"""Production voices v3 (Dec 20 night fix for 'robotic TTS cadence'): same engine as voice_cx2 (designed ref per country ->
Chatterbox Turbo + lowercase tags) but MORE takes and a LISTENING pick:
  - every line TAKES takes (default 5); lines in the episode's "retake" list get TAKES_MORE (default 8);
    temperature varies per take (0.8-1.0) for different readings
  - gate: faster-whisper word error (<= 0.12, no hallucinated length / crazy pace)
  - the gated takes (max 5, best words first) go to a free Gemini model that LISTENS to them in one request (order
    shuffled) and scores each 1-10 as a voice director (human not TTS, energy fits, natural timing, no odd pauses);
    the highest listening score wins, ties -> lower WER. No Gemini (quota/error) -> old pick (WER, then liveliness).
env: SLUG, TAKES, TAKES_MORE, GEMINI_API_KEY (optional), REDO="slug:0,2;slug2:5" (re-voice only these lines,
     keep the rest from /tmp/prev/<slug>/ = the previous voicecx3 output)
in: eps/<slug>.json, /tmp/vrefs/<code>.wav   out: /tmp/cbaudio_cx/<slug>/lineNN.wav + report.json + ref_<who>.wav"""
import base64, inspect, json, os, random, shutil, sys, time
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
from common import strip_tags, norm, wer, transcribe
try:
    import ear
except Exception:
    ear = None
torch.set_num_threads(os.cpu_count() or 4)
SLUG = os.environ["SLUG"]; TAKES = int(os.environ.get("TAKES") or 5); MORE = int(os.environ.get("TAKES_MORE") or 8)
TEMPS = [0.85, 0.95, 0.8, 1.0, 0.9, 0.85, 0.95, 0.8, 1.0, 0.9]
OUT = f"/tmp/cbaudio_cx/{SLUG}"; os.makedirs(f"{OUT}/takes", exist_ok=True)
J = None
if os.environ.get("GEMINI_API_KEY"):
    try:
        import listen as Lm
        av = Lm.pick_models()
        cands = (av if isinstance(av, list) else (av.get("flash", []) + av.get("lite", [])))
        J = Lm.Model(cands, "flash+lite") if cands else None
    except Exception as e:
        print("no listening judge:", repr(e)[:200]); J = None
from chatterbox.tts_turbo import ChatterboxTurboTTS
model = ChatterboxTurboTTS.from_pretrained(device="cpu")
sig = inspect.signature(model.generate).parameters
from faster_whisper import WhisperModel
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
ep = json.load(open(f"eps/{SLUG}.json")); RET = set(ep.get("retake", []))
REDO = {k: {int(x) for x in v.split(",") if x.strip()} for k, v in
        (p.split(":", 1) for p in os.environ.get("REDO", "").split(";") if ":" in p)}
prev = {}
if SLUG in REDO and os.path.exists(f"/tmp/prev/{SLUG}/report.json"):
    prev = {l["i"]: l for l in json.load(open(f"/tmp/prev/{SLUG}/report.json"))["lines"]}
refs = {}
for who, c in ep["cast"].items():
    refs[who] = f"/tmp/vrefs/{c['ref']}.wav"; shutil.copy(refs[who], f"{OUT}/ref_{who}.wav")
rep = {"engine": "turbo", "pick": "whisper gate + gemini listening score", "takes": TAKES, "takes_retake": MORE,
       "voices": {w: c["ref"] for w, c in ep["cast"].items()}, "lines": []}
PROMPT = """You are a voice director for a funny animated cartoon short (talking country balls). You will hear {n} takes of
the SAME line, labelled Take 1..{n}. Character: {name}. Intended feeling: {mood}. Line: "{line}"
Score every take 1-10 (one decimal) on: human (10 = sounds like a real voice actor, 1 = obvious text-to-speech cadence),
energy (lively, happy/fun cartoon energy that fits the feeling), timing (natural flow; penalise odd pauses, a pause right
before a number or year, flat robotic stress, words said wrong or cut off), overall (would you keep this take?).
Return ONLY JSON: {{"takes": [{{"take": 1, "human": n, "energy": n, "timing": n, "overall": n, "note": "..."}}], "best": n}}"""


def listen_pick(ln, cand):
    if not J or J.dead or len(cand) < 2:
        return None
    order = cand[:]; random.Random(hash(ln["text"]) & 0xffff).shuffle(order)
    parts = [{"text": PROMPT.format(n=len(order), name=ep["cast"][ln["who"]].get("name", ln["who"]), mood=ln.get("mood", "neutral"),
                                    line=strip_tags(ln["text"]))}]
    for j, t in enumerate(order):
        parts += [{"text": f"Take {j + 1}:"}, {"inline_data": {"mime_type": "audio/wav", "data": base64.b64encode(open(t["path"], "rb").read()).decode()}}]
    r = J.call(parts, gap=5.0)
    if not isinstance(r, dict) or "takes" not in r:
        print("judge failed:", str(r)[:200]); return None
    for s in r["takes"]:
        try:
            t = order[int(s["take"]) - 1]
        except Exception:
            continue
        t["listen"] = {k: s.get(k) for k in ("human", "energy", "timing", "overall", "note")}
        t["listen"]["model"] = J.name
    scored = [t for t in order if isinstance((t.get("listen") or {}).get("overall"), (int, float))]
    if not scored:
        return None
    return max(scored, key=lambda t: (t["listen"]["overall"], -t["wer"]))


for i, ln in enumerate(ep["lines"]):
    if SLUG in REDO and i not in REDO[SLUG] and os.path.exists(f"/tmp/prev/{SLUG}/line{i:02d}.wav"):
        shutil.copy(f"/tmp/prev/{SLUG}/line{i:02d}.wav", f"{OUT}/line{i:02d}.wav")
        old = dict(prev.get(i, {"i": i, "who": ln["who"], "wer": 0.0})); old["kept"] = True; rep["lines"].append(old)
        print(SLUG, i, "kept from previous run", flush=True); continue
    text = ln.get("tts") or ln["text"]
    check = strip_tags(ln.get("tts") or ln["text"]).replace("...", " ")
    n = MORE if i in RET else TAKES; takes = []
    for k in range(n):
        torch.manual_seed(1000 * i + 17 * k + 5); t0 = time.time()
        g = {kk: vv for kk, vv in {"temperature": TEMPS[k % len(TEMPS)]}.items() if kk in sig}
        a = model.generate(text, audio_prompt_path=refs[ln["who"]], **g).squeeze().cpu().numpy().astype(np.float32)
        tp = f"{OUT}/takes/line{i:02d}_t{k}.wav"; sf.write(tp, a, model.sr)
        hyp = transcribe(asr, tp, 1); e = wer(check, hyp)
        live = ((ear.analyse(tp) or {}).get("liveliness") or 0) if ear else 0
        dur = len(a) / model.sr; wps = len(norm(check)) / max(0.3, dur)
        bad = len(norm(hyp)) > 1.6 * max(1, len(norm(check))) or wps > 6.5 or wps < 1.2
        takes.append({"k": k, "temp": g.get("temperature"), "wer": round(e, 3), "live": float(live), "wps": round(wps, 2), "audio_s": round(dur, 2),
                      "cpu_s": round(time.time() - t0, 1), "heard": hyp, "bad": bad, "path": tp})
        print(SLUG, i, {x: takes[-1][x] for x in ("k", "temp", "wer", "live", "wps", "audio_s", "heard")}, flush=True)
    ok = sorted([t for t in takes if t["wer"] <= 0.12 and not t["bad"]], key=lambda t: (t["wer"], -t["live"]))
    cand = ok[:5] if len(ok) >= 2 else sorted(takes, key=lambda t: (t["bad"], t["wer"], -t["live"]))[:3]
    best = listen_pick(ln, cand); how = "listen"
    if best is None:
        best = min(takes, key=lambda t: t["wer"] + (1.0 if t["bad"] else 0) - t["live"] * 0.01); how = "wer+live"
    shutil.copy(best["path"], f"{OUT}/line{i:02d}.wav")
    rep["lines"].append({"i": i, "who": ln["who"], "tts": text, "text": check, "heard": best["heard"], "wer": best["wer"], "picked": best["k"],
                         "pick_by": how, "listen": best.get("listen"), "audio_s": best["audio_s"],
                         "takes": [{k: v for k, v in t.items() if k != "path"} for t in takes]})
    print(SLUG, i, "PICK", best["k"], how, best.get("listen"), flush=True)
    json.dump(rep, open(f"{OUT}/report.json", "w"), indent=1)
ls = [l["listen"]["overall"] for l in rep["lines"] if (l.get("listen") or {}).get("overall") is not None]
rep["listen_mean_picked"] = round(float(np.mean(ls)), 2) if ls else None
rep["flagged"] = [l["i"] for l in rep["lines"] if l["wer"] > 0.15 or ((l.get("listen") or {}).get("overall") or 10) < 6]
json.dump(rep, open(f"{OUT}/report.json", "w"), indent=1)
print(SLUG, "done flagged", rep["flagged"], "listen_mean_picked", rep["listen_mean_picked"], "mean_wer", round(float(np.mean([l["wer"] for l in rep["lines"]])), 3))

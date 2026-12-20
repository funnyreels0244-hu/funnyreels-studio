"""Production voices (Dec 20 A/B winner, variant B): designed reference per country (media:voicerefs/<code>.wav, made by
Qwen3 VoiceDesign from a text description) -> Chatterbox Turbo (MIT) clones it and performs the line, tags allowed
([sigh] [chuckle] [gasp] [angry] [sarcastic] [surprised] ...), temperature 0.85, 3 takes; faster-whisper picks the take
(words first, then liveliness; hallucinated/wrong-length takes avoided).
Text sent = line "tts" (else "say", else "text"); tts_lint.py has already failed the job on any 2+ capital word.
env: SLUG=<one episode>  TAKES=3  REDO="slug:5,6"  (prev clips in /tmp/prev/<slug>/)
in: eps/<slug>.json (cast.<who>.ref = voice code), /tmp/vrefs/<code>.wav
out: /tmp/cbaudio_cx/<slug>/lineNN.wav + report.json + ref_<who>.wav"""
import inspect, json, os, shutil, sys, time
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
from common import strip_tags, norm, wer, transcribe
try:
    import ear
except Exception:
    ear = None
torch.set_num_threads(os.cpu_count() or 4)
SLUG = os.environ["SLUG"]; TAKES = int(os.environ.get("TAKES", "3")); TEMP = 0.85
REDO = {k: {int(x) for x in v.split(",") if x.strip()} for k, v in
        (p.split(":", 1) for p in os.environ.get("REDO", "").split(";") if ":" in p)}
OUT = f"/tmp/cbaudio_cx/{SLUG}"; os.makedirs(f"{OUT}/takes", exist_ok=True)
from chatterbox.tts_turbo import ChatterboxTurboTTS
model = ChatterboxTurboTTS.from_pretrained(device="cpu")
g = {k: v for k, v in {"temperature": TEMP}.items() if k in inspect.signature(model.generate).parameters}
from faster_whisper import WhisperModel
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
ep = json.load(open(f"eps/{SLUG}.json"))
refs = {}
for who, c in ep["cast"].items():
    refs[who] = f"/tmp/vrefs/{c['ref']}.wav"; shutil.copy(refs[who], f"{OUT}/ref_{who}.wav")
rep = {"engine": "turbo", "temperature": TEMP, "takes": TAKES, "voices": {w: c["ref"] for w, c in ep["cast"].items()}, "kwargs": g, "lines": []}
prev = {}
if SLUG in REDO and os.path.exists(f"/tmp/prev/{SLUG}/report.json"):
    prev = {l["i"]: l for l in json.load(open(f"/tmp/prev/{SLUG}/report.json"))["lines"]}
for i, ln in enumerate(ep["lines"]):
    if SLUG in REDO and i not in REDO[SLUG] and os.path.exists(f"/tmp/prev/{SLUG}/line{i:02d}.wav"):
        shutil.copy(f"/tmp/prev/{SLUG}/line{i:02d}.wav", f"{OUT}/line{i:02d}.wav")
        old = dict(prev.get(i, {"i": i, "who": ln["who"], "wer": 0.0})); old["kept"] = True; rep["lines"].append(old)
        print(SLUG, i, "kept"); continue
    text = ln.get("tts") or ln.get("say") or ln["text"]
    check = strip_tags(ln.get("say") or ln.get("tts") or ln["text"]).replace("...", " ")
    best = None; takes = []
    for k in range(TAKES):
        torch.manual_seed(1000 * i + 17 * k + 5 + 131 * int(os.environ.get("SEED_OFFSET", "0"))); t0 = time.time()
        a = model.generate(text, audio_prompt_path=refs[ln["who"]], **g).squeeze().cpu().numpy().astype(np.float32)
        tp = f"{OUT}/takes/line{i:02d}_t{k}.wav"; sf.write(tp, a, model.sr)
        hyp = transcribe(asr, tp, 1); e = wer(check, hyp)
        live = ((ear.analyse(tp) or {}).get("liveliness") or 0) if ear else 0
        dur = len(a) / model.sr; wps = len(norm(check)) / max(0.3, dur)
        bad = len(norm(hyp)) > 1.6 * max(1, len(norm(check))) or wps > 6.5 or wps < 1.2
        score = e + (1.0 if bad else 0) - live * 0.01
        takes.append({"k": k, "wer": round(e, 3), "live": live, "wps": round(wps, 2), "audio_s": round(dur, 2), "cpu_s": round(time.time() - t0, 1), "heard": hyp, "bad": bad})
        print(SLUG, i, takes[-1], flush=True)
        if best is None or score < best[0]:
            best = (score, tp, k, e, hyp, dur)
    shutil.copy(best[1], f"{OUT}/line{i:02d}.wav")
    rep["lines"].append({"i": i, "who": ln["who"], "tts": text, "text": check, "heard": best[4], "wer": round(best[3], 3),
                         "picked": best[2], "audio_s": round(best[5], 2), "takes": takes})
    json.dump(rep, open(f"{OUT}/report.json", "w"), indent=1)
rep["flagged"] = [l["i"] for l in rep["lines"] if not l.get("kept") and l["wer"] > 0.15]
json.dump(rep, open(f"{OUT}/report.json", "w"), indent=1)
print(SLUG, "done flagged", rep["flagged"], "mean_wer", round(float(np.mean([l["wer"] for l in rep["lines"]])), 3))

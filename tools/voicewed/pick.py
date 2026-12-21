"""Same pick + post for every route (Dec 21 voice-fix test). For each line: Whisper gate (WER <= 0.15, sane length/pace),
then up to 5 gated takes go to ONE free Gemini lite model that listens and scores them as a voice director (same prompt as
production voicecx3); highest overall wins (no judge -> lowest WER). Then the same clip post for all routes:
trim edges at -42 dB, 24 kHz mono, loudnorm -16 LUFS. ROUTE=cur copies the current production takes (/tmp/cur/<id>.wav).
env: ROUTE, GEMINI_API_KEY  out: /tmp/vw/final/<ROUTE>/<id>.wav + /tmp/vw/final/<ROUTE>_pick.json"""
import base64, glob, json, os, random, re, subprocess, sys
sys.path.insert(0, "tools/voiceab")
from common import strip_tags, norm, wer, transcribe
R = os.environ["ROUTE"]; L = json.load(open("tools/voicewed/lines6.json"))
FIN = f"/tmp/vw/final/{R}"; os.makedirs(FIN, exist_ok=True)


def post(src, dst):
    af = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,areverse,"
          "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,loudnorm=I=-16:TP=-2:LRA=11")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-ar", "24000", "-ac", "1", dst], check=True)


rep = {"route": R, "lines": []}
if R == "cur":
    for ln in L["lines"]:
        post(f"/tmp/cur/{ln['id']}.wav", f"{FIN}/{ln['id']}.wav"); rep["lines"].append({"id": ln["id"], "src": ln["src"]})
    json.dump(rep, open(f"/tmp/vw/final/{R}_pick.json", "w"), indent=1); sys.exit(0)
from faster_whisper import WhisperModel
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
J = None
if os.environ.get("GEMINI_API_KEY"):
    try:
        import listen as Lm
        av = Lm.pick_models(); cands = av.get("lite", []) if isinstance(av, dict) else av
        J = Lm.Model(cands, "lite") if cands else None
    except Exception as e:
        print("no judge", repr(e)[:200])
PROMPT = """You are a voice director for a funny animated cartoon short (talking country balls). You will hear {n} takes of
the SAME line, labelled Take 1..{n}. Character: {name}. Intended feeling: {mood}. Line: "{line}"
Score every take 1-10 (one decimal) on: human (10 = sounds like a real voice actor, 1 = obvious text-to-speech cadence),
energy (lively, happy/fun cartoon energy that fits the feeling), timing (natural flow; penalise odd pauses, a pause right
before a number or year, flat robotic stress, words said wrong or cut off), overall (would you keep this take?).
Return ONLY JSON: {{"takes": [{{"take": 1, "human": n, "energy": n, "timing": n, "overall": n, "note": "..."}}], "best": n}}"""
for ln in L["lines"]:
    check = strip_tags(ln["tts"]).replace("...", " "); takes = []
    for p in sorted(glob.glob(f"/tmp/vw/{R}/takes/{ln['id']}_t*.wav")):
        tmp = p[:-4] + ".post.wav"; post(p, tmp)
        hyp = transcribe(asr, tmp, 1); e = wer(check, hyp)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", tmp], capture_output=True, text=True).stdout or 0)
        wps = len(norm(check)) / max(0.3, dur); bad = wps > 6.5 or wps < 1.2 or len(norm(hyp)) > 1.6 * max(1, len(norm(check)))
        takes.append({"path": tmp, "take": os.path.basename(p), "wer": round(e, 3), "heard": hyp, "audio_s": round(dur, 2), "wps": round(wps, 2), "bad": bad})
        print(R, ln["id"], takes[-1]["take"], takes[-1]["wer"], takes[-1]["heard"], flush=True)
    if not takes:
        rep["lines"].append({"id": ln["id"], "error": "no takes"}); continue
    ok = sorted([t for t in takes if t["wer"] <= 0.15 and not t["bad"]], key=lambda t: t["wer"])
    cand = ok[:5] if len(ok) >= 2 else sorted(takes, key=lambda t: (t["bad"], t["wer"]))[:3]
    best, how = None, "wer"
    if J and not J.dead and len(cand) >= 2:
        order = cand[:]; random.Random(7).shuffle(order)
        parts = [{"text": PROMPT.format(n=len(order), name=ln["who"].upper(), mood=ln["mood"], line=strip_tags(ln["tts"]))}]
        for j, t in enumerate(order):
            parts += [{"text": f"Take {j + 1}:"}, {"inline_data": {"mime_type": "audio/wav", "data": base64.b64encode(open(t["path"], "rb").read()).decode()}}]
        try:
            r = J.call(parts, gap=5.0)
            for s in r.get("takes", []):
                order[int(s["take"]) - 1]["listen"] = {k: s.get(k) for k in ("human", "energy", "timing", "overall", "note")}
            sc = [t for t in order if isinstance((t.get("listen") or {}).get("overall"), (int, float))]
            if sc:
                best, how = max(sc, key=lambda t: (t["listen"]["overall"], -t["wer"])), "listen:" + J.name
        except Exception as e:
            print("judge failed", repr(e)[:200])
    best = best or cand[0]
    subprocess.run(["cp", best["path"], f"{FIN}/{ln['id']}.wav"], check=True)
    rep["lines"].append({"id": ln["id"], "picked": best["take"], "pick_by": how, "wer": best["wer"], "heard": best["heard"], "listen": best.get("listen"),
                         "takes": [{k: v for k, v in t.items() if k != "path"} for t in takes]})
json.dump(rep, open(f"/tmp/vw/final/{R}_pick.json", "w"), indent=1)
print(R, "mean wer", round(sum(l.get("wer", 1) for l in rep["lines"]) / len(rep["lines"]), 3))

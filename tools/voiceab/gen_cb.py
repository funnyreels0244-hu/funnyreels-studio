"""Chatterbox (MIT) performer for the voice A/B.
MODE=turbo_kokoro (A: today's pipeline) | turbo_design (B: designed ref + tags, temp 0.85) | orig_design (D: original model,
exaggeration 0.7, cfg 0.3, tags stripped). 3 takes per line; faster-whisper base.en word error picks the take, ear.py
liveliness breaks ties, wrong-length takes are avoided. out: /tmp/ab/out/<VAR>/<key>.wav + gen_log.json"""
import inspect, json, os, sys, time
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
from common import strip_tags, norm, wer
import ear
torch.set_num_threads(os.cpu_count() or 4)
MODE = os.environ["MODE"]
VAR = {"turbo_kokoro": "A_control", "turbo_design": "B_design_turbo", "orig_design": "D_design_cbx"}[MODE]
LJ = json.load(open("tools/voiceab/lines.json")); TAKES = int(os.environ.get("TAKES", LJ.get("takes", 3)))
OUT = f"/tmp/ab/out/{VAR}"; os.makedirs(f"{OUT}/takes", exist_ok=True)
REFD = "/tmp/ab/krefs" if MODE == "turbo_kokoro" else "/tmp/ab/refs"
if MODE.startswith("turbo"):
    from chatterbox.tts_turbo import ChatterboxTurboTTS as M
else:
    from chatterbox.tts import ChatterboxTTS as M
model = M.from_pretrained(device="cpu")
sig = inspect.signature(model.generate).parameters


def kw(**k):
    return {a: b for a, b in k.items() if a in sig}


from faster_whisper import WhisperModel
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
log = {"mode": MODE, "var": VAR, "generate_params": list(sig), "lines": []}
for i, ln in enumerate(LJ["lines"]):
    if MODE == "turbo_kokoro":
        text, g = ln["plain"], kw(temperature=0.8)
    elif MODE == "turbo_design":
        text, g = ln["say"], kw(temperature=0.85)
    else:
        text, g = strip_tags(ln["say"]), kw(exaggeration=0.7, cfg_weight=0.3, temperature=0.8)
    ref = f"{REFD}/ref_{ln['who']}.wav"; check = ln["check"]; best = None; takes = []
    for k in range(TAKES):
        torch.manual_seed(1000 * i + 17 * k + 5); t0 = time.time()
        w = model.generate(text, audio_prompt_path=ref, **g)
        a = w.squeeze().cpu().numpy().astype(np.float32); secs = time.time() - t0
        tp = f"{OUT}/takes/{ln['key']}_t{k}.wav"; sf.write(tp, a, model.sr)
        segs, _ = asr.transcribe(tp, language="en", beam_size=1); hyp = " ".join(s.text for s in segs).strip()
        e = wer(check, hyp); an = ear.analyse(tp) or {}; live = an.get("liveliness") or 0
        dur = len(a) / model.sr; wps = len(norm(check)) / max(0.3, dur)
        bad = len(norm(hyp)) > 1.6 * max(1, len(norm(check))) or wps > 6.5 or wps < 1.2
        score = e + (1.0 if bad else 0) - live * 0.01
        takes.append({"k": k, "wer": round(e, 3), "live": live, "wps": round(wps, 2), "cpu_s": round(secs, 1), "audio_s": round(dur, 2), "heard": hyp, "bad": bad})
        print(VAR, ln["key"], takes[-1], flush=True)
        if best is None or score < best[0]:
            best = (score, tp, k)
    a, sr = sf.read(best[1], dtype="float32"); sf.write(f"{OUT}/{ln['key']}.wav", a, sr)
    log["lines"].append({"key": ln["key"], "who": ln["who"], "text": text, "kwargs": g, "picked": best[2], "takes": takes})
    json.dump(log, open(f"{OUT}/gen_log.json", "w"), indent=1)
print(VAR, "done")

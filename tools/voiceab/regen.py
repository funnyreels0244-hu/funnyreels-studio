"""Fix pass: re-voice a few lines the AI panel flagged, with the SAME engine + designed refs as the variant, using rewritten
TTS text (beats, tags, numbers split out). 5 takes; among takes whose words are right (WER <= 0.12) keep the LIVELIEST
(performance first), else the lowest WER. Same post as score.py (trim -45 dB, 8 ms fades, -16 LUFS, 40 ms pads).
env: VAR=B_design_turbo|D_design_cbx, REGEN='{"t01": "[chuckle] Your tree? ..."}' (check text = tags stripped)
out: /tmp/ab/regen/<VAR>/<key>.wav + regen_log.json"""
import json, os, subprocess, sys, time
import numpy as np, soundfile as sf, torch, pyloudnorm as pyln
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
from common import strip_tags, wer, transcribe
import ear
torch.set_num_threads(os.cpu_count() or 4)
VAR = os.environ["VAR"]; REGEN = json.loads(os.environ.get("REGEN") or "{}"); TAKES = int(os.environ.get("TAKES", "5"))
LJ = json.load(open("tools/voiceab/lines.json")); L = {l["key"]: l for l in LJ["lines"]}
OUT = f"/tmp/ab/regen/{VAR}"; os.makedirs(f"{OUT}/takes", exist_ok=True)
if VAR == "B_design_turbo":
    from chatterbox.tts_turbo import ChatterboxTurboTTS as M
    g = {"temperature": 0.85}; keep_tags = True
elif VAR == "D_design_cbx":
    from chatterbox.tts import ChatterboxTTS as M
    g = {"exaggeration": 0.7, "cfg_weight": 0.3, "temperature": 0.8}; keep_tags = False
else:
    sys.exit(f"regen supports B_design_turbo / D_design_cbx, not {VAR}")
model = M.from_pretrained(device="cpu")
import inspect
sig = inspect.signature(model.generate).parameters; g = {k: v for k, v in g.items() if k in sig}
from faster_whisper import WhisperModel
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
SR = 48000; meter = pyln.Meter(SR); log = []
for key, say in REGEN.items():
    who = L[key]["who"]; text = say if keep_tags else strip_tags(say); check = strip_tags(say).replace("...", " ")
    takes = []
    for k in range(TAKES):
        torch.manual_seed(500 + 37 * k + len(key)); t0 = time.time()
        a = model.generate(text, audio_prompt_path=f"/tmp/ab/refs/ref_{who}.wav", **g).squeeze().cpu().numpy().astype(np.float32)
        tp = f"{OUT}/takes/{key}_t{k}.wav"; sf.write(tp, a, model.sr)
        h = transcribe(asr, tp, 5); e = wer(check, h); live = (ear.analyse(tp) or {}).get("liveliness") or 0
        takes.append({"k": k, "wer": round(e, 3), "live": float(live), "heard": h, "path": tp, "cpu_s": round(time.time() - t0, 1)})
        print(VAR, key, takes[-1], flush=True)
    ok = [t for t in takes if t["wer"] <= 0.12]
    best = max(ok, key=lambda t: t["live"]) if ok else min(takes, key=lambda t: t["wer"])
    tmp = f"{OUT}/{key}.t.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", best["path"], "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                    "-ar", str(SR), "-ac", "1", tmp], check=True)
    y, _ = sf.read(tmp, dtype="float32"); os.remove(tmp); f = int(0.008 * SR)
    y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    y = pyln.normalize.loudness(y, meter.integrated_loudness(y), -16.0); pk = float(np.max(np.abs(y)) + 1e-9)
    if pk > 0.89:
        y *= 0.89 / pk
    pad = np.zeros(int(0.04 * SR), np.float32)
    sf.write(f"{OUT}/{key}.wav", np.concatenate([pad, y, pad]).astype(np.float32), SR, subtype="PCM_16")
    log.append({"key": key, "who": who, "text": text, "picked": best["k"], "takes": [{k: v for k, v in t.items() if k != "path"} for t in takes]})
json.dump(log, open(f"{OUT}/regen_log.json", "w"), indent=1)

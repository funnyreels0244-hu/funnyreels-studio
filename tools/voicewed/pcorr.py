"""Pitch-corrected IndexTTS-2 (critic ask, Dec 21): shift each idx take so its median pitch matches the current production
take of the same line (formant-preserving rubberband), to test 'idx acting + current identity'. in: /tmp/vw/final/{idx,cur}
out: /tmp/vw/final/idxpc/<id>.wav + /tmp/vw/final/idxpc_shift.json"""
import json, os, subprocess, numpy as np, librosa
def med(p):
    y, sr = librosa.load(p, sr=16000); f, v, _ = librosa.pyin(y, fmin=60, fmax=500, sr=sr, frame_length=1024); f = f[v]; return float(np.nanmedian(f))
os.makedirs("/tmp/vw/final/idxpc", exist_ok=True); log = {}
for fn in sorted(os.listdir("/tmp/vw/final/idx")):
    if not fn.endswith(".wav"): continue
    a, b = med(f"/tmp/vw/final/idx/{fn}"), med(f"/tmp/vw/final/cur/{fn}"); st = 12 * np.log2(b / a); log[fn] = round(float(st), 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"/tmp/vw/final/idx/{fn}", "-af", f"rubberband=pitch={2 ** (st / 12):.5f}:formant=preserved,loudnorm=I=-16:TP=-2",
                    "-ar", "24000", "-ac", "1", f"/tmp/vw/final/idxpc/{fn}"], check=True)
json.dump(log, open("/tmp/vw/final/idxpc_shift.json", "w"), indent=1); print(log)

"""Fix pass for one A/B variant: per-character formant-preserving pitch shift + optional per-line tempo, then -16 LUFS.
env: VAR (source variant), SHIFTS='{"de": -2.5}', TEMPO='{"t01": 1.06}', SRC=media/voicelab/ab10/clips, OUT=/tmp/ab/tree/FIX
writes OUT/lineNN.wav for the tree lines (t00..t07) and OUT/../fix_log.json"""
import json, os, subprocess
import numpy as np, soundfile as sf, pyloudnorm as pyln
LJ = json.load(open("tools/voiceab/lines.json"))
VAR = os.environ["VAR"]; SRC = os.environ.get("SRC", "media/voicelab/ab10/clips"); OUT = os.environ.get("OUT", "/tmp/ab/tree/FIX")
SH = json.loads(os.environ.get("SHIFTS") or "{}"); TE = json.loads(os.environ.get("TEMPO") or "{}")
os.makedirs(OUT, exist_ok=True); m = pyln.Meter(48000); log = []
tree = [l for l in LJ["lines"] if l["scene"] == "tree"]
for i, ln in enumerate(tree):
    src = f"{SRC}/{VAR}/{ln['key']}.wav"; dst = f"{OUT}/line{i:02d}.wav"
    st = float(SH.get(ln["who"], 0)); tp = float(TE.get(ln["key"], 1.0)); af = []
    if abs(st) > 0.01:
        af.append(f"rubberband=pitch={2 ** (st / 12):.5f}:formant=preserved")
    if abs(tp - 1) > 0.001:
        af.append(f"rubberband=tempo={tp:.4f}:formant=preserved")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", src] + (["-af", ",".join(af)] if af else []) + ["-ar", "48000", "-ac", "1", dst + ".t.wav"]
    subprocess.run(cmd, check=True)
    a, _ = sf.read(dst + ".t.wav", dtype="float32"); os.remove(dst + ".t.wav")
    try:
        a = pyln.normalize.loudness(a, m.integrated_loudness(a), -16.0)
    except Exception:
        pass
    pk = float(np.max(np.abs(a)) + 1e-9)
    if pk > 0.89:
        a *= 0.89 / pk
    sf.write(dst, a.astype(np.float32), 48000, subtype="PCM_16")
    log.append({"key": ln["key"], "who": ln["who"], "shift_st": st, "tempo": tp})
json.dump({"var": VAR, "shifts": SH, "tempo": TE, "lines": log}, open(os.path.join(os.path.dirname(OUT.rstrip("/")), "fix_log.json"), "w"), indent=1)
print(json.dumps(log))

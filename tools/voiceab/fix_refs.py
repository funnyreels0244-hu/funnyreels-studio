"""Pitch-separate designed refs (formant-preserving rubberband; falls back to asetrate if ffmpeg lacks rubberband).
Shifts come from lines.json "ref_shift_st" so the same casting rule applies to every variant that uses designed refs.
in/out: /tmp/ab/refs/ref_<who>.wav (original kept as ref_<who>.orig.wav)"""
import json, os, shutil, subprocess
LJ = json.load(open("tools/voiceab/lines.json"))
has_rb = "rubberband" in subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
for who, stv in LJ.get("ref_shift_st", {}).items():
    p = f"/tmp/ab/refs/ref_{who}.wav"
    if not os.path.exists(p):
        continue
    o = p[:-4] + ".orig.wav"
    if not os.path.exists(o):
        shutil.copy(p, o)
    r = 2 ** (stv / 12)
    af = f"rubberband=pitch={r:.5f}:formant=preserved" if has_rb else f"asetrate=24000*{r:.5f},aresample=24000,atempo={1 / r:.5f}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", o, "-af", af, p], check=True)
    print(who, stv, "st", "rubberband" if has_rb else "asetrate fallback")

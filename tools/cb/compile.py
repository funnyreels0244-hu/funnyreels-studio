"""Join Country Court cases into one long video (TikTok pays only for 1 min+).
usage: python3 compile.py out.mp4 a.mp4 b.mp4 ...   (slide transitions, 0.3 s)"""
import json, subprocess, sys

out, clips = sys.argv[1], sys.argv[2:]
dur = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", c]).decode()) for c in clips]
T = 0.3
args = []
for c in clips:
    args += ["-i", c]
v, a, fc = "[0:v]", "[0:a]", []
off = 0.0
for i in range(1, len(clips)):
    off += dur[i - 1] - T
    nv, na = f"[v{i}]", f"[a{i}]"
    tr = "slideleft" if i % 2 else "slideup"
    fc.append(f"{v}[{i}:v]xfade=transition={tr}:duration={T}:offset={off:.3f}{nv}")
    fc.append(f"{a}[{i}:a]acrossfade=d={T}{na}")
    v, a = nv, na
fc.append(f"{a}loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
cmd = ["ffmpeg", "-y", "-loglevel", "error"] + args + ["-filter_complex", ";".join(fc), "-map", v, "-map", "[aout]",
       "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", "16", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print(out, round(sum(dur) - T * (len(clips) - 1), 2), "s")

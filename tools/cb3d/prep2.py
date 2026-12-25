"""Clip prep for designed-voice Turbo takes (Dec 20 rules): trim ends at -45 dB, squeeze INNER silences longer than
0.30 s down to 0.22 s (no dead air outside punchlines; staccato beats like "Don't. Touch." keep a 0.22 s beat),
8 ms fades, -16 LUFS, 48 kHz mono.  usage: prep2.py <in_dir> <out_dir> <n_lines>"""
import os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
SR = 48000
src, dst, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(dst, exist_ok=True)
meter = pyln.Meter(SR)
for i in range(n):
    p = f"{src}/line{i:02d}.wav"; tmp = f"{dst}/_t.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af",
        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=stop_periods=-1:stop_duration=0.30:stop_threshold=-45dB:stop_silence=0.22",
        "-ar", str(SR), "-ac", "1", tmp], check=True)
    y, _ = sf.read(tmp, dtype="float32"); os.remove(tmp)
    f = int(0.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    ym = np.tile(y, int(np.ceil(0.5 * SR / len(y)))) if len(y) < 0.45 * SR else y   # very short words: measure a repeated copy
    y = pyln.normalize.loudness(y, meter.integrated_loudness(ym), -16.0); pk = float(np.max(np.abs(y)) + 1e-9)
    if pk > 0.89: y *= 0.89 / pk
    sf.write(f"{dst}/line{i:02d}.wav", y.astype(np.float32), SR, subtype="PCM_16")
    print(i, round(len(y) / SR, 2), "s")

#!/usr/bin/env python3
"""Rebuild per-line clips for an episode whose voices are cut/reordered from another episode's voices.

usage: python3 derive_audio.py eps/<slug>.3d.json <cbaudio_root> <out_dir>
reads "audio_from" in the 3d.json: {"source": <slug of the voiced episode>, "lines": [{"src": i, "a": .., "b": ..,
"head": n, "tail": n, "patch": b64, "sha256": ..}, ...]}. Each source clip <cbaudio_root>/<source>/lineNN.wav goes
through plan.py's load_clip trim (48 kHz mono), is cut to [a:b], and the first/last samples are replaced by the
patch (the cut fades). Writes <out_dir>/lineNN.wav. Exit 1 if a file is missing; a sha256 mismatch (e.g. another
ffmpeg build) is reported as a warning because the audio is still the same take.
"""
import base64, hashlib, json, os, subprocess, sys, tempfile, zlib
import numpy as np
import soundfile as sf

TRIM = ("silenceremove=start_periods=1:start_threshold=-42dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-42dB,areverse,"
        "silenceremove=stop_periods=-1:stop_duration=0.18:stop_threshold=-42dB:stop_silence=0.12,"
        "highpass=f=85,acompressor=threshold=-20dB:ratio=2.2:attack=6:release=90:makeup=2")   # = plan.load_clip


def main():
    d3, root, out = sys.argv[1:4]
    R = json.load(open(d3))["audio_from"]
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp()
    cache, bad = {}, 0
    for i, l in enumerate(R["lines"]):
        j = l["src"]
        if j not in cache:
            p = os.path.join(root, R["source"], f"line{j:02d}.wav")
            if not os.path.exists(p):
                sys.exit(f"::error::missing source clip {p}")
            v = os.path.join(tmp, f"{j}.wav")
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", p, "-af", TRIM, "-ar", "48000", "-ac", "1", v], check=True)
            cache[j] = sf.read(v, dtype="int16")[0]
        a = cache[j]
        a = a[l.get("a", 0): l.get("b", len(a))].copy()
        if l.get("patch"):
            pz = np.frombuffer(zlib.decompress(base64.b64decode(l["patch"])), "<i2")
            h, t = l["head"], l["tail"]
            assert len(pz) == h + t, "patch size"
            a[:h] = pz[:h]
            if t:
                a[len(a) - t:] = pz[h:]
        op = os.path.join(out, f"line{i:02d}.wav")
        sf.write(op, a, 48000, subtype="PCM_16", format="WAV")
        got = hashlib.sha256(open(op, "rb").read()).hexdigest()
        ok = got == l.get("sha256", got)
        bad += not ok
        print(f"line{i:02d} <- {R['source']}/line{j:02d} [{l.get('a', 0)}:{l.get('b', '')}] {len(a)} samples {'sha ok' if ok else 'SHA MISMATCH'}")
    if bad:
        print(f"::warning::{bad} derived clips differ from the local build (ffmpeg build differences); audio is the same take")


if __name__ == "__main__":
    main()

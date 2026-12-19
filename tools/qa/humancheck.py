"""Human-reaction predictor for Funnyreels audio (free, MIT).

UTMOS22 (via tarepan/SpeechMOS, MIT) predicts the 1-5 "naturalness" score a panel of human
listeners would give a voice clip. It was trained on thousands of human ratings (VoiceMOS 2022).
Rough reading: 4.0+ sounds natural to most people, 3.5-4.0 OK, under 3.5 people hear "AI".

env: DIRS="media/cbaudio/bestcars2 media/voicelab/gemini ..." (folders of .wav), OUT=humancheck
writes OUT/<folder-name>.json with a score per clip plus mean/min, and prints a ranking.
"""
import glob, json, os, sys

import librosa
import numpy as np
import torch

OUT = os.environ.get("OUT", "humancheck")
os.makedirs(OUT, exist_ok=True)
pred = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
pred.eval()


def mos(path):
    wav, sr = librosa.load(path, sr=16000, mono=True)
    if len(wav) < 1600:
        return None
    with torch.no_grad():
        return float(pred(torch.from_numpy(wav).unsqueeze(0), 16000)[0])


rows = []
for d in os.environ.get("DIRS", "").split():
    files = sorted(glob.glob(os.path.join(d, "**", "*.wav"), recursive=True))
    files = [f for f in files if "/takes/" not in f and "/ref_" not in os.path.basename(f) and not os.path.basename(f).startswith("ref_")]
    scores = {os.path.relpath(f, d): mos(f) for f in files}
    vals = [v for v in scores.values() if v is not None]
    res = {"folder": d, "n": len(vals), "mean": round(float(np.mean(vals)), 3) if vals else None,
           "min": round(float(np.min(vals)), 3) if vals else None,
           "below_3_5": [k for k, v in scores.items() if v is not None and v < 3.5],
           "scores": {k: (round(v, 3) if v is not None else None) for k, v in scores.items()}}
    name = d.strip("/").replace("media/", "").replace("/", "__")
    json.dump(res, open(f"{OUT}/{name}.json", "w"), indent=1)
    rows.append((res["mean"] or 0, d, res["n"], res["min"]))
    print(f"{d}: mean MOS {res['mean']} min {res['min']} n={res['n']} below3.5={len(res['below_3_5'])}")

print("\nRANKING (predicted human naturalness, 1-5):")
for m, d, n, mn in sorted(rows, reverse=True):
    print(f"  {m:.2f}  {d}  (n={n}, worst={mn})")

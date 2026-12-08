"""Make every line of every episode with Phonon 31m (Apache-2.0), then Whisper-check the words.
Output: /tmp/cbaudio/<ep>/lineNN.wav + report.json"""
import glob, json, os, re, sys, time
import numpy as np, soundfile as sf, ptts

OUT = "/tmp/cbaudio"
tts = ptts.TTS(lang="en")
sr = tts.sample_rate
eps = sys.argv[1:] or sorted(glob.glob("eps/*.json"))
for path in eps:
    ep = os.path.splitext(os.path.basename(path))[0]
    d = json.load(open(path))
    os.makedirs(f"{OUT}/{ep}", exist_ok=True)
    rep = []
    for i, ln in enumerate(d["lines"]):
        c = d["cast"][ln["who"]]
        text = ln.get("say", ln["text"])
        best = None
        for seed in (4242, 7, 99):  # up to 3 takes; keep the one Whisper hears best (scored later)
            a = tts.synth(text, voice=c["phonon"], seed=seed).astype(np.float32)
            sf.write(f"{OUT}/{ep}/line{i:02d}_s{seed}.wav", a, sr)
        rep.append({"i": i, "who": ln["who"], "voice": c["phonon"], "text": text})
    json.dump(rep, open(f"{OUT}/{ep}/lines.json", "w"), indent=1)
    print(ep, "done", len(rep))

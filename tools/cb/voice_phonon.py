"""Make every line of every episode with Phonon 31m (Apache-2.0): several spellings x 3 seeds per line.
ONLY="chess:8,paper:8" limits it to some lines. Output: /tmp/cbaudio/<ep>/lineNN_*.wav + lines.json"""
import glob, json, os, sys
import numpy as np, soundfile as sf, ptts

OUT = "/tmp/cbaudio"
only = {}
for item in filter(None, os.environ.get("ONLY", "").split(",")):
    if ":" in item:
        e, i = item.split(":"); only.setdefault(e, set()).add(int(i))
    else:
        only[item] = None  # whole episode
tts = ptts.TTS(lang="en")
sr = tts.sample_rate
for path in sorted(glob.glob("eps/*.json")):
    ep = os.path.splitext(os.path.basename(path))[0]
    if only and ep not in only:
        continue
    d = json.load(open(path))
    os.makedirs(f"{OUT}/{ep}", exist_ok=True)
    rep = []
    for i, ln in enumerate(d["lines"]):
        if only and only[ep] is not None and i not in only[ep]:
            continue
        c = d["cast"][ln["who"]]
        texts = ln.get("say_options") or [ln.get("say", ln["text"])]
        for k, text in enumerate(texts):
            for seed in (4242, 7, 99):
                a = tts.synth(text, voice=c["phonon"], seed=seed).astype(np.float32)
                sf.write(f"{OUT}/{ep}/line{i:02d}_o{k}_s{seed}.wav", a, sr)
        rep.append({"i": i, "who": ln["who"], "voice": c["phonon"], "text": ln.get("check", texts[0]), "options": texts})
    json.dump(rep, open(f"{OUT}/{ep}/lines.json", "w"), indent=1)
    print(ep, "done", len(rep))

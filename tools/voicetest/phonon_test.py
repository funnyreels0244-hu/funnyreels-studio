"""Voice test: Phonon 31m (Apache-2.0, CPU). Writes a sampler of every built-in voice + the coffee dialogue."""
import json, os, time
import numpy as np, soundfile as sf, ptts

OUT = "/tmp/vt"; os.makedirs(OUT, exist_ok=True)
lines = json.load(open("tools/voicetest/lines.json"))
try:
    cat = ptts.catalog_voices(ptts.DEFAULT_VOICE_CATALOG)
except TypeError:
    cat = ptts.catalog_voices()
json.dump(cat, open(f"{OUT}/phonon_voices.json", "w"), indent=1)
print("voices:", len(cat))
for v in cat:
    print(v)
t0 = time.time()
tts = ptts.TTS(lang="en")
sr = tts.sample_rate
print("loaded", round(time.time() - t0, 1), "s, sr", sr)
gap = lambda s: np.zeros(int(sr * s), dtype=np.float32)
parts = []
t0 = time.time()
for i, v in enumerate(cat):
    a = tts.synth(f"Number {i + 1}. Excuse me? It grows in MY mountains!", voice=v["name"])
    parts += [a.astype(np.float32), gap(0.6)]
sf.write(f"{OUT}/phonon_sampler.wav", np.concatenate(parts), sr)
print("sampler", round(time.time() - t0, 1), "s")
# pick 3 distinct male voices for the dialogue by description
desc = lambda v: (v.get("description") or "").lower()
males = [v for v in cat if "male" in desc(v) and "female" not in desc(v)] or cat
pick = {"ye": males[0]["name"], "et": males[min(1, len(males) - 1)]["name"],
        "un": next((v["name"] for v in males if any(k in desc(v) for k in ("deep", "older", "mature", "british"))), males[-1]["name"])}
print("dialogue voices", pick)
parts, rep = [], []
t0 = time.time()
for i, (who, text, _) in enumerate(lines):
    a = tts.synth(text, voice=pick[who]).astype(np.float32)
    sf.write(f"{OUT}/phonon_line{i:02d}.wav", a, sr)
    rep.append({"i": i, "who": who, "text": text, "sec": round(len(a) / sr, 2)})
    parts += [a, gap(0.15)]
sf.write(f"{OUT}/phonon_dialogue.wav", np.concatenate(parts), sr)
json.dump({"pick": pick, "lines": rep, "synth_sec": round(time.time() - t0, 1)}, open(f"{OUT}/phonon_report.json", "w"), indent=1)
print("dialogue done", round(time.time() - t0, 1), "s")

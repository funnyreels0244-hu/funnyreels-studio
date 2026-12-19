"""Kokoro-82M (Apache-2.0) plain baseline, cast voices from the episode files. out: /tmp/vb/bake_kokoro/<key>.wav"""
import json, os, time, soundfile as sf
from kokoro_onnx import Kokoro
L = json.load(open("tools/voicebake/lines.json"))["lines"]
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin"); times = {}
OUT = "/tmp/vb/bake_kokoro"; os.makedirs(OUT, exist_ok=True)
for ln in L:
    t = time.time()
    a, sr = k.create(ln["kok_text"], voice=ln["kokoro"], speed=0.95 if ln["role"] == "judge" else 1.08, lang="en-us")
    sf.write(f"{OUT}/{ln['key']}.wav", a, sr); times[f"bake_kokoro/{ln['key']}"] = round(time.time() - t, 2)
json.dump(times, open("/tmp/vb/times_kokoro.json", "w")); print(times)

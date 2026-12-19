"""Kokoro-82M plain (our old voice) and a 'toon' version: pitch and formants up ~4 semitones, the squeaky cartoon-ball sound
many countryball/object shorts use. out: /tmp/vl/kokoro_plain/, /tmp/vl/kokoro_toon/"""
import json, os, subprocess, time, soundfile as sf
from kokoro_onnx import Kokoro
L = json.load(open("tools/voicelab/lines.json"))["lines"]
V = {"ee": "am_puck", "lv": "am_liam", "un": "am_onyx"}
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin"); times = {}
for d in ("kokoro_plain", "kokoro_toon"): os.makedirs(f"/tmp/vl/{d}", exist_ok=True)
for ln in L:
    t = time.time()
    a, sr = k.create(ln["check"], voice=V[ln["who"]], speed=1.05, lang="en-us")
    p = f"/tmp/vl/kokoro_plain/line{ln['i']:02d}.wav"; sf.write(p, a, sr); times[f"kokoro_plain/{ln['i']}"] = round(time.time() - t, 1)
    f = 1.26 if ln["who"] != "un" else 1.12   # judge stays a bit deeper
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", f"asetrate={sr}*{f},aresample={sr},atempo={1.0 / f:.4f}",
                    f"/tmp/vl/kokoro_toon/line{ln['i']:02d}.wav"], check=True)
json.dump(times, open("/tmp/vl/times_kokoro.json", "w")); print(times)

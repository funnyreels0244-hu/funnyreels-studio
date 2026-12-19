"""Orpheus 3B (Canopy Labs) Q4 GGUF on llama.cpp CPU + SNAC decode (isaiahbjork/orpheus-tts-local, Apache-2.0).
Named stock voices recorded for the model (leo, zac, dan), emotion tags <chuckle> <laugh>. out: /tmp/vl/orpheus/lineNN.wav"""
import json, os, sys, time
sys.path.insert(0, "/tmp/otl")
import types
sys.modules["sounddevice"] = types.ModuleType("sounddevice")  # no sound card on runners; we only write wav files
import gguf_orpheus as go
L = json.load(open("tools/voicelab/lines.json"))["lines"]
V = {"ee": "leo", "lv": "zac", "un": "dan"}
os.makedirs("/tmp/vl/orpheus", exist_ok=True); times = {}
for ln in L:
    t = time.time()
    go.generate_speech_from_api(prompt=ln["orpheus"], voice=V[ln["who"]], output_file=f"/tmp/vl/orpheus/line{ln['i']:02d}.wav", max_tokens=1100)
    times[f"orpheus/{ln['i']}"] = round(time.time() - t, 1); print(times, flush=True)
json.dump(times, open("/tmp/vl/times_orpheus.json", "w"))

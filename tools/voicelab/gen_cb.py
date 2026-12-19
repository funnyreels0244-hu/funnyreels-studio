"""Chatterbox with its OWN built-in voice (no Kokoro reference). Tests whether cloning a synthetic Kokoro timbre is what makes ours sound fake.
out: /tmp/vl/cbo_default/lineNN.wav (original model, exaggeration 0.7 cfg 0.3) and /tmp/vl/cbt_default/ (Turbo)."""
import json, os, time, torch, soundfile as sf
L = json.load(open("tools/voicelab/lines.json"))["lines"]
times = {}
from chatterbox.tts import ChatterboxTTS
m = ChatterboxTTS.from_pretrained(device="cpu")
os.makedirs("/tmp/vl/cbo_default", exist_ok=True)
for ln in L:
    torch.manual_seed(7 + ln["i"]); t = time.time()
    w = m.generate(ln["check"], exaggeration=0.4 if ln["who"] == "un" else 0.7, cfg_weight=0.5 if ln["who"] == "un" else 0.3)
    sf.write(f"/tmp/vl/cbo_default/line{ln['i']:02d}.wav", w.squeeze().numpy(), m.sr); times[f"cbo_default/{ln['i']}"] = round(time.time() - t, 1)
del m
try:
    from chatterbox.tts_turbo import ChatterboxTurboTTS
    m = ChatterboxTurboTTS.from_pretrained(device="cpu")
    os.makedirs("/tmp/vl/cbt_default", exist_ok=True)
    for ln in L:
        torch.manual_seed(7 + ln["i"]); t = time.time()
        w = m.generate(ln["turbo"])
        sf.write(f"/tmp/vl/cbt_default/line{ln['i']:02d}.wav", w.squeeze().numpy(), m.sr); times[f"cbt_default/{ln['i']}"] = round(time.time() - t, 1)
except Exception as e:
    print("turbo default voice failed:", repr(e)[:300])
json.dump(times, open("/tmp/vl/times_cb.json", "w")); print(times)

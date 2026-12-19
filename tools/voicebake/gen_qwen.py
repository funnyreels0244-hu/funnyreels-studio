"""Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0) on CPU: an ORIGINAL voice designed from a text description per character
(no reference audio, nobody cloned). Fixed seed per character. out: /tmp/vb/bake_qwen/<key>.wav + qwen_log.json"""
import json, os, time, traceback
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
from qwen_tts import Qwen3TTSModel
LJ = json.load(open("tools/voicebake/lines.json")); L = LJ["lines"]
OUT = "/tmp/vb/bake_qwen"; os.makedirs(OUT, exist_ok=True)
t0 = time.time()
try:
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
except Exception as e:
    print("sdpa load failed, retry default:", repr(e)[:300])
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
log = {"load_s": round(time.time() - t0, 1), "lines": []}; times = {}
print("loaded in", log["load_s"])
for ln in L:
    torch.manual_seed(LJ["qwen_seed"][ln["role"]]); t = time.time()
    try:
        wavs, sr = m.generate_voice_design(text=ln["text"], language="English", instruct=ln["qwen_instruct"])
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); dt = time.time() - t
        sf.write(f"{OUT}/{ln['key']}.wav", a, sr); times[f"bake_qwen/{ln['key']}"] = round(dt, 1)
        log["lines"].append({"key": ln["key"], "cpu_s": round(dt, 1), "audio_s": round(len(a) / sr, 2)})
        print(ln["key"], f"cpu={dt:.1f}s audio={len(a)/sr:.2f}s", flush=True)
    except Exception:
        traceback.print_exc(); log["lines"].append({"key": ln["key"], "error": traceback.format_exc()[-400:]})
    json.dump(log, open(f"{OUT}/qwen_log.json", "w"), indent=1)
    json.dump(times, open("/tmp/vb/times_qwen.json", "w"))
print(json.dumps(log, indent=1))

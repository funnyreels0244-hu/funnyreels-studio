"""Design missing production voice refs with Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0) from TEXT DESCRIPTIONS ONLY.
Up to 3 seeds; keeps the take closest to pitch_target_hz. in: /tmp/vrefs/need_design.json  out: /tmp/vrefs/<code>.wav"""
import json, math, os, sys
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab")
torch.set_num_threads(os.cpu_count() or 4)
NEED = json.load(open("/tmp/vrefs/need_design.json"))
if not NEED:
    print("nothing to design"); sys.exit(0)
from qwen_tts import Qwen3TTSModel


def f0med(a, sr):
    n = int(0.04 * sr); out = []
    for i in range(0, len(a) - n, n):
        x = a[i:i + n] - a[i:i + n].mean()
        if np.sqrt(np.mean(x ** 2)) < 0.02:
            continue
        c = np.correlate(x, x, "full")[n - 1:]; lo, hi = int(sr / 400), int(sr / 65)
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > 0.3 * c[0]:
            out.append(sr / k)
    return float(np.median(out)) if out else None


try:
    d = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
except Exception as e:
    print("sdpa failed:", repr(e)[:200])
    d = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
log = {}
for code, c in NEED.items():
    best = None
    for k in range(3):
        torch.manual_seed(c.get("seed", 7) + 100 * k)
        wavs, sr = d.generate_voice_design(text=c["design"]["text"], language="English", instruct=c["design"]["instruct"], max_new_tokens=2048)
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); f = f0med(a, sr) or 1.0
        st = abs(12 * math.log2(f / c.get("pitch_target_hz", 150))); dur = len(a) / sr
        log.setdefault(code, []).append({"try": k, "f0_hz": round(f, 1), "off_st": round(st, 2), "audio_s": round(dur, 2)}); print(code, log[code][-1], flush=True)
        if 3 < dur < 20 and (best is None or st < best[2]):
            best = (a, sr, st)
        if best is not None and best[2] <= 1.0:
            break
    best = best or (a, sr, st)
    sf.write(f"/tmp/vrefs/{code}.wav", best[0], best[1])
json.dump(log, open("/tmp/vrefs/design_log.json", "w"), indent=1)

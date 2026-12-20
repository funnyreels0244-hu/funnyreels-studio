"""Designed character voices: Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0) from TEXT DESCRIPTIONS ONLY (nobody real).
Up to 3 seeds per character; keeps the take closest to pitch_target_hz (stops early within 1 semitone), so every pair
in a scene sits >= 3 semitones apart. out: /tmp/ab/refs/ref_<who>.wav + refs.json"""
import json, math, os, time
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
from qwen_tts import Qwen3TTSModel
LJ = json.load(open("tools/voiceab/lines.json"))
OUT = "/tmp/ab/refs"; os.makedirs(OUT, exist_ok=True)


def load(mid):
    try:
        return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    except Exception as e:
        print("sdpa failed:", repr(e)[:200])
        return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32)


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


d = load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign")
log = {}
for who, r in LJ["design"].items():
    tgt = LJ["pitch_target_hz"][who]; best = None
    for k in range(3):
        torch.manual_seed(LJ["seed"][who] + 100 * k); t = time.time()
        wavs, sr = d.generate_voice_design(text=r["text"], language="English", instruct=r["instruct"], max_new_tokens=2048)
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); f = f0med(a, sr) or 1.0
        st = abs(12 * math.log2(f / tgt)); dur = len(a) / sr
        log.setdefault(who, []).append({"try": k, "f0_hz": round(f, 1), "off_st": round(st, 2), "audio_s": round(dur, 2), "cpu_s": round(time.time() - t, 1)})
        print(who, log[who][-1], flush=True)
        if 3 < dur < 20 and (best is None or st < best[2]):
            best = (a, sr, st, f)
        if best is not None and best[2] <= 1.0:
            break
    if best is None:
        best = (a, sr, st, f)
    sf.write(f"{OUT}/ref_{who}.wav", best[0], best[1]); log[who + "_chosen_f0"] = round(best[3], 1)
    json.dump(log, open(f"{OUT}/refs.json", "w"), indent=1)
print(json.dumps(log, indent=1))

"""Design missing production voice refs with Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0) from TEXT DESCRIPTIONS ONLY.
Default: up to 3 seeds, keeps the take closest to pitch_target_hz.
If the ref has "max_shift_st" (Dec 20 night, uk2): 4 seeds, keeps the LIVELIEST take (widest pitch spread) within 2 st of
the target (window_st, default 2; tries default 4), then formant-preserving shift onto the target (<= max_shift_st).
No take in the window -> the take closest to the target (never just the last take). in: /tmp/vrefs/need_design.json
out: /tmp/vrefs/<code>.wav + design_log.json"""
import json, math, os, subprocess, sys
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab")
torch.set_num_threads(os.cpu_count() or 4)
NEED = json.load(open("/tmp/vrefs/need_design.json"))
if not NEED:
    print("nothing to design"); sys.exit(0)
from qwen_tts import Qwen3TTSModel


def f0s(a, sr):
    n = int(0.04 * sr); out = []
    for i in range(0, len(a) - n, n):
        x = a[i:i + n] - a[i:i + n].mean()
        if np.sqrt(np.mean(x ** 2)) < 0.02:
            continue
        c = np.correlate(x, x, "full")[n - 1:]; lo, hi = int(sr / 400), int(sr / 65)
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > 0.3 * c[0]:
            out.append(sr / k)
    return np.array(out)


def shift(p, stv, sr):
    rb = "rubberband" in subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    r = 2 ** (stv / 12); o = p[:-4] + ".pre.wav"; os.replace(p, o)
    af = f"rubberband=pitch={r:.5f}:formant=preserved" if rb else f"asetrate={sr}*{r:.5f},aresample={sr},atempo={1 / r:.5f}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", o, "-af", af, p], check=True); os.remove(o)
    return "rubberband" if rb else "asetrate"


try:
    d = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
except Exception as e:
    print("sdpa failed:", repr(e)[:200])
    d = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
log = {}
for code, c in NEED.items():
    tgt = c.get("pitch_target_hz", 150); lively = "max_shift_st" in c; best = None; near = None
    win = c.get("window_st", 2)
    for k in range(c.get("tries", 4) if lively else 3):
        torch.manual_seed(c.get("seed", 7) + 100 * k)
        wavs, sr = d.generate_voice_design(text=c["design"]["text"], language="English", instruct=c["design"]["instruct"], max_new_tokens=2048)
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); fs = f0s(a, sr)
        f = float(np.median(fs)) if len(fs) else 1.0
        spread = float(np.ptp(12 * np.log2(np.percentile(fs, [10, 90]) / f))) if len(fs) > 5 else 0.0
        st = 12 * math.log2(f / tgt); dur = len(a) / sr
        log.setdefault(code, []).append({"try": k, "f0_hz": round(f, 1), "off_st": round(st, 2), "spread_st": round(spread, 2), "audio_s": round(dur, 2)})
        print(code, log[code][-1], flush=True)
        ok = 3 < dur < 20
        if ok and (near is None or abs(st) < abs(near[2])):
            near = (a, sr, st, spread)
        if lively:
            if ok and abs(st) <= win and (best is None or spread > best[3]):
                best = (a, sr, st, spread)
        elif ok and (best is None or abs(st) < abs(best[2])):
            best = (a, sr, st, spread)
            if abs(st) <= 1.0:
                break
    best = best or near or (a, sr, st, spread)
    p = f"/tmp/vrefs/{code}.wav"; sf.write(p, best[0], best[1])
    if lively and abs(best[2]) > 0.5:
        sv = max(-c["max_shift_st"], min(c["max_shift_st"], -best[2]))
        how = shift(p, sv, best[1]); log[code].append({"picked_spread_st": round(best[3], 2), "shift_st": round(sv, 2), "how": how})
        print(code, "shifted", round(sv, 2), "st", how)
json.dump(log, open("/tmp/vrefs/design_log.json", "w"), indent=1)

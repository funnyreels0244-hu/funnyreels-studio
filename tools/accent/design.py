"""venv A (qwen-tts). CODE=<country>. Designs the native-language reference (or strong-accent English one), then clones it into English.
out: /tmp/ac/<code>/native_t*.wav (candidates), qwen_en_<i>.wav (language=English), qwen_nat_<i>.wav (language=native, English text)"""
import json, os, sys, math
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
torch.set_num_threads(os.cpu_count() or 4)
from qwen_tts import Qwen3TTSModel
CODE = os.environ["CODE"]; C = json.load(open("tools/accent/spec.json"))["countries"][CODE]
O = f"/tmp/ac/{CODE}"; os.makedirs(O, exist_ok=True)
if not (C.get("qwen") or C.get("english")): print("not a qwen language"); sys.exit(0)
def load(m): return Qwen3TTSModel.from_pretrained(m, device_map="cpu", dtype=torch.float32)
def f0(a, sr):
    n = int(.04 * sr); out = []
    for i in range(0, len(a) - n, n):
        x = a[i:i+n] - a[i:i+n].mean()
        if np.sqrt(np.mean(x**2)) < .02: continue
        c = np.correlate(x, x, "full")[n-1:]; lo, hi = int(sr/400), int(sr/65); k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > .3 * c[0]: out.append(sr / k)
    return np.array(out)
L = C.get("qwen", "English"); d = load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"); T = []
for k in range(8 if C.get("english") else 5):
    torch.manual_seed(400 + 37 * k)
    w, sr = d.generate_voice_design(text=C["native"], language=L, instruct=C["instruct"], max_new_tokens=2048)
    a = np.asarray(w[0], np.float32).squeeze(); f = f0(a, sr); dur = len(a) / sr
    if not len(f) or not 3 < dur < 20: print("skip", k, dur); continue
    m = float(np.median(f)); sp = float(np.ptp(12 * np.log2(np.percentile(f, [10, 90]) / m)))
    p = f"{O}/native_t{k}.wav"; sf.write(p, a, sr); T.append({"k": k, "p": p, "hz": round(m, 1), "spread": round(sp, 1), "dur": round(dur, 1), "off": abs(12 * math.log2(m / C["hz"]))}); print(T[-1], flush=True)
del d
# pick: lively, not absurdly far from the wanted pitch
best = max(T, key=lambda t: min(t["spread"], 14) - 1.2 * max(0, t["off"] - 3)); json.dump({"cands": T, "pick": best["k"]}, open(f"{O}/design.json", "w"), indent=1)
a, sr = sf.read(best["p"], dtype="float32"); sf.write(f"{O}/native.wav", a, sr)
b = load("Qwen/Qwen3-TTS-12Hz-1.7B-Base"); pr = b.create_voice_clone_prompt(ref_audio=(a, sr), ref_text=C["native"], x_vector_only_mode=False)
for i, t in enumerate(C["lines"]):
    for tag, lang in ([("qwen_en", "English")] + ([("qwen_nat", L)] if L != "English" else [])):
        torch.manual_seed(11 + i)
        try:
            w, sr = b.generate_voice_clone(text=t, language=lang, voice_clone_prompt=pr, max_new_tokens=600); sf.write(f"{O}/{tag}_{i}.wav", np.asarray(w[0], np.float32).squeeze(), sr); print(tag, i, len(w[0]) / sr, flush=True)
        except Exception as e: print("fail", tag, i, repr(e)[:200])

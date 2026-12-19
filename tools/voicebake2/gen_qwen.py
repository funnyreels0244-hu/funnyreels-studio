"""Round 2 (4 roles). Qwen3-TTS (Apache-2.0) 'design then clone' on CPU: VoiceDesign-1.7B invents ONE original reference clip per character
from a text description (nobody real), then Qwen3-TTS-12Hz-1.7B-Base clones that synthetic voice for every line, so each
character keeps the same voice across lines. out: /tmp/vb/bake_qclone/<key>.wav + ref_<role>.wav + qwen_log.json"""
import gc, json, os, time, traceback
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
from qwen_tts import Qwen3TTSModel
LJ = json.load(open("tools/voicebake2/lines.json")); L = LJ["lines"]
OUT = "/tmp/vb/" + os.environ.get("QWEN_OUT", "bake2_qwen"); CN = os.path.basename(OUT); os.makedirs(OUT, exist_ok=True)
def load(mid):
    try: return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    except Exception as e:
        print("sdpa failed:", repr(e)[:200]); return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32)
log = {"refs": {}, "lines": []}; times = {}
t = time.time(); d = load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"); log["design_load_s"] = round(time.time() - t, 1)
def f0med(a, sr):
    """rough median pitch (Hz) by autocorrelation on loud 40 ms frames"""
    n = int(0.04 * sr); out = []
    for i in range(0, len(a) - n, n):
        x = a[i:i + n] - a[i:i + n].mean()
        if np.sqrt(np.mean(x ** 2)) < 0.02: continue
        c = np.correlate(x, x, "full")[n - 1:]; lo, hi = int(sr / 400), int(sr / 65)
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > 0.3 * c[0]: out.append(sr / k)
    return float(np.median(out)) if out else None
refs = {}
# judge: 3 seeds, keep the deepest; left: 2 seeds, keep the brightest; others: 1 seed. Designed voices only, nobody real.
TRIES = json.loads(os.environ.get("QWEN_TRIES") or '{"judge": 3, "left": 2}'); REFK = os.environ.get("QWEN_REFS", "qwen_ref"); TGT = LJ.get("qwen_target_hz") if REFK != "qwen_ref" else None
for role, r in LJ[REFK].items():
    best = None
    for k in range(TRIES.get(role, 1)):
        torch.manual_seed(LJ["qwen_seed"][role] + 100 * k); t = time.time()
        wavs, sr = d.generate_voice_design(text=r["text"], language="English", instruct=r["instruct"], max_new_tokens=2048)
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); f = f0med(a, sr) or 0
        log["refs"].setdefault(role, []).append({"seed_try": k, "cpu_s": round(time.time() - t, 1), "audio_s": round(len(a) / sr, 2), "f0_hz": round(f, 1)})
        print("ref", role, log["refs"][role][-1], flush=True)
        if TGT: better = best is None or abs(f - TGT[role]) < abs(best[2] - TGT[role])
        else: better = best is None or (role == "judge" and f < best[2]) or (role == "left" and f > best[2])
        if better and len(a) / sr < 20: best = (a, sr, f)
    a, sr, _ = best; sf.write(f"{OUT}/ref_{role}.wav", a, sr); refs[role] = (a, sr)
del d; gc.collect()
t = time.time(); b = load("Qwen/Qwen3-TTS-12Hz-1.7B-Base"); log["base_load_s"] = round(time.time() - t, 1)
prompts = {role: b.create_voice_clone_prompt(ref_audio=refs[role], ref_text=LJ[REFK][role]["text"], x_vector_only_mode=False) for role in refs}
for ln in L:
    torch.manual_seed(7); t = time.time()
    try:
        wavs, sr = b.generate_voice_clone(text=ln["text"], language="English", voice_clone_prompt=prompts[ln["role"]], max_new_tokens=2048)
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); dt = time.time() - t
        sf.write(f"{OUT}/{ln['key']}.wav", a, sr); times[f"{CN}/{ln['key']}"] = round(dt, 1)
        log["lines"].append({"key": ln["key"], "cpu_s": round(dt, 1), "audio_s": round(len(a) / sr, 2)}); print(ln["key"], log["lines"][-1], flush=True)
    except Exception:
        traceback.print_exc(); log["lines"].append({"key": ln["key"], "error": traceback.format_exc()[-400:]})
    json.dump(log, open(f"{OUT}/qwen_log.json", "w"), indent=1); json.dump(times, open(f"/tmp/vb/times_{CN}.json", "w"))
print(json.dumps(log, indent=1))

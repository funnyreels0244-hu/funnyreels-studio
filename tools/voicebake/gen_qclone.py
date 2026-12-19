"""Qwen3-TTS (Apache-2.0) 'design then clone' on CPU: VoiceDesign-1.7B invents ONE original reference clip per character
from a text description (nobody real), then Qwen3-TTS-12Hz-1.7B-Base clones that synthetic voice for every line, so each
character keeps the same voice across lines. out: /tmp/vb/bake_qclone/<key>.wav + ref_<role>.wav + qclone_log.json"""
import gc, json, os, time, traceback
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
from qwen_tts import Qwen3TTSModel
LJ = json.load(open("tools/voicebake/lines.json")); L = LJ["lines"]
OUT = "/tmp/vb/bake_qclone"; os.makedirs(OUT, exist_ok=True)
def load(mid):
    try: return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    except Exception as e:
        print("sdpa failed:", repr(e)[:200]); return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32)
log = {"refs": {}, "lines": []}; times = {}
t = time.time(); d = load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"); log["design_load_s"] = round(time.time() - t, 1)
refs = {}
for role, r in LJ["qwen_ref"].items():
    torch.manual_seed(LJ["qwen_seed"][role]); t = time.time()
    wavs, sr = d.generate_voice_design(text=r["text"], language="English", instruct=r["instruct"], max_new_tokens=2048)
    a = np.asarray(wavs[0], dtype=np.float32).squeeze(); sf.write(f"{OUT}/ref_{role}.wav", a, sr); refs[role] = (a, sr)
    log["refs"][role] = {"cpu_s": round(time.time() - t, 1), "audio_s": round(len(a) / sr, 2)}; print("ref", role, log["refs"][role], flush=True)
del d; gc.collect()
t = time.time(); b = load("Qwen/Qwen3-TTS-12Hz-1.7B-Base"); log["base_load_s"] = round(time.time() - t, 1)
prompts = {role: b.create_voice_clone_prompt(ref_audio=refs[role], ref_text=LJ["qwen_ref"][role]["text"], x_vector_only_mode=False) for role in refs}
for ln in L:
    torch.manual_seed(7); t = time.time()
    try:
        wavs, sr = b.generate_voice_clone(text=ln["text"], language="English", voice_clone_prompt=prompts[ln["role"]], max_new_tokens=2048)
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); dt = time.time() - t
        sf.write(f"{OUT}/{ln['key']}.wav", a, sr); times[f"bake_qclone/{ln['key']}"] = round(dt, 1)
        log["lines"].append({"key": ln["key"], "cpu_s": round(dt, 1), "audio_s": round(len(a) / sr, 2)}); print(ln["key"], log["lines"][-1], flush=True)
    except Exception:
        traceback.print_exc(); log["lines"].append({"key": ln["key"], "error": traceback.format_exc()[-400:]})
    json.dump(log, open(f"{OUT}/qclone_log.json", "w"), indent=1); json.dump(times, open("/tmp/vb/times_qclone.json", "w"))
print(json.dumps(log, indent=1))

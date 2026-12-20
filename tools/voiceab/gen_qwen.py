"""Variant C: Qwen3-TTS-12Hz-1.7B-Base (Apache-2.0) clones the DESIGNED refs (design-then-clone keeps one timbre per
character). 3 seeds per line; faster-whisper base.en word error picks, ear.py liveliness breaks ties.
out: /tmp/ab/out/C_design_qwen/<key>.wav + gen_log.json"""
import json, os, sys, time
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
from common import strip_tags, norm, wer
import ear
torch.set_num_threads(os.cpu_count() or 4)
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
LJ = json.load(open("tools/voiceab/lines.json")); TAKES = int(os.environ.get("TAKES", LJ.get("takes", 3)))
VAR = "C_design_qwen"; OUT = f"/tmp/ab/out/{VAR}"; os.makedirs(f"{OUT}/takes", exist_ok=True)


def load(mid):
    try:
        return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    except Exception as e:
        print("sdpa failed:", repr(e)[:200])
        return Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32)


b = load("Qwen/Qwen3-TTS-12Hz-1.7B-Base")
prompts = {}
for who in LJ["design"]:
    a, sr = sf.read(f"/tmp/ab/refs/ref_{who}.wav", dtype="float32")
    prompts[who] = b.create_voice_clone_prompt(ref_audio=(a, sr), ref_text=LJ["design"][who]["text"], x_vector_only_mode=False)
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
log = {"var": VAR, "lines": []}
for i, ln in enumerate(LJ["lines"]):
    text = strip_tags(ln["say"]); check = ln["check"]; best = None; takes = []
    for k in range(TAKES):
        torch.manual_seed(7 + 31 * k + 101 * i); t0 = time.time()
        try:
            wavs, sr = b.generate_voice_clone(text=text, language="English", voice_clone_prompt=prompts[ln["who"]], max_new_tokens=2048)
        except Exception as ex:
            print("gen fail", ln["key"], k, repr(ex)[:200]); continue
        a = np.asarray(wavs[0], dtype=np.float32).squeeze(); secs = time.time() - t0
        tp = f"{OUT}/takes/{ln['key']}_t{k}.wav"; sf.write(tp, a, sr)
        segs, _ = asr.transcribe(tp, language="en", beam_size=1); hyp = " ".join(s.text for s in segs).strip()
        e = wer(check, hyp); an = ear.analyse(tp) or {}; live = an.get("liveliness") or 0
        dur = len(a) / sr; wps = len(norm(check)) / max(0.3, dur)
        bad = len(norm(hyp)) > 1.6 * max(1, len(norm(check))) or wps > 6.5 or wps < 1.2
        score = e + (1.0 if bad else 0) - live * 0.01
        takes.append({"k": k, "wer": round(e, 3), "live": live, "wps": round(wps, 2), "cpu_s": round(secs, 1), "audio_s": round(dur, 2), "heard": hyp, "bad": bad})
        print(VAR, ln["key"], takes[-1], flush=True)
        if best is None or score < best[0]:
            best = (score, tp, k)
    if best is None:
        continue
    a, sr = sf.read(best[1], dtype="float32"); sf.write(f"{OUT}/{ln['key']}.wav", a, sr)
    log["lines"].append({"key": ln["key"], "who": ln["who"], "text": text, "picked": best[2], "takes": takes})
    json.dump(log, open(f"{OUT}/gen_log.json", "w"), indent=1)
print(VAR, "done")

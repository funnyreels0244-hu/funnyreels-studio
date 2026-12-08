"""Voice test: Ming-3.0-tts-0.5b (MIT) on CPU. Design one voice per character, then clone it per line with paralinguistic tags."""
import json, os, sys, time
import numpy as np, soundfile as sf
sys.path.insert(0, "Ming-3.0-tts")
import torch
torch.set_num_threads(os.cpu_count() or 2)
from ming_tts import MingTTS
_syn = MingTTS.synthesize
def _cpu_syn(self, *a, **k):
    # the model code autocasts to bf16 only on CUDA; do the same on CPU
    with torch.autocast(device_type="cpu", dtype=torch.bfloat16):
        return _syn(self, *a, **k)
MingTTS.synthesize = _cpu_syn

OUT = "/tmp/vt"; os.makedirs(OUT, exist_ok=True)
lines = json.load(open("tools/voicetest/lines.json"))
t0 = time.time()
m = MingTTS("inclusionAI/Ming-3.0-tts-0.5b", device="cpu", text_normalization=False)
print("loaded", round(time.time() - t0, 1), "s", flush=True)
chars = {
    "ye": ("A confident young Arab man with a warm, slightly raspy voice, energetic, cheeky and playful.",
           "Listen, I have been drinking this every single morning since I was a kid."),
    "et": ("A proud East African man in his thirties with a deep, rich voice, speaking fast and passionately.",
           "No, no, no, you do not understand. This is ours, and everybody knows it."),
    "un": ("An older British judge with a deep, dry, slightly tired voice.",
           "Order in the court. Everyone, please, sit down and be quiet."),
}
rep = {"refs": {}, "lines": []}
for c, (style, text) in chars.items():
    t1 = time.time()
    m.synthesize(task="VOICE_DESIGN", text=text, controls={"style": style}, use_zero_spk_emb=True, output_path=f"{OUT}/ming_ref_{c}.wav")
    rep["refs"][c] = round(time.time() - t1, 1)
    print("ref", c, rep["refs"][c], "s", flush=True)
parts, sr = [], None
for i, (who, plain, tagged) in enumerate(lines):
    t1 = time.time()
    p = f"{OUT}/ming_line{i:02d}.wav"
    try:
        m.synthesize(task="TTS", text=tagged, language_id="English", prompt_wav_path=f"{OUT}/ming_ref_{who}.wav",
                     prompt_text=chars[who][1], use_spk_emb=True, output_path=p)
    except Exception as e:
        print("tagged failed, plain", i, e, flush=True)
        m.synthesize(task="TTS", text=plain, language_id="English", prompt_wav_path=f"{OUT}/ming_ref_{who}.wav",
                     prompt_text=chars[who][1], use_spk_emb=True, output_path=p)
    a, sr = sf.read(p, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    rep["lines"].append({"i": i, "who": who, "text": plain, "tagged": tagged, "sec": round(len(a) / sr, 2), "gen_s": round(time.time() - t1, 1)})
    print("line", i, rep["lines"][-1], flush=True)
    parts += [a, np.zeros(int(sr * 0.15), dtype=np.float32)]
    json.dump(rep, open(f"{OUT}/ming_report.json", "w"), indent=1)
sf.write(f"{OUT}/ming_dialogue.wav", np.concatenate(parts), sr)
print("done", round(time.time() - t0, 1), "s")

"""Dia 1.6B (Nari Labs, Apache-2.0): dialogue-native TTS with (laughs) etc. CPU, no voice prompt; a fixed seed per speaker.
out: /tmp/vl/dia/lineNN.wav"""
import json, os, time, torch
from transformers import AutoProcessor, DiaForConditionalGeneration
torch.set_num_threads(os.cpu_count())
L = json.load(open("tools/voicelab/lines.json"))["lines"]
ck = "nari-labs/Dia-1.6B-0626"
model = DiaForConditionalGeneration.from_pretrained(ck, torch_dtype=torch.float32).eval()
proc = AutoProcessor.from_pretrained(ck)
os.makedirs("/tmp/vl/dia", exist_ok=True); times = {}
SEED = {"ee": 11, "lv": 23, "un": 37}
for ln in L:
    torch.manual_seed(SEED[ln["who"]]); t = time.time()
    inp = proc(text=[ln["dia"]], padding=True, return_tensors="pt")
    with torch.inference_mode():
        out = model.generate(**inp, max_new_tokens=86 * 7, guidance_scale=3.0, temperature=1.8, top_p=0.9, top_k=45)
    audio = proc.batch_decode(out)
    proc.save_audio(audio, f"/tmp/vl/dia/line{ln['i']:02d}.wav")
    times[f"dia/{ln['i']}"] = round(time.time() - t, 1); print(times, flush=True)
json.dump(times, open("/tmp/vl/times_dia.json", "w"))

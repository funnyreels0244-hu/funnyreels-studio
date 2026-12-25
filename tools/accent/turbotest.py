"""Can USA's acting tool act in an accent? (Asem Dec 25: fix the voices.) Reference = our own approved light-accent voice, text spelled the way
the accent sounds. Variants: turbo with respelled text + feeling tags, turbo with normal text, multilingual (more feeling) with respelled text.
A sound-by-sound listener (wav2vec2 phonemes) writes what was really said, so we can see if 'we' came out as 've'."""
import json, os, re, sys, time, inspect
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4); _tl = torch.load
def _cpu(*a, **k): k["map_location"] = "cpu"; return _tl(*a, **k)
torch.load = _cpu
O = "/tmp/out"; os.makedirs(O, exist_ok=True); T = json.load(open("tools/accent/turbotest.json")); TK = int(os.environ.get("TAKES") or 3)
from faster_whisper import WhisperModel
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
import librosa, urllib.request
MID = "facebook/wav2vec2-lv-60-espeak-cv-ft"; fe = Wav2Vec2FeatureExtractor.from_pretrained(MID); pm = Wav2Vec2ForCTC.from_pretrained(MID).eval()
from huggingface_hub import hf_hub_download
voc = {v: k for k, v in json.load(open(hf_hub_download(MID, "vocab.json"))).items()}
def phon(f):
    y, _ = librosa.load(f, sr=16000)
    with torch.no_grad(): ids = pm(fe(y, sampling_rate=16000, return_tensors="pt").input_values).logits[0].argmax(-1).tolist()
    out = []; last = None
    for i in ids:
        if i != last and not voc[i].startswith("<"): out.append(voc[i])
        last = i
    return " ".join(out)
def words(f): return " ".join(s.text.strip() for s in asr.transcribe(f, language="en", beam_size=5)[0])
R = {}
for w in T["refs"]: R[f"ref_{w}"] = {"phon": phon(f"/tmp/refs/acc_{w}.wav"), "heard": words(f"/tmp/refs/acc_{w}.wav")}
def run(m, tag, texts, kw):
    sig = inspect.signature(m.generate).parameters
    for i, l in enumerate(T["lines"]):
        for k in range(TK):
            torch.manual_seed(100 * i + 7 * k + 3); t0 = time.time()
            try: a = m.generate(l[texts], audio_prompt_path=f"/tmp/refs/acc_{l['who']}.wav", **{a: b for a, b in kw(k).items() if a in sig}).squeeze().cpu().numpy().astype(np.float32)
            except Exception as e: print("fail", tag, i, k, repr(e)[:160]); continue
            f = f"{O}/{tag}_{i}_{k}.wav"; sf.write(f, a, m.sr); R[f"{tag}_{i}_{k}"] = {"want": l["plain"], "heard": words(f), "phon": phon(f), "s": round(len(a) / m.sr, 2), "cpu": round(time.time() - t0)}
            print(f"{tag}_{i}_{k}", R[f"{tag}_{i}_{k}"], flush=True); json.dump(R, open(f"{O}/report.json", "w"), ensure_ascii=False, indent=1)
from chatterbox.tts_turbo import ChatterboxTurboTTS
m = ChatterboxTurboTTS.from_pretrained(device="cpu")
run(m, "tspell", "spell", lambda k: {"temperature": [.85, .95, 1.0][k % 3]}); run(m, "tplain", "tagged", lambda k: {"temperature": [.85, .95, 1.0][k % 3]}); del m
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
run(m, "mspell", "spell_notag", lambda k: {"language_id": "en", "exaggeration": [.8, 1.0, .65][k % 3], "cfg_weight": [.4, .3, .5][k % 3]})
run(m, "mde", "spell_notag", lambda k: {"language_id": "de", "exaggeration": [.7, .9, .6][k % 3], "cfg_weight": [.5, .4, .3][k % 3]})

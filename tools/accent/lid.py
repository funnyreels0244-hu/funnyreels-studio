"""Offline accent check, no quota: language-ID guess from sound (VoxLingua107) + English accent guess (CommonAccent) + can a phone listener still understand it (Whisper small.en)."""
import glob, json, os, re, sys
import numpy as np, librosa, torch
sys.path.insert(0, "tools/voiceab"); from common import wer, transcribe
from faster_whisper import WhisperModel
from speechbrain.inference.classifiers import EncoderClassifier
C = json.load(open("tools/accent/lines2.json")); M = os.environ["MW"]; OUT = os.environ.get("OUT_", "accent2"); CODES = os.environ["CODES"].split(",")
LID = {"it": "it", "es": "es", "jp": "ja", "br": "pt", "dk": "da", "is": "is", "ua": "uk", "pl": "pl", "fr": "fr", "de": "de", "sco": "en", "uk": "en"}
NEAR = {"ua": ["uk", "ru", "be"], "is": ["is", "fo", "no", "nn", "sv", "da"], "dk": ["da", "no", "nn", "sv"], "br": ["pt", "gl", "es"], "de": ["de", "lb", "yi", "nl"], "pl": ["pl", "cs", "sk"], "jp": ["ja"], "it": ["it"], "es": ["es", "gl", "ca"], "fr": ["fr", "oc", "br"], "sco": ["en"], "uk": ["en"]}
lid = EncoderClassifier.from_hparams("speechbrain/lang-id-voxlingua107-ecapa", savedir="/tmp/lid"); LL = [lid.hparams.label_encoder.ind2lab[i].split(":")[0] for i in range(107)]
try: acc = EncoderClassifier.from_hparams("Jzuluaga/accent-id-commonaccent_ecapa", savedir="/tmp/acc"); AL = [acc.hparams.label_encoder.ind2lab[i] for i in range(len(acc.hparams.label_encoder.ind2lab))]
except Exception as e: acc = None; print("no accent model", repr(e)[:200])
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
def probs(m, y): 
    with torch.no_grad(): o = m.classify_batch(torch.tensor(y)[None])[0][0]
    return torch.softmax(o, -1).numpy()
R = {}
for c in CODES:
    L = C[c]["lines"]; sets = {}
    for f in glob.glob(f"{M}/voicelab/{OUT}/{c}/*_*.wav"):
        t, i = os.path.basename(f)[:-4].rsplit("_", 1)
        if i.isdigit(): sets.setdefault(t, {})[int(i)] = f
    for i, l in enumerate(L):
        if len(l) > 2 and ":" in l[2]:
            s, n = l[2].split(":"); f = f"{M}/cbaudio_cx/{s}/line{int(n):02d}.wav"
            if os.path.exists(f): sets.setdefault("NOW", {})[i] = f
    R[c] = {}
    for t, fs in sorted(sets.items()):
        near, en, top, sc, W = [], [], {}, {}, {}
        for i, f in sorted(fs.items()):
            y, _ = librosa.load(f, sr=16000); y, _ = librosa.effects.trim(y, top_db=35); W[i] = round(wer(L[i][0], transcribe(asr, f, 5)), 2)
            if len(y) < 12000: continue
            p = probs(lid, y); near.append(sum(float(p[LL.index(n)]) for n in NEAR[c] if n in LL)); en.append(float(p[LL.index("en")])); k = LL[int(p.argmax())]; top[k] = top.get(k, 0) + 1
            if acc is not None: q = probs(acc, y); a = AL[int(q.argmax())]; sc[a] = sc.get(a, 0) + 1
        R[c][t] = {"native": round(float(np.mean(near)) * 100) if near else None, "english": round(float(np.mean(en)) * 100) if en else None, "lang_votes": top, "accent_votes": sc, "wer": W, "wer_mean": round(float(np.mean(list(W.values()))), 2)}
        x = R[c][t]; print(f"{c} {t:18s} native {x['native']}% english {x['english']}% votes {top} accents {sc} wer {x['wer_mean']} {W}", flush=True)
json.dump(R, open("lid.json", "w"), indent=1)

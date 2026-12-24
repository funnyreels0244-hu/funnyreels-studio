"""Find the voice blend per country that keeps every word clear and still sounds foreign. Prints a table."""
import json, os, sys, numpy as np, soundfile as sf, librosa, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/accent"); from common import wer, transcribe
import light as G
from faster_whisper import WhisperModel
from speechbrain.inference.classifiers import EncoderClassifier
lid = EncoderClassifier.from_hparams("speechbrain/lang-id-voxlingua107-ecapa", savedir="/tmp/lid"); LL = [lid.hparams.label_encoder.ind2lab[i].split(":")[0] for i in range(107)]
A = WhisperModel("small.en", device="cpu", compute_type="int8"); L = json.load(open("tools/accent/lines2.json"))
NEAR = {"ua": ["uk", "ru", "be", "bg", "pl", "sr", "hr", "sk", "cs"], "pl": ["pl", "cs", "sk", "ru", "uk", "be"], "de": ["de", "lb", "yi", "nl"], "dk": ["da", "no", "nn", "sv", "is", "fo"], "is": ["is", "fo", "no", "nn", "sv", "da"], "nl": ["nl", "af", "fy", "de"], "fr": ["fr", "oc", "br"], "jp": ["ja"], "sco": ["gd", "gv", "cy"], "br": ["pt", "gl", "es"], "es": ["es", "gl", "ca"], "it": ["it"]}
BASE = {"ua": "am_fenrir", "pl": "am_onyx", "de": "bm_daniel", "dk": "bm_george", "is": "am_puck", "nl": "am_liam", "fr": "bm_fable", "jp": "am_michael", "sco": "bm_fable"}
R = {}
for c in os.environ["CODES"].split(","):
    P = [l for l in L[c]["lines"] if len(l) > 2 and "nahkts" not in l[0] and "no-el" not in l[0] and len(l[0].split()) > 4][:4]; R[c] = []
    for X in ("im_nicola", "em_alex", "em_santa", "pm_alex", "pm_santa", "jm_kumo", "hm_omega", "hm_psi", "ff_siwis"):
        for f in (.4, .6):
            G.CAST[c] = ({BASE[c]: 1 - f, X: f}, 1.0)
            for lv in (1, 2):
                n, e, w, top = [], [], [], {}
                for l in P:
                    y, sr = G.say(l[0], c, lv); sf.write("/tmp/x.wav", y, sr); w.append(wer(l[0], transcribe(A, "/tmp/x.wav", 5))); z = librosa.resample(np.asarray(y, np.float32), orig_sr=sr, target_sr=16000)
                    with torch.no_grad(): p = torch.softmax(lid.classify_batch(torch.tensor(z)[None])[0][0], -1).numpy()
                    n.append(sum(float(p[LL.index(k)]) for k in NEAR[c] if k in LL)); e.append(float(p[LL.index("en")])); t = LL[int(p.argmax())]; top[t] = top.get(t, 0) + 1
                R[c].append((round(float(np.mean(n)) * 100), round(100 - float(np.mean(e)) * 100), round(float(np.mean(w)), 2), X, f, lv, top))
    for r in sorted(R[c], key=lambda r: -(r[0] * .6 + r[1] * .4 - 250 * max(0, r[2] - .03)))[:7]: print("BEST", c, "native", r[0], "foreign", r[1], "wer", r[2], r[3], r[4], "lv", r[5], r[6], flush=True)

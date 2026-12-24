"""Make every line in 2 accent strengths (+ slower), check with two listeners, keep the strongest one that is fully understood."""
import json, os, sys, numpy as np, soundfile as sf, librosa, torch
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/accent"); from common import wer, transcribe
import light as G
from faster_whisper import WhisperModel
from speechbrain.inference.classifiers import EncoderClassifier
lid = EncoderClassifier.from_hparams("speechbrain/lang-id-voxlingua107-ecapa", savedir="/tmp/lid"); LL = [lid.hparams.label_encoder.ind2lab[i].split(":")[0] for i in range(107)]
A = [WhisperModel(m, device="cpu", compute_type="int8") for m in ("small.en", "base.en")]
L = json.load(open("tools/accent/lines2.json")); FIX = {"vye-nahkts-mahn!": "vi-nockts-mahn!", "pair no-el!": "pair no-ell!"}
for c in os.environ["CODES"].split(","):
    O = f"/tmp/a3/{c}"; os.makedirs(O, exist_ok=True); S = {}
    for i, l in enumerate(L[c]["lines"]):
        if len(l) < 3 or ":" not in l[2] or (os.environ.get("LINES") and l[2] not in os.environ["LINES"].split(",")): continue
        T = []
        for lv, sp in ((2, 1.0), (1, 1.0), (2, .92), (1, .94), (0, 1.0), (0, .9)):
            y, sr = G.say(FIX.get(l[0], l[0]), c, lv, sp); sf.write("/tmp/x.wav", y, sr); hs = [transcribe(a, "/tmp/x.wav", 5) for a in A]; ws = [wer(l[0], h) for h in hs]
            z = librosa.resample(np.asarray(y, np.float32), orig_sr=sr, target_sr=16000)
            with torch.no_grad(): p = torch.softmax(lid.classify_batch(torch.tensor(z)[None])[0][0], -1).numpy()
            T.append((round(-ws[0] - .5 * ws[1] + (.06 if lv == 2 else .03 if lv == 1 else 0) + (.02 if sp == 1.0 else 0), 3), lv, sp, [round(w, 2) for w in ws], round(float(p[LL.index("en")]) * 100), hs[0], y, sr))
        b = max(T, key=lambda q: q[0]); sf.write(f"{O}/auto_{i}.wav", b[6], b[7]); S[str(i)] = {"id": l[2], "say": l[0], "tag": f"light{b[1]} x{b[2]}", "native": 100 - b[4], "wer": b[3], "heard": b[5]}
        print("BEST", c, i, S[str(i)], "||", [(q[1], q[2], q[3], 100 - q[4]) for q in T], flush=True)
    json.dump(S, open(f"{O}/scores.json", "w"), indent=1, ensure_ascii=False)

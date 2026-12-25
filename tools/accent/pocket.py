"""LIVELY AND NATURAL voices (Dec 25). Method learned from Asem's race channel guide: make ONE excited clip per character with our own Kokoro mix,
then Pocket TTS (Kyutai, CC BY 4.0, runs on a normal computer) says every line with that same voice and energy. Nothing is bent or stretched.
No accents. Our own mixes, never the ones his other channels use, never a real person. Several takes; every word must be right, then the most natural wins.
usage: pocket.py <slug> [ids] [out]   cast in pocketcast.json: who: [kokoro mix, speed, lang]"""
import os, sys, re, json, subprocess
os.environ.setdefault("KM", "/tmp/ko/k.onnx"); os.environ.setdefault("KV", "/tmp/ko/v.bin"); H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/tmp/asrpy", H0]
import numpy as np, soundfile as sf, librosa, sherpa_onnx as so, act as A
from plain import mos, trim
ko, V, H = A.ko, A.V, A.H; P = os.environ.get("POCKET", "/tmp/pk"); C = json.load(open(f"{H0}/pocketcast.json")); RD = "/tmp/pkref"; os.makedirs(RD, exist_ok=True)
m = so.OfflineTtsPocketModelConfig(lm_flow=f"{P}/lm_flow.int8.onnx", lm_main=f"{P}/lm_main.int8.onnx", encoder=f"{P}/encoder.onnx", decoder=f"{P}/decoder.int8.onnx", text_conditioner=f"{P}/text_conditioner.onnx", vocab_json=f"{P}/vocab.json", token_scores_json=f"{P}/token_scores.json")
T = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(pocket=m, num_threads=int(os.environ.get("NT", 2)))))
REF = ["Oh my gosh, are you serious right now?! That's mine! Give it back!", "You can't just take it! I had it first! This is crazy!", "Wait, wait, wait. What did you just say?! No way! Come on!"]
def ref(w):
    f = f"{RD}/{w}.wav"
    if not os.path.exists(f):
        mix, sp, lang = C[w]; S = sum(x * V[v] for v, x in mix.items()).astype(np.float32); ys = []
        for t in REF: y, R = ko.create(t, voice=S, speed=sp, lang=lang); ys += [trim(np.asarray(y, np.float32), R), np.zeros(int(.22 * R), np.float32)]
        y = np.concatenate(ys); sf.write(f, y / np.abs(y).max() * .85, R)
    y, R = sf.read(f, dtype="float32"); return y, R
def clean(t):
    for w in ("belgian", "belgium", "france", "french", "paris", "peru", "italy", "italian", "germany", "spain", "monaco", "switzerland", "america", "brazil", "canada", "mona lisa", "ethiopia"): t = re.sub(rf"\b{w}\b", w.title(), t)
    return re.sub(r"\s+", " ", re.sub(r"\[[a-z ]+\]", "", t).replace("...", "")).strip()
def main(slug, ids=None, O=None):
    ep = json.load(open(f"{H0}/../../eps/{slug}.json")); O = O or f"/tmp/pocket/{slug}"; os.makedirs(O, exist_ok=True); rp = f"{O}/report.json"; RP = json.load(open(rp)) if os.path.exists(rp) else {}; tmp = f"/tmp/_pk{os.getpid()}.wav"
    for i, l in enumerate(ep["lines"]):
        if (l["who"] == "us" and "us" not in C) or (ids and i not in ids): continue
        t = clean(l["tts"]); t = ". ".join(s[:1].upper() + s[1:] for s in t.split(". ")); a, R = ref(l["who"]); best = None; n = len(t.split())
        for k in range(14):
            g = so.GenerationConfig(); g.reference_audio = a; g.reference_sample_rate = R; g.num_steps = 5; g.speed = 1.0; g.extra = {"temperature": "0.75", "seed": str(11 + 37 * k + 101 * i)}
            r = T.generate((t, t.replace('?!', '?'), t.replace('?!', '!'))[k % 3], g); y = trim(np.asarray(r.samples, np.float32), r.sample_rate); Q = r.sample_rate
            if len(y) < .2 * Q or len(y) / Q > 1.2 + .75 * n: continue      # it sometimes keeps talking nonsense: throw that take away
            sf.write(tmp, y / max(1e-3, np.abs(y).max()) * .8, Q); h = [H.hear(tmp, x) for x in H.R]; s = [A.same(l["tts"], x) for x in h]; ok = .6 * max(s) + .4 * min(s); rg, hz, j = A.f0(y, Q); pace = n / (len(y) / Q)
            sc = 5 * min(ok, .97) + mos(y, Q) + .05 * min(rg, 16) - (.6 * max(0, 1.7 - pace) if n > 2 else .5 * max(0, len(y) / Q - 1.3)) - .4 * max(0, pace - 4.6)
            if best is None or sc > best[0]: best = (sc, y, Q, ok, rg, hz, pace, h, k)
            if k >= 3 and best[3] >= .97 or k >= 8: break
        if best is None: print('PK FAIL', i, t, flush=True); continue
        _, y, Q, ok, rg, hz, pace, h, k = best; sf.write(tmp, y, Q); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "highpass=f=80,equalizer=f=190:t=q:w=1:g=1,equalizer=f=3300:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2:attack=8:release=90,loudnorm=I=-16:TP=-2", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", f"{O}/line{i:02d}.wav"], check=True)
        RP[str(i)] = dict(who=l["who"], dur=round(len(y) / Q, 2), hz=round(hz), range=round(rg, 1), ok=round(ok, 2), heard=h); json.dump(RP, open(rp, "w"), indent=1); print("PK", i, l["who"], "%.2fs hz %.0f range %.0f pace %.1f ok %.2f" % (len(y) / Q, hz, rg, pace, ok), t, "" if ok >= .9 else h, flush=True)
if __name__ == "__main__": main(sys.argv[1], [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 and sys.argv[2] else None, sys.argv[3] if len(sys.argv) > 3 else None)

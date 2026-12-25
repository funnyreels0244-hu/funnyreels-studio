"""PLAIN voices (Dec 25, 9 AM). Asem: "I don't think we should make an accent. Just make them sound good." and "my other channels already figured out the voices".
Their recipe (Dawn or Done, public repo): the same free Kokoro voice we use, normal American/British English, two voices mixed, speed about 1.1, NOTHING else.
No accent sounds, no pitch change, no stretching, no body size, no heavy filter. One voice per country, told apart by who they are.
usage: plain.py <slug> [ids] [out]"""
import os, sys, re, json, subprocess
os.environ.setdefault("KM", "/tmp/ko/k.onnx"); os.environ.setdefault("KV", "/tmp/ko/v.bin"); H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/tmp/asrpy", H0]
import numpy as np, soundfile as sf, librosa, act as A
from speechmos import dnsmos
ko, V, H = A.ko, A.V, A.H
C = json.load(open(os.environ.get("CASTF") or f"{H0}/plaincast.json")); MD = os.environ.get("MOODP", "")
def mos(y, R):
    z = librosa.resample(np.asarray(y, np.float32), orig_sr=R, target_sr=16000); z = z / max(1e-3, np.abs(z).max()) * .7; d = dnsmos.run(np.clip(np.tile(z, 3) if len(z) < 48000 else z, -1, 1).astype(np.float32), 16000); return float(d["p808_mos"]) + .5 * float(d["sig_mos"])
def trim(a, R):
    i = np.where(np.abs(a) > .01)[0]; return a[max(0, i[0] - 240):i[-1] + int(.05 * R)] if len(i) else a
def main(slug, ids=None, O=None):
    ep = json.load(open(f"{H0}/../../eps/{slug}.json")); O = O or f"/tmp/plain/{slug}"; os.makedirs(O, exist_ok=True); RP = {}; tmp = f"/tmp/_pl{os.getpid()}.wav"
    for i, l in enumerate(ep["lines"]):
        if l["who"] == "us" or (ids and i not in ids): continue
        mix, sp, lang = C[l["who"]]; t = re.sub(r"\[[a-z ]+\]\s*", "", l["tts"]).replace("...", "").replace("?!", "?" if re.match(r"\s*(who|what|why|when|where|how|which|do|does|did|is|are|can|any)\b", l["tts"].strip(". ")) else "!").strip(); t = t[0].upper() + t[1:]
        if MD == 'relax': t = t.replace('!', '.')
        if MD in ('energy', 'happy'): t = re.sub(r'\.$', '!', t)
        S = sum(w * V[v] for v, w in mix.items()).astype(np.float32); best = None
        for d in (0.0, .05, -.06, .1):
            y, R = ko.create(t, voice=S, speed=sp + d, lang=lang); y = trim(np.asarray(y, np.float32), R); sf.write(tmp, y / max(1e-3, np.abs(y).max()) * .8, R); h = [H.hear(tmp, x) for x in H.R]; ok = max(A.same(l["tts"], x) for x in h); r, m, j = A.f0(y, R); s = 4 * min(ok, .95) + mos(y, R) + .04 * min(r, 14)
            if best is None or s > best[0]: best = (s, y, R, d, ok, r, m, h)
        _, y, R, d, ok, r, m, h = best; sf.write(tmp, y, R); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "highpass=f=70,loudnorm=I=-16:TP=-2", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", f"{O}/line{i:02d}.wav"], check=True)
        RP[str(i)] = dict(who=l["who"], said=t, dur=round(len(y) / R, 2), hz=round(m), range=round(r, 1), ok=round(ok, 2), heard=h); json.dump(RP, open(f"{O}/report.json", "w"), indent=1); print("PL", i, l["who"], "%.2fs hz %.0f range %.0f ok %.2f" % (len(y) / R, m, r, ok), t, "" if ok >= .9 else h, flush=True)
if __name__ == "__main__": main(sys.argv[1], [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 and sys.argv[2] else None, sys.argv[3] if len(sys.argv) > 3 else None)

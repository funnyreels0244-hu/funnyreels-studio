"""STORYTELLER VIDEOS (Dec 25): one storyteller tells it, characters only jump in with a few words.
usage: story.py slug   feelings from eps/<slug>.act.json. out: /tmp/story/<slug>/lineNN.wav (USA lines come from his own voice)."""
import sys, json, os, re, subprocess
import numpy as np, soundfile as sf
import calm as K; Pn, A, V, H, ko = K.Pn, K.A, K.V, K.H, K.ko
C = json.load(open("calmcast.json")); C.update({"n": [{"am_michael": .55, "am_fenrir": .45}, "en-us", "m"], "vi": [{"bm_daniel": .55, "am_liam": .45}, "en-gb", "m"], "cap": [{"am_onyx": .65, "am_adam": .35}, "en-us", "m"]})
SP = {"n": {"hype": 1.18, "tell": 1.1, "dry": .98}, "vi": {"normal": 1.0, "whisper": .98, "panic": 1.12}, "cap": {"normal": .92}, "fr": {"normal": 1.0, "panic": 1.15}}
STIR = {"am_santa": .5, "am_puck": .5}
slug = sys.argv[1]; ep = json.load(open(f"../../eps/{slug}.json")); mood = json.load(open(f"../../eps/{slug}.act.json"))["mood"]; C.update({k: v["kokoro"] for k, v in ep["cast"].items() if v.get("kokoro")}); O = f"/tmp/story/{slug}"; os.makedirs(O, exist_ok=True); only = set(map(int, sys.argv[2].split(","))) if len(sys.argv) > 2 else None
for i, l in enumerate(ep["lines"]):
    w = l["who"]
    if w == "us" or (only and i not in only): continue
    m = mood[str(i)]; mix, lang, _ = C[w]; S = sum(q * V[v] for v, q in mix.items()); up = {"hype": .3, "panic": .5}.get(m, 0); S = ((1 - up) * S + up * sum(q * V[v] for v, q in STIR.items())).astype(np.float32); sp = SP.get(w, {}).get(m, {"panic": 1.12, "dry": .96}.get(m, 1.04)); t = l["tts"] if w == "n" else re.sub(r"(^|[.!?] +)([a-z])", lambda q: q[1] + q[2].upper(), l["tts"]).replace(" i ", " I "); best = None
    for k, d in enumerate((0, .05, -.05, .1, -.09)):
        y, R = ko.create(t, voice=S, speed=sp + d, lang=lang); y = Pn.trim(np.asarray(y, np.float32), R); f = f"/tmp/_st{os.getpid()}.wav"; pad = np.zeros(int(.2 * R), np.float32); sf.write(f, np.r_[pad, y / max(1e-3, np.abs(y).max()) * .8, pad], R); h = [H.hear(f, x) for x in H.R]; ok = max(A.same(l["tts"], x) for x in h); r = A.f0(y, R)[0]; s = 4 * min(ok, .95) + Pn.mos(y, R) + .03 * min(r, 20)
        if best is None or s > best[0]: best = (s, y, R, ok, h, len(y) / R)
        if k >= 2 and best[3] >= .95: break
    _, y, R, ok, h, D = best; sf.write(f, y, R); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-af", "highpass=f=65,loudnorm=I=-16:TP=-2", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", f"{O}/line{i:02d}.wav"], check=True); print(i, w, m, "%.1fs" % D, "%.2f" % ok, "" if ok > .9 else h, flush=True)

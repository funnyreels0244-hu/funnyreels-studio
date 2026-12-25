"""THE VOICES ASEM PICKED (Dec 25, 9:49 AM): calm for normal lines, energy when they fight, relaxed only for a quiet punchline. No accents, nothing bent.
Kokoro mixes, normal English. Never his other channels' mixes. USA is not made here (his own voice stays).
usage: calm.py slug[,slug]   feelings from eps/<slug>.act.json (long version's file wins), same line = same clip everywhere
out: /tmp/calm/<slug>/lineNN.wav. SLOW=0.95 slows everything a little (TikTok needs 60 s)."""
import os, sys, re, json, hashlib, shutil, subprocess
import numpy as np, soundfile as sf
import plain as Pn; A, ko, V, H = Pn.A, Pn.ko, Pn.V, Pn.H; H0 = Pn.H0
C = json.load(open(f"{H0}/calmcast.json")); FEEL = {"panic": "energy", "angry": "energy", "shock": "energy", "sad": "relax", "whisper": "relax"}
STIR = {"m": {"am_santa": .6, "am_puck": .4}, "f": {"af_bella": .7, "am_santa": .3}}; SP = {"calm": 1.04, "energy": 1.17, "relax": .95}; SLOW = float(os.environ.get("SLOW", 1)); CD = "/tmp/calm/_c"; os.makedirs(CD, exist_ok=True)
NAMES = "belgian belgium france french paris peru italy italian germany german spain monaco switzerland swiss america brazil canada lisa ethiopia denmark china yemen picasso leonardo liechtenstein triesenberg".split()
def words(tts):
    t = re.sub(r"\[[a-z ]+\]\s*", "", tts).replace("...", "").strip(); q = re.match(r"\s*(who|what|why|when|where|how|which|do|does|did|is|are|can|any|should)\b", t); t = t.replace("?!", "?" if q else "!")
    for w in NAMES: t = re.sub(rf"\b{w}\b", w.title(), t)
    return re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
def clip(who, tts, feel):
    f = f"{CD}/{hashlib.md5(f'{who}|{tts}|{feel}|{SLOW}|{json.dumps(C[who])}'.encode()).hexdigest()}.wav"
    if os.path.exists(f): return f, None
    mix, lang, sx = C[who]; S = sum(w * V[v] for v, w in mix.items()); t = words(tts)
    if feel == "energy": S = .55 * S + .45 * sum(w * V[v] for v, w in STIR[sx].items()); t = re.sub(r"\.$", "!", t)
    if feel == "relax": t = t.replace("!", ".")
    S = S.astype(np.float32); best = None; tmp = f"/tmp/_cl{os.getpid()}.wav"
    for k, d in enumerate((0.0, .05, -.06, .1, -.1)):
        y, R = ko.create(t, voice=S, speed=SP[feel] * SLOW + d, lang=lang); y = Pn.trim(np.asarray(y, np.float32), R); sf.write(tmp, y / max(1e-3, np.abs(y).max()) * .8, R); h = [H.hear(tmp, x) for x in H.R]; ok = max(A.same(tts, x) for x in h); r, m, j = A.f0(y, R); s = 4 * min(ok, .95) + Pn.mos(y, R) + .04 * min(r, 14)
        if best is None or s > best[0]: best = (s, y, R, ok, h)
        if k >= 1 and best[3] >= .95: break
    _, y, R, ok, h = best; sf.write(tmp, y, R); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "highpass=f=70,loudnorm=I=-16:TP=-2", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", f + ".p.wav"], check=True); os.replace(f + ".p.wav", f); return f, (ok, h, t)
def main(slugs):
    for s in slugs:
        ep = json.load(open(f"{H0}/../../eps/{s}.json")); src = s if os.path.exists(f"{H0}/../../eps/{s}.act.json") else s.replace("_yt", ""); M = {}
        for q in (src + "_long", src):
            if os.path.exists(f"{H0}/../../eps/{q}.act.json"):
                Lq = json.load(open(f"{H0}/../../eps/{q}.json"))["lines"]; mq = json.load(open(f"{H0}/../../eps/{q}.act.json")).get("mood", {})
                for i, l in enumerate(Lq): M.setdefault((l["who"], l["tts"]), mq.get(str(i), "normal"))
        O = f"/tmp/calm/{s}"; os.makedirs(O, exist_ok=True)
        for i, l in enumerate(ep["lines"]):
            o = f"{O}/line{i:02d}.wav"
            if l["who"] == "us":
                for a in (f"/tmp/act/{s}", f"/tmp/act/{s.replace('_yt', '')}"):
                    if os.path.exists(f"{a}/line{i:02d}.wav"): shutil.copy(f"{a}/line{i:02d}.wav", o); break
                continue
            feel = FEEL.get(M.get((l["who"], l["tts"]), "normal"), "calm"); f, r = clip(l["who"], l["tts"], feel); shutil.copy(f, o)
            if r and r[0] < .9: print("CL", s, i, l["who"], feel, r[2], "%.2f" % r[0], r[1], flush=True)
        print("DONE", s, flush=True)
if __name__ == "__main__": main(sys.argv[1].split(","))

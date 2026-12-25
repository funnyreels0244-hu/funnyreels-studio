"""ACTING layer for the light accent voices (Dec 25). Asem: "we definitely need to fix the voices".
Same people, same light accents, but every line is performed: several takes with a borrowed, livelier delivery, a body size per
country (small country = small voice), pitch and speed shaped by the line's feeling. Two listeners must understand every word,
then the liveliest natural-sounding take wins.
usage: act.py <slug> [ids]   config eps/<slug>.act.json {"size": {who: x}, "mood": {id: name}, "fx": {id: phonemes}, "sp": {id: speed}}
how it works: the model's style has two halves, [:128] = who is talking, [128:] = how. We keep the who and change the how.
size = play the voice faster or slower like tape (clean, no robot sound) while the model talks slower or faster to match."""
import os, sys, re, json, subprocess, itertools
os.environ.setdefault("KM", "/tmp/ko/k.onnx"); os.environ.setdefault("KV", "/tmp/ko/v.bin")
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/tmp/asrpy", H0]
import numpy as np, soundfile as sf, parselmouth as pm, librosa
from parselmouth.praat import call
import light as G, hear as H
from speechmos import dnsmos
ko = G.ko; V = np.load(os.environ["KV"], allow_pickle=True); MEAN = np.mean([V[k] for k in V.files if k[0] in "ab"], 0)
# who lends the energy: Santa voice = biggest swings, then fenrir, bella, puck
SRC = {"own": None, "santa": {"am_santa": 1}, "fenrir": {"am_fenrir": 1}, "puck": {"am_puck": 1}, "bella": {"af_bella": 1}, "mix": {"am_santa": .5, "am_fenrir": .5}}
# mood: (wanted range in semitones, speed, contour stretch, end lift, shift, takes to try)
MOOD = {"panic":   (19, 1.10, 1.35, 2.0, 2.0), "angry":  (17, 1.02, 1.30, -1.5, 1.0), "shock": (20, 0.98, 1.45, 4.0, 1.5),
        "shy":     (12, 0.92, 1.15, -1.5, 0.0), "confused": (15, 0.94, 1.30, 3.0, 0.5), "flat": (7, 0.90, .70, -1.5, -.5),
        "proud":   (14, 0.95, 1.25, -1.0, 0.0), "whisper": (8, .92, .9, 0, 0), "warm": (13, .95, 1.2, -1.0, 0.0), "sad": (9, .86, .95, -2.5, -.8), "normal": (12, 1.0, 1.15, 0, 0)}
# Dec 25: the channels that win with country balls talk at 230-370 Hz with no gaps (USA, the voice Asem likes, is 279). Our old cast sat at 90-130.
# who: (voice blend, speed, middle pitch in Hz). Small or nervous country = higher.
ACAST = {"ye": ({"am_adam": .35, "am_santa": .35, "am_eric": .3}, 1.08, 250), "in": ({"am_liam": .5, "am_puck": .25, "hm_omega": .25}, 1.05, 275), "et": ({"am_eric": .5, "am_santa": .3, "am_michael": .2}, 1.0, 195), "cn": ({"zm_yunxia": .6, "am_santa": .4}, 1.05, 300), "tr": ({"am_adam": .4, "am_santa": .4, "am_fenrir": .2}, 1.05, 225), "mc": ({"am_puck": .4, "zm_yunxia": .35, "bm_fable": .25}, 1.08, 325), "id": ({"am_liam": .5, "am_eric": .3, "am_santa": .2}, 1.05, 235), "pl": ({"am_fenrir": .5, "am_santa": .3, "am_onyx": .2}, 1.08, 210), "dk": ({"am_michael": .4, "am_santa": .35, "bm_george": .25}, 1.06, 200), "jp": ({"jm_kumo": .4, "zm_yunxia": .3, "am_santa": .3}, 1.05, 260), "sco": ({"bm_fable": .4, "am_fenrir": .3, "am_santa": .3}, 1.10, 245), "en": ({"bm_george": .55, "am_santa": .3, "bm_fable": .15}, 1.08, 215), "it": ({"am_santa": .4, "im_nicola": .35, "am_puck": .25}, 1.12, 260), "it2": ({"zm_yunxia": .5, "im_nicola": .5}, 1.08, 330), "be": ({"zm_yunxia": .4, "am_santa": .35, "am_liam": .25}, 1.10, 300), "pe": ({"em_alex": .5, "am_liam": .5}, .98, 200), "ca": ({"am_puck": .5, "am_liam": .3, "zm_yunxia": .2}, 1.06, 265), "ch": ({"am_santa": .5, "am_fenrir": .3, "am_michael": .2}, 1.08, 215), "ch2": ({"am_puck": .5, "am_santa": .3, "zm_yunxia": .2}, 1.08, 250), "li": ({"zm_yunxia": .5, "am_echo": .25, "am_santa": .25}, 1.08, 320),
         "au": ({"am_fenrir": .5, "am_santa": .3, "bm_fable": .2}, 1.10, 225), "gun": ({"am_puck": .5, "zm_yunxia": .3, "am_eric": .2}, 1.10, 290), "pm": ({"bm_george": .6, "am_santa": .4}, 1.02, 175), "nz": ({"am_puck": .5, "bm_daniel": .3, "am_santa": .2}, 1.08, 250), "em": ({"am_onyx": .8, "bm_lewis": .2}, .95, 92),
         "uk": ({"bm_george": .55, "am_santa": .3, "bm_fable": .15}, 1.08, 215), "adm": ({"bm_lewis": .5, "bm_george": .5}, 1.0, 140), "tour": ({"am_liam": .5, "am_santa": .5}, 1.10, 270), "de": ({"am_santa": .45, "am_onyx": .3, "am_michael": .25}, 1.05, 190),
         "es": ({"am_santa": .4, "em_alex": .35, "am_puck": .25}, 1.12, 285), "br": ({"am_fenrir": .5, "pm_alex": .5}, 1.12, 220), "fr": ({"bm_george": .4, "am_eric": .3, "am_santa": .3}, 1.05, 245), "nl": ({"zm_yunxia": .5, "am_liam": .5}, 1.05, 330)}
def castof(who): return ACAST[who][:2] if who in ACAST else G.CAST[who]
def style(who, src, a, mix):
    b, sp = castof(who); S = sum(V[v] * w for v, w in b.items()).astype(np.float32).copy(); p = S[..., 128:]
    if src: p = (1 - mix) * p + mix * sum(V[v] * w for v, w in src.items())[..., 128:]
    S[..., 128:] = MEAN[..., 128:] + a * (p - MEAN[..., 128:]); return S.astype(np.float32), sp
def f0(y, sr):
    p = pm.Sound(np.asarray(y, np.float64), sr).to_pitch(0.01, 65, 600).selected_array["frequency"]; v = p[p > 0]
    if len(v) < 6: return 0.0, 0.0, 0.0
    st = 12 * np.log2(v / np.median(v)); d = np.abs(np.diff(st)); return float(np.percentile(st, 95) - np.percentile(st, 5)), float(np.median(v)), float(np.mean(d[d < 4]) * 100)
def shape(y, sr, rng, lift, shift):
    s = pm.Sound(np.asarray(y, np.float64), sr); m = call(s, "To Manipulation", 0.01, 65, 520); t = call(m, "Extract pitch tier"); n = call(t, "Get number of points")
    if n < 5: return y
    T = np.array([call(t, "Get time from index", i + 1) for i in range(n)]); F = np.array([call(t, "Get value at index", i + 1) for i in range(n)])
    md = np.median(F); st = 12 * np.log2(F / md); st = np.clip(st, -14, 14) * rng; u = (T - T[0]) / max(1e-3, T[-1] - T[0]); st += lift * np.clip((u - .6) / .4, 0, 1) ** 1.5
    N = np.clip(md * 2 ** ((st + shift) / 12), 62, 600); call(t, "Remove points between", 0, 1e3)
    for a, b in zip(T, N): call(t, "Add point", float(a), float(b))
    call([m, t], "Replace pitch tier"); return call(m, "Get resynthesis (overlap-add)").values[0].astype(np.float32)
NUM = {"170": "a hundred and seventy", "10,000": "ten thousand", "10000": "ten thousand", "100": "a hundred", "50": "fifty", "10": "ten", "12": "twelve", "4": "four"}
def same(w, x):
    for a, b in NUM.items(): x = re.sub(rf"\b{a}\b", b, x)
    return H.sc(w, x)
def trim(y, sr, th=.012):
    i = np.where(np.abs(y) > th)[0]; return y if not len(i) else y[max(0, i[0] - int(.02 * sr)):i[-1] + int(.07 * sr)]
_HM = {}
def HOME(who):
    """natural middle pitch of the blend, so we know how far it is from where this country should sit"""
    if who not in _HM:
        S, p = style(who, None, 1, 0); y, R = ko.create(G.light("i am standing here and i am waiting for you.", who, 1), voice=S, speed=p, is_phonemes=True); _HM[who] = f0(y, R)[1] or 120.0
    return _HM[who]
RAW = {}
def take(who, phs, src, a, mix, sp, home, md, bend=1.0):
    S, p = style(who, SRC[src], a, mix); ys = []; R = 24000; want, ms, rng, lift, sh = MOOD[md]
    size = float(np.clip((home / HOME(who)) ** .5, .92, 1.24))           # half of the way with a smaller body, the rest by raising the voice, like shouting
    for k, x in enumerate(phs):
        ck = (who, x, src, a, mix, sp, size, md)
        if ck not in RAW: y, R = ko.create(x, voice=S, speed=float(np.clip(p * sp * ms / size, .5, 2.0)), is_phonemes=True); RAW[ck] = trim(np.asarray(y, np.float32), R)
        y = RAW[ck]; last = k == len(phs) - 1; r0, m0, _ = f0(y, R); g = float(np.clip(want / max(4, r0), .6, 1.6)); g = 1 + ((min(g, rng) if rng >= 1 else max(g, rng)) - 1) * bend
        up = 12 * np.log2(home / size / m0) if m0 else 0.0; y = shape(y, R, g, lift * bend if last else 0.0, sh * bend + float(np.clip(up, -6, 7)))
        if size != 1.0: y = librosa.resample(y, orig_sr=int(R * size), target_sr=R, res_type="soxr_hq")
        ys.append(y)
        if not last: ys.append(np.zeros(int(.10 * R), np.float32))
    return np.concatenate(ys), R
LOUD = {"panic": 1, "angry": 1, "shock": 1, "proud": .5, "confused": .4}
def effort(md):
    e = LOUD.get(md, .2)       # more effort in the voice = brighter and denser, like someone really shouting
    return f"highpass=f=95,equalizer=f=2900:t=q:w=0.9:g={4.5*e+1:.1f},equalizer=f=260:t=q:w=1:g={-2.5*e:.1f},acompressor=threshold=-22dB:ratio={2+3*e:.1f}:attack=4:release=70:makeup=2,loudnorm=I=-16:TP=-2"
TRY = [("own", 1, 0), ("own", 1.4, 0), ("santa", 1, .5), ("santa", 1.2, .7), ("fenrir", 1.3, .6), ("mix", 1.2, .6)]
def main(slug, ids=None, O=None):
    ep = json.load(open(f"{H0}/../../eps/{slug}.json")); cf = f"{H0}/../../eps/{slug}.act.json"; C = json.load(open(cf)) if os.path.exists(cf) else {}
    O = O or f"/tmp/act/{slug}"; os.makedirs(O, exist_ok=True); rp = f"{O}/report.json"; RP = json.load(open(rp)) if os.path.exists(rp) else {}
    for i, l in enumerate(ep["lines"]):
        if l["who"] == "us" or (ids and i not in ids): continue
        l = {**l, "tts": re.sub(r"\[[a-z ]+\]\s*", "", l["tts"])}; t = l["tts"].strip(".") if l["tts"].startswith("...") else l["tts"]; md = C.get("mood", {}).get(str(i), "normal"); sz = C.get("home", {}).get(l["who"]) or (ACAST[l["who"]][2] if l["who"] in ACAST else 1.25 * HOME(l["who"])); sp = C.get("sp", {}).get(str(i), 1.0)
        fx = C.get("fx", {}).get(str(i)); phs = re.split(r"(?<=[.!?])\s+", fx) if fx else [G.light(x, l["who"], 1) for x in re.split(r"(?<=[.!?])\s+", t) if x]
        TK = []; want = MOOD[md][0]; soft = []
        for src, a, mix in TRY:
            for bend in ((1.0, .5) if len(t) > 10 else (1.0,)):
                y, R = take(l["who"], phs, src, a, mix, sp, sz, md, bend); r, m, j = f0(y, R); y16 = librosa.resample(y, orig_sr=R, target_sr=16000); y16 = y16 / max(1e-3, np.abs(y16).max()) * .7
                q = dnsmos.run(np.clip(np.tile(y16, 3) if len(y16) < 48000 else y16, -1, 1).astype(np.float32), 16000)
                TK.append(dict(y=y, R=R, tag=f"{src}{a}/{mix} b{bend}", r=r, m=m, j=j, mos=float(q["sig_mos"]), p8=float(q["p808_mos"])))
        for k in TK: k["s"] = -abs(k["r"] - want) / 6 + min(k["j"], 90) / 45 * (1 if md not in ("flat", "sad", "whisper") else .2) + 1.6 * k["mos"] + .8 * k["p8"]
        TK.sort(key=lambda k: -k["s"]); best = None
        for k in TK:
            f = f"/tmp/_act_{slug}.wav"; sf.write(f, k["y"] / max(1e-3, np.abs(k["y"]).max()) * .8, k["R"]); h = [H.hear(f, x) for x in H.R]; k["h"] = h; sc = [same(l["tts"], x) for x in h]; k["sc"] = max(sc) * .7 + min(sc) * .3
            if best is None or k["sc"] > best["sc"] + .02: best = k
            if k["sc"] >= .97: break
        if best["sc"] < .97 and not fx:            # not understood: give the r, w and th back to English for this line only, keep the voice and the vowels
            ph2 = [re.sub("v(?=[ˈˌ]?[aɑæeɛiɪoɔuʊʌəɜ])", "v", x).replace("ʁ", "ɹ").replace("zeɪ", "ðeɪ").replace("zæt", "ðæt") for x in phs]
            if ph2 != phs:
                for src, a, mix in TRY[:4]:
                    y, R = take(l["who"], ph2, src, a, mix, sp, sz, md, .5); f = f"/tmp/_act_{slug}.wav"; sf.write(f, y / max(1e-3, np.abs(y).max()) * .8, R); h = [H.hear(f, x) for x in H.R]; sc = [same(l["tts"], x) for x in h]; v = max(sc) * .7 + min(sc) * .3; r, m, j = f0(y, R)
                    if v > best["sc"] + .02: best = dict(y=y, R=R, tag=f"easy {src}{a}/{mix}", r=r, m=m, j=j, mos=0.0, p8=0.0, h=h, sc=v); phs = ph2 if v >= .97 else phs
                    if v >= .97: break
        t0 = f"/tmp/_act_{slug}.wav"; sf.write(t0, best["y"], best["R"]); f = f"{O}/line{i:02d}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", t0, "-af", effort(md), "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", f], check=True)
        RP[str(i)] = dict(who=l["who"], mood=md, ph=phs, tag=best["tag"], range=round(best["r"], 1), hz=round(best["m"]), mos=round(best["mos"], 2), sc=round(best["sc"], 2), dur=round(len(best["y"]) / best["R"], 2), heard=best["h"]); json.dump(RP, open(rp, "w"), ensure_ascii=False, indent=1)
        print(i, l["who"], md, best["tag"], "%.2fs range %.0f hz %.0f move %.0f mos %.2f ok %.2f" % (len(best["y"]) / best["R"], best["r"], best["m"], best["j"], best["mos"], best["sc"]), "" if best["sc"] >= .97 else str(best["h"]) + " WANT " + l["tts"], flush=True)
if __name__ == "__main__":
    if not os.environ.get("ERR"): os.dup2(os.open("/dev/null", os.O_WRONLY), 2)
    main(sys.argv[1], [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None)

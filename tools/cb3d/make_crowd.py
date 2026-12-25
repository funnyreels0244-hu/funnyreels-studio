"""Crowd reactions made of MANY voices (Dec 25). The old ones were one voice, and a sound recognizer heard them as 'grunt', 'fart' and 'quack'.
gasp = real CC0 recordings of people breathing in, layered. ooh/aww/huh/what/aah = nine of our own computer voices together in a small room.
usage: make_crowd.py <out_dir> <esc50_audio_dir>"""
import os, sys
os.environ.setdefault("KM", "/tmp/ko/k.onnx"); os.environ.setdefault("KV", "/tmp/ko/v.bin")
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["/tmp/asrpy", os.path.join(H0, "..", "accent")]
import numpy as np, soundfile as sf, librosa
import act as A
OUT, ESC = sys.argv[1:3]; SR = 48000; rng = np.random.default_rng(7)
VO = ["af_bella", "af_sarah", "bf_emma", "am_fenrir", "am_puck", "am_santa", "bm_george", "am_adam", "af_nova"]
def room(y, wet=.22, t60=.32):
    n = int(t60 * SR); ir = rng.standard_normal(n) * np.exp(-6.9 * np.arange(n) / n); ir = np.convolve(ir, np.ones(6) / 6, "same"); ir[:int(.006 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
    w = np.convolve(y, ir)[:len(y) + n]; y = np.concatenate([y, np.zeros(len(w) - len(y))]); return y + wet * w
def layer(parts, spread, seed=1):
    r = np.random.default_rng(seed); n = max(len(p) for p in parts) + int(.3 * SR); o = np.zeros(n)
    for k, p in enumerate(parts):
        p = p / (np.sqrt(np.mean(p ** 2)) + 1e-9); a = int(abs(r.normal(0, spread)) * SR) if k else 0; o[a:a + len(p)] += p * r.uniform(.6, 1.0)
    return o
def fin(y, name, dur):
    y = y[:int(dur * SR)]; f = int(min(.22, dur / 4) * SR); y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2; y = y / np.abs(y).max() * .92; sf.write(f"{OUT}/{name}.wav", y.astype(np.float32), SR, subtype="PCM_16"); return y
# word: sound, model speed, pitch path in semitones (start, middle, end), wanted length
SAY = {"ooh": ("ˈuːːːːːː", .72, (-1, 4, -2), 1.15), "aww": ("ˈɔːːːːː", .72, (3, 1, -4), 1.2), "aah": ("ˈɑːːːːː", .85, (1, 4, 1), 1.0), "huh": ("hˈʌ?", .85, (-1, 0, 5), .7), "what": ("wˌʌːːt!", .95, (0, 4, 1), .75)}
VO = ["af_bella", "bf_emma", "af_sarah", "af_nova", "bf_isabella", "af_kore", "af_heart", "bf_alice", "am_adam", "am_michael", "am_liam", "bm_fable", "bm_lewis", "am_echo", "af_aoede", "bf_lily"]
BAD = {"Grunt", "Fart", "Roar", "Oink", "Groan", "Quack", "Snort", "Burping, eructation", "Animal", "Bellow", "Sigh"}
from parselmouth.praat import call
import parselmouth as pm
def path(y, sr, p, k=.8):   # keep the natural little movements, add the big shape on top
    s = pm.Sound(np.asarray(y, np.float64), sr); m = call(s, "To Manipulation", .01, 75, 520); t = call(m, "Extract pitch tier"); n = call(t, "Get number of points"); d = len(y) / sr
    if n < 5: return y
    T = [call(t, "Get time from index", i + 1) for i in range(n)]; F = np.array([call(t, "Get value at index", i + 1) for i in range(n)]); md = np.median(F); call(t, "Remove points between", 0, 1e3)
    for a, f in zip(T, F): call(t, "Add point", float(a), float(np.clip(md * 2 ** ((np.clip(12 * np.log2(f / md), -3, 3) + k * np.interp(a / d, (0, .4, 1), p)) / 12), 80, 560)))
    call([m, t], "Replace pitch tier"); return call(m, "Get resynthesis (overlap-add)").values[0].astype(np.float32)
sys.path.insert(0, os.environ.get("TAGDIR", "/tmp/tag")); from tag import tag
for nm, (ph, sp, p, dur) in SAY.items():
    pool = []
    for k, v in enumerate(VO):
        if v not in A.V.files: continue
        for size in ((1.0, 1.16) if v[1] == "f" else (1.08, 1.2)):   # size > 1 = smaller, younger speaker, like playing a tape faster
            y, sr = A.ko.create(ph if ph[-1] in "?!" else ph + "!", voice=A.V[v], speed=float(np.clip(sp / size * rng.uniform(.92, 1.08), .5, 1.3)), is_phonemes=True); y = path(A.trim(y, sr), sr, p)
            y = librosa.resample(y, orig_sr=int(sr * size), target_sr=SR); t = tag(y, SR); b = sum(q for x in t for n, q in x if n in BAD); pool.append((b, -len(y), v, size, y))
    pool.sort(key=lambda x: x[0]); keep = []; seen = {}
    for b, _, v, size, y in pool:
        if seen.get(v, 0) < 1 and .55 * dur < len(y) / SR < 1.5 * dur: keep.append((b, v, size, y)); seen[v] = 1
        if len(keep) == 9: break
    print(nm, [(v, z, round(b, 2), round(len(y) / SR, 2)) for b, v, z, y in keep], flush=True)
    best = None; r = np.random.default_rng(11)   # try many crowds, the recognizer keeps the one that sounds most like people and least like a grunt
    for tr in range(60):
        k = int(r.integers(3, 8)); ix = r.choice(len(keep), min(k, len(keep)), replace=False); sp2 = float(r.choice([.015, .03, .05, .08])); wet = float(r.choice([.1, .16, .22])); parts = []
        for i in ix:
            y = keep[i][3][:int(dur * SR)].copy(); f = int(.12 * SR); y[-f:] *= np.linspace(1, 0, f); parts.append(y)
        z = room(layer(parts, sp2, tr), wet)[:int((dur + .25) * SR)]; f = int(.22 * SR); z[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2; t = tag(z / np.abs(z).max(), SR)
        bad = sum(q for x in t for n, q in x if n in BAD); good = sum(q for x in t for n, q in x if n in ("Speech", "Crowd", "Whoop", "Cheering", "Chatter", "Children shouting", "Shout", "Yell", "Screaming", "Female speech, woman speaking")); sc = good - 2.5 * bad + .04 * k
        if best is None or sc > best[0]: best = (sc, z, k, sp2, wet, round(bad, 2), round(good, 2))
    print("  best", best[0], best[2:], flush=True); fin(best[1], nm, dur + .25)
G = [("5-233260-A-23", 1.75), ("3-108160-A-23", 3.5), ("2-95567-A-23", 2.1), ("3-112557-B-23", 1.05), ("5-235593-A-23", 1.75), ("3-166125-B-23", 2.8)]
parts = []
for k, (f, a) in enumerate(G):
    y, sr = sf.read(f"{ESC}/{f}.wav", dtype="float32"); y = y[int(a * sr):int((a + .8) * sr)]; y = librosa.resample(y * (np.ones(len(y))), orig_sr=sr, target_sr=SR); e = np.convolve(np.abs(y), np.ones(960) / 960, "same"); i = int(np.argmax(e > .3 * e.max())); y = y[max(0, i - 480):]; f2 = int(.08 * SR); y[:200] *= np.linspace(0, 1, 200); y[-f2:] *= np.linspace(1, 0, f2); parts.append(y)
fin(room(layer(parts, .03, 5), .15), "gasp", .8)

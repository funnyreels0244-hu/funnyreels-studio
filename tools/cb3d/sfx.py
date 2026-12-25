import os
import soundfile as sf
"""Synthesized sound effects and music bed (no samples, no licences needed)."""
import math
import numpy as np

SR = 48000


def env(n, a=0.002, r=0.1):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)


def lp(x, k):
    """one-pole low-pass, k in (0,1): bigger = brighter"""
    y = np.empty_like(x); a = 0.0
    for i in range(len(x)):
        a += k * (x[i] - a); y[i] = a
    return y


def bandnoise(n, rng, lo, hi):
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n)
    return y / (np.max(np.abs(y)) + 1e-9)


def sweep(f0, f1, n, curve=6):
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * curve)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


_CC0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_cc0")
_CC0MAP = {   # Kenney Impact Sounds (CC0 1.0) layered under the synth hits
    "gavel": (["impact_wood_heavy_000", "impact_wood_heavy_002"], 0.89, 1.0),
    "crash": (["impact_punch_heavy_001", "impact_punch_heavy_003"], 1.0, 1.0),
    "thud": (["impact_soft_heavy_001", "impact_soft_heavy_003"], 1.0, 1.0),
    "clank": (["impact_metal_heavy_002"], 1.0, 1.0),
}


def _cc0(name, seed):
    if name not in _CC0MAP:
        return None
    files, rate, g = _CC0MAP[name]
    p = os.path.join(_CC0, files[seed % len(files)] + ".wav")
    if not os.path.exists(p):
        return None
    a, sr = sf.read(p, dtype="float32")
    if rate != 1.0:   # pitch down by resampling
        idx = np.arange(0, len(a) - 1, rate)
        a = np.interp(idx, np.arange(len(a)), a).astype(np.float32)
    return g * a / (np.max(np.abs(a)) + 1e-9)


_STINGS = {"sting_fail": "jingles_sax_1", "sting_win": "jingles_pizzi_2", "sting_down": "jingles_pizzi_1", "sting_sad": "jingles_sax_5"}


_OWN = {}


def _own(name):   # our own crowd reactions (ooh, huh, what, aww, aah, gasp), made from our own voices
    if not _OWN:
        import base64, io, json
        for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_own.json"))).items():
            a, sr = sf.read(io.BytesIO(base64.b64decode(v)), dtype="float32"); m = int(len(a) * SR / sr); _OWN[k] = np.interp(np.arange(m) * sr / SR, np.arange(len(a)), a).astype(np.float32)
    return _OWN[name]


_REAL = {}
_ALIAS = {"whoosh": ("whoosh0", "whoosh1", "whoosh2", "whoosh3"), "crunch": ("crunch",), "r_ooh": ("r_ooh",), "r_aww": ("r_aww",), "r_aah": ("r_aah",), "r_huh": ("r_huh",), "r_what": ("r_what",), "r_gasp": ("r_gasp",)}
_NEW = {"laugh": .3, "applause": .5, "glass": .8, "horn": .5, "knock": .8, "slurp": .7, "gulp": .7, "rooster": .5, "churchbell": .6, "can": .7, "pour": .5, "crow": .5, "sheep": .5, "moo": .5, "oink": .6, "creak": .5, "thunder": .7,
        "flush": .5, "sneeze": .7, "cough2": .7, "snore": .5, "alarm": .4, "firework": .7, "siren": .35, "tick": .4, "hinge": .5, "scratch": .45, "camera": .6, "rimshot": .55, "cash": .5, "wave": .7}


def _real(name):   # real CC0 recordings and effects chosen by a sound recognizer (make_real.py, sources in sfx_real_SOURCES.md)
    if not _REAL:
        import base64, io, json
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_real.json")
        for k, v in (json.load(open(p)) if os.path.exists(p) and not os.environ.get("OLD_SFX") else {"_": ""}).items():
            if v:
                a, sr = sf.read(io.BytesIO(base64.b64decode(v)), dtype="float32"); m = int(len(a) * SR / sr); _REAL[k] = np.interp(np.arange(m) * sr / SR, np.arange(len(a)), a).astype(np.float32)
            else:
                _REAL[k] = None
    return _REAL.get(name)


def _loud(y):   # loudest 80 ms, low rumble taken out, so a swap never gets louder or quieter than what the mix was built for
    y = np.asarray(y, np.float64); y = y - lp(y, 0.03) if len(y) < 300000 else y; h = int(0.08 * SR); e = np.convolve(y * y, np.ones(h) / h, "same"); return float(np.sqrt(e.max()) + 1e-9)


_MATCH = {}


def make(name, seed=0):
    if ":" in name:   # "moo:0.9" = only the first 0.9 seconds
        name, d = name.split(":"); y = np.asarray(make(name, seed), np.float64)[:int(float(d) * SR)].copy(); k = min(len(y), int(0.12 * SR)); y[-k:] *= np.linspace(1, 0, k); return y
    if name in _NEW and _real(name) is not None:
        y = _real(name); return _NEW[name] * y / (np.max(np.abs(y)) + 1e-9)
    if name in _ALIAS and _real(_ALIAS[name][0]) is not None:
        k = _ALIAS[name][seed % len(_ALIAS[name])]; y = _real(k)
        if name in ("whoosh", "r_ooh", "r_huh"): y = np.tanh(1.7 * y / np.max(np.abs(y)))   # rounder, so it can be as loud as the old one
        if k not in _MATCH: _MATCH[k] = min(_loud(_make1(name, 1)) / _loud(y), 0.98 / float(np.max(np.abs(y))))
        return _MATCH[k] * y
    if name == "snap" and _real("whoosh2") is not None:   # quick zoom: a very short whoosh
        y = _real("whoosh3"); m = int(len(y) / 2.1); y = np.interp(np.arange(m) * 2.1, np.arange(len(y)), y); return 0.4 * y / np.max(np.abs(y))
    if name == "swish" and _real("whoosh3") is not None:
        y = _real("whoosh3"); m = int(len(y) / 1.9); y = np.interp(np.arange(m) * 1.9, np.arange(len(y)), y); return 0.6 * y / np.max(np.abs(y))
    return _make1(name, seed)


def _make1(name, seed=0):
    if name.startswith("r_"):
        return _own(name)
    if name in _STINGS:   # Kenney CC0 music jingles, used as-is (music hits on the gag beats)
        a, sr = sf.read(os.path.join(_CC0, _STINGS[name] + ".wav"), dtype="float32")
        return 0.9 * a / (np.max(np.abs(a)) + 1e-9)
    s = _cc0(name, seed)
    y = _make(name if name != "clank" else "thud", seed)
    if s is None:
        return y
    n = max(len(s), len(y)); out = np.zeros(n, np.float32)
    out[:len(s)] += s * 0.85; out[:len(y)] += y * 0.45
    return 0.95 * out / (np.max(np.abs(out)) + 1e-9)


def _make(name, seed=0):
    rng = np.random.default_rng(seed)
    if name == "gavel":           # hard wood knock: click + two body modes + small room
        n = int(0.6 * SR); t = np.arange(n) / SR
        click = bandnoise(n, rng, 1500, 9000) * env(n, 0.0002, 0.006)
        body = (np.sin(2 * np.pi * 210 * t) * 0.9 + np.sin(2 * np.pi * 470 * t) * 0.5 + np.sin(2 * np.pi * 1020 * t) * 0.2) * env(n, 0.0005, 0.045)
        room = bandnoise(n, rng, 200, 3000) * env(n, 0.01, 0.12) * 0.08
        y = click * 0.8 + body + room
        return 0.95 * y / np.max(np.abs(y))
    if name == "vineboom":        # big sub hit with a pitch drop and saturation
        n = int(1.3 * SR); t = np.arange(n) / SR
        f = 48 + 95 * np.exp(-t * 9)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.42)
        y += 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR) * env(n, 0.003, 0.2)
        y += bandnoise(n, rng, 60, 2500) * env(n, 0.0005, 0.03) * 0.5
        y = np.tanh(y * 2.4)
        return 0.95 * y / np.max(np.abs(y))
    if name == "boom":
        n = int(0.8 * SR); t = np.arange(n) / SR
        y = np.sin(2 * np.pi * np.cumsum(60 * np.exp(-t * 4) + 32) / SR) * env(n, 0.003, 0.28)
        y += bandnoise(n, rng, 40, 1200) * env(n, 0.001, 0.06) * 0.4
        return 0.9 * np.tanh(y * 1.6)
    if name == "crash":           # ball slams the floor: thump + debris
        n = int(0.9 * SR); t = np.arange(n) / SR
        thump = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 14) + 45) / SR) * env(n, 0.001, 0.12)
        deb = bandnoise(n, rng, 300, 7000) * env(n, 0.001, 0.09) * 0.6
        rattle = np.zeros(n)
        for k in range(7):
            s = int((0.06 + k * 0.05 + rng.uniform(0, 0.03)) * SR); m = int(0.04 * SR)
            if s + m < n:
                rattle[s:s + m] += bandnoise(m, rng, 1500, 6000) * env(m, 0.0005, 0.01) * (0.5 * 0.8 ** k)
        y = thump + deb + rattle
        return 0.95 * y / np.max(np.abs(y))
    if name == "thud":
        n = int(0.3 * SR); t = np.arange(n) / SR
        return 0.85 * np.sin(2 * np.pi * np.cumsum(95 * np.exp(-t * 10) + 48) / SR) * env(n, 0.002, 0.07)
    if name == "shot":            # cartoon gun: short crack + small thump, no sting
        n = int(0.22 * SR); t = np.arange(n) / SR
        y = bandnoise(n, rng, 300, 6500) * env(n, 0.0003, 0.018) + 0.8 * np.sin(2 * np.pi * np.cumsum(150 * np.exp(-t * 22) + 55) / SR) * env(n, 0.0008, 0.05)
        return 0.9 * np.tanh(1.6 * y / (np.max(np.abs(y)) + 1e-9))
    if name == "land":            # ball lands: a drum you feel more than hear, plus a little skin
        n = int(0.42 * SR); t = np.arange(n) / SR
        y = np.sin(2 * np.pi * np.cumsum(78 * np.exp(-t * 16) + 50) / SR) * env(n, 0.0015, 0.1)
        y += 0.35 * np.sin(2 * np.pi * np.cumsum(190 * np.exp(-t * 30) + 105) / SR) * env(n, 0.001, 0.035)
        y += bandnoise(n, rng, 150, 2200) * env(n, 0.0004, 0.014) * 0.35
        return 0.95 * np.tanh(1.5 * y)
    if name == "boing":
        n = int(0.38 * SR); t = np.arange(n) / SR
        f = 330 + 140 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 5) + 120 * np.exp(-t * 8)
        return 0.4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.13)
    if name == "pop":
        n = int(0.1 * SR); t = np.arange(n) / SR
        return 0.5 * np.sin(2 * np.pi * np.cumsum(1100 * np.exp(-t * 35) + 280) / SR) * env(n, 0.0008, 0.03)
    if name == "snap":            # quick zoom "whp"
        n = int(0.16 * SR)
        y = bandnoise(n, rng, 800, 6000) * np.sin(np.linspace(0, math.pi, n)) ** 2
        return 0.4 * y
    if name in ("whoosh", "swish"):
        n = int((0.32 if name == "whoosh" else 0.16) * SR)
        x = rng.standard_normal(n); y = np.zeros(n); a = 0.0
        for i in range(n):
            c = 0.02 + 0.35 * math.sin(math.pi * i / n) ** 2
            a += c * (x[i] - a); y[i] = a
        y = y * np.sin(np.linspace(0, math.pi, n))
        return 0.7 * y / (np.max(np.abs(y)) + 1e-9)
    if name == "roll":            # rolling rumble
        n = int(0.55 * SR); t = np.arange(n) / SR
        y = bandnoise(n, rng, 60, 500) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * np.minimum(1, t / 0.05) * np.exp(-np.maximum(0, t - 0.4) / 0.05)
        return 0.6 * y
    if name == "deflate":         # sad slide-whistle down
        n = int(0.7 * SR); t = np.arange(n) / SR
        f = 700 * np.exp(-t * 1.6) + 160
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.02, 0.4) * (1 + 0.02 * np.sin(2 * np.pi * 6 * t))
        return 0.28 * y
    if name == "ding":
        n = int(1.0 * SR); t = np.arange(n) / SR
        return 0.3 * (np.sin(2 * np.pi * 1318 * t) + 0.4 * np.sin(2 * np.pi * 2637 * t)) * env(n, 0.002, 0.35)
    if name == "fwoosh":          # fire whoosh
        n = int(0.9 * SR); t = np.arange(n) / SR
        y = bandnoise(n, rng, 120, 3000) * np.minimum(1, t / 0.12) * np.exp(-t / 0.35)
        y += bandnoise(n, rng, 40, 200) * np.minimum(1, t / 0.08) * np.exp(-t / 0.3) * 0.6
        return 0.8 * y / np.max(np.abs(y))
    if name == "spray":           # extinguisher blast
        n = int(1.6 * SR); t = np.arange(n) / SR
        y = bandnoise(n, rng, 1500, 12000) * np.minimum(1, t / 0.03) * np.exp(-np.maximum(0, t - 1.0) / 0.2)
        y += bandnoise(n, rng, 80, 600) * np.minimum(1, t / 0.02) * np.exp(-t / 0.15) * 0.8
        return 0.6 * y
    if name == "sputter":         # car engine dying
        n = int(1.2 * SR); t = np.arange(n) / SR
        y = np.zeros(n)
        k = 0.0; s = 0
        while s < n:
            m = int(0.05 * SR)
            if s + m < n:
                y[s:s + m] += (bandnoise(m, rng, 60, 900) * env(m, 0.001, 0.02)) * (1 - s / n)
            k += 1; s += int((0.07 + 0.02 * k) * SR)
        y += bandnoise(n, rng, 2000, 8000) * np.exp(-t / 0.5) * 0.15   # steam hiss
        return 0.7 * y
    if name == "sparkle":
        n = int(0.6 * SR); t = np.arange(n) / SR
        y = sum(np.sin(2 * np.pi * f * t) * env(n, 0.001, 0.08) * np.roll(np.ones(n), int(d * SR)) * (t > d) for f, d in ((2093, 0), (2637, 0.06), (3136, 0.12)))
        return 0.18 * y
    if name == "cough":
        n = int(0.5 * SR)
        y = bandnoise(n, rng, 200, 3000) * env(n, 0.005, 0.07)
        return 0.5 * y
    if name == "ring":            # old desk-phone bell: two short bursts of a ~22 Hz hammer on two bells
        n = int(1.1 * SR); t = np.arange(n) / SR
        gate = ((t % 0.55) < 0.42) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t)))
        y = (np.sin(2 * np.pi * 1180 * t) + 0.7 * np.sin(2 * np.pi * 1420 * t) + 0.25 * np.sin(2 * np.pi * 2950 * t)) * gate
        return 0.32 * lp(y * env(n, 0.002, 0.9), 0.6)
    if name == "chirp":           # bird whistle on the 1916 Shchedryk motif (Leontovych, public domain): Bb A Bb G
        notes = [(932.3, 0.16), (880.0, 0.16), (932.3, 0.16), (784.0, 0.28)]
        out = []
        for f, d in notes:
            m = int(d * SR); tt = np.arange(m) / SR
            fr = f * 2 * (1 + 0.04 * np.sin(2 * np.pi * 28 * tt)) * (1 + 0.06 * np.exp(-tt / 0.02))
            ph = 2 * np.pi * np.cumsum(fr) / SR
            out.append(np.sin(ph) * env(m, 0.004, d * 0.5)); out.append(np.zeros(int(0.03 * SR)))
        return 0.3 * np.concatenate(out)
    if name == "bong":            # tower bell: inharmonic partials with a soft strike
        n = int(1.9 * SR); tt = np.arange(n) / SR; y = np.zeros(n)
        for f, g, d in ((196, 1.0, 0.75), (98, 0.5, 0.95), (235, 0.45, 0.55), (293, 0.35, 0.45), (392, 0.55, 0.4), (523, 0.25, 0.28), (784, 0.16, 0.18), (1080, 0.1, 0.1)):
            y += g * np.sin(2 * np.pi * f * tt + f) * np.exp(-tt / d)
        y[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR)) ** 0.5; y *= np.minimum(1, (1.9 - tt) / 0.25)
        return 0.6 * y / (np.max(np.abs(y)) + 1e-9)
    if name == "marker":          # grease pencil on glass: four quick squeaky strokes
        n = int(1.25 * SR); y = np.zeros(n)
        for k, (s0, d) in enumerate(((0.0, 0.2), (0.27, 0.16), (0.5, 0.26), (0.84, 0.3))):
            m = int(d * SR); a = int(s0 * SR); tt = np.arange(m) / SR
            sq = np.sin(2 * np.pi * np.cumsum(1500 + 260 * k + 380 * np.sin(2 * np.pi * 6 * tt + k)) / SR)
            g = np.sin(np.linspace(0, math.pi, m)) ** 0.7
            y[a:a + m] += (bandnoise(m, rng, 1800, 7000) * 0.8 + 0.10 * sq) * g
        return 0.6 * y / (np.max(np.abs(y)) + 1e-9)
    if name == "crunch":          # cookie bites: three short crackly chomps
        n = int(0.8 * SR); y = np.zeros(n)
        for k, s0 in enumerate((0.0, 0.24, 0.47)):
            for j in range(7):
                m = int(rng.uniform(0.008, 0.022) * SR); a = int((s0 + rng.uniform(0, 0.1)) * SR)
                y[a:a + m] += bandnoise(m, rng, 700, 5200) * env(m, 0.0006, 0.006) * rng.uniform(0.5, 1.0) * (0.9 ** k)
        return 0.8 * y / (np.max(np.abs(y)) + 1e-9)
    if name == "radar":           # sonar-style ping
        n = int(0.9 * SR); t = np.arange(n) / SR
        return 0.25 * np.sin(2 * np.pi * 1320 * t) * np.exp(-t / 0.22) * (1 - np.exp(-t / 0.003))
    raise ValueError(name)


_BMATCH = {}


def bed(name, dur, seed=0):
    r = _real("bed_" + name)
    if r is not None:   # a real recording, looped, at the loudness the old one had
        n = int(dur * SR) + 1; a = int(seed * 137) % len(r); y = np.take(r, np.arange(a, a + n), mode="wrap").astype(np.float64)
        if name not in _BMATCH: q = _bed(name, 2.0, 1); _BMATCH[name] = float(np.sqrt(np.mean(q ** 2)) / (np.sqrt(np.mean(r ** 2)) + 1e-9))
        return _BMATCH[name] * y
    return _bed(name, dur, seed)


def _bed(name, dur, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR) + 1
    t = np.arange(n) / SR
    if name == "fire":
        base = bandnoise(n, rng, 80, 1800) * 0.35 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.7 * t))
        cr = np.zeros(n)
        for _ in range(int(dur * 22)):
            s = int(rng.uniform(0, max(1, n - 800)))
            m = int(rng.uniform(80, 500))
            cr[s:s + m] += rng.standard_normal(m) * env(m, 0.0001, 0.002) * rng.uniform(0.3, 1.0)
        return base + cr * 0.8
    if name == "garage":
        return bandnoise(n, rng, 50, 300) * 0.25 + np.sin(2 * np.pi * 60 * t) * 0.04
    if name == "putt":            # 1886 single-cylinder engine
        y = np.zeros(n)
        per = int(SR / 5.5)
        for s in range(0, n - 2000, per):
            m = 1800
            y[s:s + m] += bandnoise(m, rng, 50, 700) * env(m, 0.001, 0.015)
        return y * 0.9
    if name == "rain":            # steady rain on grass + close drops
        y = bandnoise(n, rng, 700, 7000) * 0.22 * (0.9 + 0.1 * np.sin(2 * np.pi * 0.23 * t))
        for _ in range(int(dur * 16)):
            s = int(rng.uniform(0, max(1, n - 900))); m = int(rng.uniform(200, 700)); f = rng.uniform(900, 2600)
            y[s:s + m] += np.sin(2 * np.pi * f * np.arange(m) / SR) * env(m, 0.0004, 0.004) * rng.uniform(0.05, 0.22)
        return y
    if name == "march":           # boots in step, about two and a half steps a second
        y = np.zeros(n); per = int(SR * 0.38)
        for j, s in enumerate(range(0, max(1, n - 5000), per)):
            m = 4800; tt = np.arange(m) / SR
            for q in range(5):    # five men, not perfectly together
                o = s + int(rng.uniform(0, 0.02) * SR); k = min(m, n - o)
                if k > 0: y[o:o + k] += ((bandnoise(m, rng, 90, 1500) * env(m, 0.001, 0.022) * 0.5 + np.sin(2 * np.pi * 72 * tt) * env(m, 0.001, 0.045) * 0.6) * rng.uniform(0.6, 1.0))[:k] * 0.35
        return y
    if name == "gallop":          # big birds running: soft double beats
        y = np.zeros(n)
        for k in range(4):
            per = int(SR * (0.235 + 0.012 * k)); o0 = int(k * 0.061 * SR)
            for s in range(o0, max(1, n - 4000), per):
                m = 3600; tt = np.arange(m) / SR; e = min(m, n - s)
                y[s:s + e] += ((np.sin(2 * np.pi * (95 + 9 * k) * tt) * env(m, 0.001, 0.028) * 0.6 + bandnoise(m, rng, 120, 1100) * env(m, 0.001, 0.014) * 0.45) * rng.uniform(0.5, 1.0))[:e] * 0.42
        return y
    if name == "crickets":
        y = np.zeros(n)
        for k, f in enumerate((4300, 4750, 3900)):
            y += np.sin(2 * np.pi * f * t) * (np.sin(2 * np.pi * (15 + k) * t) > 0.2) * (np.sin(2 * np.pi * (0.8 + 0.17 * k) * t + k) > 0.1) * 0.035
        return y
    if name == "clap":            # applause: many small dry claps
        y = np.zeros(n)
        for _ in range(int(dur * 95)):
            s = int(rng.uniform(0, max(1, n - 900))); m = 800
            y[s:s + m] += bandnoise(m, rng, 700, 4200) * env(m, 0.0004, 0.006) * rng.uniform(0.1, 0.4)
        return y
    if name == "sea":             # slow waves on a beach
        w = 0.35 + 0.65 * np.sin(np.pi * ((t * 0.31) % 1.0)) ** 2
        return bandnoise(n, rng, 180, 3200) * 0.34 * w
    if name == "creakbed":        # inside a wooden ship: low rumble and a creak now and then
        y = bandnoise(n, rng, 40, 260) * 0.22
        for s0 in np.arange(0.3, max(0.31, dur - 0.8), 1.45):
            m = int(0.6 * SR); s = int(s0 * SR); tt = np.arange(m) / SR; f = 92 + 34 * np.sin(2 * np.pi * 1.2 * tt)
            q = (np.mod(np.cumsum(f) / SR, 1.0) < 0.1).astype(float) * np.exp(-((tt - 0.3) / 0.16) ** 2)
            if s + m < n: y[s:s + m] += np.convolve(q, np.hanning(80) / 40, mode="same") * 0.5
        return y
    if name == "city":            # far traffic + a chanting crowd murmur
        y = bandnoise(n, rng, 60, 420) * 0.3 + bandnoise(n, rng, 350, 1400) * 0.16 * (0.55 + 0.45 * np.sin(2 * np.pi * 2.55 * t) ** 2)
        for s0, f in ((0.35, 392), (0.95, 330)):
            s = int(s0 * SR); m = int(0.22 * SR)
            if s + m < n: tt = np.arange(m) / SR; y[s:s + m] += 0.05 * np.sign(np.sin(2 * np.pi * f * tt)) * np.minimum(1, np.minimum(tt / 0.01, tt[::-1] / 0.03))
        return y
    if name == "gust":            # strong wind with a whistle in it
        w = 0.55 + 0.45 * np.sin(2 * np.pi * 0.9 * t); f = 520 + 160 * np.sin(2 * np.pi * 0.7 * t)
        return bandnoise(n, rng, 120, 1300) * 0.42 * w + 0.05 * w * np.sin(2 * np.pi * np.cumsum(f) / SR)
    if name == "wind":
        return bandnoise(n, rng, 100, 900) * 0.3 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t))
    raise ValueError(name)


def music(dur):
    """Light bouncy pizzicato bed, 118 bpm."""
    bpm = 118; beat = 60 / bpm
    n = int(dur * SR); out = np.zeros(n)
    prog = [(196.0, [392.0, 493.9, 587.3]), (164.8, [329.6, 392.0, 493.9]), (130.8, [329.6, 392.0, 523.3]), (146.8, [370.0, 440.0, 587.3])]
    b, t0 = 0, 0.0
    while t0 < dur:
        root, ch = prog[(b // 4) % 4]
        s = int(t0 * SR); m = int(beat * SR); t = np.arange(m) / SR
        seg = np.sin(2 * np.pi * root / 2 * t) * env(m, 0.004, 0.14) * 0.55
        note = ch[[0, 2, 1, 2][b % 4]]
        seg += np.sin(2 * np.pi * note * t) * env(m, 0.002, 0.07) * 0.22
        h = int(m / 2)
        seg[h:] += np.sin(2 * np.pi * ch[1] * 2 * t[: m - h]) * env(m - h, 0.002, 0.05) * 0.08
        if b % 2 == 1:
            seg += np.random.default_rng(b).standard_normal(m) * env(m, 0.0005, 0.015) * 0.05
        e = min(n, s + m)
        out[s:e] += seg[: e - s]
        b += 1; t0 += beat
    return out


def _ks(freq, dur, rng, bright=0.5, decay=0.996):
    """Karplus-Strong plucked string."""
    n = int(dur * SR); N = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, N) * 0.8
    buf = np.convolve(buf, [bright, 1 - bright], mode="same")
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % N]
        buf[i % N] = decay * 0.5 * (buf[i % N] + buf[(i + 1) % N])
    return out


def music2(dur, mutes=()):
    """Original light comedic bed: plucked (Karplus-Strong) pizzicato chords on a swung 112 bpm, upright-bass
    plucks, soft brush shaker. mutes: [(t0, t1)] windows where the bed drops out (comic silence)."""
    rng = np.random.default_rng(11)
    bpm = 112; beat = 60 / bpm; sw = 0.62
    n = int(dur * SR) + SR; out = np.zeros(n)
    prog = [(98.0, [392.0, 493.9, 587.3]), (82.4, [329.6, 392.0, 493.9]), (65.4, [329.6, 392.0, 523.3]), (73.4, [370.0, 440.0, 587.3])]
    cache = {}
    def pl(f, d, br, dc):
        k = (round(f, 1), d, br, dc)
        if k not in cache:
            cache[k] = _ks(f, d, np.random.default_rng(int(f * 10)), br, dc)
        return cache[k]
    b, t0 = 0, 0.0
    while t0 < dur + beat:
        root, ch = prog[(b // 4) % 4]
        for half in (0, 1):
            tt = t0 + (sw * beat if half else 0)
            s = int(tt * SR)
            if half == 0 and b % 2 == 0:
                a = pl(root, 0.9, 0.3, 0.995) * 0.55
            elif half == 0:
                a = pl(ch[0], 0.5, 0.55, 0.993) * 0.22 + pl(ch[2], 0.5, 0.55, 0.993) * 0.2
            else:
                a = pl(ch[[1, 2, 0, 1][b % 4]] * (2 if b % 4 == 3 else 1), 0.4, 0.6, 0.992) * 0.18
            e = min(n, s + len(a)); out[s:e] += a[: e - s]
            m = int(0.06 * SR); sh = rng.standard_normal(m) * np.exp(-np.arange(m) / (0.012 * SR)) * (0.05 if half else 0.03)
            sh = np.diff(np.concatenate([[0], sh]))
            e = min(n, s + m); out[s:e] += sh[: e - s]
        b += 1; t0 += beat
    out = out[: int(dur * SR)]
    g = np.ones(len(out))
    for a0, a1 in mutes:
        i0, i1 = int(a0 * SR), int(a1 * SR)
        f = int(0.04 * SR)
        g[max(0, i0):max(0, i1)] = 0
        if i0 - f > 0:
            g[i0 - f:i0] = np.minimum(g[i0 - f:i0], np.linspace(1, 0, f))
        if i1 < len(g):
            e = min(len(g), i1 + int(0.25 * SR)); g[i1:e] = np.minimum(g[i1:e], np.linspace(0, 1, e - i1))
    return (out * g / (np.max(np.abs(out)) + 1e-9)).astype(np.float32)


def music3(dur, mutes=()):
    """Our own busy comedy bed, 140 bpm, A minor: bouncing low plucks, off-beat chords, a small beat. Keeps the video from ever going quiet."""
    bpm = 140; beat = 60 / bpm; n = int(dur * SR) + SR; out = np.zeros(n); rng = np.random.default_rng(21); cache = {}
    def pl(f, d, br, dc):
        k = (round(f, 1), d, br, dc)
        if k not in cache: cache[k] = _ks(f, d, np.random.default_rng(int(f * 7)), br, dc)
        return cache[k]
    prog = [(110.0, 164.8, [440.0, 523.3, 659.3]), (110.0, 164.8, [440.0, 523.3, 659.3]), (73.4, 110.0, [440.0, 587.3, 698.5]), (82.4, 123.5, [415.3, 493.9, 659.3])]
    mel = [[0, None, 2, None, 1, None, 2, 0], [2, None, 1, 0, None, 0, 1, None]]
    def put(a, tt, g):
        s = int(tt * SR); e = min(n, s + len(a))
        if e > s: out[s:e] += a[: e - s] * g
    m = int(0.16 * SR); tk = np.arange(m) / SR; kick = np.sin(2 * np.pi * (55 + 90 * np.exp(-tk * 40)) * tk) * np.exp(-tk * 22)
    h = int(0.05 * SR); hat = np.diff(np.concatenate([[0], rng.standard_normal(h)])) * np.exp(-np.arange(h) / (0.009 * SR))
    q = int(0.13 * SR); clap = np.convolve(rng.standard_normal(q), np.ones(3) / 3, mode="same") * np.exp(-np.arange(q) / (0.03 * SR))
    b = 0
    while b * beat < dur + beat:
        r, f5, ch = prog[(b // 4) % 4]; t0 = b * beat
        put(pl(r if b % 2 == 0 else f5, 0.45, 0.35, 0.994), t0, 0.62); put(kick, t0, 0.5 if b % 2 == 0 else 0.0)
        for c in ch: put(pl(c, 0.25, 0.6, 0.988), t0 + beat / 2, 0.17)
        if b % 2: put(clap, t0, 0.10)
        put(hat, t0, 0.05); put(hat, t0 + beat / 2, 0.08)
        for j in (0, 1):
            k = mel[(b // 8) % 2][(b % 4) * 2 + j]
            if k is not None: put(pl(ch[k] * 2, 0.3, 0.7, 0.985), t0 + j * beat / 2, 0.12)
        b += 1
    out = out[: int(dur * SR)]; g = np.ones(len(out))
    for a0, a1 in mutes:
        i0, i1 = max(0, int(a0 * SR)), int(a1 * SR); f = int(0.03 * SR); g[i0:i1] = 0
        if i0 - f > 0: g[i0 - f:i0] = np.minimum(g[i0 - f:i0], np.linspace(1, 0, f))
    return (out * g / (np.max(np.abs(out)) + 1e-9)).astype(np.float32)

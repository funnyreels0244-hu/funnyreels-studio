#!/usr/bin/env python3
"""Country Court 3D: timeline + audio mix for the Three.js renderer.

usage: python3 plan.py eps/<slug>.json <audio_dir> <work_dir> [--preproc]
Per-episode timing (gaps, story events, sfx cues, beds, music mutes) and the 3D shot data come from
eps/<slug>.3d.json next to the episode file (or --d3=<path>). Expressions in that file are evaluated with:
  S(i) line start, E(i) line end, W(i, k) time of word k of line i, ev[...] events defined above,
  total, and the word indexes listed under "words".
writes <work>/plan.json (with the 3D data under "d3") and <work>/mix.wav
"""
import json, math, os, re, subprocess, sys
import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx as SFX  # noqa: E402
import moves as MV  # noqa: E402

SR = 48000
FPS = 30


def load_clip(path, work):
    out = os.path.join(work, os.path.basename(path).replace(".wav", ".v.wav"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-af",
                    "silenceremove=start_periods=1:start_threshold=-42dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-42dB,areverse,"
                    "silenceremove=stop_periods=-1:stop_duration=0.18:stop_threshold=-42dB:stop_silence=0.12,"
                    "highpass=f=85,acompressor=threshold=-20dB:ratio=2.2:attack=6:release=90:makeup=2",
                    "-ar", str(SR), "-ac", "1", out], check=True)
    a, _ = sf.read(out, dtype="float32")
    pad = np.zeros(int(0.025 * SR), np.float32)
    return np.concatenate([pad, a, pad])


def envelope(a):
    hop = SR // FPS
    n = int(math.ceil(len(a) / hop))
    a2 = np.pad(a, (0, n * hop - len(a)))
    r = np.sqrt(np.mean(a2.reshape(n, hop) ** 2, axis=1) + 1e-12)
    r = r / (np.percentile(r, 95) + 1e-9)
    r = np.clip((r - 0.08) / 0.8, 0, 1)
    return [round(float(x), 3) for x in r]


def word_times(text, a):
    """words spread over voiced spans: energy-weighted, so pauses between sentences are respected"""
    words = text.split()
    hop = SR // 100
    n = len(a) // hop
    r = np.sqrt(np.mean(a[: n * hop].reshape(n, hop) ** 2, axis=1))
    voiced = (r > 0.12 * np.percentile(r, 95)).astype(float)
    cum = np.cumsum(voiced); cum /= max(cum[-1], 1)
    w = np.array([len(re.sub(r"\W", "", x)) + 1.5 + (2.5 if re.search(r"[.!?,]$", x) else 0) for x in words], float)
    starts = np.concatenate([[0], np.cumsum(w)[:-1]]) / w.sum()
    out = []
    for s in starts:
        k = int(np.searchsorted(cum, s + 1e-6))
        out.append(round(k / 100, 3))
    out[0] = 0.0
    return words, out


def creak(dur=0.7, seed=3):
    """self-made wood creak: slow pitch-wobbling friction pulses"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    f = 95 + 40 * np.sin(2 * np.pi * 1.3 * t) + 18 * rng.standard_normal(n).cumsum() / np.sqrt(n)
    ph = np.cumsum(f) / SR
    y = (np.mod(ph, 1.0) < 0.12).astype(np.float32) * np.exp(-((t - dur / 2) / (dur / 2.4)) ** 2)
    y = np.convolve(y, np.hanning(64) / 32, mode="same")
    return (y / (np.max(np.abs(y)) + 1e-9) * 0.8).astype(np.float32)


def blast(seed=5):
    """self-made hood blast: sub thump + noise burst + crackle tail (attack ~70 ms)"""
    rng = np.random.default_rng(seed); n = int(1.4 * SR); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (70 * np.exp(-t * 3) + 32) * t) * np.exp(-t * 4.5)
    nz = rng.standard_normal(n) * np.exp(-t * 6)
    nz = np.convolve(nz, np.ones(24) / 24, mode="same")
    crk = (rng.random(n) < 0.004) * rng.standard_normal(n) * np.exp(-t * 2.5) * 0.8
    att = np.minimum(1, t / 0.06) ** 1.5
    y = (sub * 0.9 + nz * 0.7 + crk) * att
    return (y / (np.max(np.abs(y)) + 1e-9)).astype(np.float32)


def main():
    ep_path, audio_dir, work = sys.argv[1:4]
    opts = dict(a[2:].split("=", 1) for a in sys.argv[4:] if a.startswith("--") and "=" in a)
    d3_path = opts.get("d3") or re.sub(r"\.json$", ".3d.json", ep_path)
    D = json.load(open(d3_path))
    A = D["audio"]
    preproc = "--preproc" in sys.argv or A.get("preproc", False)
    os.makedirs(work, exist_ok=True)
    ep = json.load(open(ep_path))
    L = ep["lines"]
    clips = []; drop = set(A.get("drop", []))   # lines left out of a shorter cut: zero length, silent, their sounds skipped
    for i, l in enumerate(L):
        if i in drop:
            clips.append(np.zeros(0, np.float32)); continue
        p = os.path.join(audio_dir, f"line{i:02d}.wav")
        if not os.path.exists(p):
            sys.exit(f"missing audio {p}")
        if preproc:
            a, _ = sf.read(p, dtype="float32"); pad = np.zeros(int(0.025 * SR), np.float32)
            clips.append(np.concatenate([pad, a, pad]))
        else:
            clips.append(load_clip(p, work))
    gap_before = {int(k): v for k, v in A.get("gap_before", {}).items()}
    t = 0.0
    lines = []
    for i, (l, a) in enumerate(zip(L, clips)):
        if i in drop:
            lines.append({"i": i, "who": l["who"], "text": l["text"], "mood": "neutral", "start": round(t, 3), "end": round(t, 3), "words": l["text"].split(), "wt": [0.0] * len(l["text"].split()), "env": [0.0], "drop": True}); continue
        t += gap_before.get(i, A.get("gap_default", 0.25))
        d = len(a) / SR
        words, wt = word_times(l["text"], a)
        lines.append({"i": i, "who": l["who"], "text": l["text"], "mood": l.get("mood", "neutral"),
                      "start": round(t, 3), "end": round(t + d, 3), "words": words, "wt": wt,
                      "env": envelope(a)})
        t += d
    total = round(t + A.get("tail", 0.45), 3)
    total = round(math.floor(total * FPS) / FPS, 4)
    S = lambda i: lines[i]["start"]
    E = lambda i: lines[i]["end"]
    W = lambda i, k: lines[i]["start"] + lines[i]["wt"][min(k, len(lines[i]["wt"]) - 1)]
    env = {"S": S, "E": E, "W": W, "total": total, "round": round, "FPS": FPS, "min": min, "max": max}
    for name, (li, prefix, default) in A.get("words", {}).items():   # first word of line li starting with prefix
        env[name] = next((k for k, w in enumerate(lines[li]["words"]) if w.lower().startswith(prefix.lower())), default)
    for k in ("fx", "beds"):
        A[k] = [f for f in A.get(k, []) if not any(isinstance(z, str) and re.search(rf"[SEW]\({j}\b", z) for z in f for j in drop)]
    X = lambda e: e if isinstance(e, (int, float)) else eval(e, {"__builtins__": {}}, env)
    ev = {}
    env["ev"] = ev
    for k, e in A.get("ev", {}).items():
        ev[k] = X(e)
    plan = {"fps": FPS, "total": total, "title": ep["title"], "lines": lines, "ev": ev,
            "cast": {k: {"name": v["name"]} for k, v in ep["cast"].items()},
            "scene": D["scene"], "d3": D.get("d3", {}), "moves": MV.build(lines, A, X)}
    json.dump(plan, open(os.path.join(work, "plan.json"), "w"), indent=1)

    # ---------------------------------------------------------------- audio
    n = int(total * SR)
    voice = np.zeros(n, np.float32)
    act = np.zeros(n, np.float32)
    for l, a in zip(lines, clips):
        s = int(l["start"] * SR); e = min(n, s + len(a))
        voice[s:e] += a[: e - s]; act[s:e] = 1
    mix = voice.copy()
    for st, name, g in list(A.get("fx", [])) + MV.sounds(plan["moves"], A):
        st = X(st)
        a = SFX.make(name, seed=int(abs(st) * 1000) % 9973)
        s = max(0, int(st * SR)); e = min(n, s + len(a))
        if e > s:
            hero = name in ("gavel", "crash", "vineboom")
            mix[s:e] += a[: e - s] * g * (0.7 if hero else 0.45)
    if A.get("seam_blast"):
        # a blast split across the loop seam: attack in the last 2 frames, body + tail at frame 0
        gb = A["seam_blast"]
        b = blast(); ka = int(2 / FPS * SR)
        mix[n - ka:] += b[:ka] * gb
        e = min(n, len(b) - ka); mix[:e] += b[ka:ka + e] * gb
    for name, a0, a1, g in A.get("beds", []):
        s = int(X(a0) * SR); e = min(n, int(X(a1) * SR))
        if e > s:
            a = SFX.bed(name, (e - s) / SR, seed=s % 997)
            fade = np.minimum(1, np.minimum(np.arange(e - s), np.arange(e - s)[::-1]) / (0.04 * SR))
            mix[s:e] += a[: e - s] * fade * g
    if A.get("room_tone"):
        # faint room tone so a comic silence is quiet, not a digital dropout (own noise)
        rt = np.convolve(np.random.default_rng(9).standard_normal(n), np.ones(200) / 200, mode="same").astype(np.float32)
        rt *= 0.0035 / (np.sqrt((rt ** 2).mean()) + 1e-9)
        for a0, a1 in A["room_tone"]:
            c0, c1 = int(X(a0) * SR), int(X(a1) * SR); mix[c0:c1] += rt[c0:c1]
    M = A.get("music")
    if M:
        mus = getattr(SFX, M.get("fn", "music2"))(total, mutes=[(X(a), X(b)) for a, b in M.get("mutes", [])])[:n]
        mus = np.pad(mus, (0, n - len(mus)))
        kern = np.ones(int(0.2 * SR)) / int(0.2 * SR)
        duck = np.convolve(act, kern, mode="same")
        mix += mus * (M.get("level", 0.075) - M.get("duck", 0.04) * duck)
    mix = mix / (np.max(np.abs(mix)) + 1e-6) * 0.9
    sf.write(os.path.join(work, "mix.wav"), mix.astype(np.float32), SR)
    print(f"total {total}s")
    for l in lines:
        print(f"  {l['i']} {l['who']} {l['start']:6.2f}-{l['end']:6.2f} {l['text']}  {[round(l['start']+w,2) for w in l['wt']]}")
    print(json.dumps(ev))


if __name__ == "__main__":
    main()

"""Voice / music / SFX stems for the Monday tree episode re-voiced by one variant, on the timeline plan.py just made.
SFX cues and levels are evaluated exactly like tools/cb3d/plan.py; music = our own music2 bed at a flat level (the
sidechain in mix.sh ducks it) with hard mutes before punchlines from the d3 file; room tone under punchline silences.
usage: tree_stems.py <work_dir_with_plan.json> <d3.json> <clip_dir>  -> <work>/voice.wav music.wav sfx.wav"""
import json, sys
import numpy as np, soundfile as sf
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import sfx as SFX
import moves as MV
SR = 48000
W, d3p, aud = sys.argv[1:4]
P = json.load(open(f"{W}/plan.json")); A = json.load(open(d3p))["audio"]; L = P["lines"]; total = P["total"]; n = int(total * SR)
DROP = A.get("drop", [])
for k in ("fx", "beds"):
    A[k] = [f for f in A.get(k, []) if not any(isinstance(z, str) and __import__("re").search(rf"[SEW]\({j}\b", z) for z in f for j in DROP)]
S = lambda i: L[i]["start"]
E = lambda i: L[i]["end"]
Wd = lambda i, k: L[i]["start"] + L[i]["wt"][min(k, len(L[i]["wt"]) - 1)]
env = {"S": S, "E": E, "W": Wd, "total": total, "round": round, "FPS": 30, "min": min, "max": max}
for name, (li, prefix, default) in A.get("words", {}).items():
    env[name] = next((k for k, w in enumerate(L[li]["words"]) if w.lower().startswith(prefix.lower())), default)
env["ev"] = P["ev"]
X = lambda e: e if isinstance(e, (int, float)) else eval(e, {"__builtins__": {}}, env)
voice = np.zeros(n, np.float32)
pad = np.zeros(int(0.025 * SR), np.float32)
for l in L:
    if l.get("drop"): continue
    a, _ = sf.read(f"{aud}/line{l['i']:02d}.wav", dtype="float32")
    a = np.concatenate([pad, a, pad]); s = int(l["start"] * SR); e = min(n, s + len(a)); voice[s:e] += a[: e - s]
fx = np.zeros(n, np.float32)
for st, name, g in list(A.get("fx", [])) + MV.sounds(P.get("moves", []), A):
    st = X(st); a = SFX.make(name, seed=int(abs(st) * 1000) % 9973)
    s = max(0, int(st * SR)); e = min(n, s + len(a))
    if e > s:
        fx[s:e] += a[: e - s] * g * (0.7 if name in ("gavel", "crash", "vineboom") else 0.45)
for name, a0, a1, g in (A.get("beds", []) if A.get("moves") else []):   # rain, wind, fire, city, marching: quiet, faded in and out
    s = max(0, int(X(a0) * SR)); e = min(n, int(X(a1) * SR))
    if e > s:
        a = SFX.bed(name, (e - s) / SR, seed=s % 997)[: e - s]; r = np.arange(e - s) / SR
        fx[s:e] += (a * np.minimum(1, np.minimum(r / 0.06, r[::-1] / 0.06)) * g).astype(np.float32)
if A.get("room_tone"):
    rt = np.convolve(np.random.default_rng(9).standard_normal(n), np.ones(200) / 200, mode="same").astype(np.float32)
    rt *= 0.0035 / (np.sqrt((rt ** 2).mean()) + 1e-9)
    for a0, a1 in A["room_tone"]:
        c0, c1 = max(0, int(X(a0) * SR)), min(n, int(X(a1) * SR)); fx[c0:c1] += rt[c0:c1]
M = A.get("music", {})
mus = getattr(SFX, M.get("fn", "music2"))(total, mutes=[(X(a), X(b)) for a, b in M.get("mutes", [])])[:n]
mus = np.pad(mus, (0, n - len(mus))) * float(M.get("flat_level", 0.06))
for nm, x in (("voice", voice), ("music", mus), ("sfx", fx)):
    sf.write(f"{W}/{nm}.wav", x.astype(np.float32), SR)
print("stems", total, "s; mutes", [(round(X(a), 2), round(X(b), 2)) for a, b in M.get("mutes", [])])

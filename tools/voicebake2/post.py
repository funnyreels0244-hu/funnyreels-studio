"""Post variant (hint V4): duration-safe pitch shift with ffmpeg rubberband so the judge sits <= ~115 Hz and every pair of
characters in a scene is >= ~3 st apart. One shift per role per episode (same voice across lines). in: /tmp/vb/<cand>/
out: /tmp/vb/<cand>_post/<key>.wav + post_log.json. Candidates from env POST_CANDS."""
import json, os, subprocess
import numpy as np, librosa
LJ = json.load(open("tools/voicebake2/lines.json"))
CANDS = [c for c in os.environ.get("POST_CANDS", "bake2_qwen2,bake2_gemduo,bake2_cbfactory").split(",") if c]
def f0med(p):
    y, sr = librosa.load(p, sr=16000); y, _ = librosa.effects.trim(y, top_db=40)
    f0, _, _ = librosa.pyin(y, fmin=60, fmax=600, sr=sr, frame_length=1024, hop_length=256); v = f0[~np.isnan(f0)]
    return float(np.median(v)) if len(v) > 10 else None
GAP, JT = 3.2, 112.0
for cand in CANDS:
    src = f"/tmp/vb/{cand}"
    if not os.path.isdir(src) or cand.endswith("_post"): print("skip", cand); continue
    out = f"{src}_post"; os.makedirs(out, exist_ok=True); log = {}
    for slug in ("bestcars2", "christmastree2"):
        ks = [l for l in LJ["lines"] if l["slug"] == slug and os.path.exists(f"{src}/{l['key']}.wav")]
        roles = {}
        for l in ks:
            f = f0med(f"{src}/{l['key']}.wav")
            if f: roles.setdefault(l["role"], []).append(f)
        p = {r: 12 * np.log2(np.median(v)) for r, v in roles.items()}   # semitone scale
        sh = {r: 0.0 for r in p}
        if "judge" in p and 2 ** (p["judge"] / 12) > 120: sh["judge"] = max(-7.0, 12 * np.log2(JT / 2 ** (p["judge"] / 12)))
        for _ in range(60):
            moved = False; rs = sorted(p, key=lambda r: p[r] + sh[r])
            for a, b in zip(rs, rs[1:]):
                d = (p[b] + sh[b]) - (p[a] + sh[a])
                if d >= GAP: continue
                need = GAP - d; moved = True
                if a == "judge": sh[b] = min(3.0, sh[b] + need)
                elif b == "judge": sh[a] = max(-3.0, sh[a] - need)
                else: sh[a] = max(-3.0, sh[a] - need / 2); sh[b] = min(3.0, sh[b] + need / 2)
            if not moved: break
        log[slug] = {r: {"f0_before_hz": round(2 ** (p[r] / 12), 1), "shift_st": round(sh[r], 2), "f0_target_hz": round(2 ** ((p[r] + sh[r]) / 12), 1)} for r in p}
        print(cand, slug, log[slug], flush=True)
        for l in ks:
            s = sh.get(l["role"], 0.0); i, o = f"{src}/{l['key']}.wav", f"{out}/{l['key']}.wav"
            if abs(s) < 0.3: subprocess.run(["cp", i, o], check=True); continue
            ratio = 2 ** (s / 12)
            if l["role"] == "judge" and s <= -5: af = f"rubberband=pitch={ratio:.4f}:formant=preserved,equalizer=f=120:t=q:w=1:g=3"
            elif l["role"] == "judge": af = f"rubberband=pitch={ratio:.4f}:formant=shifted"
            else: af = f"rubberband=pitch={ratio:.4f}:formant=preserved"
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af", af, o], capture_output=True, text=True)
            if r.returncode: print("ffmpeg fail", r.stderr[-300:]); subprocess.run(["cp", i, o])
    json.dump(log, open(f"{out}/post_log.json", "w"), indent=1)

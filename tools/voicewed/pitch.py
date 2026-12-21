"""Voice identity check for the voice-fix test (Dec 21): does a route keep each character's voice? pyin median f0 of every
final line vs the character's stored reference (media:voicerefs) and vs the current production take. A route that moves a
character by more than ~4 semitones changes who the character sounds like (Tuesday's videos set the voices).
in: /tmp/vw/final/<route>/<id>.wav, /tmp/vrefs/<ref>.wav (or /tmp/arts/vwin/vrefs)  out: /tmp/vw/panel/pitch.json + pitch.md"""
import json, os, glob, numpy as np, librosa
L = json.load(open("tools/voicewed/lines6.json"))["lines"]
VR = "/tmp/vrefs" if os.path.isdir("/tmp/vrefs") else "/tmp/arts/vwin/vrefs"
def med(p):
    y, sr = librosa.load(p, sr=16000); f, v, _ = librosa.pyin(y, fmin=60, fmax=500, sr=sr, frame_length=1024); f = f[v]
    return float(np.nanmedian(f)) if len(f) else None
st = lambda a, b: round(12 * np.log2(a / b), 2) if a and b else None
routes = sorted(d.split("/")[-1] for d in glob.glob("/tmp/vw/final/*") if os.path.isdir(d))
out = {"lines": {}, "routes": {}}
for l in L:
    ref = med(f"{VR}/{l['ref']}.wav"); row = {"ref_hz": round(ref, 1) if ref else None}
    for r in routes:
        p = f"/tmp/vw/final/{r}/{l['id']}.wav"
        if os.path.exists(p):
            m = med(p); row[r] = {"hz": round(m, 1) if m else None, "st_vs_ref": st(m, ref)}
    cur = (row.get("cur") or {}).get("hz")
    for r in routes:
        if r in row and r != "cur": row[r]["st_vs_cur"] = st(row[r]["hz"], cur)
    out["lines"][l["id"]] = row
for r in routes:
    d = [abs(out["lines"][l["id"]][r]["st_vs_ref"]) for l in L if r in out["lines"][l["id"]] and out["lines"][l["id"]][r]["st_vs_ref"] is not None]
    out["routes"][r] = {"mean_abs_st_vs_ref": round(float(np.mean(d)), 2) if d else None, "max_abs_st_vs_ref": round(float(np.max(d)), 2) if d else None,
                        "lines_over_4st": sum(1 for x in d if x > 4)}
    c = [abs(out["lines"][l["id"]][r].get("st_vs_cur") or 0) for l in L if r in out["lines"][l["id"]] and r != "cur"]
    out["routes"][r]["mean_abs_st_vs_cur"] = round(float(np.mean(c)), 2) if c else 0.0
os.makedirs("/tmp/vw/panel", exist_ok=True); json.dump(out, open("/tmp/vw/panel/pitch.json", "w"), indent=1)
md = ["| route | mean shift vs ref (st) | max | lines > 4 st | mean shift vs current take (st) |", "|---|---|---|---|---|"] + [f"| {r} | {v['mean_abs_st_vs_ref']} | {v['max_abs_st_vs_ref']} | {v['lines_over_4st']} | {v['mean_abs_st_vs_cur']} |" for r, v in out["routes"].items()]
open("/tmp/vw/panel/pitch.md", "w").write("\n".join(md) + "\n"); print("\n".join(md)); print(json.dumps(out["lines"], indent=1))

"""Runs inside the ZONOS3 uv venv (cwd /tmp/z3). Builds one v2 GenerateRequest per line and calls the reference CLI."""
import base64, glob, json, os, subprocess, sys, time
WS = os.environ["GITHUB_WORKSPACE"]
L = json.load(open(f"{WS}/tools/voicebake/lines.json"))["lines"]
OUT = "/tmp/vb/bake_zonos"; os.makedirs(OUT, exist_ok=True)
bundle_p = "assets/steering/studio_bundle_mect60k_x10.json"
keys = set()
try:
    B = json.load(open(bundle_p))
    def summ(o, d=0):
        if isinstance(o, dict): return {k: (summ(v, d + 1) if d < 2 else type(v).__name__) for k, v in list(o.items())[:60]}
        if isinstance(o, list): return f"list[{len(o)}]"
        return o if isinstance(o, (int, float, str)) and len(str(o)) < 40 else type(o).__name__
    print("BUNDLE:", json.dumps(summ(B))[:6000])
except Exception as e:
    print("bundle read fail", e)
voices = {os.path.basename(p)[:-4]: p for p in glob.glob("assets/default_voices/**/*.mp3", recursive=True)}
print("voices:", sorted(voices)[:40])
WANT = {
    "left": ("AmericanMale", {"pitch.pitch": 2.0, "mood.arousal": 3.0, "mood.tempo": 2.0, "mood.dominance": 2.0, "emotions.happy": 2.0}),
    "right": ("AmericanFemale", {"mood.arousal": 1.5, "mood.valence": -1.0, "mood.tempo": 1.5, "mood.dominance": 2.0, "delivery.conversational": 2.0}),
    "judge": ("AmericanMale", {"texture.deep": 3.0, "texture.authoritative": 2.5, "pitch.pitch": -2.5, "mood.tempo": -2.0, "mood.dominance": 3.0}),
}
def ok_controls(c):
    return {k: v for k, v in c.items() if not keys or k in keys}
times, log = {}, {"lines": []}
for ln in L:
    vname, ctl = WANT[ln["role"]]
    ctl = ok_controls(ctl)
    vp = voices.get(vname)
    attempts = [
        dict(text=ln["text"], speaker_audio_base64=base64.b64encode(open(vp, "rb").read()).decode() if vp else None, controls=ctl),
        dict(text=ln["text"], speaker_audio_base64=base64.b64encode(open(vp, "rb").read()).decode() if vp else None),
        dict(text=ln["text"]),
    ]
    for n, req in enumerate(attempts):
        req = {k: v for k, v in req.items() if v}
        json.dump(req, open("/tmp/zreq.json", "w"))
        t = time.time()
        r = subprocess.run([sys.executable, "-m", "zonos3.reference", "--model", "hf://Zyphra/ZONOS3-Mini/lm/zonos3_mini",
                            "--request", "/tmp/zreq.json", "-o", f"{OUT}/{ln['key']}.wav", "--device", "cpu"], capture_output=True, text=True)
        dt = time.time() - t
        tail = (r.stdout + r.stderr)[-600:]
        print(ln["key"], "attempt", n, "rc", r.returncode, f"{dt:.1f}s", tail[-300:], flush=True)
        if r.returncode == 0 and os.path.exists(f"{OUT}/{ln['key']}.wav"):
            gen = [l for l in tail.splitlines() if " s, seed" in l]
            times[f"bake_zonos/{ln['key']}"] = round(dt, 1)
            log["lines"].append({"key": ln["key"], "voice": vname, "controls": req.get("controls"), "attempt": n, "wall_s": round(dt, 1), "gen": gen[-1] if gen else None})
            break
json.dump(log, open(f"{OUT}/zonos_log.json", "w"), indent=1)
json.dump(times, open("/tmp/vb/times_zonos.json", "w")); print(json.dumps(log, indent=1))

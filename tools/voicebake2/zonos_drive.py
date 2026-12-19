"""Round 2. Runs inside the ZONOS3 uv venv (cwd /tmp/z3). One stock preset voice per character; tries steering controls
(--steer-bundle flag, then STEER_BUNDLE env), else plain preset voice."""
import base64, glob, json, os, subprocess, sys, time
WS = os.environ["GITHUB_WORKSPACE"]
L = json.load(open(f"{WS}/tools/voicebake2/lines.json"))["lines"]
OUT = "/tmp/vb/bake2_zonos"; os.makedirs(OUT, exist_ok=True)
BUNDLE = "assets/steering/studio_bundle_mect60k_x10.json"
emb = {os.path.basename(p)[:-len(".embedding.npy")]: p for p in glob.glob("assets/default_voices/**/*.embedding.npy", recursive=True)}
print("embeddings:", sorted(emb))
def pick(*names):
    for n in names:
        if n in emb: return n
    return "AmericanMale"
WANT = {
    "left": (pick("Jett_en-energetic_M_1", "AmericanMale"), {"identity.age": -2.0, "expressive.expressive": 5.0, "delivery.tempo": 1.0, "emotions.happy": 2.0, "mood.arousal": 3.0}),
    "right": (pick("Wyatt_en-American_M_1", "AmericanMale"), {"mood.valence": -2.0, "delivery.conversational": 3.0, "expressive.expressive": 3.0}),
    "third": (pick("Lorenzo_it_M_1", "AmericanMale"), {"expressive.expressive": 6.0, "mood.arousal": 2.5, "delivery.loud": 1.0}),
    "judge": (pick("Thaddeus_en-announcervoice_M_1", "AmericanMale"), {"texture.deep": 3.0, "texture.authoritative": 3.0, "pitch.pitch": -1.5, "delivery.tempo": -0.5}),
}
print("cast:", {k: v[0] for k, v in WANT.items()})
times, log = {}, {"cast": {k: v[0] for k, v in WANT.items()}, "lines": []}
mode_ok = None
def run(req, extra, env):
    json.dump(req, open("/tmp/zreq.json", "w"))
    t = time.time()
    r = subprocess.run([sys.executable, "-m", "zonos3.reference", "--model", "hf://Zyphra/ZONOS3-Mini/lm/zonos3_mini",
                        "--request", "/tmp/zreq.json", "-o", "/tmp/zout.wav", "--device", "cpu"] + extra, capture_output=True, text=True, env=env)
    return r, time.time() - t
for ln in L:
    vname, ctl = WANT[ln["role"]]
    e64 = base64.b64encode(open(emb[vname], "rb").read()).decode()
    base = dict(text=ln["text"], language="en_us", speaker_mode="embedding", speaker_embedding_base64=e64, speaker_embedding_name=f"{vname}.embedding.npy")
    modes = [("flag", dict(base, controls=ctl), ["--steer-bundle", BUNDLE], None),
             ("env", dict(base, controls=ctl), [], dict(os.environ, STEER_BUNDLE=BUNDLE)),
             ("plain", base, [], None), ("plain_nolang", {k: v for k, v in base.items() if k != "language"}, [], None)]
    if mode_ok: modes = [m for m in modes if m[0] == mode_ok] + [m for m in modes if m[0] != mode_ok]
    for name, req, extra, env in modes:
        if os.path.exists("/tmp/zout.wav"): os.remove("/tmp/zout.wav")
        r, dt = run(req, extra, env)
        tail = (r.stdout + r.stderr)[-500:]
        print(ln["key"], name, "rc", r.returncode, f"{dt:.1f}s", tail[-250:].replace("\n", " | "), flush=True)
        if r.returncode == 0 and os.path.exists("/tmp/zout.wav"):
            os.replace("/tmp/zout.wav", f"{OUT}/{ln['key']}.wav"); mode_ok = name
            times[f"bake2_zonos/{ln['key']}"] = round(dt, 1)
            log["lines"].append({"key": ln["key"], "voice": vname, "mode": name, "wall_s_incl_model_load": round(dt, 1)}); break
    json.dump(log, open(f"{OUT}/zonos_log.json", "w"), indent=1)
json.dump(times, open("/tmp/vb/times_zonos.json", "w")); print(json.dumps(log, indent=1))

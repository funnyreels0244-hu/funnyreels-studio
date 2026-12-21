"""Blind Gemini listening panel for the Dec 21 voice-fix test (free tier, no humans).
Part 1 (per line): every route's take of the SAME line in one request, random labels + random order, asked twice per
model (different labels/order): "which sounds most like a real voice actor, and why" + 1-10 ratings per take.
Part 2 (per route): a reel of the route's 6 lines (fixed order, 0.4 s room tone between) judged alone by each model.
Calibration: a human-voice-cast cartoon short (public YouTube URL, not downloaded) judged with the same reel prompt.
The routes' real names are never sent; mapping saved in key.json. env: GEMINI_API_KEY, ROUTES (space list), MODELS (opt)
in: /tmp/vw/final/<route>/<id>.wav  out: /tmp/vw/panel/{raw.jsonl,summary.json,summary.md,key.json}"""
import base64, json, os, random, statistics as st, subprocess, sys
sys.path.insert(0, "tools/voiceab")
import listen as Lm
L = json.load(open("tools/voicewed/lines6.json"))["lines"]
ROUTES = [r for r in os.environ.get("ROUTES", "cur cbx qvc idx").split() if all(os.path.exists(f"/tmp/vw/final/{r}/{l['id']}.wav") for l in L)]
OUT = "/tmp/vw/panel"; os.makedirs(OUT, exist_ok=True)
rng = random.Random(int(os.environ.get("SEED", "1221")))
HUMAN = "https://www.youtube.com/watch?v=5jMz8ue5MZQ"
print("routes judged:", ROUTES)
for r in ROUTES:
    files = []
    for l in L:
        files += [f"/tmp/vw/final/{r}/{l['id']}.wav", "/tmp/vw/gap.wav"]
    if not os.path.exists("/tmp/vw/gap.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anoisesrc=c=pink:a=0.002:r=24000", "-t", "0.4", "-ac", "1", "/tmp/vw/gap.wav"], check=True)
    lst = f"/tmp/vw/{r}_list.txt"; open(lst, "w").write("".join(f"file '{f}'\n" for f in files[:-1]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "24000", "-ac", "1", f"/tmp/vw/reel_{r}.wav"], check=True)
av = Lm.pick_models()
if os.environ.get("MODELS"):
    models = [Lm.Model([m], m) for m in os.environ["MODELS"].split(",")]
else:
    fl = av.get("flash", []); models = []
    for i, m in enumerate(fl[:2]):
        models.append(Lm.Model([m] + fl[2:], "flash%d" % i))
    if av.get("lite"):
        models.append(Lm.Model(av["lite"], "lite"))
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
P1 = """You are a voice director casting an animated comedy short (talking country-ball cartoon characters). You will hear {n}
recordings of the SAME line, labelled {labels}. Character: {who}. Intended delivery: {mood}. Line: "{line}"
QUESTION: which recording sounds MOST like a real human voice actor performing the line (not text-to-speech), and why?
Then rate EVERY recording 1-10 with one decimal: voice_actor (10 = cannot tell it from a professional human voice actor,
1 = obvious AI text-to-speech cadence), acting_fits_line, glitch_free (10 = no glitches, slurs, buzz or odd pauses), overall.
Be harsh and use the full range; differences matter. Return ONLY JSON:
{{"best": "<label>", "why": "...", "ratings": [{{"label": "<label>", "voice_actor": n, "acting_fits_line": n, "glitch_free": n, "overall": n, "note": "..."}}]}}"""
P2 = """You are a voice director for animated comedy. Listen to the WHOLE clip. {what} Judge only the VOICES and acting.
10 = as good as the best human-voiced cartoon shorts. Be honest and harsh. Return ONLY JSON:
{{"sounds_human_not_ai": n, "real_acting": n, "energy_fits": n, "glitch_free": n, "overall_voices": n,
 "most_robotic": "quote + why", "most_human": "quote + why", "one_fix": "..."}} (all scores 1-10, one decimal)"""
raw = open(f"{OUT}/raw.jsonl", "w"); res = {"line": [], "reel": []}
for M in models:
    for l in L:
        for rep_i in range(2):
            labs = rng.sample("BCFGHKMNPRSTVWXZ", len(ROUTES)); order = ROUTES[:]; rng.shuffle(order)
            lab = dict(zip(order, labs))
            parts = [{"text": P1.format(n=len(order), labels=", ".join(lab[r] for r in order), who=l["who"].upper(), mood=l["mood"],
                                        line=l["tts"].split("] ")[-1])}]
            for r in order:
                parts += [{"text": f"Recording {lab[r]}:"}, {"inline_data": {"mime_type": "audio/wav", "data": b64(f'/tmp/vw/final/{r}/{l["id"]}.wav')}}]
            try:
                j = M.call(parts, gap=6.0)
            except Exception as e:
                j = {"error": repr(e)[:200]}
            inv = {v: k for k, v in lab.items()}
            rec = {"part": "line", "model": M.name, "line": l["id"], "rep": rep_i, "labels": lab, "resp": j}
            if isinstance(j, dict) and "ratings" in j:
                rec["best_route"] = inv.get(str(j.get("best", "")).strip().strip("<>").upper()[:1])
                rec["scores"] = {inv[x["label"].strip().upper()[:1]]: x for x in j["ratings"] if x.get("label", "").strip().upper()[:1] in inv}
                res["line"].append(rec)
            raw.write(json.dumps(rec) + "\n"); raw.flush(); print("line", M.name, l["id"], rep_i, rec.get("best_route"), flush=True)
    items = [(r, f"/tmp/vw/reel_{r}.wav") for r in ROUTES] + [("human_ref", HUMAN)]; rng.shuffle(items)
    for r, p in items:
        if r == "human_ref":
            parts = [{"text": P2.format(what="It is a cartoon short.")}, {"file_data": {"file_uri": p}}]
        else:
            parts = [{"text": P2.format(what="It is 6 separate lines from different cartoon characters, with short gaps.")}, {"inline_data": {"mime_type": "audio/wav", "data": b64(p)}}]
        try:
            j = M.call(parts, gap=6.0)
        except Exception as e:
            j = {"error": repr(e)[:200]}
        rec = {"part": "reel", "model": M.name, "route": r, "resp": j}; raw.write(json.dumps(rec) + "\n"); raw.flush()
        if isinstance(j, dict) and "overall_voices" in j:
            res["reel"].append(rec)
        print("reel", M.name, r, {k: j.get(k) for k in ("sounds_human_not_ai", "overall_voices")} if isinstance(j, dict) else j, flush=True)
S = {"routes": ROUTES, "models": [m.name for m in models], "per_route": {}}
mean = lambda xs: round(st.mean(xs), 2) if xs else None
for r in ROUTES + ["human_ref"]:
    ls = [x["scores"][r] for x in res["line"] if r in x.get("scores", {})]
    num = lambda k: [float(s[k]) for s in ls if isinstance(s.get(k), (int, float))]
    rl = [x["resp"] for x in res["reel"] if x["route"] == r]
    S["per_route"][r] = {"line_voice_actor": mean(num("voice_actor")), "line_acting": mean(num("acting_fits_line")), "line_glitch_free": mean(num("glitch_free")),
                         "line_overall": mean(num("overall")), "line_n": len(ls), "best_votes": sum(1 for x in res["line"] if x.get("best_route") == r),
                         "reel_human": mean([float(x["sounds_human_not_ai"]) for x in rl if isinstance(x.get("sounds_human_not_ai"), (int, float))]),
                         "reel_overall": mean([float(x["overall_voices"]) for x in rl if isinstance(x.get("overall_voices"), (int, float))]), "reel_n": len(rl)}
S["line_calls"] = len(res["line"])
S["best_votes_by_line"] = {l["id"]: {r: sum(1 for x in res["line"] if x["line"] == l["id"] and x.get("best_route") == r) for r in ROUTES} for l in L}
json.dump(S, open(f"{OUT}/summary.json", "w"), indent=1)
md = ["| route | line voice_actor | line overall | best votes | reel sounds human | reel overall |", "|---|---|---|---|---|---|"]
for r, v in S["per_route"].items():
    md.append(f"| {r} | {v['line_voice_actor']} | {v['line_overall']} | {v['best_votes']}/{S['line_calls']} | {v['reel_human']} | {v['reel_overall']} |")
open(f"{OUT}/summary.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))

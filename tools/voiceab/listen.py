"""AI listening panel for the voice A/B (no humans): several free Gemini models x 3 personas actually LISTEN to each clip.
Blind: our clips are named tree_N / reel_N; reference shorts from other channels go in by public YouTube URL (Gemini's
video-URL input; nothing is downloaded or re-uploaded). Order of items is shuffled per model.
Part 1 - every item, structured experiment questions (scores + swipe second + what kept/lost attention + punchlines + SFX).
Part 2 - head-to-heads, each asked twice with A/B swapped (a win counts only if it holds in both orders):
         our best tree video vs an AI-voiced countryball short from another channel; our best vs Monday's pipeline.
env: GEMINI_API_KEY (repo secret), MEDIA=media/voicelab/ab10, MODELS (optional comma list), PERSONAS (optional), REFS (optional JSON)
out: listen/raw.jsonl, listen/summary.json, listen/summary.md"""
import json, os, random, re, statistics as st, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

KEY = os.environ["GEMINI_API_KEY"]
API = "https://generativelanguage.googleapis.com"
MEDIA = os.environ.get("MEDIA", "media/voicelab/ab10")
OUT = "listen"; os.makedirs(OUT, exist_ok=True)
REFS = json.loads(os.environ.get("REFS") or json.dumps([
    {"id": "ref_ai_1", "url": "https://www.youtube.com/watch?v=1X_7Sx7-cj4", "label": "other channel, countryballs, description credits ElevenLabs AI voice"},
    {"id": "ref_ai_2", "url": "https://www.youtube.com/watch?v=F5mCJ0z4he4", "label": "other channel, countryballs, description credits ElevenLabs AI voice"},
    {"id": "ref_human_1", "url": "https://www.youtube.com/watch?v=5jMz8ue5MZQ", "label": "other channel, animated comedy with a human voice cast (Chikn Nuggit)"}]))
OPPONENT = os.environ.get("OPPONENT", "ref_ai_1")
PERSONAS = {
    "scroller": "You are a 17-year-old who scrolls TikTok and YouTube Shorts for hours every day. You swipe away fast, you love funny cartoons, and you instantly notice and hate voices that sound like a fake AI narrator.",
    "animator": "You are a professional animator and editor of viral cartoon shorts. You judge comic timing, pacing, sound design, and whether the audio sells each joke.",
    "director": "You are a voice director who casts and directs voice actors for animated comedy. You can hear the difference between a human acting performance and text-to-speech within one line.",
}
PERSONAS = {k: v for k, v in PERSONAS.items() if k in os.environ.get("PERSONAS", ",".join(PERSONAS)).split(",")}
QUESTIONS = """Watch/listen to the WHOLE clip with sound. Judge the AUDIO: voices, acting, timing, music and sound effects
(if there is a picture, use it only to know who is talking). Be honest and harsh: 10 = as good as the best human-voiced cartoon shorts.
Return ONLY JSON:
{"scores": {"real_people_acting": n, "characters_distinct": n, "energy_fits_line": n, "punchlines_land": n,
            "music_sfx_never_cover_words": n, "glitch_free": n, "sounds_human_not_ai": n, "overall_audio": n},
 "predicted_average_viewer_rating": n,
 "swipe_second": n or null (the second you would swipe away; null = you would watch to the end),
 "swipe_reason": "...",
 "kept_watching": [{"time": "m:ss", "what": "..."}],
 "did_not_work": [{"time": "m:ss", "what": "..."}],
 "most_human_line": {"time": "m:ss", "quote": "...", "why": "..."},
 "most_robotic_line": {"time": "m:ss", "quote": "...", "why": "..."},
 "punchlines": [{"time": "m:ss", "quote": "...", "landed": true, "why": "..."}],
 "music_sfx": [{"time": "m:ss", "sound": "...", "effect": "helps|hurts", "why": "..."}],
 "glitches": [{"time": "m:ss", "type": "robotic|chipmunk|slur|clipped|wrong word|breath|other", "what": "..."}],
 "accents": "are the accents light and friendly, or mocking? one short note per character",
 "would_rewatch_or_share": "yes/no + why",
 "top3_audio_fixes": [{"rank": 1, "time": "m:ss", "fix": "..."}]}
All scores are 1-10 with one decimal. glitch_free 10 = no glitches. sounds_human_not_ai 1 = obviously AI text-to-speech, 10 = cannot tell it from human actors."""
PAIR_EXP = {
    "natural": ("animator", "Which clip's voices sound more natural, like real characters talking to each other?"),
    "keep_watching": ("scroller", "Because of how it SOUNDS (voices, timing, music, effects), which clip would keep you watching longer?"),
    "human": ("director", "In which clip do the voices sound more like human voice actors and less like AI text-to-speech?"),
}
PAIR_Q = """You get two short clips: Clip A (first) and Clip B (second). Judge only the audio. QUESTION: {q}
Return ONLY JSON: {{"winner": "A" | "B" | "tie", "confidence": 1-5, "why": "...", "A_swipe_second": n or null, "B_swipe_second": n or null,
"A_best_moment": "m:ss ...", "B_best_moment": "m:ss ...", "A_worst_moment": "m:ss ...", "B_worst_moment": "m:ss ..."}}"""
lock = threading.Lock()


def req(url, data=None, headers=None, method=None, timeout=600):
    r = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(r, timeout=timeout) as f:
        return f.read(), f.headers


def upload(path, mime):
    size = os.path.getsize(path)
    _, h = req(f"{API}/upload/v1beta/files?key={KEY}", data=json.dumps({"file": {"display_name": os.path.basename(path)}}).encode(),
               headers={"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start", "X-Goog-Upload-Header-Content-Length": str(size),
                        "X-Goog-Upload-Header-Content-Type": mime, "Content-Type": "application/json"}, method="POST")
    body, _ = req(h["X-Goog-Upload-URL"], data=open(path, "rb").read(), headers={"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, method="POST")
    f = json.loads(body)["file"]
    for _ in range(60):
        if f.get("state") == "ACTIVE":
            return f
        time.sleep(4); f = json.loads(req(f"{API}/v1beta/{f['name']}?key={KEY}")[0])
    raise RuntimeError("file never became ACTIVE")


def pick_models():
    if os.environ.get("MODELS"):
        return [m.strip() for m in os.environ["MODELS"].split(",") if m.strip()]
    body, _ = req(f"{API}/v1beta/models?key={KEY}&pageSize=200")
    ms = [m for m in json.loads(body).get("models", []) if "generateContent" in m.get("supportedGenerationMethods", [])]
    names = [m["name"].split("/", 1)[1] for m in ms]
    bad = re.compile(r"tts|image|embed|live|audio|robotics|computer|learnlm|gemma|nano|veo|imagen|aqa|exp-|thinking")
    names = [n for n in names if n.startswith("gemini-") and not bad.search(n)]
    ver = lambda n: tuple(float(x) for x in re.findall(r"gemini-(\d+(?:\.\d+)?)", n)[:1] or [0])
    fam = lambda n: "lite" if "flash-lite" in n else "flash" if "flash" in n else "pro" if "pro" in n else "other"
    out = {}
    for n in sorted(names, key=lambda n: (ver(n), "latest" in n, "preview" not in n), reverse=True):
        out.setdefault(fam(n), []).append(n)
    print("available:", json.dumps(out))
    return out


def parse(txt):
    txt = txt.strip()
    m = re.search(r"\{.*\}", txt, re.S)
    return json.loads(m.group(0) if m else txt)


class Model:
    def __init__(self, cands, fam):
        self.cands, self.fam, self.name, self.dead, self.last = list(cands), fam, (cands[0] if cands else None), False, 0.0

    def call(self, parts, gap=7.0):
        while self.name:
            wait = self.last + gap - time.time()
            if wait > 0:
                time.sleep(wait)
            self.last = time.time()
            payload = {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"response_mime_type": "application/json", "temperature": 0.4}}
            for attempt in range(6):
                try:
                    body, _ = req(f"{API}/v1beta/models/{self.name}:generateContent?key={KEY}", data=json.dumps(payload).encode(),
                                  headers={"Content-Type": "application/json"}, method="POST")
                    c = json.loads(body)["candidates"][0]["content"]["parts"]
                    return parse("".join(p.get("text", "") for p in c if not p.get("thought")))
                except urllib.error.HTTPError as e:
                    msg = e.read().decode()[:400]
                    if e.code == 429 and ("PerDay" in msg or "per day" in msg.lower() or "limit: 0" in msg or attempt >= 2):
                        print(f"[{self.name}] quota exhausted -> next model in family {self.fam}: {msg[:160]}"); break
                    if e.code == 429:
                        time.sleep(30 * (attempt + 1)); continue
                    if e.code in (400, 403, 404) and ("not found" in msg.lower() or "not supported" in msg.lower() or "free" in msg.lower() or e.code == 404):
                        print(f"[{self.name}] unusable ({e.code}) {msg[:160]}"); break
                    if e.code >= 500:  # Google overloaded: wait longer each time, then use the next free model (Dec 23)
                        print(f"[{self.name}] HTTP {e.code} try {attempt + 1}/6: {msg[:120]}", flush=True); time.sleep(min(120, 15 * 2 ** attempt)); continue
                    return {"error": f"HTTP {e.code}: {msg}"}
                except Exception as ex:
                    if attempt >= 2:
                        return {"error": repr(ex)[:300]}
                    time.sleep(10)
            else:
                print(f"[{self.name}] still overloaded -> next free model", flush=True)
            self.cands.pop(0); self.name = self.cands[0] if self.cands else None
        self.dead = True
        return {"error": "no usable model left in family " + self.fam}


def media_part(item):
    if item.get("url"):
        return {"file_data": {"file_uri": item["url"]}}
    return {"file_data": {"mime_type": item["mime"], "file_uri": item["uri"]}}


def main():
    av = pick_models()
    if isinstance(av, list):
        models = [Model([m], m) for m in av]
    else:
        models = [Model(av[f], f) for f in ("flash", "lite", "pro") if av.get(f)][:3]
    items = []
    for d, mime in (("vid", "video/mp4"), ("reels", "audio/mpeg")):
        p = f"{MEDIA}/{d}"
        for fn in sorted(os.listdir(p)) if os.path.isdir(p) else []:
            f = upload(f"{p}/{fn}", mime); items.append({"id": fn.rsplit(".", 1)[0], "uri": f["uri"], "fname": f["name"], "mime": mime, "kind": "ours"})
            print("uploaded", fn)
    items += [dict(r, kind="ref") for r in REFS]
    raw = open(f"{OUT}/raw.jsonl", "a")

    def rec(x):
        with lock:
            raw.write(json.dumps(x) + "\n"); raw.flush()

    def run_model(m):
        res = []
        jobs = [(it, p) for it in items for p in PERSONAS if it["id"].startswith(("tree_", "ref_")) or p == "director"]
        if os.environ.get("REF_PAIRS_ONLY"):
            jobs = [(it, p) for it, p in jobs if it["kind"] != "ref"]
        random.Random(hash(m.fam)).shuffle(jobs)
        for it, p in jobs:
            if m.dead:
                break
            r = m.call([media_part(it), {"text": PERSONAS[p] + "\n\n" + QUESTIONS}])
            x = {"part": 1, "model": m.name, "family": m.fam, "persona": p, "item": it["id"], "result": r}
            rec(x); res.append(x); print(m.name, p, it["id"], json.dumps(r.get("scores", r))[:200], flush=True)
        return res

    with ThreadPoolExecutor(len(models)) as ex:
        part1 = [x for r in ex.map(run_model, models) for x in r]
    # ---- averages
    def mean(v):
        v = [float(a) for a in v if isinstance(a, (int, float))]
        return round(st.mean(v), 2) if v else None
    summ = {}
    for it in items:
        R = [x for x in part1 if x["item"] == it["id"] and "scores" in x["result"]]
        if not R:
            continue
        keys = list(R[0]["result"]["scores"])
        s = {k: mean([x["result"]["scores"].get(k) for x in R]) for k in keys}
        s["predicted_average_viewer_rating"] = mean([x["result"].get("predicted_average_viewer_rating") for x in R])
        sw = [x["result"].get("swipe_second") for x in R]
        s["watched_to_end_share"] = round(sum(1 for a in sw if a is None) / len(sw), 2)
        s["median_swipe_second"] = st.median([float(a) for a in sw if isinstance(a, (int, float))]) if any(isinstance(a, (int, float)) for a in sw) else None
        per_model = {}
        for x in R:
            per_model.setdefault(x["model"], []).append(x["result"]["scores"].get("overall_audio"))
        pm = {k: mean(v) for k, v in per_model.items()}
        vals = [v for v in pm.values() if v is not None]
        s["overall_by_model"] = pm
        s["model_spread"] = round(max(vals) - min(vals), 2) if len(vals) > 1 else 0
        s["disagree"] = s["model_spread"] > 2
        s["n"] = len(R)
        summ[it["id"]] = s
    key = json.load(open(f"{MEDIA}/key.json")) if os.path.exists(f"{MEDIA}/key.json") else {}
    gates = json.load(open(f"{MEDIA}/ab10_report.json"))["agg"] if os.path.exists(f"{MEDIA}/ab10_report.json") else {}
    BASE = os.environ.get("BASELINE_VAR", "M_monday")
    tree_ours = [i for i in summ if i.startswith("tree_") and key.get("tree", {}).get(i) != BASE]
    passing = [i for i in tree_ours if gates.get(key.get("tree", {}).get(i), {}).get("gates_passed", 0) >= max(1, gates.get(key.get("tree", {}).get(i), {}).get("gates_total", 1) - 1)]
    pool = passing or tree_ours
    best = max(pool, key=lambda i: (summ[i].get("overall_audio") or 0)) if pool else None
    monday = next((b for b, v in key.get("tree", {}).items() if v == BASE), None)
    # ---- part 2: blind head-to-heads, both orders
    byid = {it["id"]: it for it in items}
    pairs = []
    if best and OPPONENT in byid:
        pairs += [("vs_other_channel", best, OPPONENT, e) for e in PAIR_EXP]
    if best and monday in byid:
        tagb = "vs_monday" if BASE == "M_monday" else "vs_" + BASE
        pairs += [(tagb, best, monday, "natural"), (tagb, best, monday, "keep_watching"), (tagb, best, monday, "human")]

    def run_pairs(m):
        out = []
        for tag, ours, other, e in pairs:
            persona, q = PAIR_EXP[e]
            for order in ("ours_first", "other_first"):
                if m.dead:
                    return out
                a, b = (ours, other) if order == "ours_first" else (other, ours)
                r = m.call([{"text": "Clip A:"}, media_part(byid[a]), {"text": "Clip B:"}, media_part(byid[b]), {"text": PERSONAS[persona] + "\n\n" + PAIR_Q.format(q=q)}])
                w = r.get("winner")
                ours_won = None if w not in ("A", "B") else ((w == "A") == (order == "ours_first"))
                x = {"part": 2, "model": m.name, "family": m.fam, "pair": tag, "exp": e, "order": order, "ours": ours, "other": other, "result": r, "ours_won": ours_won}
                rec(x); out.append(x); print(m.name, tag, e, order, w, "ours_won=", ours_won, flush=True)
        return out

    with ThreadPoolExecutor(len(models)) as ex:
        part2 = [x for r in ex.map(run_pairs, models) for x in r]
    h2h = {}
    for tag in sorted({x["pair"] for x in part2}):
        for e in PAIR_EXP:
            X = [x for x in part2 if x["pair"] == tag and x["exp"] == e]
            if not X:
                continue
            by_model = {}
            for x in X:
                by_model.setdefault(x["model"], {})[x["order"]] = x["ours_won"]
            consistent_wins = sum(1 for v in by_model.values() if v.get("ours_first") is True and v.get("other_first") is True)
            consistent_losses = sum(1 for v in by_model.values() if v.get("ours_first") is False and v.get("other_first") is False)
            h2h[f"{tag}/{e}"] = {"ours_votes": sum(1 for x in X if x["ours_won"] is True), "other_votes": sum(1 for x in X if x["ours_won"] is False),
                                 "ties_or_errors": sum(1 for x in X if x["ours_won"] is None), "models_consistent_win": consistent_wins,
                                 "models_consistent_loss": consistent_losses, "models": len(by_model)}
    out = {"models": [m.name for m in models], "personas": list(PERSONAS), "items": summ, "best_tree": best, "monday": monday,
           "opponent": OPPONENT, "head_to_head": h2h, "key": key, "refs": REFS}
    json.dump(out, open(f"{OUT}/summary.json", "w"), indent=1)
    cols = ["overall_audio", "sounds_human_not_ai", "real_people_acting", "characters_distinct", "energy_fits_line", "punchlines_land",
            "music_sfx_never_cover_words", "glitch_free", "predicted_average_viewer_rating", "watched_to_end_share", "median_swipe_second", "model_spread", "n"]
    md = ["# AI listening panel (Gemini, blind)", f"models: {', '.join(m.name or m.fam for m in models)}; personas: {', '.join(PERSONAS)}", "",
          "| item | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for i, s in sorted(summ.items(), key=lambda kv: -(kv[1].get("overall_audio") or 0)):
        md.append(f"| {i} | " + " | ".join(str(s.get(c)) for c in cols) + " |")
    md += ["", f"best tree (gates + panel): {best}; Monday baseline: {monday}; opponent: {OPPONENT}", "",
           "| head-to-head | ours votes | other votes | ties/errors | models winning in BOTH orders | models losing in both | models |", "|---|---|---|---|---|---|---|"]
    md += [f"| {k} | {v['ours_votes']} | {v['other_votes']} | {v['ties_or_errors']} | {v['models_consistent_win']} | {v['models_consistent_loss']} | {v['models']} |" for k, v in h2h.items()]
    md += ["", "Unblinded key (read after scoring): " + json.dumps(key)]
    open(f"{OUT}/summary.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
    for it in items:
        if it.get("fname"):
            try:
                req(f"{API}/v1beta/{it['fname']}?key={KEY}", method="DELETE")
            except Exception:
                pass


if __name__ == "__main__":
    main()

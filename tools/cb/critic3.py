"""Critic number 3 for Bad Idea, True Story (hired Dec 26 2026, after Asem fired number 2).
Why number 2 was fired: gave the crown 9.1, Asem: "it just doesn't look good". It was still told it judged the old courtroom
show, it watched one picture a second, it was asked for one friendly total, and nothing was ever compared with a good video.

What is different:
 1. MEASURED, no opinion: places, share of time in one place, colour, number of different flags (look_facts.py + eps/<slug>.json).
 2. LOOK, blind: full pictures of this video against the Eiffel Tower video Asem called perfect, asked twice with the order swapped.
 3. WATCH: 4 pictures a second, high detail, with sound. Every score starts at 5 and has to be earned with a second.
 4. The grade is the WEAKEST part, never an average. Below 8.5 anywhere, a "high" problem or a measured fault = FAIL.
A pass only means "Asem may look at it". It never means it can be posted. env: GEMINI_API_KEY SLUGS DIR MODEL"""
import base64, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look_facts import facts

KEY = os.environ["GEMINI_API_KEY"]; API = "https://generativelanguage.googleapis.com"; DIR = os.environ.get("DIR", "cc2")
MODELS = list(dict.fromkeys([os.environ.get("MODEL") or "gemini-3-flash-preview", "gemini-3-flash-preview", "gemini-3.5-flash", "gemini-3.6-flash"]))
BAR = 8.5; REF = "tower_yt"; REF2 = "lisaheist"
PARTS = ["first_3_seconds", "look", "places_and_variety", "who_is_who", "movement", "voices", "story", "ending"]

WATCH = """You are the strictest reviewer of animated vertical shorts. The show is "Bad Idea, True Story": a storyteller tells ONE true
story about one person with a crazy plan, and flag balls act it out. It is not a debate and not a courtroom show.
You are paid to stop weak videos. The last reviewer was fired for being nice: he gave 9.1 to a video the owner says "just doesn't look good".
Watch every second WITH sound. Imagine a stranger with his thumb on the screen.

SCORING. Every part STARTS AT 5.0 (ordinary, forgettable). Going up needs proof, going down needs none.
6 = fine. 7 = good. 8 = clearly better than most big channels. 9 = you would send it to a friend. 10 = never.
Do not praise 3D rendering, flags or clean captions: every video here has them. Judge what is different in THIS one.
Go lower when you see: the same room again and again; bare walls or an empty floor filling the picture; dull or muddy colour; people standing
in a row talking; two characters with the same flag you can mix up; a famous place named but never shown; a thing named in the voice that is not
in the picture; an action told but not seen; covered or cut off faces; a joke that needs explaining; two history facts in a row; voices alike.

Return ONLY JSON:
{"what_happens": "the story in two sentences, so I know you watched it",
 "scores": {"first_3_seconds": n, "look": n, "places_and_variety": n, "who_is_who": n, "movement": n, "voices": n, "story": n, "ending": n},
 "proof": {"<each part>": "the second and what you saw that earned or cost points"},
 "problems": [{"from": s, "to": s, "what_is_on_screen": "...", "problem": "...", "fix": "...", "hurts": "high/med/low"}],
 "swipe_second": s or null, "boring_stretch": {"from": s, "to": s, "why": "..."}, "best_moment": "second and why", "verdict": "one plain sentence"}
List AT LEAST 6 real problems, worst first, each at its exact second. If you can't find 6, you have not looked. Never invent one."""

LOOK = """Pictures from two animated shorts in the same style, in time order: first all of video A, then all of video B. You don't know who made them.
Look only at the PICTURES. Ignore the topic and the words. Be blunt.
Return ONLY JSON: {"winner_look": "A"|"B"|"tie", "winner_variety": "A"|"B"|"tie", "winner_who_is_who": "A"|"B"|"tie", "winner_overall": "A"|"B"|"tie",
"gap": 1-5 (1 = hardly any, 5 = huge), "A_look": n, "B_look": n (1-10, one decimal), "why": "...",
"A_worst_pictures": [{"picture": n, "why": "..."}], "B_worst_pictures": [{"picture": n, "why": "..."}]}"""


def req(url, data=None, headers=None, method=None):
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers or {}, method=method), timeout=600) as f:
        return f.read(), f.headers


def upload(path):
    size = os.path.getsize(path)
    _, h = req(f"{API}/upload/v1beta/files?key={KEY}", json.dumps({"file": {"display_name": "video.mp4"}}).encode(),
               {"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start", "X-Goog-Upload-Header-Content-Length": str(size),
                "X-Goog-Upload-Header-Content-Type": "video/mp4", "Content-Type": "application/json"}, "POST")
    f = json.loads(req(h["X-Goog-Upload-URL"], open(path, "rb").read(), {"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, "POST")[0])["file"]
    for _ in range(60):
        if f.get("state") == "ACTIVE":
            return f
        time.sleep(5); f = json.loads(req(f"{API}/v1beta/{f['name']}?key={KEY}")[0])
    raise RuntimeError("video never became ready")


def ask(parts):
    err = ""
    for m in MODELS:
        for t in range(5):
            try:
                body = {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"response_mime_type": "application/json", "temperature": 0.4, "mediaResolution": "MEDIA_RESOLUTION_HIGH"}}
                r = json.loads(req(f"{API}/v1beta/models/{m}:generateContent?key={KEY}", json.dumps(body).encode(), {"Content-Type": "application/json"}, "POST")[0])
                txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"] if not p.get("thought"))
                j = json.loads(re.search(r"\{.*\}", txt, re.S).group(0)); j["model"] = m; time.sleep(8); return j
            except urllib.error.HTTPError as e:
                err = f"{m} HTTP {e.code} {e.read().decode()[:300]}"; print("  ", err[:220], flush=True)
                if e.code in (400, 403, 404) or (e.code == 429 and "PerDay" in err): break
                time.sleep(35 * (t + 1))
            except Exception as ex:
                err = f"{m} {ex!r}"[:300]; print("  ", err, flush=True); time.sleep(12)
    return {"error": err}


def stills(path, n=16):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)
    out = []
    with tempfile.TemporaryDirectory() as t:
        for i in range(n):
            f = f"{t}/{i}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{d * (i + .5) / n:.2f}", "-i", path, "-frames:v", "1", "-vf", "scale=540:-2,drawbox=y=ih*0.955:h=ih*0.045:color=black:t=fill", "-q:v", "4", f])
            out.append((base64.b64encode(open(f, "rb").read()).decode(), round(d * (i + .5) / n, 1)))
    return out


def compare(a, b):
    p = [{"text": LOOK}]
    for name, s in (("A", a), ("B", b)):
        for i, (x, _) in enumerate(s):
            p += [{"text": f"Video {name}, picture {i + 1}"}, {"inline_data": {"mime_type": "image/jpeg", "data": x}}]
    return ask(p)


def measured(path, slug):
    f = facts(path); bad = []
    try:
        ep = json.load(open(f"eps/{slug}.json")); fl = [c.get("flag") for k, c in ep["cast"].items() if k != "n"]
        f["flags"] = len(set(fl)); f["most_same_flag"] = max(fl.count(x) for x in set(fl)); f["cast"] = len(fl)
    except Exception:
        pass
    # lines drawn between the videos Asem said yes to (Eiffel, Mona Lisa, Swiss) and the ones he turned down (crown, sandwich, dog)
    if f["main_place_share"] > .45: bad.append(f"{round(f['main_place_share'] * 100)}% of the video is in one place (Eiffel 24%)")
    if f["colour"] < .45: bad.append(f"dull colour: {f['colour']} (Eiffel 0.57)")
    if f.get("flags") == 1: bad.append("everybody has the same flag")
    elif f.get("cast", 0) >= 4 and f.get("most_same_flag", 0) / f["cast"] > .6: bad.append(f"{f['most_same_flag']} of {f['cast']} characters have the same flag")
    f["faults"] = bad
    return f


def review(slug):
    path = f"media/{DIR}/cc_{slug}.mp4"; ref = REF2 if slug.startswith("tower") else REF
    m = measured(path, slug); mine, other = stills(path), stills(f"media/cc2/cc_{ref}.mp4")
    c1, c2 = compare(mine, other), compare(other, mine)
    v = upload(path)
    w = ask([{"file_data": {"mime_type": "video/mp4", "file_uri": v["uri"]}, "video_metadata": {"fps": 4}}, {"text": WATCH}])
    try: req(f"{API}/v1beta/{v['name']}?key={KEY}", method="DELETE")
    except Exception: pass
    sc = {k: float(x) for k, x in (w.get("scores") or {}).items() if k in PARTS}
    tested = len(sc) == len(PARTS) and "A_look" in c1 and "B_look" in c2
    lost = c1.get("winner_overall") == "B" and c2.get("winner_overall") == "A"
    if tested:
        sc["look"] = min(sc["look"], round((float(c1["A_look"]) + float(c2["B_look"])) / 2, 1))
        if m["faults"]: sc["look"] = min(sc["look"], 7.0)
    why = ([] if tested else ["not fully tested"]) + m["faults"] + ([f"looks worse than {ref}, both ways round (gap {c1.get('gap')}, {c2.get('gap')})"] if lost else []) \
        + [f"{k} {x}" for k, x in sc.items() if x < BAR] + [f"{p.get('from')}s: {p.get('problem')}" for p in w.get("problems", []) if p.get("hurts") == "high"]
    worst = [mine[int(x["picture"]) - 1][1] for x in (c1.get("A_worst_pictures") or []) if str(x.get("picture", "")).isdigit() and 0 < int(x["picture"]) <= len(mine)]
    return {"critic": 3, "slug": slug, "grade": min(sc.values()) if tested else None, "average_for_ranking_only": round(sum(sc.values()) / len(sc), 2) if sc else None,
            "passed": tested and not why, "why_not": why, "scores": sc, "measured": m, "against": ref, "lost_look_both_ways": lost, "worst_picture_seconds": worst,
            "compare_1": c1, "compare_2": c2, "watch": w, "models": [c1.get("model"), c2.get("model"), w.get("model")]}


if __name__ == "__main__":
    os.makedirs("review", exist_ok=True)
    for s in os.environ.get("SLUGS", "").split():
        if not os.path.exists(f"media/{DIR}/cc_{s}.mp4"): print("missing", s); continue
        r = review(s); json.dump(r, open(f"review/{s}.json", "w"), indent=1, ensure_ascii=False)
        print(s, "PASS" if r["passed"] else "FAIL", r["grade"], "avg", r["average_for_ranking_only"], json.dumps(r["scores"]), r["models"], flush=True)
        for x in r["why_not"][:12]: print("   -", x, flush=True)

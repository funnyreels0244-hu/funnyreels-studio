"""Honest outside video critic for Funnyreels (Gemini free tier, watches the real video with sound).

env: GEMINI_API_KEY (repo secret, free AI Studio key, no billing), SLUGS="a b", MODEL (default gemini-3.5-flash)
reads cc/cc_<slug>.mp4 from the media branch checkout at ./media, writes review/<slug>.json
A video passes only if every score is >= 9.5 (Asem's bar). The job never posts anything.
"""
import json, os, sys, time, urllib.request

KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ.get("MODEL", "gemini-3.5-flash")
API = "https://generativelanguage.googleapis.com"
RUBRIC = """You are a harsh, honest critic of viral vertical short videos (TikTok, Reels, YouTube Shorts).
This is a "countryballs" comedy series called Country Court: flag-balls argue over who invented something, Judge Earth rules.
Watch the WHOLE video with sound. Do not be nice. 9.5+ means as good as the best channels in this niche.
Return ONLY JSON with this shape:
{"scores": {"first_2_seconds_hook": n, "art_and_visual_quality": n, "faces_and_emotion": n,
            "readability_on_phone": n, "motion_and_camera": n, "voices_natural_and_energetic": n,
            "comedy_and_story": n, "ending_and_loop": n, "overall": n},
 "would_you_keep_watching_after_2s": "yes/no + why",
 "fix": [{"rank": 1, "time": "0:03", "problem": "...", "fix": "...", "hurts_views": "high/med/low"}],
 "keep": ["what works, keep it"],
 "one_sentence_verdict": "..."}
Scores are 1-10 with one decimal. Name exact timestamps. Check: blank or half-empty boxes, text cut off,
characters cut off by the frame edge, faces hard to read, busy background, robotic or mumbled voice,
silence or audio out of sync with text, things hidden under the app UI (bottom 20%, right 15%), boring repeated shots."""

VOICE = """You are a casting director and sound editor for viral animated comedy Shorts. Flag-balls (countries) talk. Watch the WHOLE video with sound.
Judge ONLY the voices and the sounds, not the picture and not the story. Be harsh and exact. The voices are computer made: say where that shows.
10 = could be a real funny voice actor. 7 = fine but forgettable. 5 = robotic, flat, mumbled or annoying.
Return ONLY JSON with this shape:
{"voices": [{"country": "France", "score": n, "easy_to_understand": n, "sounds_like_a_real_person": n, "funny_and_alive": n, "accent": "what accent you hear, or none", "problem": "the one worst thing, or none", "fix": "..."}],
 "lines": [{"time": "0:03", "country": "...", "heard": "the exact words you hear", "score": n, "problem": "robotic / flat / rushed / mumbled / too loud / too quiet / wrong feeling / none"}],
 "worst_three_lines": ["time + words + why"],
 "best_three_lines": ["time + words + why"],
 "sounds": [{"time": "0:07", "sounds_like": "what you think the sound effect is", "fits_the_joke": "yes/no", "too_loud_or_quiet": "ok/too loud/too quiet"}],
 "music": "one sentence: does it help, is it too loud, is it annoying",
 "two_voices_that_sound_too_alike": "names or none",
 "biggest_voice_improvement": "one sentence"}
List EVERY spoken line in order."""


def req(url, data=None, headers=None, method=None):
    r = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(r, timeout=600) as f:
        return f.read(), f.headers


def upload(path):
    size = os.path.getsize(path)
    _, h = req(f"{API}/upload/v1beta/files?key={KEY}", data=json.dumps({"file": {"display_name": os.path.basename(path)}}).encode(),
               headers={"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
                        "X-Goog-Upload-Header-Content-Length": str(size), "X-Goog-Upload-Header-Content-Type": "video/mp4",
                        "Content-Type": "application/json"}, method="POST")
    up = h["X-Goog-Upload-URL"]
    body, _ = req(up, data=open(path, "rb").read(), headers={"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, method="POST")
    f = json.loads(body)["file"]
    for _ in range(60):
        if f.get("state") == "ACTIVE":
            return f
        time.sleep(5)
        f = json.loads(req(f"{API}/v1beta/{f['name']}?key={KEY}")[0])
    raise RuntimeError("video never became ACTIVE")


def review(path):
    """Dec 20 night: retries + model fallback (gemini-3.5-flash first, then the other free flash / flash-lite models via
    tools/voiceab/listen.py), because a single 429 used to kill the whole review."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voiceab"))
    import listen as Lm
    f = upload(path)
    av = Lm.pick_models()
    fl = av if isinstance(av, list) else av.get("flash", []) + av.get("lite", [])
    cands = [MODEL] + [m for m in fl if m != MODEL]
    J = Lm.Model(cands, "review")
    r = J.call([{"file_data": {"mime_type": "video/mp4", "file_uri": f["uri"]}}, {"text": VOICE if os.environ.get("MODE") == "voices" else RUBRIC}], gap=3.0)
    try:
        req(f"{API}/v1beta/{f['name']}?key={KEY}", method="DELETE")
    except Exception:
        pass
    if isinstance(r, dict):
        r["model_used"] = J.name
    return r


def main():
    if os.environ.get("MODE") != "voices":
        sys.exit("critic 2 was fired Dec 26: use tools/cb/critic3.py")
    os.makedirs("review", exist_ok=True)
    bad = []
    for slug in os.environ.get("SLUGS", "").split():
        p = f"media/{os.environ.get('DIR', 'cc')}/cc_{slug}.mp4"
        if not os.path.exists(p):
            print("missing", p); bad.append(slug); continue
        r = review(p)
        if os.environ.get("MODE") == "voices":
            json.dump(r, open(f"review/voices_{slug}.json", "w"), indent=1, ensure_ascii=False); print(slug, "voices", json.dumps([(v.get("country"), v.get("score")) for v in r.get("voices", [])] if isinstance(r, dict) else r)); continue
        sc = r.get("scores", {}) if isinstance(r, dict) else {}
        r["passed"] = bool(sc) and min(sc.values()) >= 9.5
        r["model"] = r.get("model_used") or MODEL
        json.dump(r, open(f"review/{slug}.json", "w"), indent=1)
        print(slug, "PASS" if r["passed"] else "FAIL", json.dumps(sc))
        for x in r.get("fix", [])[:8]:
            print("  fix", x)
        if not r["passed"]:
            bad.append(slug)
    print("FAILED:", " ".join(bad) or "none")


if __name__ == "__main__":
    main()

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
    f = upload(path)
    payload = {"contents": [{"role": "user", "parts": [{"file_data": {"mime_type": "video/mp4", "file_uri": f["uri"]}}, {"text": RUBRIC}]}],
               "generationConfig": {"response_mime_type": "application/json", "temperature": 0.2}}
    body, _ = req(f"{API}/v1beta/models/{MODEL}:generateContent?key={KEY}", data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json"}, method="POST")
    txt = json.loads(body)["candidates"][0]["content"]["parts"][0]["text"]
    try:
        req(f"{API}/v1beta/{f['name']}?key={KEY}", method="DELETE")
    except Exception:
        pass
    return json.loads(txt)


def main():
    os.makedirs("review", exist_ok=True)
    bad = []
    for slug in os.environ.get("SLUGS", "").split():
        p = f"media/{os.environ.get('DIR', 'cc')}/cc_{slug}.mp4"
        if not os.path.exists(p):
            print("missing", p); bad.append(slug); continue
        r = review(p)
        sc = r.get("scores", {})
        r["passed"] = bool(sc) and min(sc.values()) >= 9.5
        r["model"] = MODEL
        json.dump(r, open(f"review/{slug}.json", "w"), indent=1)
        print(slug, "PASS" if r["passed"] else "FAIL", json.dumps(sc))
        for x in r.get("fix", [])[:8]:
            print("  fix", x)
        if not r["passed"]:
            bad.append(slug)
    print("FAILED:", " ".join(bad) or "none")


if __name__ == "__main__":
    main()

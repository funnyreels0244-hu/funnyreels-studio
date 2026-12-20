"""Ask several free Gemini models to rate videos: personal 1-10 and predicted human 1-10.
env: GEMINI_API_KEY, IDS="A=<drive id> B=<drive id>", MODELS="gemini-3.5-flash gemini-3.8-flash ..."
Writes rate2/<model>.json. Never posts anything."""
import json, os, time, urllib.request

KEY = os.environ["GEMINI_API_KEY"]
API = "https://generativelanguage.googleapis.com"
PROMPT = """Two vertical short videos (YouTube Shorts/TikTok/Reels) tell the same countryball comedy story with the same script and voices.
The first attached video is Video A, the second is Video B. Watch both fully with sound. Be honest, not polite.
Return ONLY JSON:
{"A": {"personal": n, "human": n, "why_personal": "...", "why_human": "...", "stop_scrolling_at_frame0": "yes/no", "swipe_second": n,
       "strengths": ["..."], "weaknesses": ["... with timestamp"]},
 "B": {same keys},
 "keep": "A or B", "keep_why": "..."}
personal = your own opinion 1-10 (one decimal). human = your prediction of how a typical 16-30 year old scrolling Shorts would rate it, 1-10."""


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
    body, _ = req(h["X-Goog-Upload-URL"], data=open(path, "rb").read(),
                  headers={"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, method="POST")
    f = json.loads(body)["file"]
    for _ in range(60):
        if f.get("state") == "ACTIVE":
            return f
        time.sleep(5)
        f = json.loads(req(f"{API}/v1beta/{f['name']}?key={KEY}")[0])
    raise RuntimeError("not ACTIVE")


def main():
    os.makedirs("rate2", exist_ok=True)
    vids = {}
    for pair in os.environ["IDS"].split():
        k, fid = pair.split("=", 1)
        p = f"/tmp/{k}.mp4"
        req_ = urllib.request.Request(f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t")
        open(p, "wb").write(urllib.request.urlopen(req_, timeout=300).read())
        print(k, os.path.getsize(p), "bytes")
        vids[k] = upload(p)
    for model in os.environ.get("MODELS", "gemini-3.5-flash").split():
        parts = [{"file_data": {"mime_type": "video/mp4", "file_uri": vids[k]["uri"]}} for k in sorted(vids)] + [{"text": PROMPT}]
        payload = {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"response_mime_type": "application/json", "temperature": 0.3}}
        try:
            body, _ = req(f"{API}/v1beta/models/{model}:generateContent?key={KEY}", data=json.dumps(payload).encode(),
                          headers={"Content-Type": "application/json"}, method="POST")
            out = json.loads(json.loads(body)["candidates"][0]["content"]["parts"][0]["text"])
        except Exception as e:
            out = {"error": str(e)[:300]}
        json.dump(out, open(f"rate2/{model}.json", "w"), indent=1)
        print(model, json.dumps({k: (out.get(k, {}) or {}).get("personal") for k in ("A", "B")}), json.dumps({k: (out.get(k, {}) or {}).get("human") for k in ("A", "B")}), out.get("keep"))


if __name__ == "__main__":
    main()

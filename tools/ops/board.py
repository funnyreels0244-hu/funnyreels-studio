"""Airport board: reads the REAL posting queue and writes it to branch `live` (board.json). Can also hold / release / move one post, only when a person asks.
env BUFFER_KEY, GH_TOKEN, ACTION (refresh|hold|release|move), ID, DUE, REQ"""
import base64, datetime as dt, json, os, re, subprocess, sys, time, urllib.error, urllib.request
REPO = os.environ["GITHUB_REPOSITORY"]; RAW = f"https://raw.githubusercontent.com/{REPO}"; ORG = "6afce2ec388d26ff2dea3fbe"
now = lambda: dt.datetime.now(dt.timezone.utc); iso = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
def http(url, data=None, headers=None, method=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, headers={"Content-Type": "application/json", "User-Agent": "funnyreels", **(headers or {})}, method=method)
    with urllib.request.urlopen(r, timeout=60) as f: return f.read().decode()
def buf(q, v=None):
    r = json.loads(http("https://api.buffer.com", {"query": q, "variables": v or {}}, {"Authorization": "Bearer " + os.environ["BUFFER_KEY"]}))
    if r.get("errors"): raise RuntimeError(r["errors"][0].get("message", "Buffer said no"))
    return r["data"]
F = """id status dueAt sentAt text channelId channelService externalLink error{message} assets{__typename ... on VideoAsset{source video{durationMs}}} metadata{__typename ... on InstagramPostMetadata{type shouldShareToFeed isAiGenerated firstComment}
 ... on YoutubePostMetadata{title privacy madeForKids isAiGenerated notifySubscribers type category{id}} ... on TiktokPostMetadata{title isAiGenerated}}"""
try: buf('query{__typename}')
except Exception as e: print("buffer:", e)
def posts():
    q = "query($i:PostsInput!){posts(first:100,input:$i){edges{node{" + F + "}}}}"
    try: d = buf(q, {"i": {"organizationId": ORG}})
    except RuntimeError as e:
        print("retry without category:", e); d = buf(q.replace(" category{id}", "").replace(" firstComment", ""), {"i": {"organizationId": ORG}})
    return [e["node"] for e in d["posts"]["edges"]]
def edit(p, draft, due=None):
    """send the whole post back unchanged, only as a draft / scheduled / with a new time"""
    m, s = p.get("metadata") or {}, p["channelService"]; a = next((x for x in p["assets"] if x.get("source")), None)
    if not a: raise RuntimeError("this post has no video attached")
    if s == "youtube": meta = {"youtube": {"title": m.get("title"), "privacy": m.get("privacy") or "public", "madeForKids": bool(m.get("madeForKids")), "isAiGenerated": bool(m.get("isAiGenerated")), "notifySubscribers": m.get("notifySubscribers", True) is not False, "categoryId": str((m.get("category") or {}).get("id") or "1"), "type": m.get("type") or "short"}}
    elif s == "instagram": meta = {"instagram": {"type": m.get("type") or "reel", "shouldShareToFeed": m.get("shouldShareToFeed", True) is not False, "isAiGenerated": m.get("isAiGenerated", True) is not False}}
    else: meta = {"tiktok": {"title": m.get("title") or p["text"][:60], "isAiGenerated": m.get("isAiGenerated", True) is not False}}
    inp = {"id": p["id"], "text": p["text"], "dueAt": due or p["dueAt"], "mode": "customScheduled", "schedulingType": "automatic", "assets": [{"video": {"url": a["source"], "metadata": {"thumbnailOffset": 1300}}}], "metadata": meta, "saveToDraft": draft}
    r = buf("mutation($i:EditPostInput!){editPost(input:$i){__typename ... on PostActionSuccess{post{id status dueAt}} ... on MutationError{message}}}", {"i": inp})["editPost"]
    if r["__typename"] != "PostActionSuccess": raise RuntimeError(r.get("message") or r["__typename"])
    return r["post"]
act, pid, due, req = (os.environ.get(k, "").strip() for k in ("ACTION", "ID", "DUE", "REQ")); act = act or "refresh"; done = None; P = posts()
approved = set(json.loads(http(f"{RAW}/main/tools/ops/flights.json")).get("not_approved", []))  # ids that may never be released from the board
if act != "refresh":
    done = {"req": req, "action": act, "id": pid, "at": iso(now()), "ok": False}
    try:
        p = next((x for x in P if x["id"] == pid), None)
        if not p: raise RuntimeError("I can't find that post any more")
        if p["status"] == "sent": raise RuntimeError("that one is already out")
        when = dt.datetime.fromisoformat((due or p["dueAt"]).replace("Z", "+00:00"))
        if act in ("release", "move") and when < now() + dt.timedelta(minutes=5): raise RuntimeError("that time has already passed, pick a later one")
        if act == "release" and pid in approved: raise RuntimeError("this one still needs your OK in the chat first")
        want = "draft" if act == "hold" or (act == "move" and p["status"] == "draft") else "scheduled"
        r = edit(p, want == "draft", iso(when)); time.sleep(3); P = posts(); q = next((x for x in P if x["id"] == pid), {})
        if q.get("status") != want: raise RuntimeError(f"Buffer still says {q.get('status')}")
        if abs((dt.datetime.fromisoformat(q["dueAt"].replace("Z", "+00:00")) - when).total_seconds()) > 90: raise RuntimeError("the time didn't change")
        done["ok"] = True; done["status"], done["due"] = q["status"], q["dueAt"]
    except Exception as e: done["error"] = str(e)[:200]
    print("ACTION", done)
cat = json.loads(http(f"{RAW}/main/tools/ops/flights.json")); VID = cat["videos"]; byfile = {f: s for s, v in VID.items() for f in v.get("files", [])}; ids = cat.get("ids", {}); rows = []
for p in P:
    src = next((a.get("source") or "" for a in p["assets"] if a.get("source")), ""); m = re.search(r"file-(\d+)", src); slug = ids.get(p["id"]) or byfile.get(m.group(1) if m else ""); t = p["sentAt"] or p["dueAt"]
    if not t or not (now() - dt.timedelta(days=3) < dt.datetime.fromisoformat(t.replace("Z", "+00:00")) < now() + dt.timedelta(days=30)): continue
    if p["id"] in cat.get("hide", []) or "/stories/" in (p["externalLink"] or ""): continue
    if any(n["id"] in (p["externalLink"] or "") for n in cat.get("youtube_native", [])): continue   # Buffer also lists videos we booked inside YouTube: show them once
    dur = next(((a.get("video") or {}).get("durationMs") for a in p["assets"] if a.get("video")), None)
    rows.append({"id": p["id"], "app": p["channelService"], "slug": slug, "name": (VID.get(slug) or {}).get("name") or (p.get("metadata") or {}).get("title") or p["text"].split("\n")[0][:60], "status": p["status"], "at": t, "sec": round(dur / 1000) if dur else None, "link": (p["externalLink"] or "").split("?")[0] or None, "error": (p.get("error") or {}).get("message"), "caption": p["text"], "by": "buffer"})
def live(v):
    try: http(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={v}"); return "sent"
    except urllib.error.HTTPError as e: return "gone" if e.code == 404 else "scheduled"
    except Exception: return "unknown"
for n in cat.get("youtube_native", []):
    st = live(n["id"]); late = dt.datetime.fromisoformat(n["at"].replace("Z", "+00:00")) < now() - dt.timedelta(minutes=12)
    rows.append({"id": n["id"], "app": "youtube", "slug": n["slug"], "name": VID[n["slug"]]["name"], "status": "late" if st == "scheduled" and late else st, "at": n["at"], "sec": n.get("sec"), "link": f"https://www.youtube.com/shorts/{n['id']}" if st == "sent" else None, "error": "it should be public by now" if st == "scheduled" and late else None, "caption": n.get("caption", ""), "by": "youtube"})
for r in rows:
    if not r["slug"]: continue
    try:
        x = json.loads(http(f"{RAW}/media/inspect/{r['slug']}.json?x={int(time.time())}")); r["checks"] = {"passed": x["passed"], "skills": x["skills"], "fix": [{k: f[k] for k in ("from", "to", "skill", "problem", "fix", "blocks")} for f in x["fix_list"]][:12]}
    except Exception: r["checks"] = None
rows.sort(key=lambda r: r["at"])
try: old = json.loads(http(f"{RAW}/live/board.json?x={int(time.time())}"))
except Exception: old = {}
hist = ([done] if done else []) + old.get("actions", [])[:14]
out = {"updated": iso(now()), "posts": rows, "actions": hist, "goals": cat.get("goals"), "buffer_free": {k: 10 - sum(1 for p in P if p["status"] == "scheduled" and p["channelService"] == k) for k in ("youtube", "instagram", "tiktok")}}
open("board.json", "w").write(json.dumps(out, ensure_ascii=False)); print(len(rows), "posts"); [print(r["at"], r["app"][:2], r["status"], r["slug"], r["name"], r["error"] or "") for r in rows]
api = f"https://api.github.com/repos/{REPO}/contents/board.json"; H = {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"}
for k in range(5):
    try:
        try:
            g = json.loads(http(api + "?ref=live", headers=H)); sha = g["sha"]; seen = json.loads(base64.b64decode(g["content"])) if g.get("content") else {}
            out["actions"] = ([done] if done else []) + [x for x in seen.get("actions", []) if not done or x.get("req") != done["req"]][:14]; open("board.json", "w").write(json.dumps(out, ensure_ascii=False))
        except urllib.error.HTTPError as e: sha = None
        body = {"message": f"board {act}", "branch": "live", "content": base64.b64encode(open("board.json", "rb").read()).decode()}; body.update({"sha": sha} if sha else {})
        http(api, body, H, "PUT"); print("PUSHED"); break
    except Exception as e: print("push retry", e); time.sleep(3 + 2 * k)
else: sys.exit(1)

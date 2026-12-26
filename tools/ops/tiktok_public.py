"""TikTok numbers without anybody signing in: reads OUR OWN public page (views, likes, shares, saves, comments, followers).
Metricool stopped at Dec 23 and TikTok Studio needs Asem's browser. Read only, no key, no login. Writes tiktok.json and adds to tiktok_history.jsonl."""
import datetime, json, os, re, sys, time, urllib.request

ME = os.environ.get("TT_USER", "funnyreels6686"); OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def get(u):
    for t in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
        except Exception as e:
            err = e; time.sleep(5 * (t + 1))
    raise err


def script(html, i):
    m = re.search(r'<script id="%s"[^>]*>(.*?)</script>' % i, html, re.S)
    return json.loads(m.group(1)) if m else {}


def find(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: yield o
            yield from find(v, key)
    elif isinstance(o, list):
        for v in o: yield from find(v, key)


prof = next(find(script(get(f"https://www.tiktok.com/@{ME}"), "__UNIVERSAL_DATA_FOR_REHYDRATION__"), "followerCount"), {})
ids = list(dict.fromkeys(str(v["id"]) for v in find(script(get(f"https://www.tiktok.com/embed/@{ME}"), "__FRONTITY_CONNECT_STATE__"), "playCount") if v.get("id")))
vids = []
for i in ids:
    s = next(find(script(get(f"https://www.tiktok.com/@{ME}/video/{i}"), "__UNIVERSAL_DATA_FOR_REHYDRATION__"), "itemStruct"), {}).get("itemStruct", {})
    st = s.get("statsV2") or s.get("stats") or {}
    if not st: continue
    n = lambda k: int(st.get(k) or 0)
    vids.append({"id": i, "posted": datetime.datetime.fromtimestamp(int(s["createTime"]), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "seconds": (s.get("video") or {}).get("duration"),
                 "views": n("playCount"), "likes": n("diggCount"), "shares": n("shareCount"), "saves": n("collectCount"), "comments": n("commentCount"), "text": (s.get("desc") or "")[:90]})
    time.sleep(1)
if not vids: sys.exit("::error::TikTok page gave no videos: the page changed or blocked us")
out = {"at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "followers": prof.get("followerCount"), "likes_total": prof.get("heartCount"), "videos": vids, "note": "our own public page, last 10 videos"}
os.makedirs(OUT, exist_ok=True); json.dump(out, open(f"{OUT}/tiktok.json", "w"), indent=1, ensure_ascii=False)
open(f"{OUT}/tiktok_history.jsonl", "a").write(json.dumps({"at": out["at"], "followers": out["followers"], "v": {v["id"]: [v["views"], v["likes"], v["shares"], v["saves"], v["comments"]] for v in vids}}) + "\n")
print(out["followers"], "followers;", [(v["posted"][5:10], v["views"], v["shares"]) for v in vids])

"""AI listening judge for FINISHED episodes (Dec 20 pass check): every free Gemini family x 3 personas (scroller, animator,
voice director) watches each final mp4 with sound and answers listen.py's structured questions. Calibration: the
human-voice-cast reference short (public YouTube URL, never downloaded) gets the same questions, so scores can be read
against it (it scored 7.5 overall on Dec 20). env: GEMINI_API_KEY, VIDS=<dir of mp4s>  out: listen2/raw.jsonl, summary.md"""
import json, os, statistics as stt, sys, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import listen as Lm
OUT = "listen2"; os.makedirs(OUT, exist_ok=True)
VIDS = os.environ.get("VIDS", "vids")
av = Lm.pick_models()
models = [Lm.Model([m], m) for m in av] if isinstance(av, list) else [Lm.Model(av[f], f) for f in ("flash", "lite", "pro") if av.get(f)][:3]
items = []
for fn in sorted(os.listdir(VIDS)):
    if fn.endswith(".mp4"):
        f = Lm.upload(f"{VIDS}/{fn}", "video/mp4"); items.append({"id": fn[:-4], "uri": f["uri"], "mime": "video/mp4"}); print("uploaded", fn, flush=True)
items.append({"id": "ref_human_1", "url": "https://www.youtube.com/watch?v=5jMz8ue5MZQ"})
raw = open(f"{OUT}/raw.jsonl", "a"); lock = threading.Lock(); res = []


def run(m):
    for it in items:
        for p in Lm.PERSONAS:
            if m.dead:
                return
            r = m.call([Lm.media_part(it), {"text": Lm.PERSONAS[p] + "\n\n" + Lm.QUESTIONS}])
            x = {"model": m.name, "family": m.fam, "persona": p, "item": it["id"], "result": r}
            with lock:
                raw.write(json.dumps(x) + "\n"); raw.flush(); res.append(x)
            print(m.name, p, it["id"], json.dumps(r.get("scores", r))[:220], flush=True)


with ThreadPoolExecutor(len(models) or 1) as ex:
    list(ex.map(run, models))
md = ["| clip | n | overall_audio | sounds_human | punchlines_land | music_sfx_ok | glitch_free | avg viewer | swipes |", "|---|---|---|---|---|---|---|---|---|"]
for it in items:
    rs = [x["result"] for x in res if x["item"] == it["id"] and "scores" in x["result"]]
    def m(k):
        v = [float(r["scores"].get(k)) for r in rs if isinstance(r["scores"].get(k), (int, float))]
        return round(stt.mean(v), 2) if v else None
    av2 = [float(r.get("predicted_average_viewer_rating")) for r in rs if isinstance(r.get("predicted_average_viewer_rating"), (int, float))]
    sw = [r.get("swipe_second") for r in rs]
    md.append(f"| {it['id']} | {len(rs)} | {m('overall_audio')} | {m('sounds_human_not_ai')} | {m('punchlines_land')} | {m('music_sfx_never_cover_words')} | {m('glitch_free')} | {round(stt.mean(av2), 2) if av2 else None} | {sw} |")
md.append("\n## top fixes / glitches per clip")
for it in items:
    for x in res:
        r = x["result"]
        if x["item"] == it["id"] and "scores" in r:
            md.append(f"- {it['id']} [{x['family']}/{x['persona']}] fixes={json.dumps(r.get('top3_audio_fixes'))[:400]} glitches={json.dumps(r.get('glitches'))[:300]} robotic={json.dumps(r.get('most_robotic_line'))[:200]}")
open(f"{OUT}/summary.md", "w").write("\n".join(md)); print("\n".join(md[:10]))

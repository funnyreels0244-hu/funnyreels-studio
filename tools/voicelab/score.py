"""Score every voice-lab folder in /tmp/vl (plus current = media:cbaudio/christmastreegz) with ear.py + Whisper word error.
out: /tmp/vl/report.json and report.md"""
import glob, json, os, re, sys
sys.path.insert(0, "tools/cb")
import ear
from faster_whisper import WhisperModel
from num2words import num2words
L = {l["i"]: l for l in json.load(open("tools/voicelab/lines.json"))["lines"]}
def _num(m):
    n = int(m.group(0).replace(",", "")); return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "
def norm(t):
    t = re.sub(r"\d[\d,]*", _num, t.lower()).replace("-", " ")
    return [w for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w != "and"]
def wer(r, h):
    r, h = norm(r), norm(h); d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
times = {}
for f in glob.glob("/tmp/vl/times_*.json"): times.update(json.load(open(f)))
rows = []
for d in sorted(glob.glob("/tmp/vl/*/")):
    eng = os.path.basename(d.rstrip("/"))
    for w in sorted(glob.glob(d + "line*.wav")):
        i = int(re.findall(r"line(\d+)", w)[0])
        if i not in L: continue
        an = ear.analyse(w) or {}
        segs, _ = asr.transcribe(w, language="en", beam_size=1); hyp = " ".join(s.text for s in segs).strip()
        dur = an.get("dur") or 0.01
        rows.append(dict(engine=eng, i=i, who=L[i]["who"], wer=round(wer(L[i]["check"], hyp), 3), heard=hyp,
                         wps=round(len(norm(L[i]["check"])) / dur, 2), cpu_s=times.get(f"{eng}/{i}"), **an))
json.dump(rows, open("/tmp/vl/report.json", "w"), indent=1)
md = ["| engine | line | wer | liveliness | pitch range st | pitch move st | words/s | pause | cpu s | dur s | heard |", "|" + "---|" * 11]
for r in sorted(rows, key=lambda r: (r["engine"], r["i"])):
    md.append(f"| {r['engine']} | {r['i']} | {r['wer']} | {r.get('liveliness')} | {r.get('pitch_range_st')} | {r.get('pitch_move_st')} | {r['wps']} | {r.get('pause_ratio')} | {r['cpu_s']} | {r.get('dur')} | {r['heard'][:70]} |")
agg = {}
for r in rows: agg.setdefault(r["engine"], []).append(r)
md += ["", "| engine | mean wer | mean liveliness | mean pitch range |", "|---|---|---|---|"]
for e, rs in sorted(agg.items()):
    lv = [x.get("liveliness") or 0 for x in rs]; pr = [x.get("pitch_range_st") or 0 for x in rs]
    md.append(f"| {e} | {sum(x['wer'] for x in rs) / len(rs):.3f} | {sum(lv) / len(lv):.2f} | {sum(pr) / len(pr):.2f} |")
open("/tmp/vl/report.md", "w").write("\n".join(md)); print("\n".join(md))

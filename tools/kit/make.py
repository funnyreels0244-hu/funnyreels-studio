#!/usr/bin/env python3
"""One story file in, one video out. usage: python3 tools/kit/make.py stories/<slug>.json
A story: {title, yt_title, first_comment, captions, facts, cast:{k:{flag,name,fit,voice,R}}, sets, items, lines:[{who, mood, text, tts?, gap?, fx:[[time,sound,vol]], shots:[...]}]}
Writes eps/<slug>.json, .act.json, .3d.json for the normal voice, preview and render tools. Times: s, e, w3, wMOON, +.1 (see _kit.js)."""
import json, re, sys, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); p = sys.argv[1]; slug = os.path.basename(p)[:-5]; st = json.load(open(p)); L = st["lines"]
def low(t): return re.sub(r"\b[A-Z][A-Z']+\b", lambda m: m[0].lower(), t)
lines = [{"who": l["who"], "text": l["text"], "tts": l.get("tts") or low(l["text"])} for l in L]
def ex(e, i):
    if isinstance(e, (int, float)): return str(e)
    m = re.match(r"^(?:(\d+)\.)?(s|e|T|w(\d+)|w([A-Za-z']+))([+-][\d.]+)?$", e); assert m, f"line {i}: bad time {e}"
    j = int(m[1]) if m[1] else i; d = (" " + m[5][0] + " " + m[5][1:]) if m[5] else ""
    if m[2] == "T": return "total" + d
    if m[2] in "se": return f"{'S' if m[2] == 's' else 'E'}({j}){d}"
    W = L[j]["text"].split(); k = int(m[3]) if m[3] else next((n for n, w in enumerate(W) if re.sub(r"[^A-Z']", "", w.upper()).startswith(m[4].upper())), None)
    assert k is not None and k < len(W), f"line {i}: no word {e}"; return f"W({j},{k}){d}"
shots, fx, gap, mutes = [], [], {}, []
for i, l in enumerate(L):
    gap[str(i)] = l.get("gap", 0.08 if i == 0 else 0.22)
    for h in l.get("shots", []): shots.append({**h, "i": i}); fx += [["S(%d) - 0.1" % i if h.get("at", "s") == "s" else ex(h["at"], i) + " - 0.08", "whoosh", 0.5]] if h.get("whip") else []
    for f in l.get("fx", []): fx.append([ex(f[0], i), f[1], f[2] if len(f) > 2 else 0.45])
    if l.get("quiet"): mutes.append([f"S({i}) - 0.3", f"E({i}) + 0.1"])
json.dump({"title": st["title"], "badge": "TRUE STORY", "theme": {"seed": st.get("seed", 5)}, "cast": {k: {"ref": "us", "flag": v["flag"], "name": v.get("name", ""), **({"kokoro": v["voice"]} if v.get("voice") else {})} for k, v in st["cast"].items()}, "v2": {"loop_to_start": True}, "captions": st["captions"], "yt_title": st["yt_title"], "first_comment": st["first_comment"], "facts": st["facts"], "lines": lines}, open(f"{R}/eps/{slug}.json", "w"), indent=1, ensure_ascii=False)
json.dump({"mood": {str(i): l.get("mood", "tell") for i, l in enumerate(L)}}, open(f"{R}/eps/{slug}.act.json", "w"))
cast3 = {k: {q: v[q] for q in ("flag", "fit", "R") if q in v} for k, v in st["cast"].items() if k != "n"}
json.dump({"scene": "xmas_ep", "d3": {"module": "_kit", "story": {"cast": cast3, "sets": st["sets"], "items": st.get("items", {}), "shots": shots}}, "mix": "tools/voiceab/mix3.sh", "audio": {"preproc": True, "gap_default": 0.22, "gap_before": gap, "tail": st.get("tail", 0.7), "ev": {}, "fx": fx, "beds": [[b[0], ex(b[1], 0), ex(b[2], 0), b[3]] for b in st.get("beds", [])], "room_tone": [["0", "total"]], "music": {"fn": "music3", "level": 0.1, "duck": 0.038, "flat_level": 0.085, "mutes": mutes}}}, open(f"{R}/eps/{slug}.3d.json", "w"), indent=1)
print(slug, len(L), "lines", len(shots), "shots", sum(len(l["text"].split()) for l in L), "words")

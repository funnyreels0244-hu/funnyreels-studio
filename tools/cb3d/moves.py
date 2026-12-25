"""Jump timetable (motion v3, Dec 24): one list for the picture AND the sound, so every landing has a hit exactly when the ball touches down.
A line that starts with "..." stays still on purpose (contrast is the joke). Config in <slug>.3d.json, audio.moves:
  {"off": [line ids], "h": {"5": 0.6}, "word": {"5": 1}, "extra": [["who", "S(3) - 0.2", 0.4]], "gain": 1.0}"""
import math, re
G = 21.6   # makes a 0.35-high hop last 0.36 s, like act() in cb_core.js


def is_key(w):
    a = re.sub(r"\W", "", w)
    return bool(re.search(r"\d", w)) or (len(a) > 1 and a == a.upper())


def build(lines, A, X):
    C = A.get("moves")
    if not C:
        return []
    off = set(C.get("off", [])); out = []
    for l in lines:
        i = l["i"]
        if i in off or l.get("drop") or l["text"].startswith("..."):
            continue
        ks = [k for k, w in enumerate(l["words"]) if is_key(w)] or ([len(l["words"]) - 1] if l["text"].rstrip().endswith("!") else [])
        if str(i) in C.get("word", {}):
            ks = [C["word"][str(i)]]
        if not ks:
            continue
        h = C.get("h", {}).get(str(i), 0.42 if "!" in l["text"] else 0.24)
        out.append([l["who"], l["start"] + l["wt"][ks[-1]] - 0.06, h])
    for who, e, h in C.get("extra", []):
        out.append([who, X(e), h])
    return [{"who": w, "t": round(max(0.0, t), 3), "h": h, "d": round(math.sqrt(8 * h / G), 3)} for w, t, h in sorted(out, key=lambda q: q[1])]


def sounds(moves, A):
    """a soft drum under every landing, a small swish on the bigger take-offs"""
    g = (A.get("moves") or {}).get("gain", 1.0); out = []
    for m in moves:
        if m["h"] >= 0.12:
            out.append((m["t"] + m["d"] - 0.004, "land", g * min(1.0, 0.45 + 0.9 * m["h"])))
        if m["h"] >= 0.35:
            out.append((m["t"] - 0.03, "swish", g * 0.22))
    return out

"""Blind opening judge. First proves itself: learns from half of our real "stayed to watch" numbers and has to predict the other half.
Then it scores new openings with all real numbers as the reference. out: media:hookjudge/<name>.json"""
import json, os, random, sys
sys.path.insert(0, "tools/voiceab"); import listen as Lm
D = json.load(open("tools/hooks/calib.json")); C = json.load(open("tools/hooks/" + os.environ.get("CAND", "cand_jan1.json"))); OUT = os.environ.get("NAME", "jan1")
av = Lm.pick_models(); M = av if isinstance(av, list) else av.get("flash", []) + av.get("lite", []); J = Lm.Model(M, "hooks")
desc = lambda x: json.dumps({"title": x["title"], "style": x["style"], **({"first two lines": x["lines"]} if x.get("lines") else {})}, ensure_ascii=False)
def ask(ref, items):
    p = "You predict YouTube Shorts behaviour. Channel: funny history cartoons. 'stayed' = percent of people who kept watching instead of swiping away in the first seconds. These are REAL measured results from this channel:\n" + "\n".join(f"{desc(r)} -> stayed {r['stayed']}" for r in ref) + "\n\nNow predict 'stayed' for each new opening below, using the patterns in the real results (topic, who is accused of what, how quickly a stranger gets it). Do not be polite; spread the numbers out.\n" + "\n".join(f"{i}: {desc(x)}" for i, x in enumerate(items)) + '\n\nAnswer only JSON: {"p": {"0": {"stayed": number, "why": "max 12 words"}, ...}}'
    for _ in range(4):
        r = J.call([{"text": p}], gap=6.0)
        if isinstance(r, dict) and r.get("p"):
            try: return [(float(r["p"][str(i)]["stayed"]), r["p"][str(i)].get("why", "")) for i in range(len(items))]
            except Exception as e: print("bad", e)
    return None
def rk(a):
    s = sorted(range(len(a)), key=lambda i: a[i]); r = [0] * len(a)
    for k, i in enumerate(s): r[i] = k
    return r
def sp(a, b): x, y = rk(a), rk(b); n = len(a); return round(1 - 6 * sum((p - q) ** 2 for p, q in zip(x, y)) / (n * (n * n - 1)), 2)
P = [[] for _ in D]
for seed in range(int(os.environ.get("ROUNDS", "3"))):
    ix = list(range(len(D))); random.Random(seed).shuffle(ix); h = len(ix) // 2
    for a, b in ((ix[:h], ix[h:]), (ix[h:], ix[:h])):
        r = ask([D[i] for i in a], [D[i] for i in b])
        if r: [P[i].append(v[0]) for i, v in zip(b, r)]
ok = [i for i in range(len(D)) if P[i]]; pred = [sum(P[i]) / len(P[i]) for i in ok]; real = [D[i]["stayed"] for i in ok]
ln = [k for k, i in enumerate(ok) if D[i].get("lines")]
res = {"model": J.name, "tested": len(ok), "spearman_all": sp(pred, real) if len(ok) > 4 else None, "spearman_country_only": sp([pred[k] for k in ln], [real[k] for k in ln]) if len(ln) > 4 else None, "mean_abs_error": round(sum(abs(a - b) for a, b in zip(pred, real)) / max(1, len(ok)), 1), "calib": [{"t": D[i]["title"], "real": D[i]["stayed"], "pred": round(p, 1)} for i, p in zip(ok, pred)]}
print(json.dumps({k: v for k, v in res.items() if k != "calib"}))
S = {c["id"]: [] for c in C}; W = {c["id"]: [] for c in C}
for seed in range(4):
    c = list(C); random.Random(100 + seed).shuffle(c); d = list(D); random.Random(seed).shuffle(d); r = ask(d, c)
    if r: [(S[x["id"]].append(v[0]), W[x["id"]].append(v[1])) for x, v in zip(c, r)]
res["cand"] = sorted([{"id": c["id"], "pred": round(sum(S[c["id"]]) / max(1, len(S[c["id"]])), 1), "runs": S[c["id"]], "why": W[c["id"]][:2], "lines": c["lines"]} for c in C], key=lambda x: -x["pred"])
os.makedirs("hj", exist_ok=True); json.dump(res, open(f"hj/{OUT}.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(res["cand"], ensure_ascii=False)[:6000])

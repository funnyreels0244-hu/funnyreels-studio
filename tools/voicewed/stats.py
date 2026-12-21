"""Noise floor for the voice panel: per route, mean line 'overall' with a bootstrap 95% interval, per model and pooled, and the
paired difference vs 'cur' (same request = same line, same model, same rep). in: /tmp/vw/panel/raw.jsonl out: panel/stats.md"""
import json, random, collections, statistics as st
raw = [json.loads(l) for l in open("/tmp/vw/panel/raw.jsonl")]; rows = [r for r in raw if r.get("part") == "line" and "scores" in r]
def ci(xs, n=4000):
    if len(xs) < 2: return (None, None)
    rng = random.Random(1); m = sorted(st.mean(rng.choices(xs, k=len(xs))) for _ in range(n)); return (round(m[int(.025 * n)], 2), round(m[int(.975 * n)], 2))
routes = sorted({k for r in rows for k in r["scores"]}); out = ["| model | route | mean | 95% CI | paired diff vs cur | 95% CI of diff | n |", "|---|---|---|---|---|---|---|"]
for model in sorted({r["model"] for r in rows}) + ["ALL"]:
    rr = [r for r in rows if model == "ALL" or r["model"] == model]
    for rt in routes:
        xs = [float(r["scores"][rt]["overall"]) for r in rr if rt in r["scores"] and isinstance(r["scores"][rt].get("overall"), (int, float))]
        d = [float(r["scores"][rt]["overall"]) - float(r["scores"]["cur"]["overall"]) for r in rr if rt in r["scores"] and "cur" in r["scores"]
             and isinstance(r["scores"][rt].get("overall"), (int, float)) and isinstance(r["scores"]["cur"].get("overall"), (int, float))]
        if xs: out.append(f"| {model} | {rt} | {st.mean(xs):.2f} | {ci(xs)} | {st.mean(d):+.2f} | {ci(d)} | {len(xs)} |" if rt != "cur" else f"| {model} | {rt} | {st.mean(xs):.2f} | {ci(xs)} | - | - | {len(xs)} |")
open("/tmp/vw/panel/stats.md", "w").write("\n".join(out) + "\n"); print("\n".join(out))

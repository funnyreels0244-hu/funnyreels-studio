"""Arguing critic (Dec 21, Asem's rule: every decision goes through a critic that argues against it).
Fresh prompt, no access to the author's reasoning beyond the document itself. Free Gemini text model.
env: GEMINI_API_KEY, DOCS (space list of repo paths), TAG, MODEL (optional)  out: /tmp/crit/<basename>_<TAG>.json"""
import json, os, sys
sys.stdout.reconfigure(line_buffering=True)
sys.path.insert(0, "tools/voiceab")
import listen as Lm
OUT = "/tmp/crit"; os.makedirs(OUT, exist_ok=True)
TAG = os.environ.get("TAG", "r1")
P = {
 "decision": """You are an independent, hostile reviewer. Someone else wrote the DECISION below with its evidence. You did not
write it and you have no stake in it. Your job: find every reason it could be wrong. Check whether the numbers actually support
the conclusion (sample sizes, noise, judge bias, fairness of the comparison, cherry-picking, missing controls, whether a cheaper
or safer option was ignored, whether the claimed rules were followed). Then score how well the decision is justified, 1-10
(one decimal; 9.5+ means you genuinely cannot find a substantive argument left).""",
 "script": """You are an independent, hostile script editor for 25-35 second animated comedy shorts (talking country-ball
characters, YouTube Shorts / TikTok / Reels). Someone else wrote the SCRIPT below. You have no stake in it. Attack it against
these hard rules: (1) the first line is a bold claim or clash in the first second, NEVER a question (a question is allowed only at
the very end); (2) a re-hook (new tension, reveal or escalation) every 4-6 seconds (assume ~2.6 spoken words per second);
(3) a real twist in the middle that changes what the viewer thought; (4) a payoff that loops back to the first frame so a
rewatch feels seamless; (5) every fact has 2 independent sources listed and the line does not overstate them; (6) no ALL-CAPS
words in the voice (tts) text, lowercase tts, numbers written as words; (7) lines sound like real people talking (short,
punchy, casual), not like an AI narrator; jokes actually land; nothing offensive about a nation, religion or saint; no logos or
trademarks shown. Also judge: would a 17-year-old keep watching to the end and share it? Score 1-10 (one decimal; 9.5+ means you
genuinely cannot find a substantive problem left).""",
}
TAIL = """
Return ONLY JSON: {"score": n, "verdict": "one sentence", "arguments_against": ["strongest first, specific"],
"rule_breaks": ["rule number + exact line"], "missing_evidence": ["..."], "fixes_for_9_5": ["concrete edit"],
"can_argue_further": true|false}"""
av = Lm.pick_models()
cands = [m.strip() for m in os.environ["MODEL"].split(",")] if os.environ.get("MODEL") else (av.get("flash", []) + av.get("lite", []))
cands = [m for m in cands if "omni" not in m and "latest" not in m]
for d in os.environ["DOCS"].split():
    txt = open(d).read()
    kind = "script" if "/scripts/" in d or d.endswith(".script.md") else "decision"
    r, used = {"error": "no model"}, None
    for m in cands:
        r = Lm.Model([m], m).call([{"text": P[kind] + TAIL + "\n\n=== DOCUMENT ===\n" + txt}], gap=1.0)
        r = r if isinstance(r, dict) else {"raw": r}; used = m
        if "score" in r: break
        print("model failed", m, str(r)[:200])
    r["_model"] = used; r["_doc"] = d; r["_kind"] = kind; r["_tag"] = TAG
    name = os.path.basename(d).rsplit(".", 1)[0]
    json.dump(r, open(f"{OUT}/{name}_{TAG}.json", "w"), indent=1)
    print(name, r.get("score"), used, json.dumps(r)[:1500])

"""TTS lint (Dec 20 rule): Chatterbox Turbo SPELLS words written in capitals ("WHO" -> W-H-O, "PLAQUE" -> "PLA QE").
Fails (exit 1) if any text sent to TTS has a word with 2+ capital letters, tags included. CAPS stay fine in the bubble
"text" as long as the line has a lowercase "tts". Words meant to be read as letters can be allowed per episode with
"tts_letters": ["GPS"]. Also checks: tags are lowercase [word], every cast member has a voice ref, no digits in tts
(numbers are written as words so they are said as their own beat).
usage: python3 tools/cb/tts_lint.py eps/a.json [eps/b.json ...]"""
import json, os, re, sys
CAPS = re.compile(r"[A-Za-z']*[A-Z][A-Za-z']*")
HERE = os.path.dirname(os.path.abspath(__file__))
REFS = json.load(open(os.path.join(HERE, "voicerefs.json")))["refs"]
bad = 0
for p in sys.argv[1:]:
    ep = json.load(open(p)); allow = set(ep.get("tts_letters", []))
    for who, c in ep["cast"].items():
        if c.get("ref") not in REFS:
            print(f"::error file={p}::cast '{who}' has ref {c.get('ref')!r}, not in tools/cb/voicerefs.json"); bad += 1
    for i, ln in enumerate(ep["lines"]):
        t = ln.get("tts") or ln.get("say") or ln["text"]
        for w in CAPS.findall(t):
            if sum(ch.isupper() for ch in w) >= 2 and w.strip("'") not in allow:
                print(f"::error file={p}::line {i}: '{w}' has 2+ capital letters in the TTS text (Turbo spells it): {t!r}"); bad += 1
        for tag in re.findall(r"\[([^\]]*)\]", t):
            if not re.fullmatch(r"[a-z ]+", tag):
                print(f"::error file={p}::line {i}: tag [{tag}] must be lowercase letters"); bad += 1
        if re.search(r"\d", t):
            print(f"::error file={p}::line {i}: digits in TTS text, write numbers as words: {t!r}"); bad += 1
    print(p, "lines", len(ep["lines"]))
if bad:
    print(f"TTS LINT FAILED: {bad} problem(s)"); sys.exit(1)
print("TTS LINT OK")

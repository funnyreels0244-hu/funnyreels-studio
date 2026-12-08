"""Transcribe every test line with Whisper and compare to the script (proves the words are right)."""
import glob, json, re, os
from faster_whisper import WhisperModel
lines = json.load(open("tools/voicetest/lines.json"))
w = WhisperModel("small", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\[[^\]]*\]", "", s.lower())).split()
def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = [[i + j if i * j == 0 else 0 for j in range(len(h) + 1)] for i in range(len(r) + 1)]
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (r[i-1] != h[j-1]))
    return round(d[-1][-1] / max(1, len(r)), 2)
out = {}
for eng in ("phonon", "ming"):
    res = []
    for i, (who, text, _) in enumerate(lines):
        p = f"/tmp/arts/{eng}/{eng}_line{i:02d}.wav"
        if not os.path.exists(p): continue
        segs, _ = w.transcribe(p, language="en", beam_size=5)
        hyp = " ".join(s.text.strip() for s in segs)
        res.append({"i": i, "text": text, "heard": hyp, "wer": wer(text, hyp)})
    out[eng] = res
json.dump(out, open("/tmp/arts/check.json", "w"), indent=1)
print(json.dumps(out, indent=1))

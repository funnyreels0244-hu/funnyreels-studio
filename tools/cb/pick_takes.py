"""Whisper every take, keep the take whose words match the script best (ties: first seed)."""
import glob, json, os, re, shutil
from faster_whisper import WhisperModel
w = WhisperModel("small", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("-", " ")).split()
def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = [[i + j if i * j == 0 else 0 for j in range(len(h) + 1)] for i in range(len(r) + 1)]
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (r[i-1] != h[j-1]))
    return round(d[-1][-1] / max(1, len(r)), 3)
def cer(ref, hyp):
    r, h = "".join(norm(ref)), "".join(norm(hyp))
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j-1] + 1, prev + (r[i-1] != h[j-1]))
            prev, d[j] = d[j], cur
    return round(d[-1] / max(1, len(r)), 3)
report = {}
for epdir in sorted(glob.glob("/tmp/cbaudio/*/")):
    ep = os.path.basename(epdir.rstrip("/"))
    lines = json.load(open(f"{epdir}lines.json"))
    out = []
    for ln in lines:
        takes = sorted(glob.glob(f"{epdir}line{ln['i']:02d}_*.wav"))
        scored = []
        for t in takes:
            segs, _ = w.transcribe(t, language="en", beam_size=5)
            hyp = " ".join(s.text.strip() for s in segs)
            scored.append(((wer(ln["text"], hyp), cer(ln["text"], hyp)), t, hyp))
        scored.sort(key=lambda x: x[0])
        best = scored[0]
        shutil.copy(best[1], f"{epdir}line{ln['i']:02d}.wav")
        out.append({**ln, "wer": best[0], "heard": best[2], "take": os.path.basename(best[1]), "all": [(s[0], os.path.basename(s[1]), s[2]) for s in scored]})
        print(ep, ln["i"], best[0][0], "|", ln["text"], "|", best[2])
    for t in glob.glob(f"{epdir}line*_*.wav"):
        os.remove(t)
    report[ep] = out
json.dump(report, open("/tmp/cbaudio/report_" + "_".join(sorted(report)) + ".json", "w"), indent=1)

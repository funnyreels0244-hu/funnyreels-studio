"""Shared text helpers for the voice A/B (numbers -> words, tag strip, WER)."""
import re
from num2words import num2words
TAG = re.compile(r"\[[a-z ]+\]\s*", re.I)


def strip_tags(t):
    return re.sub(r"\s+", " ", TAG.sub("", t)).strip()


def _num(m):
    n = int(m.group(1).replace(",", ""))
    w = num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal")
    return " " + (w + "s" if m.group(2) else w) + " "


HOMO = {"presence": "presents", "than": "then"}
FILL = {"and", "uh", "um", "hmm", "ha", "heh", "oh", "huh", "hah", "ah", "ahh", "ugh"}


def norm(t):
    t = re.sub(r"(\d[\d,]*)(s)?\b", _num, strip_tags(t).lower()).replace("-", " ")
    return [HOMO.get(w, w) for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w not in FILL]


def wer(r, h):
    r, h = norm(r), norm(h)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))


def transcribe(asr, path, beam_size=1):
    """faster-whisper on a decoded 16 kHz array (avoids PyAV version clashes when passing a path)."""
    import librosa
    y, _ = librosa.load(path, sr=16000, mono=True)
    segs, _ = asr.transcribe(y.astype("float32"), language="en", beam_size=beam_size)
    return " ".join(s.text for s in segs).strip()

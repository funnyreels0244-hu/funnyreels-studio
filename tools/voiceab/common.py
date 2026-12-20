"""Shared text helpers for the voice A/B (numbers -> words, tag strip, WER)."""
import re
from num2words import num2words
TAG = re.compile(r"\[[a-z ]+\]\s*", re.I)


def strip_tags(t):
    return re.sub(r"\s+", " ", TAG.sub("", t)).strip()


def _num(m):
    n = int(m.group(0).replace(",", ""))
    return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "


def norm(t):
    t = re.sub(r"\d[\d,]*", _num, strip_tags(t).lower()).replace("-", " ")
    return [w for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w not in ("and", "uh", "um", "hmm", "ha", "heh", "oh")]


def wer(r, h):
    r, h = norm(r), norm(h)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))

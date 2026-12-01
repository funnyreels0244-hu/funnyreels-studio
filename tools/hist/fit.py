"""Predict short length from the original episode's voice timing; trim the keep list until it fits.
usage: fit.py <cutsfile...>   (lines: '<src_ep> <keep>')  prints '<src> <newkeep> <pred>' """
import sys, json
W = '/home/claude/studio/work/'
SP, QDUR, GAP, TAIL, MAXL = 1.06, 4.0, 0.42, 3.4, 40.5
def pred(t, keep, mq=True):
    L = t['lines']; d = sum((L[i]['end'] - L[i]['start']) / SP for i in keep) + GAP * len(keep) + TAIL
    return d + (QDUR if mq else 0)
for fn in sys.argv[1:]:
    for ln in open(fn):
        if not ln.strip(): continue
        src, k = ln.split()[:2]; keep = [int(x) for x in k.split(',')]
        t = json.load(open(W + src + '/voice/timing.json'))
        while pred(t, keep) > MAXL and len(keep) > 4:
            mid = keep[1:-1]
            # drop the longest middle line, but never the 2nd line (story setup)
            cand = mid[1:] if len(mid) > 2 else mid
            drop = max(cand, key=lambda i: t['lines'][i]['end'] - t['lines'][i]['start'])
            keep.remove(drop)
        print(src, ','.join(map(str, keep)), round(pred(t, keep), 1))

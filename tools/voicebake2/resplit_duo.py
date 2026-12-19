"""Re-split the gemduo scene audio (saved by gen_gemduo.py, no new API calls) into lines using Whisper word timestamps:
DP-align the script words to the heard words, cut in the gap between line i's last word and line i+1's first word,
snapped to the quietest 10 ms inside that gap. in: /tmp/vb/bake2_gemduo/scene_<first>.wav  out: same folder <key>.wav"""
import glob, json, os, re, wave
import numpy as np
from faster_whisper import WhisperModel
from num2words import num2words
LJ = json.load(open("tools/voicebake2/lines.json")); L = {l["key"]: l for l in LJ["lines"]}
D = "/tmp/vb/" + os.environ.get("RS_CAND", "bake2_gemduo")
if os.environ.get("RS_CAND") == "bake2_gemini":   # per-character batches: rebuild each batch from its (mis-split) pieces
    GROUPS = {}
    for l in LJ["lines"]: GROUPS.setdefault((l["slug"], l["role"]), []).append(l["key"])
    GROUPS = list(GROUPS.values())
else: GROUPS = LJ["duo_groups"]
def _num(m):
    n = int(m.group(0).replace(",", "")); return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "
def norm(t):
    t = re.sub(r"<[^>]+>|\[[^\]]+\]", " ", t.lower()); t = re.sub(r"\d[\d,]*", _num, t).replace("-", " ")
    return re.sub(r"[^a-z0-9' ]", " ", t).replace("'", "").split()
def load(p):
    w = wave.open(p); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).copy(); return a, sr
def save(p, a, sr):
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.astype(np.int16).tobytes()); w.close()
def trim(a, sr):
    hop = int(0.01 * sr); fr = len(a) // hop
    rms = np.sqrt(np.mean(a[:fr * hop].astype(np.float64).reshape(fr, hop) ** 2, axis=1) + 1e-9)
    nz = np.where(rms > max(rms.max() * 0.02, 30))[0]
    return a if len(nz) == 0 else a[max(0, (nz[0] - 6) * hop): min(len(a), (nz[-1] + 12) * hop)]
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
log = {}
for G in GROUPS:
    p = f"{D}/scene_{G[0]}.wav"
    if not os.path.exists(p):
        if not all(os.path.exists(f"{D}/{k}.wav") for k in G): print("missing", p); continue
        pcs = [load(f"{D}/{k}.wav") for k in G]; sr = pcs[0][1]; gap = np.zeros(int(0.35 * sr), dtype=np.int16)
        save(p, np.concatenate([x for a_, _ in pcs for x in (a_, gap)]), sr)
    a, sr = load(p)
    segs, _ = asr.transcribe(p, language="en", word_timestamps=True, beam_size=5)
    hw = []  # (normalized token, start, end)
    for s in segs:
        for w in s.words:
            for tok in norm(w.word): hw.append((tok, w.start, w.end))
    ref, owner = [], []
    for li, k in enumerate(G):
        for tok in norm(L[k]["gem_text"]): ref.append(tok); owner.append(li)
    n, m = len(ref), len(hw)
    C = np.zeros((n + 1, m + 1)); C[:, 0] = np.arange(n + 1); C[0, :] = np.arange(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            C[i, j] = min(C[i - 1, j] + 1, C[i, j - 1] + 1, C[i - 1, j - 1] + (0 if ref[i - 1] == hw[j - 1][0] else 1))
    i, j, amap = n, m, {}
    while i > 0 and j > 0:
        if C[i, j] == C[i - 1, j - 1] + (0 if ref[i - 1] == hw[j - 1][0] else 1): amap[i - 1] = j - 1; i, j = i - 1, j - 1
        elif C[i, j] == C[i - 1, j] + 1: i -= 1
        else: j -= 1
    cuts = []
    for li in range(len(G) - 1):
        last = [amap[r] for r in range(n) if owner[r] == li and r in amap]
        nxt = [amap[r] for r in range(n) if owner[r] == li + 1 and r in amap]
        if not last or not nxt: cuts = None; break
        t0, t1 = hw[max(last)][2], hw[min(nxt)][1]
        if t1 < t0: t0, t1 = t1, t0
        s0, s1 = int(t0 * sr), max(int(t1 * sr), int(t0 * sr) + 1)
        hop = int(0.01 * sr); best = (s0 + s1) // 2
        if s1 - s0 > 2 * hop:
            e = [np.mean(a[x:x + hop].astype(np.float64) ** 2) for x in range(s0, s1 - hop, hop // 2)]
            best = s0 + int(np.argmin(e)) * (hop // 2) + hop // 2
        cuts.append(best)
    ok = cuts is not None and all(y > x for x, y in zip([0] + cuts, cuts + [len(a)]))
    log[G[0]] = {"heard": " ".join(t for t, _, _ in hw), "cuts_s": [round(c / sr, 2) for c in cuts] if cuts else None, "ok": ok, "edit_dist": int(C[n, m]), "ref_words": n}
    print(G, log[G[0]], flush=True)
    if not ok: continue
    for k, x, y in zip(G, [0] + cuts, cuts + [len(a)]): save(f"{D}/{k}.wav", trim(a[x:y], sr), sr)
json.dump(log, open(f"{D}/resplit_log.json", "w"), indent=1)

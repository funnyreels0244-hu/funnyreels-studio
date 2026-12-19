"""Score every /tmp/vb/bake_* folder: Whisper small.en WER (numbers -> words), duration, words/s, pitch median+range (pyin),
loudness (LUFS), ear.py liveliness; per-character distinctness (pitch semitones + MFCC timbre); 6-line A/B reels.
out: /tmp/vb/bake_report.json, bake_report.md, /tmp/vb/bake_reels/reel_<cand>.mp3"""
import glob, json, os, re, subprocess, sys
import numpy as np, librosa, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, "tools/cb"); import ear
from faster_whisper import WhisperModel
from num2words import num2words
LJ = json.load(open("tools/voicebake/lines.json")); L = {l["key"]: l for l in LJ["lines"]}
def _num(m):
    n = int(m.group(0).replace(",", "")); return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "
def norm(t):
    t = re.sub(r"\d[\d,]*", _num, t.lower()).replace("-", " ")
    return [w for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w != "and"]
def wer(r, h):
    r, h = norm(r), norm(h); d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
times = {}
for f in sorted(glob.glob("/tmp/vb/times_*.json"), key=lambda f: not f.endswith("times_prev.json")): times.update(json.load(open(f)))
SR = 22050; meter = pyln.Meter(SR)
def feats(p):
    y, _ = librosa.load(p, sr=SR, mono=True)
    yt, _ = librosa.effects.trim(y, top_db=40)
    f0, _, _ = librosa.pyin(yt, fmin=60, fmax=600, sr=SR, frame_length=1024, hop_length=256)
    v = f0[~np.isnan(f0)]
    med = float(np.median(v)) if len(v) > 10 else None
    rng = float(np.subtract(*np.percentile(12 * np.log2(v / med), [90, 10]))) if med else None
    try: lufs = float(meter.integrated_loudness(yt)) if len(yt) > 0.5 * SR else None
    except Exception: lufs = None
    mf = librosa.feature.mfcc(y=yt, sr=SR, n_mfcc=20)[1:].mean(axis=1)
    return dict(dur=round(len(y) / SR, 2), speech_s=round(len(yt) / SR, 2), f0_med_hz=round(med, 1) if med else None,
                f0_range_st=round(rng, 2) if rng else None, lufs=round(lufs, 1) if lufs and np.isfinite(lufs) else None), mf
rows, mf = [], {}
for d in sorted(glob.glob("/tmp/vb/bake_*/")):
    cand = os.path.basename(d.rstrip("/"))
    if cand == "bake_reels": continue
    for w in sorted(glob.glob(d + "*.wav")):
        key = os.path.basename(w)[:-4]
        if key not in L: continue
        ln = L[key]
        try:
            ft, m = feats(w); an = ear.analyse(w) or {}
        except Exception as e:
            print("feat fail", w, e); continue
        segs, _ = asr.transcribe(w, language="en", beam_size=5); hyp = " ".join(s.text for s in segs).strip()
        nw = len(norm(ln["check"]))
        rows.append(dict(cand=cand, key=key, slug=ln["slug"], role=ln["role"], wer=round(wer(ln["check"], hyp), 3), heard=hyp,
                         wps=round(nw / max(0.3, ft["speech_s"]), 2), cpu_s=times.get(f"{cand}/{key}"),
                         liveliness=an.get("liveliness"), pitch_move_st=an.get("pitch_move_st"), loud_range_db=an.get("loud_range_db"), **ft))
        mf[(cand, key)] = m
        print(cand, key, rows[-1]["wer"], ft, "|", hyp, flush=True)
# distinctness per candidate per episode
dist = []
for cand in sorted({r["cand"] for r in rows}):
    for slug in ("christmastreegz", "bestcars"):
        R = [r for r in rows if r["cand"] == cand and r["slug"] == slug]
        by = {}
        for r in R: by.setdefault(r["role"], []).append(r)
        if len(by) < 3: continue
        med = {k: float(np.median([x["f0_med_hz"] for x in v if x["f0_med_hz"]] or [np.nan])) for k, v in by.items()}
        tim = {k: np.mean([mf[(cand, x["key"])] for x in v], axis=0) for k, v in by.items()}
        jk = [x["key"] for x in by["judge"]]
        intra = float(np.linalg.norm(mf[(cand, jk[0])] - mf[(cand, jk[1])])) if len(jk) > 1 else None
        for a, b in (("left", "right"), ("left", "judge"), ("right", "judge")):
            st = abs(12 * np.log2(med[a] / med[b])) if med[a] > 0 and med[b] > 0 else None
            td = float(np.linalg.norm(tim[a] - tim[b]))
            ok = (st is not None and st >= 3) or (intra is not None and td >= 1.5 * intra)
            dist.append(dict(cand=cand, slug=slug, pair=f"{a}-{b}", semitones=round(st, 2) if st is not None else None,
                             timbre_dist=round(td, 1), judge_self_dist=round(intra, 1) if intra else None, distinct=bool(ok)))
agg = {}
for cand in sorted({r["cand"] for r in rows}):
    R = [r for r in rows if r["cand"] == cand]; D = [x for x in dist if x["cand"] == cand]
    f = lambda k: round(float(np.mean([r[k] for r in R if r.get(k) is not None])), 2) if any(r.get(k) is not None for r in R) else None
    agg[cand] = dict(n=len(R), mean_wer=f("wer"), lines_wer_le_0_1=sum(r["wer"] <= 0.1 for r in R), mean_liveliness=f("liveliness"),
                     mean_f0_range_st=f("f0_range_st"), mean_wps=f("wps"), mean_cpu_s=f("cpu_s"), mean_lufs=f("lufs"),
                     distinct_pairs=f"{sum(x['distinct'] for x in D)}/{len(D)}")
# reels: same 6 lines, same order, each line loudness-matched to -16 LUFS, 0.35 s gaps
os.makedirs("/tmp/vb/bake_reels", exist_ok=True); reels = {}
for cand in agg:
    parts = []; ok = True
    for key in LJ["reel"]:
        p = f"/tmp/vb/{cand}/{key}.wav"
        if not os.path.exists(p): ok = False; break
        y, _ = librosa.load(p, sr=24000, mono=True); y, _ = librosa.effects.trim(y, top_db=40)
        try: y = pyln.normalize.loudness(y, pyln.Meter(24000).integrated_loudness(y), -16.0)
        except Exception: pass
        parts += [np.clip(y, -0.99, 0.99), np.zeros(int(0.35 * 24000))]
    if not ok: continue
    a = np.concatenate(parts).astype(np.float32); wp = f"/tmp/vb/bake_reels/reel_{cand}.wav"; sf.write(wp, a, 24000)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wp, "-codec:a", "libmp3lame", "-b:a", "160k", wp[:-4] + ".mp3"], check=True)
    os.remove(wp); reels[cand] = round(len(a) / 24000, 1)
json.dump(dict(rows=rows, distinct=dist, agg=agg, reels=reels), open("/tmp/vb/bake_report.json", "w"), indent=1)
md = ["# Voice bake-off (auto)", "", "| cand | n | mean WER | lines WER<=0.1 | liveliness | pitch range st | words/s | LUFS | CPU s/line | distinct pairs | reel s |", "|" + "---|" * 11]
for c, a in agg.items():
    md.append(f"| {c} | {a['n']} | {a['mean_wer']} | {a['lines_wer_le_0_1']} | {a['mean_liveliness']} | {a['mean_f0_range_st']} | {a['mean_wps']} | {a['mean_lufs']} | {a['mean_cpu_s']} | {a['distinct_pairs']} | {reels.get(c)} |")
md += ["", "| cand | slug | pair | semitones | timbre dist | judge self dist | distinct |", "|---|---|---|---|---|---|---|"]
md += [f"| {x['cand']} | {x['slug']} | {x['pair']} | {x['semitones']} | {x['timbre_dist']} | {x['judge_self_dist']} | {x['distinct']} |" for x in dist]
md += ["", "| cand | key | role | WER | dur | words/s | f0 med Hz | range st | LUFS | live | cpu s | heard |", "|" + "---|" * 12]
md += [f"| {r['cand']} | {r['key']} | {r['role']} | {r['wer']} | {r['dur']} | {r['wps']} | {r['f0_med_hz']} | {r['f0_range_st']} | {r['lufs']} | {r['liveliness']} | {r['cpu_s']} | {r['heard'][:80]} |" for r in rows]
open("/tmp/vb/bake_report.md", "w").write("\n".join(md)); print("\n".join(md))

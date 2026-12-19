"""Round 2 scorer. Every /tmp/vb/bake2_* folder: Whisper small.en WER (numbers -> words), duration, words/s, pitch median+range
(librosa pyin), loudness (LUFS), ear.py liveliness; per-episode character distinctness (median pitch >= 3 semitones apart OR
MFCC timbre distance >= 1.5x the same-character spread); one ~30 s A/B reel per candidate (same lines, same order, -16 LUFS).
out: /tmp/vb/bake2_report.json, bake2_report.md, /tmp/vb/bake2_reels/reel_<cand>.mp3"""
import glob, itertools, json, os, re, subprocess, sys
import numpy as np, librosa, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, "tools/cb"); import ear
from faster_whisper import WhisperModel
from num2words import num2words
LJ = json.load(open("tools/voicebake2/lines.json")); L = {l["key"]: l for l in LJ["lines"]}
def _num(m):
    n = int(m.group(0).replace(",", "")); return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "
def norm(t):
    t = re.sub(r"\d[\d,]*", _num, t.lower()).replace("-", " ")
    t = re.sub(r"\bf1\b", "f one", t)
    return [w for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w not in ("and", "uh", "um", "hmm", "ha", "heh")]
def wer(r, h):
    r, h = norm(r), norm(h); d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
times = {}
for f in glob.glob("/tmp/vb/times_*.json"): times.update(json.load(open(f)))
MOS = json.load(open("/tmp/vb/mos.json")) if os.path.exists("/tmp/vb/mos.json") else {}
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
CANDS = sorted(os.path.basename(d.rstrip("/")) for d in glob.glob("/tmp/vb/bake2_*/") if not d.rstrip("/").endswith("bake2_reels"))
for cand in CANDS:
    for key in L:
        w = f"/tmp/vb/{cand}/{key}.wav"
        if not os.path.exists(w): continue
        ln = L[key]
        try: ft, m = feats(w); an = ear.analyse(w) or {}
        except Exception as e: print("feat fail", w, e); continue
        segs, _ = asr.transcribe(w, language="en", beam_size=5); hyp = " ".join(s.text for s in segs).strip()
        nw = len(norm(ln["check"]))
        rows.append(dict(cand=cand, key=key, slug=ln["slug"], role=ln["role"], wer=round(wer(ln["check"], hyp), 3), heard=hyp,
                         wps=round(nw / max(0.3, ft["speech_s"]), 2), cpu_s=times.get(f"{cand}/{key}"), mos=MOS.get(f"{cand}/{key}"),
                         liveliness=an.get("liveliness"), pitch_move_st=an.get("pitch_move_st"), loud_range_db=an.get("loud_range_db"), **ft))
        mf[(cand, key)] = m
        print(cand, key, rows[-1]["wer"], ft, "|", hyp, flush=True)
dist = []
for cand in CANDS:
    for slug in ("bestcars2", "christmastree2"):
        R = [r for r in rows if r["cand"] == cand and r["slug"] == slug]; by = {}
        for r in R: by.setdefault(r["role"], []).append(r)
        intra = [float(np.linalg.norm(mf[(cand, a["key"])] - mf[(cand, b["key"])])) for v in by.values() for a, b in itertools.combinations(v, 2)]
        intra = float(np.mean(intra)) if intra else None
        med = {k: float(np.median([x["f0_med_hz"] for x in v if x["f0_med_hz"]] or [np.nan])) for k, v in by.items()}
        tim = {k: np.mean([mf[(cand, x["key"])] for x in v], axis=0) for k, v in by.items()}
        order = [r for r in ("left", "right", "third", "judge") if r in by]
        for a, b in itertools.combinations(order, 2):
            st = abs(12 * np.log2(med[a] / med[b])) if med[a] > 0 and med[b] > 0 else None
            td = float(np.linalg.norm(tim[a] - tim[b]))
            ok = (st is not None and st >= 3) or (intra is not None and td >= 1.5 * intra)
            dist.append(dict(cand=cand, slug=slug, pair=f"{a}-{b}", semitones=round(st, 2) if st is not None else None,
                             timbre_dist=round(td, 1), same_char_spread=round(intra, 1) if intra else None, distinct=bool(ok)))
agg = {}
for cand in CANDS:
    R = [r for r in rows if r["cand"] == cand]; D = [x for x in dist if x["cand"] == cand]
    if not R: continue
    f = lambda k, RR=R: round(float(np.mean([r[k] for r in RR if r.get(k) is not None])), 2) if any(r.get(k) is not None for r in RR) else None
    rolemed = {ro: round(float(np.median([r["f0_med_hz"] for r in R if r["role"] == ro and r["f0_med_hz"]] or [0])), 1) for ro in ("left", "right", "third", "judge")}
    agg[cand] = dict(n=len(R), mean_wer=f("wer"), lines_wer_le_0_1=sum(r["wer"] <= 0.1 for r in R), mean_liveliness=f("liveliness"),
                     mean_f0_range_st=f("f0_range_st"), mean_wps=f("wps"), judge_wps=f("wps", [r for r in R if r["role"] == "judge"]),
                     mean_cpu_s=f("cpu_s"), mean_lufs=f("lufs"), role_f0_med_hz=rolemed,
                     distinct_pairs=f"{sum(x['distinct'] for x in D)}/{len(D)}", mean_mos=f("mos"), lines_mos_lt_2_8=sum(1 for r in R if r.get("mos") is not None and r["mos"] < 2.8), pitch3st_pairs=f"{sum((x['semitones'] or 0) >= 3 for x in D)}/{len(D)}")
os.makedirs("/tmp/vb/bake2_reels", exist_ok=True); reels = {}
for cand in agg:
    parts = []; miss = []
    for key in LJ["reel"]:
        p = f"/tmp/vb/{cand}/{key}.wav"
        if not os.path.exists(p): miss.append(key); continue
        y, _ = librosa.load(p, sr=24000, mono=True); y, _ = librosa.effects.trim(y, top_db=40)
        try: y = pyln.normalize.loudness(y, pyln.Meter(24000).integrated_loudness(y), -16.0)
        except Exception: pass
        parts += [np.clip(y, -0.99, 0.99), np.zeros(int(0.3 * 24000))]
    if not parts or len(miss) > 2: continue
    a = np.concatenate(parts).astype(np.float32); wp = f"/tmp/vb/bake2_reels/reel_{cand}.wav"; sf.write(wp, a, 24000)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wp, "-codec:a", "libmp3lame", "-b:a", "160k", wp[:-4] + ".mp3"], check=True)
    os.remove(wp); reels[cand] = dict(secs=round(len(a) / 24000, 1), missing=miss)
json.dump(dict(rows=rows, distinct=dist, agg=agg, reels=reels, reel_lines=LJ["reel"]), open("/tmp/vb/bake2_report.json", "w"), indent=1)
md = ["# Voice bake-off round 2 (auto): bestcars2 + christmastree2, all lines", "",
      "| cand | n | mean WER | lines WER<=0.1 | liveliness | pitch range st | words/s | judge words/s | LUFS | s/line | distinct pairs | >=3st pairs | f0 L/R/3rd/J Hz | reel s | MOS (reel lines) | MOS<2.8 |",
      "|" + "---|" * 16]
for c, a in agg.items():
    rm = a["role_f0_med_hz"]
    md.append(f"| {c} | {a['n']} | {a['mean_wer']} | {a['lines_wer_le_0_1']} | {a['mean_liveliness']} | {a['mean_f0_range_st']} | {a['mean_wps']} | {a['judge_wps']} | {a['mean_lufs']} | {a['mean_cpu_s']} | {a['distinct_pairs']} | {a['pitch3st_pairs']} | {rm['left']}/{rm['right']}/{rm['third']}/{rm['judge']} | {reels.get(c, {}).get('secs')} | {a['mean_mos']} | {a['lines_mos_lt_2_8']} |")
md += ["", "| cand | slug | pair | semitones | timbre dist | same-char spread | distinct |", "|---|---|---|---|---|---|---|"]
md += [f"| {x['cand']} | {x['slug']} | {x['pair']} | {x['semitones']} | {x['timbre_dist']} | {x['same_char_spread']} | {x['distinct']} |" for x in dist]
md += ["", "| cand | key | role | WER | dur | words/s | f0 med Hz | range st | LUFS | live | MOS | s | heard |", "|" + "---|" * 13]
md += [f"| {r['cand']} | {r['key']} | {r['role']} | {r['wer']} | {r['dur']} | {r['wps']} | {r['f0_med_hz']} | {r['f0_range_st']} | {r['lufs']} | {r['liveliness']} | {r.get('mos')} | {r['cpu_s']} | {r['heard'][:80]} |" for r in rows]
open("/tmp/vb/bake2_report.md", "w").write("\n".join(md) + "\n"); print("\n".join(md[:14]))

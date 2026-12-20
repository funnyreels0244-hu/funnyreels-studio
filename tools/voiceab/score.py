"""Voice A/B: identical post for every variant + automatic gates (audio research report 4c) + blind reels.
usage: score.py post   -> /tmp/ab/clips/<VAR>/<key>.wav (trim -45 dB, 8 ms fades, -16 LUFS, 40 ms pads) + /tmp/ab/tree/<VAR>/lineNN.wav
       score.py score  -> gates, 4 blind reels through tools/voiceab/mix.sh (music cut before punchlines, -14 LUFS / -1.5 dBTP),
                          /tmp/ab/reels/reel_N.mp3, /tmp/ab/key.json (blind mapping - open only after judging), ab10_report.{json,md}"""
import glob, itertools, json, os, random, re, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb"); sys.path.insert(0, "tools/cb3d")
from common import norm, wer
SR = 48000; meter = pyln.Meter(SR)
LJ = json.load(open("tools/voiceab/lines.json")); LINES = {l["key"]: l for l in LJ["lines"]}
VARS = [v for v in LJ["variants"] if os.path.isdir(f"/tmp/ab/out/{v}")]
TREE = [l["key"] for l in LJ["lines"] if l["scene"] == "tree"]
MUSIC_LEVEL = 0.06


def edge_db(a, sr):
    k = max(1, int(0.01 * sr)); f = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    return round(float(f(a[:k])), 1), round(float(f(a[-k:])), 1)


def post():
    for v in VARS:
        os.makedirs(f"/tmp/ab/clips/{v}", exist_ok=True); os.makedirs(f"/tmp/ab/tree/{v}", exist_ok=True)
        for key in LINES:
            src = f"/tmp/ab/out/{v}/{key}.wav"
            if not os.path.exists(src):
                print("MISSING", src); continue
            dst = f"/tmp/ab/clips/{v}/{key}.wav"; tmp = dst + ".t.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                            "-ar", str(SR), "-ac", "1", tmp], check=True)
            a, _ = sf.read(tmp, dtype="float32"); os.remove(tmp)
            f = int(0.008 * SR)
            if len(a) > 4 * f:
                a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
            try:
                a = pyln.normalize.loudness(a, meter.integrated_loudness(a), -16.0)
            except Exception as e:
                print("lufs fail", src, e)
            pk = float(np.max(np.abs(a)) + 1e-9)
            if pk > 0.89:
                a = a * 0.89 / pk
            pad = np.zeros(int(0.04 * SR), np.float32)
            sf.write(dst, np.concatenate([pad, a, pad]).astype(np.float32), SR, subtype="PCM_16")
            if key in TREE:
                sf.write(f"/tmp/ab/tree/{v}/line{TREE.index(key):02d}.wav", np.concatenate([pad, a, pad]).astype(np.float32), SR, subtype="PCM_16")
    print("post done", VARS)


def score():
    import librosa, ear
    from faster_whisper import WhisperModel
    asr = WhisperModel("small.en", device="cpu", compute_type="int8")
    MOS = json.load(open("/tmp/ab/mos.json")) if os.path.exists("/tmp/ab/mos.json") else {}

    def hear(p):
        segs, _ = asr.transcribe(p, language="en", beam_size=5); return " ".join(s.text for s in segs).strip()

    def phone(p):
        q = p[:-4] + ".phone.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "highpass=f=300,lowpass=f=7000", "-ac", "1", q], check=True)
        h = hear(q); os.remove(q); return h

    rows = []
    for v in VARS:
        for key, ln in LINES.items():
            p = f"/tmp/ab/clips/{v}/{key}.wav"
            if not os.path.exists(p):
                continue
            raw, rsr = sf.read(f"/tmp/ab/out/{v}/{key}.wav", dtype="float32")
            raw = raw if raw.ndim == 1 else raw.mean(1)
            y, _ = librosa.load(p, sr=22050, mono=True)
            f0, _, _ = librosa.pyin(y, fmin=60, fmax=600, sr=22050, frame_length=1024, hop_length=256)
            vv = f0[~np.isnan(f0)]; med = float(np.median(vv)) if len(vv) > 10 else None
            speech = len(y) / 22050 - 0.08
            h = hear(p); hp = phone(p); an = ear.analyse(p) or {}
            e0, e1 = edge_db(raw, rsr)
            rows.append(dict(var=v, key=key, who=ln["who"], scene=ln["scene"], wer=round(wer(ln["check"], h), 3),
                             wer_phone=round(wer(ln["check"], hp), 3), speech_s=round(speech, 2),
                             wps=round(len(norm(ln["check"])) / max(0.3, speech), 2), f0_hz=round(med, 1) if med else None,
                             liveliness=an.get("liveliness"), pitch_range_st=an.get("pitch_range_st"), mos=MOS.get(f"{v}/{key}"),
                             edge_start_db=e0, edge_end_db=e1, heard=h, heard_phone=hp))
            print(rows[-1], flush=True)
    for r in rows:
        others = [x["speech_s"] for x in rows if x["key"] == r["key"]]
        r["dur_ratio"] = round(r["speech_s"] / max(0.1, float(np.median(others))), 2)
    agg = {}
    for v in VARS:
        R = [r for r in rows if r["var"] == v]
        if not R:
            continue
        m = lambda k, RR=R: round(float(np.mean([r[k] for r in RR if r.get(k) is not None])), 3) if any(r.get(k) is not None for r in RR) else None
        pairs = []
        for sc, cast in LJ["scenes"].items():
            med = {w: np.median([r["f0_hz"] for r in R if r["who"] == w and r["f0_hz"]] or [np.nan]) for w in cast}
            for a, b in itertools.combinations(cast, 2):
                st = abs(12 * np.log2(med[a] / med[b])) if med[a] > 0 and med[b] > 0 else None
                pairs.append(dict(scene=sc, pair=f"{a}-{b}", semitones=round(float(st), 2) if st is not None and np.isfinite(st) else None))
        rivals = [r for r in R if r["who"] not in LJ["judges"]]; judge = [r for r in R if r["who"] in LJ["judges"]]
        g = dict(n=len(R), mean_wer=m("wer"), max_wer=max(r["wer"] for r in R), mean_wer_phone=m("wer_phone"),
                 max_dur_ratio=max(r["dur_ratio"] for r in R), mean_mos=m("mos"),
                 min_mos=min([r["mos"] for r in R if r["mos"] is not None] or [None]) if any(r["mos"] is not None for r in R) else None,
                 rival_wps=m("wps", rivals), judge_wps=m("wps", judge), mean_liveliness=m("liveliness"), mean_pitch_range_st=m("pitch_range_st"),
                 edges_ok=f"{sum(r['edge_start_db'] <= -45 and r['edge_end_db'] <= -45 for r in R)}/{len(R)}",
                 pitch_pairs=pairs, min_pair_st=min([p["semitones"] for p in pairs if p["semitones"] is not None] or [0]))
        gates = {
            "wer_clean (mean<=0.08, max<=0.15)": g["mean_wer"] <= 0.08 and g["max_wer"] <= 0.15,
            "wer_phone (mean<=0.12)": g["mean_wer_phone"] <= 0.12,
            "hallucination (dur ratio<=1.6)": g["max_dur_ratio"] <= 1.6,
            "utmosv2 floor (mean>=3.0, min>=2.8)": None if g["mean_mos"] is None else (g["mean_mos"] >= 3.0 and g["min_mos"] >= 2.8),
            "pitch gap (every scene pair>=3 st)": g["min_pair_st"] >= 3,
            "pace (rivals 3.0-3.6, judge 2.6-3.0 w/s)": (g["rival_wps"] is not None and 3.0 <= g["rival_wps"] <= 3.6) and (g["judge_wps"] is None or 2.6 <= g["judge_wps"] <= 3.0),
            "clip edges (raw first/last 10 ms <= -45 dB, >=90% lines)": int(g["edges_ok"].split("/")[0]) >= 0.9 * len(R),
        }
        g["gates"] = gates; g["gates_passed"] = sum(1 for x in gates.values() if x); g["gates_total"] = sum(1 for x in gates.values() if x is not None)
        agg[v] = g
    # blind reels (ab lines) through the shared mix chain
    import sfx as SFX
    os.makedirs("/tmp/ab/reels", exist_ok=True); os.makedirs("/tmp/ab/stems", exist_ok=True)
    rnd = random.SystemRandom(); order = list(VARS); rnd.shuffle(order)
    vids = list(VARS) + ["M_monday"]; rnd.shuffle(vids)
    key = {"reels": {f"reel_{i + 1}": v for i, v in enumerate(order)}, "tree": {f"tree_{i + 1}": v for i, v in enumerate(vids)}}
    reels = {}
    for name, v in key["reels"].items():
        parts, t, spans = [], 0.1, {}
        for k in LJ["reel"]:
            a, _ = sf.read(f"/tmp/ab/clips/{v}/{k}.wav", dtype="float32")
            t += 0.45 if k in LJ["punch"] else 0.15
            spans[k] = (t, t + len(a) / SR); parts.append((t, a)); t += len(a) / SR
        total = t + 0.4; n = int(total * SR); voice = np.zeros(n, np.float32)
        for s, a in parts:
            i0 = int(s * SR); voice[i0:i0 + len(a)] += a[: n - i0]
        mutes = [(spans[k][0] - 0.4, spans[k][1] + 0.3) for k in LJ["reel"] if k in LJ["punch"]]
        mus = SFX.music2(total, mutes=mutes)[:n]; mus = np.pad(mus, (0, n - len(mus))) * MUSIC_LEVEL
        st = f"/tmp/ab/stems/{name}"
        sf.write(st + "_v.wav", voice, SR); sf.write(st + "_m.wav", mus.astype(np.float32), SR); sf.write(st + "_s.wav", np.zeros(n, np.float32), SR)
        out = f"/tmp/ab/reels/{name}.wav"
        lv = subprocess.run(["bash", "tools/voiceab/mix.sh", st + "_v.wav", st + "_m.wav", st + "_s.wav", out], capture_output=True, text=True)
        print(name, lv.stdout.strip(), lv.stderr[-300:])
        hp = phone(out); ref = " ".join(LINES[k]["check"] for k in LJ["reel"])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-codec:a", "libmp3lame", "-b:a", "192k", out[:-4] + ".mp3"], check=True)
        os.remove(out)
        reels[name] = dict(secs=round(total, 1), loudness=lv.stdout.strip(), reel_wer_phone_with_music=round(wer(ref, hp), 3))
        agg[v]["reel_wer_phone_with_music"] = reels[name]["reel_wer_phone_with_music"]
    json.dump(key, open("/tmp/ab/key.json", "w"), indent=1)
    ranked = sorted(agg, key=lambda v: (-agg[v]["gates_passed"], agg[v]["mean_wer"]))
    json.dump(dict(rows=rows, agg=agg, reels=reels, ranked_by_gates=ranked, note="reel/tree names are blind; mapping in key.json"),
              open("/tmp/ab/ab10_report.json", "w"), indent=1)
    md = ["# ab10 voice A/B - automatic gates", "", "Variant names shown here because gates are objective; the listening judges only see blind reel_N / tree_N names.", "",
          "| variant | gates | WER | max WER | WER phone | reel WER phone+music | max dur ratio | UTMOSv2 | min MOS | rival w/s | judge w/s | liveliness | pitch range st | min pair st | edges ok |",
          "|" + "---|" * 15]
    for v in ranked:
        g = agg[v]
        md.append(f"| {v} | {g['gates_passed']}/{g['gates_total']} | {g['mean_wer']} | {g['max_wer']} | {g['mean_wer_phone']} | {g.get('reel_wer_phone_with_music')} | {g['max_dur_ratio']} | {g['mean_mos']} | {g['min_mos']} | {g['rival_wps']} | {g['judge_wps']} | {g['mean_liveliness']} | {g['mean_pitch_range_st']} | {g['min_pair_st']} | {g['edges_ok']} |")
    md += ["", "| variant | gate | pass |", "|---|---|---|"] + [f"| {v} | {k} | {x} |" for v in ranked for k, x in agg[v]["gates"].items()]
    md += ["", "| variant | scene | pair | semitones |", "|---|---|---|---|"] + [f"| {v} | {p['scene']} | {p['pair']} | {p['semitones']} |" for v in ranked for p in agg[v]["pitch_pairs"]]
    md += ["", "| variant | key | who | WER | WER phone | w/s | f0 | live | MOS | dur ratio | edges | heard |", "|" + "---|" * 12]
    md += [f"| {r['var']} | {r['key']} | {r['who']} | {r['wer']} | {r['wer_phone']} | {r['wps']} | {r['f0_hz']} | {r['liveliness']} | {r['mos']} | {r['dur_ratio']} | {r['edge_start_db']}/{r['edge_end_db']} | {r['heard'][:70]} |" for r in rows]
    open("/tmp/ab/ab10_report.md", "w").write("\n".join(md) + "\n"); print("\n".join(md[:12]))


if __name__ == "__main__":
    {"post": post, "score": score}[sys.argv[1]]()

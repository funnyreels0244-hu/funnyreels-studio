"""ear.py: a measurable 'ear' for Funnyreels voices, so Claude can judge delivery without hearing it.

usage: python3 ear.py <wav or folder> [more ...]
Per clip it prints:
  pitch_range_st  : spread of the voice pitch in semitones (10th..90th percentile). Flat/robotic < ~4, lively speech ~6-10+.
  pitch_move_st   : average jump between syllable pitches in semitones. Monotone ~<1, expressive ~1.5+.
  rate_sps        : syllable-ish onsets per second of speech (energetic casual talk ~4.5-6.5).
  pause_ratio     : share of the clip that is silence (snappy delivery < ~0.15).
  loud_range_db   : loudness spread while talking (emphasis/punch; flat < ~6 dB).
A summary score 0-10 (liveliness) combines them. It measures energy and expressiveness, not accuracy:
pair it with Whisper word error for "are the words right".
"""
import glob, os, sys
import numpy as np, librosa


def analyse(path):
    y, sr = librosa.load(path, sr=22050, mono=True)
    if len(y) < sr * 0.3:
        return None
    f0, vflag, _ = librosa.pyin(y, fmin=70, fmax=500, sr=sr, frame_length=1024, hop_length=256)
    f0 = f0[~np.isnan(f0)]
    st = 12 * np.log2(f0 / np.median(f0)) if len(f0) > 10 else np.array([0.0])
    p10, p90 = np.percentile(st, [10, 90])
    # syllable-level pitch movement: median pitch per voiced chunk of ~80 ms
    chunk = max(1, int(0.08 * sr / 256))
    meds = [np.median(st[i:i + chunk]) for i in range(0, len(st) - chunk, chunk)]
    move = float(np.mean(np.abs(np.diff(meds)))) if len(meds) > 2 else 0.0
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0]
    db = 20 * np.log10(rms + 1e-6)
    talk = db > (db.max() - 35)
    pause_ratio = float(1 - talk.mean())
    ldb = db[talk]
    loud_range = float(np.percentile(ldb, 90) - np.percentile(ldb, 10)) if len(ldb) > 5 else 0.0
    onsets = librosa.onset.onset_detect(y=y, sr=sr, hop_length=256, units="time")
    talk_s = talk.sum() * 256 / sr
    rate = len(onsets) / talk_s if talk_s > 0 else 0.0
    score = (min(p90 - p10, 10) / 10 * 3.5 + min(move, 2.5) / 2.5 * 3 + min(loud_range, 12) / 12 * 1.5
             + (1.0 if 4.0 <= rate <= 7.0 else 0.4) + (1.0 if pause_ratio < 0.18 else 0.4))
    return dict(dur=round(len(y) / sr, 2), pitch_range_st=round(p90 - p10, 2), pitch_move_st=round(move, 2),
                rate_sps=round(rate, 2), pause_ratio=round(pause_ratio, 2), loud_range_db=round(loud_range, 1),
                liveliness=round(score, 1))


if __name__ == "__main__":
    files = []
    for a in sys.argv[1:]:
        files += sorted(glob.glob(os.path.join(a, "*.wav"))) if os.path.isdir(a) else [a]
    rows = []
    for f in files:
        r = analyse(f)
        if r:
            rows.append(r)
            print(os.path.basename(f), r)
    if rows:
        keys = ["pitch_range_st", "pitch_move_st", "rate_sps", "pause_ratio", "loud_range_db", "liveliness"]
        print("MEAN", {k: round(float(np.mean([r[k] for r in rows])), 2) for k in keys})

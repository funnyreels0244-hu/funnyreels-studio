"""Find hype moments in a stream's audio.
usage: python3 find_moments.py <audio16k.raw (f32le mono 16k)> <out.json> [top_n]
1) loudness per 0.5s, z-score vs a rolling 60s baseline -> spikes (yelling, laughing, chaos)
2) transcribe +-25s around the top spikes with Whisper small, score hype words
3) write ranked candidate clips with start/end (start ~1.5s before the setup, end ~3s after payoff)"""
import sys, json, re, numpy as np
from faster_whisper import WhisperModel
SR = 16000
a = np.fromfile(sys.argv[1], dtype=np.float32); out = sys.argv[2]; TOP = int(sys.argv[3]) if len(sys.argv) > 3 else 25
hop = SR // 2; n = len(a) // hop
rms = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop] ** 2) + 1e-9) for i in range(n)]); db = 20 * np.log10(rms)
k = 120  # 60s baseline
base = np.array([np.median(db[max(0, i-k):i+1]) for i in range(n)]); sd = np.array([np.std(db[max(0, i-k):i+1]) + 1 for i in range(n)])
z = (db - base) / sd
# smooth over 2s, pick peaks at least 60s apart
zs = np.convolve(z, np.ones(4) / 4, mode='same')
order = np.argsort(-zs); picks = []
for i in order:
    if zs[i] < 0.6 or len(picks) >= TOP: break
    if all(abs(i - p) > 120 for p in picks): picks.append(int(i))
HYPE = r"\b(no way|bro|yo+|what+|oh my god|omg|let'?s go+|holy|insane|crazy|dude|wait|run|chat|clip (that|it)|nah|bruh|why|help|ha(ha)+|stop|dead|lmao|look at)\b"
m = WhisperModel('/home/claude/models/small', device='cpu', compute_type='int8', cpu_threads=2)
# GTA phrase cues adapted from ColinGPT9/Grand-Theft-Auto-6-Clips-Kitty-Plugin (MIT)
GTA = [('chase', r"(cops|police) (are |were |keep )?(chasing|following|after) (me|us)|(police|cop|high speed) chase|(escaped|lost|outran) (the )?(cops|police)"),
 ('crash', r"(just |actually )?crashed|(car|truck|bike) (just )?(flipped|rolled|exploded)|spun out|lost control"),
 ('stunt', r"(landed|nailed|stuck|missed) (that |the |a )?(jump|stunt|backflip|landing)|pulled off"),
 ('combat', r"shootout|firefight|gunfight|got shot|got ambushed|blew up (the|that|a)"),
 ('reaction', r"no way|oh my god|what just happened|are you kidding|can'?t believe|that was (so )?crazy"),
 ('mission', r"(mission|heist) (passed|complete|completed|failed)")]
cands = []
for p in sorted(picks):
    t = p * .5; s0 = max(0, t - 25); s1 = min(len(a) / SR, t + 20)
    segs, _ = m.transcribe(a[int(s0*SR):int(s1*SR)], language='en', word_timestamps=True, vad_filter=False)
    words = [{'w': w.word.strip(), 's': round(s0 + w.start, 2), 'e': round(s0 + w.end, 2)} for sg in segs for w in (sg.words or [])]
    text = ' '.join(w['w'] for w in words)
    hype = len(re.findall(HYPE, text.lower()))
    tags = [c for c, r in GTA if re.search(r, text.lower())]; hype += 2 * len(tags)
    # clip window: find sentence start ~8-20s before the peak, end 3s after the last loud moment
    pre = [w for w in words if t - 22 <= w['s'] <= t - 6]
    st = pre[0]['s'] if pre else max(0, t - 15)
    for w in pre:  # start right after a pause so it opens clean
        idx = words.index(w)
        if idx and w['s'] - words[idx-1]['e'] > .6: st = w['s']; break
    en = min(s1, t + 4)
    if en - st < 12: st = max(0, en - 15)
    if en - st > 50: st = en - 45
    cands.append({'peak': round(t, 1), 'start': round(max(0, st - .3), 2), 'end': round(en, 2), 'z': round(float(zs[p]), 2), 'hype': hype, 'tags': tags,
                  'score': round(float(zs[p]) + .6 * hype, 2), 'text': text, 'words': [w for w in words if st - .3 <= w['s'] <= en]})
cands.sort(key=lambda c: -c['score'])
json.dump({'duration': len(a) / SR, 'cands': cands}, open(out, 'w'), indent=1)
for c in cands[:12]: print(f"{c['score']:5.2f} {c['start']/60:6.1f}m {c['end']-c['start']:4.0f}s  {c['text'][:110]}")

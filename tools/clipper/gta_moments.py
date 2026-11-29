"""Rank clip moments for a downloaded VOD using chat spikes + loudness, then transcribe only around the top ones.
usage: python3 gta_moments.py <audio_dir with a0..aN.opus (1800s each)> <chat.json> <chat_offset_s> <out.json> [top]
chat_offset_s = VOD time at which the downloaded video starts (chat offsets are absolute VOD time)."""
import sys, os, json, re, glob, subprocess, collections, numpy as np
from faster_whisper import WhisperModel
SR = 16000
adir, chatf, off, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
TOP = int(sys.argv[5]) if len(sys.argv) > 5 else 24
parts = sorted(glob.glob(os.path.join(adir, 'a*.opus')), key=lambda p: int(re.findall(r'\d+', os.path.basename(p))[0]))
a = np.concatenate([np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, dtype=np.float32) for p in parts])
dur = len(a) / SR; N = int(dur // 5)  # 5s bins
# loudness z per 5s bin vs rolling 2 min median
rms = np.array([np.sqrt(np.mean(a[i*5*SR:(i+1)*5*SR] ** 2) + 1e-9) for i in range(N)]); db = 20 * np.log10(rms)
loud = np.array([(db[i] - np.median(db[max(0, i-24):i+1])) / (np.std(db[max(0, i-24):i+1]) + 1) for i in range(N)])
# chat
LAUGH = re.compile(r'(LMAO|LOL|KEKW|OMEGALUL|ICANT|LMFAO|💀|😂|😭|LUL|DEAD)', re.I)
HYPE = re.compile(r'(\bW{2,}\b|NO WAY|HOLY|CLIP|🔥|POG|\?\?\?|WHAT)', re.I)
cnt = np.zeros(N); lau = np.zeros(N); hyp = np.zeros(N)
for m in json.load(open(chatf))['comments']:
    t = (m['content_offset_seconds'] - off) // 5
    if 0 <= t < N:
        t = int(t); b = m['message']['body']; cnt[t] += 1
        if LAUGH.search(b): lau[t] += 1
        if HYPE.search(b): hyp[t] += 1
# chat reacts ~5-15s after the moment: shift chat back 2 bins
sh = lambda x: np.concatenate([x[2:], np.zeros(2)])
c, l, h = sh(cnt), sh(lau), sh(hyp)
base = np.median(c) + 1
score = 0.8 * np.clip(loud, 0, None) + (c / base) + 3 * l / (c + 5) + 1.5 * h / (c + 5)
sm = np.convolve(score, np.ones(3) / 3, mode='same')
picks = []
for i in np.argsort(-sm):
    if len(picks) >= TOP: break
    if all(abs(i - p) > 18 for p in picks): picks.append(int(i))  # 90s apart
model = WhisperModel('/home/claude/models/small', device='cpu', compute_type='int8', cpu_threads=2)
GTA = r"(cops|police|chase|crash|flip|explod|jump|shoot|shot|heist|mission|lucia|jason|wanted|car|bike|boat|gun)"
cands = []
for p in sorted(picks):
    t = p * 5.0; s0 = max(0, t - 30); s1 = min(dur, t + 20)
    segs, _ = model.transcribe(a[int(s0*SR):int(s1*SR)], language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    words = [{'w': w.word.strip(), 's': round(s0 + w.start, 2), 'e': round(s0 + w.end, 2)} for sg in segs for w in (sg.words or [])]
    text = ' '.join(w['w'] for w in words)
    cands.append({'peak': t, 'vod_time': t + off, 'win': [s0, s1], 'score': round(float(sm[p]), 2), 'loud': round(float(loud[p]), 2),
                  'chat': int(cnt[p+2] if p+2 < N else 0), 'laugh': int(l[p]), 'hype': int(h[p]), 'gta': len(re.findall(GTA, text.lower())),
                  'text': text, 'words': words})
    print(f"{t/60:6.1f}m score={sm[p]:.2f} laugh={int(l[p])} hype={int(h[p])} | {text[:150]}", flush=True)
cands.sort(key=lambda c: -c['score'])
json.dump({'duration': dur, 'offset': off, 'cands': cands}, open(out, 'w'), indent=1)
print('done', len(cands))

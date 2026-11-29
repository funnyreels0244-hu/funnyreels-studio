"""Rich stereo mix (fixes 'dry' sound): voice EQ+compression+room reverb, characters panned with more room,
stereo music with gentle sidechain duck, ambience beds, foley/sfx with their own reverb send. Master -14 LUFS / -1.5 dBTP.
usage: mix_rich.py <plan.json> <out.wav>
plan: {duration, voice, timing, music, music_db, sfx, beds:[{file,start,end,gain_db,fade,pan}], hits:[{file,t,gain_db,pan,verb}]}"""
import json, sys, subprocess, numpy as np, soundfile as sf
from numpy.fft import rfft, irfft
SR = 48000
P = json.load(open(sys.argv[1])); n = int(P['duration'] * SR)
def load(p, st=True):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(a, np.float32).reshape(-1, 2).astype(np.float64)
def db(x): return 10 ** (x / 20)
def conv(x, ir):
    m = len(x) + len(ir); N = 1 << int(np.ceil(np.log2(m)))
    return np.stack([irfft(rfft(x[:, c], N) * rfft(ir[:, c], N), N)[:len(x)] for c in range(2)], 1)
def room(sec, decay, seed, predelay=.018):
    L = int(sec * SR); k = np.arange(L) / SR; r = np.random.default_rng(seed)
    ir = r.normal(0, 1, (L, 2)) * np.exp(-k * decay)[:, None]
    # darker tail
    for c in range(2):
        X = rfft(ir[:, c]); f = np.fft.rfftfreq(L, 1 / SR); X *= 1 / (1 + (f / 5000) ** 2); ir[:, c] = irfft(X, L)
    ir[:int(predelay * SR)] = 0
    return ir / np.sqrt((ir ** 2).sum(0))
def fit(x):
    o = np.zeros((n, 2)); o[:min(n, len(x))] = x[:n]; return o
# ---- voice: EQ + compression in ffmpeg, then per-character pan/room
vp = '/tmp/_vproc.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', P['voice'], '-af',
    'highpass=f=75,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=380:t=q:w=1.4:g=-2.5,equalizer=f=3200:t=q:w=1.2:g=3,'
    'treble=g=2.5:f=8000,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3.5:attack=5:release=90:makeup=3,'
    'aresample=48000', '-ac', '2', vp], check=True)
V = fit(load(vp)); T = json.load(open(P['timing']))
dry = np.zeros((n, 2)); send = np.zeros((n, 2)); env = np.zeros(n)
PAN = P.get('pan', {}); VERB = P.get('verb', {'nar': .10})
for l in T['lines']:
    a, b = int(max(0, l['start'] - .05) * SR), min(n, int((l['end'] + .25) * SR))
    seg = V[a:b].copy(); p = PAN.get(l['who'], 0.0); w = VERB.get(l['who'], .2)
    seg[:, 0] *= np.sqrt((1 - p) / 2) * 1.414; seg[:, 1] *= np.sqrt((1 + p) / 2) * 1.414
    dry[a:b] += seg; send[a:b] += seg * w; env[a:b] = 1
VOX = dry + conv(send, room(1.2, 4.2, 11)) * 1.0
# smooth duck envelope (attack 60ms, release 400ms)
e = np.zeros(n); s = 0
for i in range(0, n, 480):
    tgt = env[i]; s += (tgt - s) * (.6 if tgt > s else .12); e[i:i + 480] = s
# ---- music
M = fit(load(P['music'])) * db(P.get('music_db', -10)) * (1 - P.get('duck', .72) * e)[:, None]
# ---- beds
BED = np.zeros((n, 2))
for bd in P.get('beds', []):
    x = load(bd['file']); s0, e0 = int(bd['start'] * SR), min(n, int(bd['end'] * SR)); L = e0 - s0
    if L <= 0: continue
    y = np.tile(x, (L // len(x) + 1, 1))[:L]; f = int(bd.get('fade', .6) * SR); r = np.ones(L)
    f = min(f, L // 2); r[:f] = np.linspace(0, 1, f); r[L - f:] = np.linspace(1, 0, f)
    BED[s0:e0] += y * r[:, None] * db(bd.get('gain_db', -14))
BED *= (1 - P.get('bed_duck', .5) * e)[:, None]
# ---- hits + sfx
HIT = np.zeros((n, 2)); HSEND = np.zeros((n, 2))
if P.get('sfx'): sx = fit(load(P['sfx'])) * db(P.get('sfx_db', -5)); HIT += sx; HSEND += sx * .25
for h in P.get('hits', []):
    x = load(h['file']); s0 = int(h['t'] * SR)
    if s0 >= n or s0 < 0: continue
    e0 = min(n, s0 + len(x)); y = x[:e0 - s0] * db(h.get('gain_db', -6)); p = h.get('pan', 0)
    y = y * np.array([np.sqrt((1 - p) / 2), np.sqrt((1 + p) / 2)]) * 1.414
    HIT[s0:e0] += y; HSEND[s0:e0] += y * h.get('verb', .2)
FX = HIT + conv(HSEND, room(1.6, 3.5, 12))
mix = VOX + M + BED + FX
sf.write('/tmp/_rich_raw.wav', (mix / max(1, np.max(np.abs(mix)) * 1.05)).astype(np.float32), SR)
# master: glue comp + 2-pass loudnorm
j = subprocess.run(['ffmpeg', '-hide_banner', '-i', '/tmp/_rich_raw.wav', '-af', 'acompressor=threshold=-14dB:ratio=2:attack=20:release=200,loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(j[j.rfind('{'):j.rfind('}') + 1])
af = ('acompressor=threshold=-14dB:ratio=2:attack=20:release=200,loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true,alimiter=limit=0.8').format(**js)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_rich_raw.wav', '-af', af, '-ar', str(SR), sys.argv[2]], check=True)
print('rich mix ->', sys.argv[2])
# loudnorm in linear mode can overshoot; measure and trim to -14 LUFS with a hard ceiling
import re, shutil
o = subprocess.run(['ffmpeg', '-i', sys.argv[2], '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]); g = -14.0 - I
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[2], '-af', f'volume={g:.2f}dB,alimiter=limit=0.82:level=false', '/tmp/_rich_trim.wav'], check=True)
shutil.move('/tmp/_rich_trim.wav', sys.argv[2]); print('trimmed', round(g, 2), 'dB')

#!/usr/bin/env python3
"""Layered story mix. usage: mix_story.py <sound_plan.json> <out.wav>
plan = {"duration": s, "voice": "voice/vo.wav",
        "beds": [{"file": "sfxlib/ocean.wav", "start": 0, "end": 12, "gain_db": -6, "fade": 1.0}],
        "hits": [{"file": "sfxlib/boom.wav", "t": 4.6, "gain_db": -3}]}
Beds loop to fill their span, crossfade in/out, and duck 6 dB under the voice. Master -14 LUFS, peak -1 dBTP."""
import json, sys, subprocess, numpy as np, soundfile as sf
SR = 48000
def load(p):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(a, np.float32).copy()
P = json.load(open(sys.argv[1])); n = int(P['duration'] * SR); out_bed = np.zeros(n); out_hit = np.zeros(n)
voice = load(P['voice'])[:n]; voice = np.pad(voice, (0, n - len(voice)))
db = lambda g: 10 ** (g / 20)
for b in P.get('beds', []):
    x = load(b['file']); s, e = int(b['start'] * SR), min(n, int(b['end'] * SR)); L = e - s
    if L <= 0 or len(x) == 0: continue
    reps = int(np.ceil(L / len(x))) + 1; y = np.tile(x, reps)[:L]
    f = int(b.get('fade', 1.0) * SR); f = min(f, L // 2)
    if f > 0: y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    out_bed[s:e] += y * db(b.get('gain_db', -8))
for h in P.get('hits', []):
    x = load(h['file']); s = int(h['t'] * SR); e = min(n, s + len(x))
    if s < n: out_hit[s:e] += x[:e - s] * db(h.get('gain_db', -4))
# duck beds under voice (smoothed envelope)
env = np.abs(voice); k = int(.25 * SR); env = np.convolve(env, np.ones(k) / k, 'same'); duck = 1 - .68 * np.clip(env / (env.max() * .15 + 1e-9), 0, 1)
mix = voice * 1.0 + out_bed * duck + out_hit
sf.write('/tmp/_mix_raw.wav', mix.astype(np.float32), SR)
import re as _re
m = subprocess.run(['ffmpeg', '-i', '/tmp/_mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_mix_raw.wav', '-af', af, '-ar', str(SR), sys.argv[2]], check=True)
print('mixed', sys.argv[2])

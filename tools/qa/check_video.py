#!/usr/bin/env python3
"""Funnyreels pre-post QA. usage: check_video.py <video.mp4> [--script script.txt] [--out dir]
Verdict BLOCK / FIX / PASS, written to <out>/qa.json + qa.md + contact sheet. Exit 1 on BLOCK."""
import sys, json, re, subprocess, argparse, os, difflib
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--script'); ap.add_argument('--out')
a = ap.parse_args(); V = a.video; OUT = a.out or os.path.splitext(V)[0] + '_qa'; os.makedirs(OUT, exist_ok=True)
R = []  # (level, item, evidence)
def add(level, item, ev): R.append((level, item, ev))
def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
# 1 format
pr = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', V]).stdout)
vs = [s for s in pr['streams'] if s['codec_type'] == 'video']; au = [s for s in pr['streams'] if s['codec_type'] == 'audio']
dur = float(pr['format']['duration'])
if not vs: add('BLOCK', 'video stream', 'none');
else:
    v = vs[0]; w, h = v['width'], v['height']; fps = eval(v['r_frame_rate'])
    add('PASS' if (w, h) == (1080, 1920) else 'BLOCK', 'vertical 1080x1920', f'{w}x{h}')
    add('PASS' if 23 <= fps <= 61 else 'FIX', 'frame rate', f'{fps:.2f}')
    add('PASS' if v.get('pix_fmt') == 'yuv420p' else 'FIX', 'pixel format yuv420p', v.get('pix_fmt'))
add('PASS' if 15 <= dur <= 90 else ('FIX' if dur <= 180 else 'BLOCK'), 'length 15-90 s (Shorts max 180)', f'{dur:.1f}s')
if not au: add('BLOCK', 'audio stream', 'none'); json.dump(R, open(OUT + '/qa.json', 'w')); print('BLOCK no audio'); sys.exit(1)
# 2 loudness
lo = run(['ffmpeg', '-nostats', '-i', V, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', lo)[-1]); TP = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', lo)[-1])
add('PASS' if -16.5 <= I <= -11.5 else 'FIX', 'loudness -14 LUFS (-16.5..-11.5)', f'{I} LUFS')
add('PASS' if TP <= -0.5 else 'FIX', 'true peak <= -0.5 dBFS', f'{TP} dBFS')
# 3 audio analysis: silence holes + background bed between speech
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, dtype=np.float32)
win = 1600; rms = np.array([np.sqrt(np.mean(pcm[i:i+win]**2) + 1e-12) for i in range(0, len(pcm) - win, win)]); db = 20*np.log10(rms)
holes = []; run_ = 0
for i, d in enumerate(db):
    if d < -55: run_ += 1
    else:
        if run_ >= 15: holes.append((round((i-run_)*.1, 1), round(i*.1, 1)))
        run_ = 0
if run_ >= 15: holes.append((round((len(db)-run_)*.1, 1), round(len(db)*.1, 1)))
add('PASS' if not holes else 'FIX', 'no dead-silent holes > 1.5 s', str(holes) if holes else 'none')
# speech via whisper
words = []; transcript = ''
try:
    from faster_whisper import WhisperModel
    m = WhisperModel('/home/claude/models/small' if os.path.isdir('/home/claude/models/small') else 'small', device='cpu', compute_type='int8', cpu_threads=2)
    segs, _ = m.transcribe(pcm, language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    for s in segs:
        transcript += s.text
        words += [(w.start, w.end, w.word) for w in s.words]
except Exception as e: add('FIX', 'transcription', f'failed: {e}')
if words:
    first = words[0][0]; add('PASS' if first <= 0.6 else 'FIX', 'voice starts in first 0.6 s (hook)', f'{first:.2f}s')
    sp = np.zeros(len(db), bool)
    for s, e, _ in words: sp[int(s*10):int(e*10)+1] = True
    gaps = db[(~sp) & (np.arange(len(db)) > 5) & (np.arange(len(db)) < len(db) - 5)]
    bed = float(np.median(gaps)) if len(gaps) else -99
    add('PASS' if bed > -42 else ('FIX' if bed > -55 else 'BLOCK'), 'background bed audible between lines (> -42 dB)', f'median {bed:.1f} dB in {len(gaps)/10:.1f}s of non-speech')
    if a.script:
        ref = re.sub(r'[^a-z0-9 ]', '', open(a.script).read().lower()).split(); hyp = re.sub(r'[^a-z0-9 ]', '', transcript.lower()).split()
        ratio = difflib.SequenceMatcher(None, ref, hyp).ratio()
        add('PASS' if ratio >= .9 else ('FIX' if ratio >= .75 else 'BLOCK'), 'voice says the script (word match)', f'{ratio*100:.0f}%')
# 4 picture: black / frozen / scene cuts
bd = run(['ffmpeg', '-i', V, '-vf', 'blackdetect=d=0.4:pix_th=0.06', '-an', '-f', 'null', '-']).stderr
blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', bd); blacks = [(float(x), float(y)) for x, y in blacks if not (float(x) < .3 or float(y) > dur - .5)]
add('PASS' if not blacks else 'FIX', 'no black frames mid-video', str(blacks) if blacks else 'none')
fz = run(['ffmpeg', '-i', V, '-vf', 'freezedetect=n=0.002:d=2.5', '-an', '-f', 'null', '-']).stderr
fr = re.findall(r'freeze_start: ([\d.]+)', fz); add('PASS' if not fr else 'FIX', 'no frozen picture > 2.5 s', ','.join(fr) if fr else 'none')
sc = run(['ffmpeg', '-i', V, '-vf', "select='gt(scene,0.1)',showinfo", '-an', '-f', 'null', '-']).stderr
cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', sc)]; pts = [0] + cuts + [dur]; longest = max(b - a_ for a_, b in zip(pts, pts[1:]))
cpm = len(cuts) / dur * 60
add('PASS' if cpm >= 12 else 'FIX', 'pacing >= 12 cuts/min', f'{cpm:.0f} cuts/min, {len(cuts)} cuts')
add('PASS' if longest <= 7 else 'FIX', 'no shot longer than 7 s', f'longest {longest:.1f}s')
# 5 contact sheet for the reviewers' eyes
ts = [0.2] + [dur*i/11 for i in range(1, 11)] + [dur-.3]
for i, t in enumerate(ts): run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', V, '-frames:v', '1', '-vf', 'scale=270:-1', f'{OUT}/f{i:02d}.png'])
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/f%02d.png', '-vf', 'tile=6x2', f'{OUT}/sheet.png'])
levels = [r[0] for r in R]; verdict = 'BLOCK' if 'BLOCK' in levels else 'FIX' if 'FIX' in levels else 'PASS'
md = [f'# QA {os.path.basename(V)}: **{verdict}**', '', '| result | check | evidence |', '|---|---|---|'] + [f'| {l} | {i} | {e} |' for l, i, e in R]
if transcript: md += ['', '**Heard:** ' + transcript.strip()]
open(OUT + '/qa.md', 'w').write('\n'.join(md)); json.dump({'verdict': verdict, 'checks': R, 'transcript': transcript, 'sheet': OUT + '/sheet.png'}, open(OUT + '/qa.json', 'w'), indent=1)
print('\n'.join(md)); sys.exit(1 if verdict == 'BLOCK' else 0)

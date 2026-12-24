"""Listening test: two speech checkers listen to every voice line of an episode and must write down the right words.
usage: hearcheck.py out.json slug1,slug2 [clips root, default /tmp/mw/cbaudio_cx]
Dec 24: found 'neither'->'Niza', 'this sweater'->'disveter', 'as France'->'as friends', 'first foot'->'first food', 'coal'->'call'.
A line passes when either checker gets 90%+ of the words. Numbers said as words and foreign words are listed, not failed."""
import sys, json, re, os, difflib, numpy as np, soundfile as sf, sherpa_onnx as S
OUT, SL, ROOT = sys.argv[1], [s for s in re.split(r'[ ,]+', sys.argv[2]) if s], (sys.argv[3] if len(sys.argv) > 3 else '/tmp/mw/cbaudio_cx')
M = os.environ.get('ASR', '/tmp/asr')
def mk(m):
    d = f'{M}/sherpa-onnx-whisper-{m}/{m}'
    return S.OfflineRecognizer.from_whisper(encoder=d + '-encoder.int8.onnx', decoder=d + '-decoder.int8.onnx', tokens=d + '-tokens.txt', num_threads=2, language='en', task='transcribe')
R = [mk('base.en'), mk('small.en')]
def hear(f, r):
    y, sr = sf.read(f, dtype='float32'); y = y if y.ndim == 1 else y.mean(1)
    y = np.concatenate([np.zeros(int(.3 * sr), np.float32), y, np.zeros(int(.6 * sr), np.float32)]); s = r.create_stream(); s.accept_waveform(sr, y); r.decode_stream(s); return s.result.text.strip()
# slang and names a machine spells its own way; they are written on screen
SAME = {'aye': 'i', 'numpty': '', 'numpti': '', 'numpy': '', 'yanupti': '', 'yule': '', 'ulads': 'lads', 'nein': '', 'yanumpty': ''}
n = lambda t: [w for w in (SAME.get(w, w) for w in re.sub(r'[^a-z ]', '', t.lower().replace('-', ' ')).split()) if w]
NUM = set('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand thirteenth thirtieth'.split())
res, bad = [], 0
for s in SL:
    for i, l in enumerate(json.load(open(f'eps/{s}.json'))['lines']):
        w = re.sub(r'\[[^\]]*\]', '', l.get('tts') or l['text']); f = f'{ROOT}/{s}/line{i:02d}.wav'
        if not os.path.exists(f): res.append(dict(slug=s, line=i, who=l['who'], verdict='NO CLIP', want=w)); bad += 1; continue
        h = [hear(f, r) for r in R]; sc = max(difflib.SequenceMatcher(None, n(w), n(x)).ratio() for x in h)
        v = 'ok' if sc >= .9 else ('check by ear: has a number' if NUM & set(n(w)) else 'foreign words, on screen' if re.search(r'pair no-el|vye-nahkts|\bfeliz\b|\bbuon\b', w) else 'NOT UNDERSTOOD'); bad += v == 'NOT UNDERSTOOD'
        res.append(dict(slug=s, line=i, who=l['who'], verdict=v, score=round(sc, 2), want=w.strip(), heard=h)); print(v, s, i, l['who'], round(sc, 2), '|', w.strip(), '|', h[1], flush=True)
json.dump(dict(lines=len(res), not_understood=bad, results=res), open(OUT, 'w'), indent=1, ensure_ascii=False); print('LINES', len(res), 'NOT UNDERSTOOD', bad)

"""Two free speech checkers listen to one line and write down what they heard. Used by act.py, plain.py, calm.py and story.py.
Models: sherpa-onnx whisper base.en + small.en, unpacked in $ASR (default /tmp/asr), same as hearcheck.py."""
import re, os, difflib, numpy as np, soundfile as sf, sherpa_onnx as S
M = os.environ.get('ASR', '/tmp/asr')
def mk(m):
    d = f'{M}/sherpa-onnx-whisper-{m}/{m}'
    return S.OfflineRecognizer.from_whisper(encoder=d + '-encoder.int8.onnx', decoder=d + '-decoder.int8.onnx', tokens=d + '-tokens.txt', num_threads=2, language='en', task='transcribe')
R = [mk('base.en'), mk('small.en')]
def hear(f, r):
    y, sr = sf.read(f, dtype='float32'); y = y if y.ndim == 1 else y.mean(1)
    y = np.concatenate([np.zeros(int(.3 * sr), np.float32), y, np.zeros(int(.6 * sr), np.float32)]); s = r.create_stream(); s.accept_waveform(sr, y); r.decode_stream(s); return s.result.text.strip()
n = lambda t: re.sub(r'[^a-z ]', '', re.sub(r'\[[^\]]*\]', '', t).lower().replace('-', ' ')).split()
def sc(want, heard): return difflib.SequenceMatcher(None, n(want), n(heard)).ratio()

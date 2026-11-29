"""Kokoro voice per line + estimated word timings (no transcription model available offline).
Writes <reel>/voice/vo.wav (48k) and voice/timing.json in edit-video's format."""
import sys, json, importlib.util, pathlib, re, glob
import numpy as np, soundfile as sf, kokoro_onnx
reel = pathlib.Path(sys.argv[1]); speed = float(sys.argv[2]) if len(sys.argv) > 2 else 1.1
spec = importlib.util.spec_from_file_location('spec', reel/'spec.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
vfile = glob.glob('/root/.cache/hyperframes/tts/voices/*')[0]
K = kokoro_onnx.Kokoro('/root/.cache/hyperframes/tts/models/kokoro-v1.0.onnx', vfile)
SR = 24000; OUT_SR = 48000; AT, GAP, TAIL = 0.06, float(__import__("os").environ.get("GAP","0.14")), 0.6
said = getattr(m, 'SPOKEN', {})
def phon_len(w):
    try: return max(1, len(K.tokenizer.phonemize(w, 'en-us').replace(' ', '')))
    except Exception: return max(1, len(re.sub(r'[^a-z]', '', w.lower())))
def speech_segments(a, thr_db=-38, min_gap=0.07):
    hop = int(SR*0.01); e = np.array([np.sqrt(np.mean(a[i:i+hop]**2)+1e-12) for i in range(0, len(a)-hop, hop)])
    on = 20*np.log10(e) > thr_db; segs=[]; i=0; n=len(on)
    while i < n:
        if on[i]:
            j=i
            while j<n and on[j]: j+=1
            segs.append([i*0.01, j*0.01]); i=j
        else: i+=1
    merged=[]
    for s in segs:
        if merged and s[0]-merged[-1][1] < min_gap: merged[-1][1]=s[1]
        else: merged.append(s)
    return merged
voice = m.VOICES['host']; parts=[]; t=AT; lines=[]
for li, text in enumerate(m.LINES):
    voice = m.VOICES['host']; vk='host'
    if isinstance(text, tuple): vk=text[0]; voice, text = m.VOICES[text[0]], text[1]
    words = text.split()
    spoken_text = ' '.join(said.get(w.strip('.,!?:;"'), w) + (w[-1] if w[-1] in '.,!?:;' and w.strip('.,!?:;"') in said else '') for w in words)
    pf=getattr(m,'PITCH',{}).get(vk,1.0)
    a, sr = K.create(spoken_text, voice=voice, speed=speed/pf if pf!=1 else speed, lang='en-us'); a = np.asarray(a, dtype=np.float32)
    if pf!=1: a = np.interp(np.arange(0,len(a),pf), np.arange(len(a)), a).astype(np.float32)
    # trim
    nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0]-240): nz[-1]+480]
    a = a / (np.sqrt(np.mean(a**2))+1e-9) * 10**(-21/20)
    segs = speech_segments(a)
    # chunks split at punctuation
    chunks=[[]]
    for wi, w in enumerate(words):
        chunks[-1].append(wi)
        if w[-1] in ',.?!:;' and wi < len(words)-1: chunks.append([])
    weights = [phon_len(said.get(w.strip('.,!?:;"'), w)) for w in words]
    if len(segs) != len(chunks):
        segs = [[segs[0][0], segs[-1][1]]] if segs else [[0, len(a)/SR]]; chunks=[list(range(len(words)))]
    wt=[None]*len(words)
    for seg, ch in zip(segs, chunks):
        tot = sum(weights[i] for i in ch); cur = seg[0]; span = seg[1]-seg[0]
        for i in ch:
            d = span*weights[i]/tot; wt[i] = {'w': words[i], 's': round(t+cur, 3), 'e': round(t+cur+d, 3)}; cur += d
    dur = len(a)/SR
    lines.append({'text': text, 'start': round(t, 3), 'end': round(t+dur, 3), 'words': wt})
    ex=getattr(m,'PAUSE',{}).get(li,0)
    parts.append(a); t += dur + GAP + ex
    parts.append(np.zeros(int((GAP+ex)*SR), np.float32))
audio = np.concatenate([np.zeros(int(AT*SR), np.float32)] + parts[:-1] + [np.zeros(int(TAIL*SR), np.float32)])
(reel/'voice').mkdir(exist_ok=True)
sf.write(str(reel/'voice/vo24.wav'), audio, SR)
import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',str(reel/'voice/vo24.wav'),'-af',__import__('os').environ.get('VFX','anull'),'-ar','48000',str(reel/'voice/vo.wav')], check=True)
json.dump({'duration': round(len(audio)/SR, 3), 'lines': lines}, open(reel/'voice/timing.json','w'), indent=1)
print('duration', round(len(audio)/SR, 2), 'words', sum(len(l['words']) for l in lines))

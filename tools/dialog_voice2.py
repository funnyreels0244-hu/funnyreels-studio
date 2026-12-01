# dialogue voices v2 (humanized narrator: sentence chunks, speed/pitch drift, natural pauses, breaths):
import re
# dialogue voices: per-character Kokoro voice + pitch-up (cartoon), per-line speed, silent beats, fx
import sys,json,importlib.util,pathlib,glob,subprocess,numpy as np,soundfile as sf,kokoro_onnx
ep=pathlib.Path(sys.argv[1]);sp=importlib.util.spec_from_file_location('s',ep/'spec.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
import os as _os;_C=next(d for d in ['/root/.cache/hyperframes/tts',_os.path.expanduser('~/.cache/hyperframes/tts')] if _os.path.exists(d+'/models/kokoro-v1.0.onnx'));K=kokoro_onnx.Kokoro(_C+'/models/kokoro-v1.0.onnx',glob.glob(_C+'/voices/*')[0])
SR=24000;rng=np.random.default_rng(4);t=0.05;parts=[np.zeros(int(.05*SR),np.float32)];lines=[]
def muffle(a):  # chewing: lowpass-ish moving average + slight wobble
    k=np.ones(9)/9;b=np.convolve(a,k,'same');w=1+.25*np.sin(np.arange(len(b))/SR*2*np.pi*7);return (b*w).astype(np.float32)
for who,text,pre,speed,fx in m.LINES:
    voice,pitch=m.CAST[who]
    if pre>0: parts.append(np.zeros(int(pre*SR),np.float32));t+=pre
    HUM=who in getattr(m,'HUMAN',[])
    chunks=[c for c in re.findall(r'[^.,?!]+[.,?!]*',text) if c.strip()] if HUM else [text]
    seg=[]
    if HUM and t>.3 and pre>=.2:  # quiet breath before a new beat
        b=rng.normal(0,1,int(.32*SR));B=np.fft.rfft(b);f=np.fft.rfftfreq(len(b),1/SR);B[(f<350)|(f>2600)]=0;b=np.fft.irfft(B,len(b))
        k=np.arange(len(b))/SR;b=b*np.minimum(1,k/.14)*np.minimum(1,(.32-k)/.16);b=b/np.max(np.abs(b))*.012;seg.append(b.astype(np.float32))
    for ci,c in enumerate(chunks):
        sp=speed*(rng.uniform(.95,1.05) if HUM else 1);pi=pitch*(rng.uniform(.985,1.015) if HUM else 1)
        a,_=K.create(c.strip(),voice=voice,speed=sp/pi,lang='en-us');a=np.asarray(a,np.float32)
        nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-200):nz[-1]+400]
        a=np.interp(np.arange(0,len(a),pi),np.arange(len(a)),a).astype(np.float32)
        a=a/(np.sqrt(np.mean(a**2))+1e-9)*10**((-20+(rng.uniform(-1.2,.6) if HUM else 0))/20);seg.append(a)
        if ci<len(chunks)-1:
            e=c.strip()[-1];gap={',':.13,'.':.30,'?':.34,'!':.28}.get(e,.08)*rng.uniform(.85,1.2);seg.append(np.zeros(int(gap*SR),np.float32))
    a=np.concatenate(seg)
    if fx=='muffle':a=muffle(a)
    d=len(a)/SR;ws=text.split();L=sum(len(w) for w in ws);c=t;words=[]
    for w in ws:
        dd=d*len(w)/L;words.append({'w':w,'s':round(c,3),'e':round(c+dd*.92,3)});c+=dd
    lines.append({'who':who,'text':text,'start':round(t,3),'end':round(t+d,3),'words':words})
    parts.append(a);t+=d+.12;parts.append(np.zeros(int(.12*SR),np.float32))
parts.append(np.zeros(int(.6*SR),np.float32));au=np.concatenate(parts)
(ep/'voice').mkdir(exist_ok=True);sf.write(str(ep/'voice/vo24.wav'),au,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(ep/'voice/vo24.wav'),'-ar','48000',str(ep/'voice/vo.wav')],check=True)
json.dump({'duration':round(len(au)/SR,3),'lines':lines},open(ep/'voice/timing.json','w'),indent=1)
print('dur',round(len(au)/SR,2))

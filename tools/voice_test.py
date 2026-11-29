import numpy as np, kokoro_onnx, glob, sys
K=kokoro_onnx.Kokoro('/root/.cache/hyperframes/tts/models/kokoro-v1.0.onnx',glob.glob('/root/.cache/hyperframes/tts/voices/*')[0])
vs=[v for v in K.get_voices() if v[:2] in ('am','bm')];print('voices',vs)
txt='He sold ice where it never snows. Garbage made him rich. The whole town thinks he has lost it. Ice? In the tropics? Good luck, genius.'
def f0(a,sr=24000):
    fr=int(.04*sr);hop=int(.01*sr);out=[]
    for i in range(0,len(a)-fr,hop):
        x=a[i:i+fr];x=x-x.mean()
        if np.sqrt((x**2).mean())<.02:continue
        c=np.correlate(x,x,'full')[fr-1:];lo,hi=int(sr/300),int(sr/70)
        k=lo+np.argmax(c[lo:hi])
        if c[k]>.4*c[0]:out.append(sr/k)
    return np.array(out)
for v in vs:
    a,sr=K.create(txt,voice=v,speed=1.3,lang='en-us');p=f0(np.asarray(a))
    st=12*np.log2(p/np.median(p))
    print(f'{v:12s} dur {len(a)/sr:5.2f}s  median {np.median(p):5.0f}Hz  pitch-range(p10-p90) {np.percentile(st,90)-np.percentile(st,10):4.1f} st  std {st.std():4.2f}')

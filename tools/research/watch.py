import cv2,sys,json,os,subprocess,numpy as np
from faster_whisper import WhisperModel
k,n=int(sys.argv[1]),int(sys.argv[2]); L=json.load(open('list.json'))[k::n]; os.makedirs('out',exist_ok=True); wm=WhisperModel('small.en',device='cpu',compute_type='int8')
for m in L:
    i=m['id']; p=f'{i}.mp4'; o=f'out/{i}'
    if subprocess.run(['curl','-sfL','-m','120','-o',p,m['url']]).returncode: print('no',i); continue
    v=cv2.VideoCapture(p); fps=v.get(5) or 30; N=int(v.get(7)); T=N/fps
    ts=[0.03,.5,1,1.5,2,3,4,5,6,7,8,10]; a=12 if T>14 else 10; ts+=[a+(T-a-.3)*q/11 for q in range(12)]; want={int(min(t,T-.1)*fps):q for q,t in enumerate(ts)}; W,H=168,298; S=np.zeros((2*H,12*W,3),np.uint8); dif=[]; prev=None; j=0
    while True:
        ok=v.grab()
        if not ok: break
        if j in want or j%3==0:
            _,f=v.retrieve(); g=cv2.cvtColor(cv2.resize(f,(54,96),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(int)
            if prev is not None: dif.append((round(j/fps,2),round(float(abs(g-prev).mean()),1)))
            prev=g
            if j in want:
                q=want[j]; t=ts[q]; f=cv2.resize(f,(W-2,H-2),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{t:.1f}',(4,H-8),0,.45,(0,0,0),3); cv2.putText(f,f'{t:.1f}',(4,H-8),0,.45,(255,255,255),1); r,c=divmod(q,12); S[r*H:r*H+H-2,c*W:c*W+W-2]=f
        j+=1
    cv2.imwrite(o+'.jpg',S,[1,74]); subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ac','1','-ar','16000',f'{i}.wav'])
    seg,_=wm.transcribe(f'{i}.wav',word_timestamps=False,vad_filter=False); tr=[[round(s.start,1),round(s.end,1),s.text.strip()] for s in seg]
    import wave; w=wave.open(f'{i}.wav'); y=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; lv=[round(float(20*np.log10(np.sqrt((y[z:z+8000]**2).mean())+1e-6)),1) for z in range(0,len(y)-4000,8000)]
    cuts=[t for t,d in dif if d>22]; json.dump({'id':i,'T':round(T,2),'cap':m['cap'],'when':m['when'],'tr':tr,'cuts':cuts,'level':lv},open(o+'.json','w')); print(i,round(T,1),len(tr))

# mixt.sh <slug> <voices dir> <n> [d3]   full mix + how quiet + every line heard back from the finished sound
cd /home/claude/fr/clean; s=$1; W=/tmp/w_$s; D=${4:-eps/$s.3d.json}; mkdir -p $W; python3 tools/cb3d/prep2.py $2 $W/clips $3 >/dev/null 2>&1; python3 tools/cb3d/plan.py eps/$s.json $W/clips $W --d3=$D --preproc 2>&1 | grep -E "^total|rror" ; python3 tools/cb3d/stems2.py $W $D $W/clips | tail -1; bash ${MIXER:-tools/voiceab/mix2.sh} $W/voice.wav $W/music.wav $W/sfx.wav $W/final.wav | tail -1
python3 - $W 2>/dev/null <<'Q' | grep RES
import sys,json,subprocess; sys.path[:0]=['/tmp/asrpy','/home/claude/fr/clean/tools/accent']; import soundfile as sf, act as A, numpy as np; H=A.H
W=sys.argv[1]; subprocess.run(f'ffmpeg -v error -y -i {W}/final.wav -ac 1 -ar 16000 {W}/f16.wav',shell=True); y,sr=sf.read(f'{W}/f16.wav',dtype='float32'); L=json.load(open(f'{W}/plan.json'))
r=np.array([20*np.log10(np.sqrt((y[i:i+640]**2).mean())+1e-6) for i in range(0,len(y)-640,160)]); print('RES total',L['total'],'quiet %.2f'%np.mean(r<np.quantile(r,.95)-25),'words/s %.2f'%(sum(len(l['text'].split()) for l in L['lines'] if not l.get('drop'))/L['total']))
for l in L['lines']:
    if l.get('drop'): continue
    a=max(0,l['start']-.3); b=l['end']+.3; f=f'{W}/_p.wav'; sf.write(f,y[int(a*sr):int(b*sr)],sr); h=[H.hear(f,m) for m in H.R]; s=max(A.same(l['text'],x) for x in h)
    if s<.8: print('RES bad',l['i'],l['text'],round(s,2),h)
Q

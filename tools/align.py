# fix word timings in <ep>/voice/timing.json using faster-whisper on vo.wav
import json,sys,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
ep=sys.argv[1];p=ep+'/voice/timing.json';T=json.load(open(p))
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ep+'/voice/vo.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
m=WhisperModel('/home/claude/models/small',device='cpu',compute_type='int8',cpu_threads=4)
segs,_=m.transcribe(pcm,language='en',word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
H=[w for s in segs for w in s.words];n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
ours=[w for l in T['lines'] for w in l['words']]
print('heard:',' '.join(w.word.strip() for w in H))
sm=difflib.SequenceMatcher(None,[n(w['w']) for w in ours],[n(w.word) for w in H],autojunk=False);hit=0
for a,b,k in sm.get_matching_blocks():
    for i in range(k):
        o=ours[a+i];h=H[b+i];o['s']=round(h.start,3);o['e']=round(h.end,3);hit+=1
for l in T['lines']:  # keep words inside line bounds and ordered
    for w in l['words']:w['s']=max(w['s'],l['start']);w['e']=min(max(w['e'],w['s']+.05),l['end'])
json.dump(T,open(p,'w'),indent=1);print('matched',hit,'/',len(ours))

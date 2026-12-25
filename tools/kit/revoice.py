# after lines are added or moved: keep every voice whose line did not change, print the ones to record
import json,sys,os,shutil,glob
s=sys.argv[1]; O=[(l['who'],l['text']) for l in json.load(open(f'/tmp/old_{s}.json'))['lines']]; N=[(l['who'],l['text']) for l in json.load(open(f'eps/{s}.json'))['lines']]; d=f'/tmp/story/{s}'; b=d+'_old'; shutil.rmtree(b,ignore_errors=True); shutil.move(d,b); os.makedirs(d); need=[]
for i,l in enumerate(N):
    if l in O: shutil.copy(f'{b}/line{O.index(l):02d}.wav',f'{d}/line{i:02d}.wav')
    else: need.append(i)
print(','.join(map(str,need)))

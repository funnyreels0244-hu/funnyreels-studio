import numpy as np, soundfile as sf, json, sys
sr=48000; T=json.load(open(sys.argv[1])); dur=T['duration']+0.5; L=T['lines']
bpm=116; beat=60/bpm; n=int(dur*sr); out=np.zeros(n)
rng=np.random.default_rng(7)
def ks(freq,length,decay=.996):
    N=int(sr/freq); buf=rng.uniform(-1,1,N); y=np.zeros(int(length*sr))
    for i in range(len(y)):
        y[i]=buf[i%N]; buf[i%N]=decay*.5*(buf[i%N]+buf[(i+1)%N])
    return y
cache={}
def pluck(f,l=.5):
    k=(round(f,1),l)
    if k not in cache: cache[k]=ks(f,l)
    return cache[k]
def add(x,t,g):
    i=int(t*sr); j=min(n,i+len(x))
    if i<n: out[i:j]+=x[:j-i]*g
mid=lambda m:440*2**((m-69)/12)
prog=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]  # C G Am F
import os
_s=os.environ.get('SAD');sad=(L[int(_s.split(',')[0])]['start'],L[int(_s.split(',')[1])]['start']) if _s else (-1,-1)
lift=L[int(os.environ.get('LIFT','18'))]['start']
def gain(t):
    g=1.0
    if sad[0]<=t<sad[1]: g=.45
    if t>=lift: g=1.25
    return g
t=0;b=0
while t<dur:
    ch=prog[(b//4)%4]; g=gain(t)
    # bass on beats 1 and 3
    if b%2==0: add(pluck(mid(ch[0]-24),.45),t,.55*g)
    # arpeggio eighths
    for e in range(2):
        tt=t+e*beat/2; note=ch[(b*2+e)%3]
        if not (sad[0]<=tt<sad[1] and e==1): add(pluck(mid(note),.35),tt,.14*g)
    # kick on 1,3 ; light hat on offbeats (dropped in the sad part)
    if b%2==0 and not sad[0]<=t<sad[1]:
        k=np.arange(int(.18*sr))/sr; add(np.sin(2*np.pi*(55+90*np.exp(-k*30))*k)*np.exp(-k*14),t,.6*g)
    if not sad[0]<=t<sad[1]:
        h=rng.uniform(-1,1,int(.05*sr))*np.exp(-np.arange(int(.05*sr))/sr*90); h=np.diff(h,prepend=0); add(h,t+beat/2,.05*g)
    t+=beat;b+=1
out=out/np.max(np.abs(out))*.8
fade=int(.4*sr); out[-fade:]*=np.linspace(1,0,fade)
sf.write(sys.argv[2],out,sr); print('music',round(dur,2),'s')

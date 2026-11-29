"""Middle-Eastern groove bed: darbuka (maqsum), oud melody in Hijaz, bass drone, pad, riq.
usage: music_maqsum.py <timing.json> <out.wav> [bpm]   (energy dips on narrator-only stretches handled by mixer ducking)"""
import numpy as np, soundfile as sf, json, sys
sr=48000; T=json.load(open(sys.argv[1])); dur=T['lines'][-1]['end']+2.5; bpm=float(sys.argv[3]) if len(sys.argv)>3 else 104
n=int(dur*sr); L=np.zeros(n); R=np.zeros(n); rng=np.random.default_rng(7)
beat=60/bpm; bar=beat*4
def tt(l): return np.arange(int(l*sr))/sr
def put(x,t,g=1.,pan=0.):
    i=int(t*sr)
    if i>=n: return
    j=min(n,i+len(x)); L[i:j]+=x[:j-i]*g*(1-pan)*.5*2**.5; R[i:j]+=x[:j-i]*g*(1+pan)*.5*2**.5
def noise(l): return rng.uniform(-1,1,int(l*sr))
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
# drums
def doum():
    k=tt(.45); f=95*np.exp(-k*9)+62; return (np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-k*7)+.15*bp(noise(.45),80,400)*np.exp(-k*30))
def tek():
    k=tt(.12); return bp(noise(.12),2500,9000)*np.exp(-k*55)*.9+np.sin(2*np.pi*1900*k)*np.exp(-k*80)*.3
def ka():
    k=tt(.08); return bp(noise(.08),1500,6000)*np.exp(-k*70)*.5
def riq():
    k=tt(.25); x=sum(np.sin(2*np.pi*f*k+rng.uniform(0,6)) for f in (5300,6900,8200,9700))*.25; return (x+bp(noise(.25),6000,12000)*.6)*np.exp(-k*16)*.35
# oud: Karplus-Strong with body resonance
def oud(f,l=.9):
    N=int(sr/f); buf=rng.uniform(-1,1,N); buf=bp(np.tile(buf,4),f*.5,f*12)[:N]; out=np.zeros(int(l*sr))
    for i in range(len(out)):
        out[i]=buf[i%N]; buf[i%N]=.5*(buf[i%N]+buf[(i+1)%N])*.996
    k=tt(l); body=np.sin(2*np.pi*f*k)*np.exp(-k*6)*.25
    return (out+body)*np.minimum(1,k*400)
def pad(f,l):
    k=tt(l); x=sum(np.sin(2*np.pi*f*h*k*(1+.002*np.sin(2*np.pi*.3*k+h)))/h**1.4 for h in range(1,7))
    return x*np.minimum(1,k/1.5)*np.minimum(1,(l-k)/1.5)*.12
D=220*2**(-5/12)  # D3 ~146.8
HIJ=[0,1,4,5,7,8,10,12]   # D hijaz: D Eb F# G A Bb C D
def note(deg,oct=0): s=HIJ[deg%8]+12*(deg//8)+12*oct; return D*2**(s/12)
# maqsum: D T - T D - T -   (8 eighths)
PAT=[('D',0),('T',.5),('T',1.5),('D',2),('T',3)]
nbar=int(dur/bar)+1
lines=T['lines']
quiet_until=0.0
MEL=[[4,5,4,2,1,2,0,0],[0,1,2,4,5,4,2,1],[7,5,4,5,4,2,1,0],[2,4,5,7,5,4,2,0]]
for b in range(nbar):
    t0=b*bar
    for typ,p in PAT:
        put(doum() if typ=='D' else tek(), t0+p*beat, .55 if typ=='D' else .32, -.1 if typ=='D' else .15)
    for e in range(8):
        if e%2: put(ka(),t0+e*beat/2+.01,.18,.3)
    for s in range(16):
        if s%4==2 or rng.random()<.25: put(riq(),t0+s*beat/4,.5 if s%4==2 else .25,.4)
    # drone bass + pad every 2 bars
    if b%2==0:
        k=tt(bar*2); bass=(np.sin(2*np.pi*D/2*k)+.4*np.sin(2*np.pi*D*k))*np.minimum(1,k*8)*np.exp(-k*.6)*.22
        put(bass,t0,1,0); put(pad(D,bar*2)+pad(D*1.5,bar*2),t0,.8,0)
    # oud riff (sparser to leave room for voice)
    m=MEL[(b//2)%4]
    for e,deg in enumerate(m):
        if (b%2==1 and e>=4): continue
        if rng.random()<.15: continue
        put(oud(note(deg,1) if deg<8 else note(deg-8,2),.7),t0+e*beat/2,.28,.25*np.sin(e))
# master bus: glue + simple stereo room
mix=np.stack([L,R],1)
ir_l=int(1.1*sr); k=np.arange(ir_l)/sr; ir=np.random.default_rng(3).normal(0,1,(ir_l,2))*np.exp(-k*5.5)[:,None]*.06; ir[0]=1
from numpy.fft import rfft,irfft
N2=1<<int(np.ceil(np.log2(n+ir_l)))
wet=np.stack([irfft(rfft(mix[:,c],N2)*rfft(ir[:,c],N2),N2)[:n] for c in range(2)],1)
out=np.tanh(wet*1.3); out=out/np.max(np.abs(out))*.9
fade=np.minimum(1,np.arange(n)/sr/.8)[:,None]*np.minimum(1,(n-np.arange(n))/sr/1.5)[:,None]
sf.write(sys.argv[2],out*fade,sr); print('maqsum',round(dur,1),'s',bpm,'bpm')

import numpy as np, soundfile as sf
# code-made sfx for the iso demo: block thuds, whoosh, rising count ticks, riser, boom, soft shimmer
sr=48000; dur=9.5; n=int(dur*sr); out=np.zeros(n); rng=np.random.default_rng(5)
def add(x,t,g):
    i=int(t*sr); j=min(n,i+len(x))
    if 0<=i<n: out[i:j]+=x[:j-i]*g
def tt(l): return np.arange(int(l*sr))/sr
def thud(f=90):
    k=tt(.22); return np.sin(2*np.pi*(f+80*np.exp(-k*40))*k)*np.exp(-k*18)+.25*rng.uniform(-1,1,len(k))*np.exp(-k*60)
def tick(f):
    k=tt(.07); return (np.sin(2*np.pi*f*k)+.4*np.sin(2*np.pi*2*f*k))*np.exp(-k*55)
def lp(x,a):
    y=np.zeros_like(x); s=0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def whoosh(l=.5):
    k=tt(l); w=rng.uniform(-1,1,len(k)); env=np.sin(np.pi*k/l)**2
    return lp(w,.08)*env*3
# block drops (same schedule as the picture: t = .55 + k*.13, landing ~ +.3s)
for k in range(18):
    add(thud(80+k*4),.55+k*.13+.3,.5)
add(whoosh(.45),4.35,.9)
# count ticks: follow the eased counter 0->130 between 4.55 and 7.35, a tick every 5 tons, pitch rising
CS,CE=4.55,7.35
def eio(t): t=min(max(t,0),1); return 4*t**3 if t<.5 else 1-(-2*t+2)**3/2
last=0
for i in range(1,1600):
    t=CS+(CE-CS)*i/1600; v=round(eio((t-CS)/(CE-CS))*130)
    if v//5>last//5:
        last=v; p=v/130; add(tick(330*2**(p*1.6)),t,.35+.3*p)
# riser under the count (filtered noise + rising tone)
k=tt(CE-CS); r=lp(rng.uniform(-1,1,len(k)),.05)*2; f=110*2**(k/(CE-CS)*2.2)
riser=(r+.5*np.sin(2*np.pi*np.cumsum(f)/sr))*(k/(CE-CS))**2
add(riser,CS,.55)
# boom on landing
k=tt(1.4); boom=np.sin(2*np.pi*(45+70*np.exp(-k*12))*k)*np.exp(-k*3.5)+.6*lp(rng.uniform(-1,1,len(k)),.2)*np.exp(-k*9)
add(boom,CE,1.0)
# soft shimmer (kept mellow, not a high ding)
k=tt(1.2); sh=sum(np.sin(2*np.pi*f*k+i)*np.exp(-k*3) for i,f in enumerate([880,1108,1320]))/3
add(sh,CE+.02,.18)
out=out/np.max(np.abs(out))*.9
sf.write('/home/claude/studio/work/iso-demo/sfx.wav',out,sr); print('ok')

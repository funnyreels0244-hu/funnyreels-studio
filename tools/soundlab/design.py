import sys,json,numpy as np,soundfile as sf; sys.path[:0]=['/tmp/tag','/home/claude/fr/clean/tools/cb3d']
from scipy.signal import lfilter,butter,sosfilt
from tag import tag
SR=48000
def bn(n,r,lo,hi):
    X=np.fft.rfft(r.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); X*=1/(1+(lo/np.maximum(f,1))**4)*1/(1+(f/hi)**4); y=np.fft.irfft(X,n); return y/(np.abs(y).max()+1e-9)
def svf(x,fc,q):   # sweeping band-pass
    import math
    lo=bd=0.0; o=np.empty(len(x)); k=1/q
    for i in range(len(x)):
        g=2*math.sin(math.pi*min(fc[i],SR/6.5)/SR); lo+=g*bd; hi=x[i]-lo-k*bd; bd+=g*hi; o[i]=bd
    return o
def N(y): return y/(np.abs(y).max()+1e-9)
def whoosh(p,r):
    n=int(p['d']*SR); u=np.linspace(0,1,n); fc=np.exp(np.interp(u,(0,p['pk'],1),np.log((p['f0'],p['f1'],p['f2'])))); x=r.standard_normal(n); a=np.where(u<p['pk'],(u/p['pk'])**p['up'],((1-u)/(1-p['pk']))**p['dn'])
    y=N(svf(x,fc,p['q']))+p['b']*N(svf(r.standard_normal(n),fc*.35,1.0)); return N(y*a)
def P_whoosh(r): return dict(d=r.uniform(.3,.75),pk=r.uniform(.35,.7),f0=r.uniform(150,500),f1=r.uniform(700,3500),f2=r.uniform(150,900),q=r.uniform(.7,3),up=r.uniform(1,3),dn=r.uniform(1,3),b=r.uniform(0,.6))
def crunch(p,r):
    n=int(.95*SR); y=np.zeros(n)
    for k in range(int(p['c'])):
        s0=.02+k*p['gap']; L=p['len']
        for _ in range(int(p['g'])):
            m=int(r.uniform(.002,p['gl'])*SR); a=int((s0+L*r.beta(1.2,2.5))*SR); fr=r.uniform(p['lo'],p['hi']); t=np.arange(m*3)/SR; g=(r.standard_normal(len(t))*.6+np.sin(2*np.pi*fr*t+r.uniform(0,6)))*np.exp(-t/(m/SR/2.5)); e=min(n,a+len(g)); y[a:e]+=g[:e-a]*r.pareto(2.2)*.4*(.85**k)
    return N(np.tanh(N(y+0)*p['dr']))
def P_crunch(r): return dict(c=r.integers(1,4),gap=r.uniform(.2,.33),len=r.uniform(.08,.22),g=r.integers(15,90),gl=r.uniform(.004,.016),lo=r.uniform(300,1500),hi=r.uniform(2500,8000),dr=r.uniform(1.5,6))
def scratch(p,r):
    n=int(p['d']*SR); u=np.linspace(0,1,n); path=np.zeros(n); k=int(p['s']); 
    for j in range(k): i=(u>=j/k)&(u<(j+1)/k); v=(u[i]-j/k)*k; path[i]=np.sin(np.pi*v)**p['e']
    f=p['f0']+(p['f1']-p['f0'])*path; ph=2*np.pi*np.cumsum(f)/SR; tone=np.sign(np.sin(ph))*.5+np.sin(ph*2.01)*.4+np.sin(ph*3.98)*.3; nz=svf(r.standard_normal(n),np.clip(f*p['m'],200,7000),1.6)
    return N((tone*p['t']+N(nz))*path**.6)
def P_scratch(r): return dict(d=r.uniform(.3,.8),s=r.integers(1,4),e=r.uniform(.5,1.6),f0=r.uniform(60,250),f1=r.uniform(500,2200),m=r.uniform(1.2,4),t=r.uniform(.1,1.2))
def cash(p,r):
    n=int(1.25*SR); y=np.zeros(n); t=np.arange(n)/SR
    for k in range(int(p['cl'])): a=int((.0+k*p['cg'])*SR); m=int(.03*SR); y[a:a+m]+=bn(m,r,900,7000)*np.exp(-np.arange(m)/SR/.006)*p['ca']
    a=int((p['cl']*p['cg']+.03)*SR); tt=t[:n-a]
    for f,g,d in ((1,1,1),(2.0,.35,.8),(2.76,.6,.55),(5.4,.4,.3),(8.9,.2,.18)): y[a:]+=g*np.sin(2*np.pi*p['bf']*f*tt)*np.exp(-tt/(p['bd']*d))*(1+.15*np.sin(2*np.pi*11*tt))
    b=a+int(p['dr']*SR); m=int(.16*SR); y[b:b+m]+=bn(m,r,120,1800)*np.exp(-np.arange(m)/SR/.05)*p['da']
    for _ in range(int(p['co'])):
        c=b+int(r.uniform(.03,.42)*SR); m=min(n-c,int(.12*SR))
        if m>100: q=np.arange(m)/SR; fr=r.uniform(3200,7600); y[c:c+m]+=(np.sin(2*np.pi*fr*q)+.6*np.sin(2*np.pi*fr*1.53*q))*np.exp(-q/r.uniform(.01,.045))*r.uniform(.05,.3)
    return N(y)
def P_cash(r): return dict(cl=r.integers(1,4),cg=r.uniform(.05,.09),ca=r.uniform(.4,1.4),bf=r.uniform(1500,3200),bd=r.uniform(.15,.55),dr=r.uniform(.05,.2),da=r.uniform(.2,1),co=r.integers(4,26))
def camera(p,r):
    n=int(.42*SR); y=np.zeros(n)
    for a,g,lo,hi,d in ((0,1,p['lo'],p['hi'],p['d1']),(p['g1'],.7,p['lo']*1.5,p['hi']*1.2,p['d2']),(p['g2'],1,p['lo'],p['hi'],p['d1'])):
        m=int(.1*SR); i=int((.01+a)*SR); y[i:i+m]+=bn(m,r,lo,min(hi,15000))*np.exp(-np.arange(m)/SR/d)*g
    m=int(p['w']*SR); i=int((.02+p['g2'])*SR); y[i:i+m]+=bn(m,r,1500,6000)*np.sin(np.linspace(0,np.pi,m))*p['wa']; return N(y)
def P_camera(r): return dict(lo=r.uniform(400,2500),hi=r.uniform(4000,12000),d1=r.uniform(.003,.02),d2=r.uniform(.002,.01),g1=r.uniform(.02,.06),g2=r.uniform(.07,.17),w=r.uniform(.04,.16),wa=r.uniform(0,.4))
def rim(p,r):
    n=int(1.5*SR); y=np.zeros(n); t=np.arange(n)/SR
    def sn(a,g):
        i=int(a*SR); q=t[:n-i]; y[i:]+=g*(np.sin(2*np.pi*np.cumsum(180+p['sp']*np.exp(-q/.02))/SR)*np.exp(-q/.07)+.8*bn(len(q),r,1500,9000)*np.exp(-q/p['sd']))
    def tom(a,g): i=int(a*SR); q=t[:n-i]; y[i:]+=g*np.sin(2*np.pi*np.cumsum(p['tf']+70*np.exp(-q/.03))/SR)*np.exp(-q/.16)
    sn(0,.8); tom(p['b'],1.0); i=int(2*p['b']*SR); q=t[:n-i]; cy=bn(len(q),r,p['cl'],15000)*np.exp(-q/p['cd'])
    for f in (3120,4210,5380,6770,8230): cy+=.12*np.sin(2*np.pi*f*q+f)*np.exp(-q/p['cd'])
    y[i:]+=p['cg']*cy+.7*np.sin(2*np.pi*np.cumsum(50+90*np.exp(-q/.02))/SR)*np.exp(-q/.12); return N(y)
def P_rim(r): return dict(sp=r.uniform(60,200),sd=r.uniform(.05,.16),tf=r.uniform(75,140),b=r.uniform(.13,.24),cl=r.uniform(2500,6000),cd=r.uniform(.2,.6),cg=r.uniform(.5,1.3))
T={'whoosh':(whoosh,P_whoosh,{'Whoosh, swoosh, swish':1,'Static':-.5,'Scratch':-.5},220),'crunch':(crunch,P_crunch,{'Crunch':1.2,'Chewing, mastication':1,'Biting':1.2,'Crushing':1,'Crackle':.4,'Gunshot, gunfire':-1},220),
 'scratch':(scratch,P_scratch,{'Scratching (performance technique)':1,'Scratch':.7,'Fart':-1},200),'cash':(cash,P_cash,{'Cash register':1.2,'Coin (dropping)':.6},260),'camera':(camera,P_camera,{'Camera':1,'Single-lens reflex camera':1},200),'rimshot':(rim,P_rim,{'Rimshot':1,'Cymbal':.6,'Drum kit':.5,'Drum':.4,'Snare drum':.6},160)}
for nm in sys.argv[1:]:
    fn,pf,w,k=T[nm]; best=None
    for s in range(k):
        r=np.random.default_rng(s); p=pf(r); y=fn(p,np.random.default_rng(s+999))
        if not np.isfinite(y).all(): continue
        t=tag(y,SR); sc=sum(w.get(n,0)*q for x in t for n,q in x)
        if best is None or sc>best[0]: best=(sc,s,p,y,t)
    sf.write(f'/tmp/tag/d_{nm}.wav',best[3].astype(np.float32),SR); print(nm,round(best[0],2),{a:round(float(b),3) for a,b in best[2].items()},best[4][0][:3],best[4][1][:3],flush=True)

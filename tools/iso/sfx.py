import numpy as np, soundfile as sf, json, sys
# code-made sfx from cues.json (same sound family as the approved iso test)
d=json.load(open(sys.argv[1]));out_path=sys.argv[2]
sr=48000; dur=d['duration']; n=int(dur*sr); out=np.zeros(n); rng=np.random.default_rng(5)
def add(x,t,g):
    i=int(t*sr); j=min(n,i+len(x))
    if i<0: x=x[-i:]; i=0
    if i<n: out[i:j]+=x[:j-i]*g
def tt(l): return np.arange(int(l*sr))/sr
def lp(x,a):
    y=np.zeros_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
noise_cache={}
def lpn(l,a,seed):
    k=(round(l,3),a,seed)
    if k not in noise_cache:
        r=np.random.default_rng(seed); noise_cache[k]=lp(r.uniform(-1,1,int(l*sr)),a)
    return noise_cache[k]
def thud(f=90):
    k=tt(.22); return np.sin(2*np.pi*(f+80*np.exp(-k*40))*k)*np.exp(-k*18)+.25*rng.uniform(-1,1,len(k))*np.exp(-k*60)
def tick(f):
    k=tt(.07); return (np.sin(2*np.pi*f*k)+.4*np.sin(2*np.pi*2*f*k))*np.exp(-k*55)
def whoosh(l=.45,seed=1):
    k=tt(l); env=np.sin(np.pi*k/l)**2; return lpn(l,.08,seed)*env*3
def swish(l=.3,seed=2):
    k=tt(l); env=(k/l)*np.exp(-(k/l)*4)*6; return lpn(l,.18,seed)*env*1.6
def pop():
    k=tt(.12); return np.sin(2*np.pi*(380+500*np.exp(-k*60))*k)*np.exp(-k*30)
def boom():
    k=tt(1.4); return np.sin(2*np.pi*(45+70*np.exp(-k*12))*k)*np.exp(-k*3.5)+.6*lpn(1.4,.2,3)*np.exp(-k*9)
def shimmer():
    k=tt(1.2); return sum(np.sin(2*np.pi*f*k+i)*np.exp(-k*3) for i,f in enumerate([880,1108,1320]))/3
def stamp():
    k=tt(.35); return np.sin(2*np.pi*(70+60*np.exp(-k*30))*k)*np.exp(-k*12)+.5*lpn(.35,.35,4)*np.exp(-k*25)
def slam():
    k=tt(.8); metal=sum(np.sin(2*np.pi*f*k)*np.exp(-k*(5+i)) for i,f in enumerate([220,331,467]))/3
    st=stamp(); return np.pad(st,(0,len(k)-len(st)))+.45*metal
def drip():
    k=tt(.18); return np.sin(2*np.pi*(1400*np.exp(-k*18)+300)*k)*np.exp(-k*28)*.6
def splash():
    k=tt(.6); return lpn(.6,.25,6)*np.exp(-k*6)*2
def coins():
    o=np.zeros(int(.9*sr))
    for i in range(7):
        k=tt(.18); c=(np.sin(2*np.pi*(700+i*45)*k)+.5*np.sin(2*np.pi*(1050+i*60)*k))*np.exp(-k*30)*.5
        s=int(i*.11*sr); o[s:s+len(c)]+=c[:len(o)-s]
    return o
def riser(l,short=False):
    k=tt(l); r=lp(rng.uniform(-1,1,len(k)),.05)*2; f=110*2**(k/l*2.2)
    return (r+.5*np.sin(2*np.pi*np.cumsum(f)/sr))*(k/l)**2

def saw(f,k): return 2*((f*k)%1)-1
def scratch():
    k=tt(.45); f=np.where(k<.2,900-3000*k,300+1500*(k-.2)); ph=np.cumsum(f)/sr
    return (lpn(.45,.5,8)*.6+.4*np.sign(np.sin(2*np.pi*ph)))*np.exp(-k*3)*np.minimum(1,k*80)
def trombone():
    o=np.zeros(int(2.2*sr)); notes=[(311,.42),(293,.42),(277,.42),(262,.9)]; t0=0
    for i,(f,l) in enumerate(notes):
        k=tt(l); vib=1+(.012*np.sin(2*np.pi*5.5*k)*(k>.2) if i==3 else 0)
        ph=np.cumsum(f*vib*np.ones_like(k))/sr; x=sum(np.sin(2*np.pi*h*ph)/h for h in range(1,7))
        env=np.minimum(1,k*25)*np.minimum(1,(l-k)*12); x=lp(x*env,.25)
        s=int(t0*sr); o[s:s+len(x)]+=x[:len(o)-s]; t0+=l*.98
    return o*.8
def slide(up=True):
    k=tt(.6); f=(300+900*(k/.6)**1.2) if up else (1200-900*(k/.6)**.8); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*k/.6)*.7
def boing():
    k=tt(.6); f=180+120*np.sin(2*np.pi*9*k)*np.exp(-k*4)+60*np.exp(-k*8); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-k*4)
def register():
    o=np.zeros(int(1.0*sr)); k=tt(.08); clk=lpn(.08,.6,9)*np.exp(-k*60); o[:len(clk)]+=clk
    k2=tt(.8); bell=(np.sin(2*np.pi*1046*k2)+.6*np.sin(2*np.pi*1568*k2)+.3*np.sin(2*np.pi*2093*k2))*np.exp(-k2*5)*.5
    s=int(.09*sr); o[s:s+len(bell)]+=bell[:len(o)-s]; return o
def jet():
    k=tt(2.2); env=np.exp(-((k-1.0)/.55)**2); r=lpn(2.2,.06,10)*3+.5*lpn(2.2,.3,11)
    f=520-220*np.tanh((k-1)*3); whine=.25*np.sin(2*np.pi*np.cumsum(f)/sr)
    return (r+whine)*env
def gavel():
    o=np.zeros(int(.9*sr))
    for i in range(2):
        k=tt(.3); x=(np.sin(2*np.pi*(160+80*np.exp(-k*40))*k)*np.exp(-k*22)+.5*lpn(.3,.5,12+i)*np.exp(-k*40))
        s=int(i*.28*sr); o[s:s+len(x)]+=x[:len(o)-s]
    return o
def tada():
    o=np.zeros(int(1.4*sr))
    for i,(f,t0) in enumerate([(392,0),(523,.12),(659,.24),(784,.36)]):
        k=tt(1.0-t0*0); x=sum(np.sin(2*np.pi*f*h*k)/h for h in range(1,5))*np.exp(-k*(3 if i==3 else 7))*np.minimum(1,k*40)
        x=lp(x,.3); s=int(t0*sr); o[s:s+len(x)]+=x[:len(o)-s]
    return o*.6
def bonk():
    k=tt(.25); return np.sin(2*np.pi*(520*np.exp(-k*14)+90)*k)*np.exp(-k*16)
def typing(n=8):
    o=np.zeros(int(n*.075*sr+.1*sr))
    for i in range(n):
        k=tt(.04); x=lpn(.04,.7,20+i)*np.exp(-k*120); s=int(i*.075*sr+rng.uniform(0,.01)*sr); o[s:s+len(x)]+=x[:len(o)-s]
    return o
def eio(t):
    t=min(max(t,0),1); return 4*t**3 if t<.5 else 1-(-2*t+2)**3/2
for c in d['cues']:
    t,ty,g=c['t'],c['type'],c.get('g',1)
    if ty=='thud': add(thud(80+rng.uniform(0,40)),t,.5*g)
    elif ty=='pop': add(pop(),t,.35*g)
    elif ty=='whoosh': add(whoosh(),t-.25,.8*g)
    elif ty=='swish': add(swish(),t-.12,.55*g)
    elif ty=='boom': add(boom(),t,1.0*g)
    elif ty=='shimmer': add(shimmer(),t,.18*g)
    elif ty=='stamp': add(stamp(),t,.8*g)
    elif ty=='slam': add(slam(),t,.8*g)
    elif ty=='drip': add(drip(),t,.5*g)
    elif ty=='splash': add(splash(),t,.5*g)
    elif ty=='coins': add(coins(),t,.35*g)
    elif ty=='riserShort': add(riser(.6),t-.6,.4*g)
    elif ty=='tick': add(tick(c.get('f',660)),t,.6*g)
    elif ty=='scratch': add(scratch(),t,.55*g)
    elif ty=='trombone': add(trombone(),t,.6*g)
    elif ty=='slideUp': add(slide(True),t,.4*g)
    elif ty=='slideDown': add(slide(False),t,.4*g)
    elif ty=='boing': add(boing(),t,.55*g)
    elif ty=='register': add(register(),t,.45*g)
    elif ty=='jet': add(jet(),t-1.0,.9*g)
    elif ty=='gavel': add(gavel(),t,.8*g)
    elif ty=='tada': add(tada(),t,.5*g)
    elif ty=='bonk': add(bonk(),t,.6*g)
    elif ty=='typing': add(typing(c.get('n',8)),t,.5*g)
    elif ty=='riser': add(riser(c['t1']-t),t,.55*g)
    elif ty=='count':
        t0,t1,a,b=t,c['t1'],c['from'],c['to']; step=abs(c.get('step') or (b-a)/26) or 1
        last=None; N=1600
        for i in range(1,N+1):
            tm=t0+(t1-t0)*i/N; v=a+(b-a)*eio((tm-t0)/(t1-t0)); q=int(abs(v-a)//step)
            if last is None: last=q; continue
            if q>last:
                last=q; p=abs(v-a)/max(abs(b-a),1e-9); add(tick(330*2**(p*1.6)),tm,.35+.3*p)
out=out/np.max(np.abs(out))*.9
sf.write(out_path,out,sr); print('sfx ok',len(d['cues']),'cues')

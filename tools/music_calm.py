import numpy as np, soundfile as sf, json, sys
# calm, smooth bed: slow warm pad chords + soft sub, no beat, no plucks, no high notes
sr=48000; T=json.load(open(sys.argv[1])); dur=T['duration']+0.6; n=int(dur*sr)
t=np.arange(n)/sr; out=np.zeros(n)
mid=lambda m:440*2**((m-69)/12)
prog=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]  # C  Am  F  G, low voicing
chord_len=4.0
rng=np.random.default_rng(3)
for k in range(int(dur/chord_len)+2):
    s=k*chord_len-1.0; e=s+chord_len+2.0  # overlap for smooth crossfades
    i0=max(0,int(s*sr)); i1=min(n,int(e*sr))
    if i1<=i0: continue
    tt=t[i0:i1]-s; L=e-s
    env=np.sin(np.pi*np.clip(tt/L,0,1))**2  # slow swell in and out
    for m in prog[k%4]:
        f=mid(m)
        for det in (-0.12,0.12):  # gentle chorus
            ph=rng.uniform(0,2*np.pi)
            x=np.sin(2*np.pi*f*(1+det/100)*tt+ph)+.25*np.sin(2*np.pi*2*f*tt+ph)
            out[i0:i1]+=x*env*.12
    out[i0:i1]+=np.sin(2*np.pi*mid(prog[k%4][0]-12)*tt)*env*.22  # soft sub
# slow breathing movement
out*=0.85+0.15*np.sin(2*np.pi*t/9)
out=out/np.max(np.abs(out))*.8
fi=int(1.5*sr); out[:fi]*=np.linspace(0,1,fi)
fo=int(1.2*sr); out[-fo:]*=np.linspace(1,0,fo)
sf.write(sys.argv[2],out,sr); print('calm music',round(dur,2),'s')

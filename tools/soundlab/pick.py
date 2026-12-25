import sys,json,numpy as np,soundfile as sf; sys.path.insert(0,'/tmp/tag')
from tag import tag
C=json.load(open('esc_cc0.json'))
W={'laughing':(['Laughter','Giggle','Snicker','Belly laugh','Chuckle, chortle'],2.2),'clapping':(['Applause','Clapping','Crowd'],2.0),'glass_breaking':(['Shatter','Glass','Breaking','Smash, crash'],1.6),'car_horn':(['Vehicle horn, car horn, honking','Toot','Air horn, truck horn'],1.0),'door_wood_knock':(['Knock'],1.0),'drinking_sipping':(['Slurp','Gargling','Gulp','Sip','Gurgling','Liquid','Drink'],1.2),'crickets':(['Cricket','Insect'],2.0),'rooster':(['Chicken, rooster','Crowing, cock-a-doodle-doo'],2.0),'church_bells':(['Church bell','Bell'],2.5),'can_opening':(['Hiss','Pour','Can opening','Spray','Burst, pop'],1.0),'pouring_water':(['Pour','Liquid','Trickle, dribble','Fill (with liquid)'],1.6),'crow':(['Crow','Caw'],1.2),'fireworks':(['Fireworks','Firecracker'],2.0),'siren':(['Siren','Police car (siren)','Emergency vehicle'],1.8),'sheep':(['Sheep','Bleat'],1.3),'cow':(['Moo','Cattle, bovinae'],1.8),'pig':(['Pig','Oink'],1.3),'door_wood_creaks':(['Creak','Squeak','Door'],1.5),'breathing':(['Gasp','Breathing'],0.9),'thunderstorm':(['Thunder','Thunderstorm'],2.4),'toilet_flush':(['Toilet flush'],2.0),'footsteps':(['Walk, footsteps'],1.6),'clock_tick':(['Tick-tock','Tick','Clock'],2.0),'train':(['Train horn','Train whistle','Train'],2.0),'sneezing':(['Sneeze'],1.2),'coughing':(['Cough'],1.0),'snoring':(['Snoring'],1.8),'mouse_click':(['Mouse','Clicking','Camera'],0.6),'clock_alarm':(['Alarm clock','Alarm','Beep, bleep'],1.5),'engine':(['Engine','Engine starting'],1.8)}
def ev(y,sr,mx):
    h=int(.01*sr); e=np.sqrt(np.convolve(y**2,np.ones(h)/h,'same'))[::h]; d=20*np.log10(e+1e-6); pk=d.max(); act=d>pk-22
    # segment (allow gaps 0.25 s) with the most energy
    best=None; i=0; n=len(act)
    while i<n:
        if act[i]:
            j=i; gap=0; k=i
            while k<n and gap<25:
                if act[k]: j=k; gap=0
                else: gap+=1
                k+=1
            en=(e[i:j+1]**2).sum()
            if best is None or en>best[0]: best=(en,i,j)
            i=k
        else: i+=1
    _,i,j=best; a=max(0,i*h-int(.015*sr)); b=min(len(y),j*h+int(.12*sr),a+int(mx*sr)); nz=d[(d>-90)]; fl=np.percentile(nz,10) if len(nz) else -90
    return a,b,pk-fl
out={}
for c,(lab,mx) in W.items():
    r=[]
    for f,name,url,by in C[c]:
        y,sr=sf.read('esc/'+f,dtype='float32'); 
        if y.ndim>1: y=y.mean(1)
        if np.abs(y).max()<.02: continue
        a,b,snr=ev(y,sr,mx); z=y[a:b]
        if len(z)<.08*sr: continue
        t=tag(z,sr); p=sum(max([q for n,q in x if n in lab] or [0]) for x in t)/2
        hf=np.abs(np.fft.rfft(z)); fr=np.fft.rfftfreq(len(z),1/sr); bw=float((hf[fr>5000]**2).sum()/((hf**2).sum()+1e-9))
        r.append((round(p+min(snr,50)/250,3),f,round(p,2),round(float(snr)),round((b-a)/sr,2),round(a/sr,2),round(bw,3),name[:40],by,url,t[0][0][0],t[1][0][0]))
    r.sort(reverse=True); out[c]=r; print(c,*[x[1:8]+(x[8],) for x in r[:3]],sep='\n   ',flush=True)
json.dump(out,open('pick.json','w'))

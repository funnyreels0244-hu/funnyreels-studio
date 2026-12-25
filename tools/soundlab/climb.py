import sys; sys.argv,ar=[sys.argv[0]],sys.argv[1:]
exec(open('/tmp/tag/design.py').read().split("for nm in sys.argv[1:]:")[0])
import json
def score(nm,p,s):
    fn,pf,w,k=T[nm]; y=fn(p,np.random.default_rng(s)); t=tag(y,SR); return sum(w.get(n,0)*q for x in t for n,q in x),y,t
for nm in ar:
    if nm=='whoosh':
        R=[]
        for s in range(260):
            r=np.random.default_rng(5000+s); p=P_whoosh(r); p['d']=r.uniform(.36,.56); p['pk']=r.uniform(.4,.6); sc,y,t=score(nm,p,s); R.append((sc,s,p,y,t))
        R.sort(key=lambda x:-x[0]); keep=[]
        for x in R:
            if all(abs(np.log(x[2]['f1']/k[2]['f1']))>.18 for k in keep): keep.append(x)
            if len(keep)==4: break
        for i,x in enumerate(keep): sf.write(f'/tmp/tag/d_whoosh{i}.wav',x[3].astype(np.float32),SR); print('whoosh',i,round(x[0],2),round(x[2]['d'],2),round(x[2]['f1']),x[4][0][0],x[4][1][0],flush=True)
        continue
    fn,pf,w,k=T[nm]; P=[]
    for s in range(120):
        r=np.random.default_rng(3000+s); p=pf(r); sc,y,t=score(nm,p,s); P.append((sc,p,s,y,t))
    P.sort(key=lambda x:-x[0]); P=P[:10]
    for g in range(170):
        r=np.random.default_rng(9000+g); a,b=P[r.integers(len(P))][1],P[r.integers(len(P))][1]; f=pf(r); p={}
        for k2 in a:
            u=r.random(); v=a[k2] if u<.45 else b[k2] if u<.8 else f[k2]; p[k2]=int(v) if isinstance(v,(int,np.integer)) else float(np.clip(v*np.exp(r.normal(0,.08)),0,1e5))
        s=int(P[0][2]) if r.random()<.6 else 9000+g; sc,y,t=score(nm,p,s); P.append((sc,p,s,y,t)); P.sort(key=lambda x:-x[0]); P=P[:10]
    x=P[0]; sf.write(f'/tmp/tag/d_{nm}.wav',x[3].astype(np.float32),SR); print(nm,round(x[0],2),x[4][0][:3],x[4][1][:3],flush=True)

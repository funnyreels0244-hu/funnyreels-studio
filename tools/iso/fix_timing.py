import json,sys,re
# respread words of a line from word index k onward between t0 and line end, weighted by letters
p,li,k,t0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
T=json.load(open(p));L=T['lines'][li];ws=L['words'][k:];end=L['end']-.05
wts=[max(2,len(re.sub(r'[^A-Za-z0-9]','',w['w'])))+ (3 if re.search(r'[,.?!]$',w['w']) else 0) for w in ws]
tot=sum(wts);t=t0
for w,x in zip(ws,wts):
    d=(end-t0)*x/tot;w['s']=round(t,3);w['e']=round(t+d*.9,3);t+=d
json.dump(T,open(p,'w'),indent=1);print([(w['w'],w['s']) for w in ws])

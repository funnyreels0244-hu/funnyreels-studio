# kshots.sh slug out cols [frac list]: one frame per shot (at 35% and 85%), so a video is checked on one or two pictures
cd /home/claude/fr/clean; s=$1; W=/tmp/wp_$s; bash /tmp/prev.sh $s /tmp/story/$s "0" /tmp/_x.jpg 1 | head -1; T=$(python3 - $W/plan.json "${4:-.3 .85}" <<'P'
import json,sys,re
p=json.load(open(sys.argv[1])); L=p['lines']; sh=p['d3']['story']['shots']; fr=[float(x) for x in sys.argv[2].split()]
def tm(e,i):
    m=re.match(r"^(?:(\d+)\.)?(s|e|T|w(\d+)|w([A-Za-z']+))([+-][\d.]+)?$",e); l=L[int(m[1]) if m[1] else i]; d=float(m[5] or 0)
    if m[2]=='s': return l['start']+d
    if m[2]=='e': return l['end']+d
    k=int(m[3]) if m[3] else next(n for n,w in enumerate(l['words']) if re.sub(r"[^A-Z']","",w.upper()).startswith(m[4].upper())); return l['start']+l['wt'][k]+d
t=[max(0,tm(h.get('at','s'),h['i'])-(.05 if h.get('at','s')=='s' else 0)) for h in sh]+[p['total']]; t[0]=0
print(*[round(t[i]+f*(t[i+1]-t[i]),2) for i in range(len(sh)) for f in fr])
P
); W=$W bash /tmp/frames.sh $2 $3 $T; echo $T

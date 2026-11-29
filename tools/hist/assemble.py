src=open('/home/claude/studio/work/hist0/template.html').read().split('\n')
cut=[i for i,l in enumerate(src) if l.startswith('// ---------- camera keys')][0]
lib='\n'.join(src[:cut])
for a,b in [("const K25=Math.cos(25*Math.PI/180);const WP=(lon,lat)=>[(lon-45)*K25,-(lat-25)];","const PJ=MAP.proj;const K25=Math.cos(PJ[1]*Math.PI/180);const WP=(lon,lat)=>[(lon-PJ[0])*K25,-(lat-PJ[1])];"),
 (" const hy=-150;X.fillStyle=o.skin||'#d9a57a';"," const hy=-150;if(o.pre)o.pre(hy);X.fillStyle=o.skin||'#d9a57a';"),
 (" // hats\n const hat=o.hat;"," // hats\n if(o.hatx)o.hatx(hy);const hat=o.hat;")]:
    if a in lib: lib=lib.replace(a,b)
rt=open('/home/claude/studio/tools/hist/runtime.js').read()
rt=rt.replace("prop:()=>{propX(c.prop,t)},hatx:(hy)=>hatX(c.hat,hy,c,t)})}","prop:()=>{propX(c.prop,t)},pre:(hy)=>{if(c.hat==='queen'){X.fillStyle=c.hair||'#2a160c';X.beginPath();X.ellipse(0,hy+14,66,80,0,0,6.28);X.fill();X.stroke()}},hatx:(hy)=>hatX(c.hat,hy,c,t)})}")
rt=rt.replace("if(hat==='queen'){X.fillStyle=o.hair||'#2a160c';X.beginPath();X.ellipse(0,hy+10,64,78,0,0,6.28);X.fill();X.stroke()}\n","")
open('/home/claude/studio/tools/hist/engine.html','w').write(lib+'\n'+rt+'\n</script></body></html>\n')
print('engine ok')

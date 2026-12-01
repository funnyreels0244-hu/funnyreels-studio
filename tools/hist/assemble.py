src=open('/home/claude/studio/work/hist0/template.html').read().split('\n')
cut=[i for i,l in enumerate(src) if l.startswith('// ---------- camera keys')][0]
lib='\n'.join(src[:cut])
for a,b in [("const K25=Math.cos(25*Math.PI/180);const WP=(lon,lat)=>[(lon-45)*K25,-(lat-25)];","const PJ=MAP.proj;const K25=Math.cos(PJ[1]*Math.PI/180);const WP=(lon,lat)=>[(lon-PJ[0])*K25,-(lat-PJ[1])];"),
 (" const hy=-150;X.fillStyle=o.skin||'#d9a57a';"," const hy=-150;if(o.pre)o.pre(hy);X.fillStyle=o.skin||'#d9a57a';"),
 (" // hats\n const hat=o.hat;"," // hats\n if(o.hatx)o.hatx(hy);const hat=o.hat;")]:
    if a in lib: lib=lib.replace(a,b)

lib=lib.replace("function title(t,s1,s2){X.save();X.fillStyle='rgba(40,20,10,.78)';X.beginPath();X.roundRect(70,150,940,190,24);X.fill();X.strokeStyle='#e8c27a';X.lineWidth=6;X.stroke();txt(s1,540,205,62,'#ffe6a8',{lw:0});txt(s2,540,282,62,'#fff',{lw:0});X.restore()}",
"function title(t,s1,s2){X.save();X.fillStyle='rgba(40,20,10,.78)';X.beginPath();X.roundRect(50,150,980,190,24);X.fill();X.strokeStyle='#e8c27a';X.lineWidth=6;X.stroke();X.font='900 62px IT';const f=s=>Math.min(62,62*900/Math.max(1,X.measureText(s).width));const a=f(s1),b=f(s2);txt(s1,540,205,a,'#ffe6a8',{lw:0});txt(s2,540,282,b,'#fff',{lw:0});X.restore()}")
rt=open('/home/claude/studio/tools/hist/runtime.js').read()
rt=rt.replace("prop:()=>{propX(c.prop,t)},hatx:(hy)=>hatX(c.hat,hy,c,t)})}","prop:()=>{propX(c.prop,t)},pre:(hy)=>{if(c.hat==='queen'){X.fillStyle=c.hair||'#2a160c';X.beginPath();X.moveTo(-68,hy+24);X.lineTo(-68,hy-10);X.arc(0,hy-10,68,Math.PI,0);X.lineTo(68,hy+24);X.quadraticCurveTo(80,hy+90,50,hy+96);X.lineTo(36,hy+20);X.lineTo(-36,hy+20);X.lineTo(-50,hy+96);X.quadraticCurveTo(-80,hy+90,-68,hy+24);X.closePath();X.fill();X.stroke()}},hatx:(hy)=>hatX(c.hat,hy,c,t)})}")
rt=rt.replace("if(hat==='queen'){X.fillStyle=o.hair||'#2a160c';X.beginPath();X.ellipse(0,hy+10,64,78,0,0,6.28);X.fill();X.stroke()}\n","")
open('/home/claude/studio/tools/hist/engine.html','w').write(lib+'\n'+rt+'\n</script></body></html>\n')
print('engine ok')

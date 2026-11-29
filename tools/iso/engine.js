// ===== ISO EPISODE ENGINE (Money Moves series) =====
const T=__TIMING__, EP=__EP__;
const W=1080,H=1920;
const IS_NODE=typeof document==='undefined';
let X=null;
const INK='#1d1230';
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const eo=t=>1-Math.pow(1-clamp(t),3),eio=t=>{t=clamp(t);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2};
const back=t=>{t=clamp(t);const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
function hash(n){n=Math.sin(n*127.1+311.7)*43758.5453;return n-Math.floor(n)}
const L=T.lines,ls=i=>L[i].start,le=i=>L[i].end;
const norm=s=>s.toLowerCase().replace(/[^a-z0-9]/g,'');
function wt(line,p,n=1){let k=0;for(const w of L[line].words){if(norm(w.w).startsWith(norm(p))){k++;if(k===n)return w.s}}return ls(line)}
function we(line,p,n=1){let k=0;for(const w of L[line].words){if(norm(w.w).startsWith(norm(p))){k++;if(k===n)return w.e}}return le(line)}
// ---------- scene + cue registry ----------
const S=[],CUES=[],PUNCH=[],NOCAP=[];
function scene(a,b,o,fn){o=o||{};S.push({a,b,o,fn});if(a>0.01&&!o.reveal&&!o.quiet)sfx(a,'swish',.45)}
function sfx(t,type,g=1,extra={}){CUES.push(Object.assign({t,type,g},extra))}
function punch(t,amt=.06){PUNCH.push([t,amt])}
// ---------- iso camera ----------
let CAM={cx:540,cy:900,s:60};
const C30=Math.cos(Math.PI/6);
function P(x,y,z=0){return[CAM.cx+(x-y)*C30*CAM.s,CAM.cy+(x+y)*.5*CAM.s-z*CAM.s]}
function cam(cx,cy,s){CAM={cx,cy,s}}
function poly(pts,fill,lw=4){X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fillStyle=fill;X.fill();if(lw){X.lineWidth=lw;X.strokeStyle=INK;X.lineJoin='round';X.stroke()}}
function rgb(hex){const n=parseInt(hex.slice(1),16);return[n>>16,n>>8&255,n&255]}
function shade(hex,k){let[r,g,b]=rgb(hex);
 if(k>1){r=Math.min(255,r*k+18);g=Math.min(255,g*k+10);b=Math.min(255,b*k)}else{r=r*k;g=g*k;b=Math.min(255,b*k+38*(1-k))}
 return`rgb(${r|0},${g|0},${b|0})`}
function box(x,y,z,w,d,h,col,o={}){
 const lw=o.lw??4;
 if(o.shadow!==false&&z<=0.05){X.globalAlpha=.26;poly([P(x,y,z),P(x+w+h*.6,y,z),P(x+w+h*.6,y+d,z),P(x,y+d,z)],'#2a1450',0);X.globalAlpha=1}
 poly([P(x,y+d,z),P(x+w,y+d,z),P(x+w,y+d,z+h),P(x,y+d,z+h)],shade(col,.78),lw);
 poly([P(x+w,y,z),P(x+w,y+d,z),P(x+w,y+d,z+h),P(x+w,y,z+h)],shade(col,.55),lw);
 poly([P(x,y,z+h),P(x+w,y,z+h),P(x+w,y+d,z+h),P(x,y+d,z+h)],shade(col,1.12),lw);
 if(o.ice){const a=P(x+w*.15,y+d*.2,z+h),b=P(x+w*.6,y+d*.2,z+h),c=P(x+w*.15,y+d*.55,z+h);X.globalAlpha=.7;poly([a,b,c],'#ffffff',0);X.globalAlpha=1}
 if(o.gold){const a=P(x+w*.1,y+d*.25,z+h),b=P(x+w*.9,y+d*.25,z+h);X.strokeStyle='rgba(255,255,230,.8)';X.lineWidth=5;X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}
}
// extruded ground polygon (pts in ground coords), sides facing camera drawn first
function prism(pts,z,h,col,o={}){
 const n=pts.length,lw=o.lw??4;
 if(o.shadow!==false){X.globalAlpha=.25;poly(pts.map(p=>P(p[0]+h*.5,p[1]+h*.2,z)),'#1a0c40',0);X.globalAlpha=1}
 const sides=[];for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n];const nx=b[1]-a[1],ny=-(b[0]-a[0]);// outward normal for clockwise-in-screen? test both
  sides.push({a,b,nx,ny,depth:(a[0]+b[0]+a[1]+b[1])/2})}
 // determine orientation
 let area=0;for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n];area+=a[0]*b[1]-b[0]*a[1]}
 const sgn=area>0?-1:1;
 sides.sort((p,q)=>p.depth-q.depth).forEach(s=>{const vx=s.nx*sgn,vy=s.ny*sgn;if(vx+vy<=0)return;
  const k=vx>vy?.55:.78;poly([P(s.a[0],s.a[1],z),P(s.b[0],s.b[1],z),P(s.b[0],s.b[1],z+h),P(s.a[0],s.a[1],z+h)],shade(o.side||col,k),lw)});
 poly(pts.map(p=>P(p[0],p[1],z+h)),o.top||shade(col,1.08),lw);
}
function glow(x,y,r,c,a=1){const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(0,0,0,0)');X.globalAlpha=a;X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r);X.globalAlpha=1}
function vgrad(st){const g=X.createLinearGradient(0,0,0,H);st.forEach((c,i)=>g.addColorStop(c[0]??i/(st.length-1),c[1]??c));return g}
function line(a,b,c,w){X.strokeStyle=c;X.lineWidth=w;X.lineCap='round';X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}
function txt(s,x,y,size,fill='#fff',o={}){X.save();X.font=`${o.w||900} ${size}px IT`;X.textAlign=o.al||'center';X.textBaseline='middle';X.lineJoin='round';
 if(o.rot)X.translate(x,y),X.rotate(o.rot),x=0,y=0;
 if(o.stroke!==false){X.lineWidth=o.lw||size*.16;X.strokeStyle=o.sc||INK;X.strokeText(s,x,y)}X.fillStyle=fill;X.fillText(s,x,y);X.restore()}
// ---------- backgrounds ----------
function bgSunset(t,o={}){X.fillStyle=vgrad([[0,'#ff9a5c'],[.34,'#f6c37a'],[.35,'#2b8fb8'],[1,'#123a6b']]);X.fillRect(-200,-200,W+400,H+400);
 glow(o.sx||260,o.sy||420,520,'rgba(255,236,170,.95)',.9);hills('#b4627a',700);waterStripes(t,760)}
function bgTropic(t){X.fillStyle=vgrad([[0,'#46b8ff'],[.33,'#bfeaff'],[.34,'#26b5c9'],[1,'#0d5d8c']]);X.fillRect(-200,-200,W+400,H+400);
 glow(820,300,560,'rgba(255,245,190,.95)',1);hills('#3e9e7a',680);waterStripes(t,730)}
function bgWinter(t){X.fillStyle=vgrad([[0,'#9fb7e8'],[.36,'#e7ecff'],[.37,'#dfe8f7'],[1,'#a9b9d9']]);X.fillRect(-200,-200,W+400,H+400);
 glow(300,360,480,'rgba(255,240,220,.9)',.8);hills('#8696c4',720,'#c9d3ef')}
function bgNight(t){X.fillStyle=vgrad([[0,'#0e0a2e'],[.5,'#2a1a5e'],[1,'#120a33']]);X.fillRect(-200,-200,W+400,H+400);
 for(let i=0;i<70;i++){X.globalAlpha=.4+.4*Math.sin(t*2+i);X.fillStyle='#fff';X.fillRect(hash(i)*W,hash(i+9)*900,3,3)}X.globalAlpha=1}
function bgStage(t,c1='#3f2a8f',c2='#120a33'){const g=X.createRadialGradient(540,900,50,540,900,1300);g.addColorStop(0,c1);g.addColorStop(1,c2);X.fillStyle=g;X.fillRect(-200,-200,W+400,H+400)}
function bgArctic(t,o={}){X.fillStyle=vgrad([[0,o.top||'#5a7bd8'],[.34,o.mid||'#cfe2ff'],[.35,'#2a6fa8'],[1,'#0c2c5c']]);X.fillRect(-200,-200,W+400,H+400);
 glow(760,330,520,'rgba(255,230,200,.8)',.8);waterStripes(t,740,'#d8f2ff')}
function hills(c,y,c2){X.filter='blur(6px)';X.fillStyle=c;X.beginPath();X.moveTo(-200,y);X.quadraticCurveTo(250,y-140,520,y-10);X.quadraticCurveTo(800,y-100,1280,y-20);X.lineTo(1280,y+40);X.lineTo(-200,y+40);X.fill();
 if(c2){X.fillStyle=c2;X.beginPath();X.moveTo(130,y-95);X.lineTo(170,y-118);X.lineTo(220,y-90);X.fill()}X.filter='none'}
function waterStripes(t,y0,c='#bfe9ff'){for(let i=0;i<28;i++){const yy=y0+i*44,ph=(t*40+i*70)%W;X.globalAlpha=.18;X.fillStyle=c;X.fillRect((ph+hash(i)*900)%W-60,yy,90+hash(i+3)*120,5);X.globalAlpha=1}}
function shafts(t,c='#ffe2a8',a=.1){X.globalCompositeOperation='screen';for(let i=0;i<3;i++){X.globalAlpha=a+.04*Math.sin(t+i);X.fillStyle=c;X.beginPath();X.moveTo(120+i*140,-100);X.lineTo(260+i*140,-100);X.lineTo(700+i*170,H);X.lineTo(480+i*170,H);X.fill()}X.globalCompositeOperation='source-over';X.globalAlpha=1}
function snowfall(t,n=60){X.fillStyle='#fff';for(let i=0;i<n;i++){const x=(hash(i)*W+Math.sin(t+i)*30)%W,y=(hash(i+5)*H+t*(60+hash(i+2)*80))%H;X.globalAlpha=.75;X.beginPath();X.arc(x,y,3+hash(i+7)*4,0,6.28);X.fill()}X.globalAlpha=1}
// ---------- props ----------
function house(x,y,w,d,h,wall,roof,o={}){box(x,y,0,w,d,h,wall);
 const rz=h,rh=o.rh||h*.55;poly([P(x-.15,y-.15,rz),P(x+w+.15,y-.15,rz),P(x+w/2,y+d/2,rz+rh)],shade(roof,1.05));
 poly([P(x+w+.15,y-.15,rz),P(x+w+.15,y+d+.15,rz),P(x+w/2,y+d/2,rz+rh)],shade(roof,.6));
 poly([P(x-.15,y+d+.15,rz),P(x+w+.15,y+d+.15,rz),P(x+w/2,y+d/2,rz+rh)],shade(roof,.82));
 if(o.win!==false){for(let i=0;i<2;i++){const a=P(x+w*(.25+i*.4),y+d,h*.45),b=P(x+w*(.25+i*.4)+w*.2,y+d,h*.45),c=P(x+w*(.25+i*.4)+w*.2,y+d,h*.75),e=P(x+w*(.25+i*.4),y+d,h*.75);poly([a,b,c,e],o.lit?'#ffd27a':'#5d7fb8',3)}}
 if(o.snow){poly([P(x-.15,y-.15,rz+.02),P(x+w+.15,y-.15,rz+.02),P(x+w/2,y+d/2,rz+rh+.02)],'#ffffff',3)}}
function dome(x,y,r,col){const c=P(x,y,0),s=CAM.s;box(x-r,y-r,0,2*r,2*r,r*1.2,col);const top=P(x,y,r*1.2);X.beginPath();X.ellipse(top[0],top[1]-r*.15*s,r*1.25*s,r*1.3*s,0,Math.PI,0);X.closePath();X.fillStyle=shade('#f2f2f2',1);X.fill();X.lineWidth=4;X.strokeStyle=INK;X.stroke();
 line([top[0],top[1]-r*1.45*s],[top[0],top[1]-r*1.8*s],INK,5)}
function pine(x,y,z,s=1,snow=false){const b=P(x,y,z);const k=CAM.s*s;X.fillStyle='rgba(30,10,60,.25)';X.beginPath();X.ellipse(b[0]+k*.3,b[1],k*.5,k*.2,0,0,6.28);X.fill();
 for(let i=0;i<3;i++){const yy=b[1]-k*(.35+i*.55),w=k*(.75-i*.18);X.beginPath();X.moveTo(b[0]-w,yy);X.lineTo(b[0]+w,yy);X.lineTo(b[0],yy-k*.85);X.closePath();X.fillStyle=i%2?'#2f8f5a':'#277a4c';X.fill();X.lineWidth=3.5;X.strokeStyle=INK;X.stroke();
  if(snow){X.beginPath();X.moveTo(b[0]-w*.45,yy-k*.45);X.lineTo(b[0]+w*.45,yy-k*.45);X.lineTo(b[0],yy-k*.85);X.closePath();X.fillStyle='#fff';X.fill()}}}
function palm(x,y,z,t,s=1){const b=P(x,y,z),k=CAM.s*s;const top=[b[0]+k*.4,b[1]-k*2.6];X.strokeStyle=INK;X.lineWidth=k*.32;X.lineCap='round';X.beginPath();X.moveTo(b[0],b[1]);X.quadraticCurveTo(b[0]+k*.5,b[1]-k*1.4,top[0],top[1]);X.stroke();X.strokeStyle='#a36a3a';X.lineWidth=k*.22;X.stroke();
 for(let i=0;i<5;i++){const a=-Math.PI/2+(i-2)*.75+Math.sin(t*1.5+i)*.06;X.save();X.translate(top[0],top[1]);X.rotate(a);X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(k*.6,-k*.35,k*1.3,k*.25);X.quadraticCurveTo(k*.6,0,0,0);X.fillStyle='#2fae5f';X.fill();X.lineWidth=3;X.strokeStyle=INK;X.stroke();X.restore()}}
function ship(x,y,bob,o={}){box(x,y,-.2+bob,6,3,1.4,o.hull||'#6b3f2a');box(x+.4,y+.3,1.2+bob,5.2,2.4,.15,'#c08a55',{shadow:false});
 const m0=P(x+3.8,y+1.5,1.35+bob),m1=P(x+3.8,y+1.5,7+bob);line(m0,m1,INK,12);line(m0,m1,'#8a5634',7);
 const sa=P(x+3.8,y+1.5,6.6+bob),sb=P(x+3.8,y+1.5,3+bob),sc=P(x+3.8,y-2.3,3.4+bob);poly([sa,sb,sc],'#fff4dc');
 if(o.cargo)for(let i=0;i<o.cargo;i++){const xx=i%3,yy=Math.floor(i/3)%2,zz=Math.floor(i/6);box(x+1.2+xx*1.15,y+.45+yy*1.15,1.35+bob+zz,1.05,1.05,.95,o.cargoCol||'#9fdcff',{ice:!o.cargoCol,shadow:false,lw:3.5})}}
function iceBlock(x,y,z,s=1,melt=0){const m=1-melt*.6;box(x+(1-m)*s*.5,y+(1-m)*s*.5,z,s*m,s*m,s*.9*m,'#9fdcff',{ice:true,lw:3.5,shadow:z<=.05})}
function puddle(x,y,z,r,a=1){const c=P(x,y,z);X.globalAlpha=.55*a;X.fillStyle='#7fd0ff';X.beginPath();X.ellipse(c[0],c[1],r*CAM.s*1.7,r*CAM.s*.85,0,0,6.28);X.fill();X.globalAlpha=1}
function sawdustPile(x,y,z,r,col='#d9a35b'){const c=P(x,y,z),k=CAM.s*r;X.beginPath();X.moveTo(c[0]-k*1.6,c[1]);X.quadraticCurveTo(c[0]-k*.6,c[1]-k*1.5,c[0],c[1]-k*1.55);X.quadraticCurveTo(c[0]+k*.6,c[1]-k*1.5,c[0]+k*1.6,c[1]);X.quadraticCurveTo(c[0],c[1]+k*.55,c[0]-k*1.6,c[1]);X.fillStyle=col;X.fill();X.lineWidth=4;X.strokeStyle=INK;X.stroke();
 for(let i=0;i<40;i++){X.fillStyle=i%2?'#b07a3c':'#f0c27f';X.fillRect(c[0]+(hash(i)-.5)*k*2.4,c[1]-k*hash(i+3)*1.2,5,3)}}
function coin(x,y,r,rot){X.save();X.translate(x,y);X.scale(Math.cos(rot),1);X.beginPath();X.arc(0,0,r,0,6.28);X.fillStyle='#ffc93c';X.fill();X.lineWidth=4;X.strokeStyle=INK;X.stroke();X.fillStyle='#e09a12';X.font=`900 ${r*1.1}px IT`;X.textAlign='center';X.textBaseline='middle';X.fillText('$',0,2);X.restore()}
function moneyRain(t,t0,n=26){if(t<t0)return;for(let i=0;i<n;i++){const u=t-t0-hash(i)*.6;if(u<0)continue;const x=hash(i+2)*W,y=-80+u*(500+hash(i+4)*400);if(y>H+100)continue;coin(x,y,26+hash(i)*14,u*6+i)}}
function bars(xs,ys,n,col='#ffc93c'){for(let i=0;i<n;i++){const xx=i%3,yy=Math.floor(i/3)%2,zz=Math.floor(i/6);box(xs+xx*1.15,ys+yy*.7,zz*.5,1.05,.6,.45,col,{gold:true,lw:3.5,shadow:zz===0})}}
// ---------- people ----------
// o: body color, skin, hat:'top'|'crown'|'cap'|'helmet', bounce, mouth:'smile'|'open'|'sad', arm:'up'|'point'|null, prop fn, scale, face dir
function person(x,y,z,o={}){const p=P(x,y,z),k=CAM.s*(o.s||1),b=(o.bounce||0);const px=p[0],py=p[1]-b*k;
 X.fillStyle='rgba(30,10,60,.28)';X.beginPath();X.ellipse(p[0]+k*.15,p[1],k*.45,k*.17,0,0,6.28);X.fill();
 const body=o.body||'#3c5ba8',skin=o.skin||'#f1c39a';
 // legs
 X.lineCap='round';line([px-k*.13,py-k*.05],[px-k*.13,py-k*.45],INK,k*.17);line([px+k*.13,py-k*.05],[px+k*.13,py-k*.45],INK,k*.17);
 // arms
 const sh=[px+k*.3,py-k*1.05],shL=[px-k*.3,py-k*1.05];
 const armR=o.arm==='up'?[px+k*.55,py-k*1.75]:o.arm==='point'?[px+k*.8,py-k*1.15]:o.arm==='hold'?[px+k*.45,py-k*1.3]:[px+k*.38,py-k*.62];
 const armL=o.armL==='up'?[px-k*.55,py-k*1.75]:[px-k*.38,py-k*.62];
 line(shL,armL,INK,k*.2);line(shL,armL,body,k*.12);
 // torso
 X.beginPath();X.roundRect(px-k*.36,py-k*1.25,k*.72,k*.85,k*.24);X.fillStyle=body;X.fill();X.lineWidth=4;X.strokeStyle=INK;X.stroke();
 X.globalAlpha=.25;X.fillStyle='#1a0c40';X.beginPath();X.roundRect(px+k*.06,py-k*1.25,k*.3,k*.85,k*.2);X.fill();X.globalAlpha=1;
 line(sh,armR,INK,k*.2);line(sh,armR,body,k*.12);X.fillStyle=skin;X.beginPath();X.arc(armR[0],armR[1],k*.09,0,6.28);X.fill();
 if(o.prop)o.prop(armR[0],armR[1],k);
 // head
 const hx=px,hy=py-k*1.62;X.beginPath();X.arc(hx,hy,k*.36,0,6.28);X.fillStyle=skin;X.fill();X.lineWidth=4;X.strokeStyle=INK;X.stroke();
 X.globalAlpha=.18;X.fillStyle='#5a2a6a';X.beginPath();X.arc(hx,hy,k*.36,-.9,1.4);X.lineTo(hx,hy);X.fill();X.globalAlpha=1;
 if(o.longHair){X.fillStyle=o.longHair;X.beginPath();X.ellipse(hx,hy+k*.15,k*.46,k*.55,0,Math.PI*.9,Math.PI*2.1);X.fill();X.beginPath();X.arc(hx,hy-k*.06,k*.4,Math.PI,0);X.fill()}
 if(o.hair){X.fillStyle=o.hair;X.beginPath();X.arc(hx,hy-k*.05,k*.37,Math.PI*1.05,Math.PI*1.95);X.fill()}
 if(o.messy){X.fillStyle=o.messy;for(let i=0;i<7;i++){X.save();X.translate(hx-k*.3+i*k*.1,hy-k*.34);X.rotate((hash(i+3)-.5)*1.2);X.beginPath();X.moveTo(-k*.06,0);X.lineTo(0,-k*.22);X.lineTo(k*.06,0);X.fill();X.restore()}}
 const ex=(o.dir||0)*k*.06;X.fillStyle=INK;
 if(o.mouth==='laugh'){X.lineWidth=3.5;X.strokeStyle=INK;X.beginPath();X.arc(hx-k*.12+ex,hy-k*.05,k*.06,Math.PI,0);X.stroke();X.beginPath();X.arc(hx+k*.12+ex,hy-k*.05,k*.06,Math.PI,0);X.stroke()}
 else{X.beginPath();X.arc(hx-k*.12+ex,hy-k*.04,k*.045,0,6.28);X.arc(hx+k*.12+ex,hy-k*.04,k*.045,0,6.28);X.fill()}
 if(o.mouth==='open'||o.mouth==='laugh'){X.beginPath();X.ellipse(hx+ex,hy+k*.14,k*.1,k*.08,0,0,6.28);X.fillStyle='#7a1f3a';X.fill();X.lineWidth=3;X.stroke()}
 else if(o.mouth==='sad'){X.lineWidth=3.5;X.beginPath();X.arc(hx+ex,hy+k*.2,k*.09,Math.PI*1.15,Math.PI*1.85);X.stroke()}
 else{X.lineWidth=3.5;X.beginPath();X.arc(hx+ex,hy+k*.06,k*.1,.3,Math.PI-.3);X.stroke()}
 if(o.acne){X.fillStyle='#d9534f';[[-.2,.1],[.22,.12],[-.05,-.18],[.15,-.05],[-.25,-.05],[.05,.22],[.25,-.15]].forEach((q,i)=>{X.beginPath();X.arc(hx+q[0]*k,hy+q[1]*k,k*(.035+.015*(i%2)),0,6.28);X.fill()})}
 if(o.hat==='top'){X.fillStyle='#22182e';X.beginPath();X.roundRect(hx-k*.42,hy-k*.38,k*.84,k*.1,4);X.fill();X.beginPath();X.roundRect(hx-k*.25,hy-k*.86,k*.5,k*.5,4);X.fill();X.fillStyle='#b23a48';X.fillRect(hx-k*.25,hy-k*.5,k*.5,k*.08)}
 if(o.hat==='crown'){X.beginPath();X.moveTo(hx-k*.3,hy-k*.3);X.lineTo(hx-k*.32,hy-k*.68);X.lineTo(hx-k*.15,hy-k*.5);X.lineTo(hx,hy-k*.75);X.lineTo(hx+k*.15,hy-k*.5);X.lineTo(hx+k*.32,hy-k*.68);X.lineTo(hx+k*.3,hy-k*.3);X.closePath();X.fillStyle='#ffc93c';X.fill();X.lineWidth=3.5;X.strokeStyle=INK;X.stroke();X.fillStyle='#9fdcff';X.beginPath();X.arc(hx,hy-k*.42,k*.06,0,6.28);X.fill()}
 if(o.hat==='helmet'){X.fillStyle='#4d6b3a';X.beginPath();X.arc(hx,hy-k*.08,k*.4,Math.PI,0);X.fill();X.lineWidth=3.5;X.strokeStyle=INK;X.stroke()}
 if(o.hat==='cap'){X.fillStyle=o.capCol||'#c94b4b';X.beginPath();X.arc(hx,hy-k*.1,k*.37,Math.PI,0);X.fill();X.fillRect(hx,hy-k*.14,k*.45,k*.08)}
 if(o.tear){X.fillStyle='#7fd0ff';X.beginPath();X.arc(hx+k*.16,hy+k*.08+((o.tear*3)%1)*k*.3,k*.05,0,6.28);X.fill()}
}
const TUDOR={body:'#2d3e78',hat:'top',hair:'#5a3a22'};
function laughCrowd(t,pos,t0){pos.forEach((q,i)=>{const on=t>t0;const b=on?Math.abs(Math.sin((t-t0)*14+i))*.18:0;person(q[0],q[1],0,{body:['#c94b4b','#3f8f6a','#c08a2a','#6a4fb0'][i%4],mouth:on?'laugh':'smile',bounce:b,s:q[2]||1,hair:['#2a1a12','#6b3a1a','#111','#a0522d'][i%4]});
  if(on){const p=P(q[0],q[1],2.6);const u=((t-t0)*1.6+i*.3)%1;X.globalAlpha=1-u;txt('HA',p[0]+(i%2?40:-40),p[1]-u*80,46,'#ffd27a');X.globalAlpha=1}})}
function bubble(x,y,w,h,a=1,tail='down'){X.save();X.globalAlpha=a;X.translate(x,y);X.scale(.7+.3*a,.7+.3*a);X.beginPath();X.roundRect(-w/2,-h/2,w,h,36);X.fillStyle='#fff';X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke();
 X.beginPath();X.moveTo(-30,h/2-3);X.lineTo(-60,h/2+50);X.lineTo(10,h/2-3);X.fill();X.stroke();X.fillStyle='#fff';X.fillRect(-28,h/2-8,36,10);X.restore()}
function sign(x,y,z,s,col='#ffd27a',tcol=INK){const p=P(x,y,z);X.save();X.translate(p[0],p[1]);line([0,0],[0,-130],INK,12);line([0,0],[0,-130],'#8a5634',6);X.font='900 54px IT';const w=X.measureText(s).width+60;X.beginPath();X.roundRect(-w/2,-215,w,90,16);X.fillStyle=col;X.fill();X.lineWidth=6;X.strokeStyle=INK;X.stroke();X.fillStyle=tcol;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,-168);X.restore()}
function arrowPath(pts,prog,col='#ffd27a',w=12){const n=pts.length;let total=0;const seg=[];for(let i=1;i<n;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(d);total+=d}
 let left=total*clamp(prog);X.setLineDash([26,20]);X.strokeStyle=INK;X.lineWidth=w+8;X.lineCap='round';const draw1=(c,lw)=>{X.strokeStyle=c;X.lineWidth=lw;X.beginPath();X.moveTo(pts[0][0],pts[0][1]);let l=left,last=pts[0];for(let i=1;i<n&&l>0;i++){const k=Math.min(1,l/seg[i-1]);last=[lerp(pts[i-1][0],pts[i][0],k),lerp(pts[i-1][1],pts[i][1],k)];X.lineTo(last[0],last[1]);l-=seg[i-1]}X.stroke();return last};
 draw1(INK,w+8);const tip=draw1(col,w);X.setLineDash([]);if(prog>0){X.beginPath();X.arc(tip[0],tip[1],w*1.2,0,6.28);X.fillStyle=col;X.fill();X.lineWidth=5;X.strokeStyle=INK;X.stroke()}}
function smoothPts(a,b,bend,n=40){const out=[];const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2-bend;for(let i=0;i<=n;i++){const t=i/n;out.push([(1-t)*(1-t)*a[0]+2*(1-t)*t*mx+t*t*b[0],(1-t)*(1-t)*a[1]+2*(1-t)*t*my+t*t*b[1]])}return out}
// pop-in helper: scale from 0 with back ease, also registers nothing (cues are declared in scenes)
const pop=(t,t0,d=.35)=>back(clamp((t-t0)/d));
function sparkles(t,t0,cx,cy,R=520,n=22){const land=t-t0;if(land<0||land>1)return;for(let k=0;k<n;k++){const a=hash(k)*6.283,r=lerp(80,R,eo(land))*(.6+hash(k+40)*.5),s=(1-land)*14;const x=cx+Math.cos(a)*r,y=cy+Math.sin(a)*r*.8;X.globalAlpha=1-land;X.fillStyle=k%3?'#ffffff':'#ffd27a';X.beginPath();X.moveTo(x,y-s*2);X.lineTo(x+s*.5,y);X.lineTo(x,y+s*2);X.lineTo(x-s*.5,y);X.fill()}X.globalAlpha=1}
function rays(t,t0,cx,cy,col='#ffd27a'){const land=t-t0;if(land<=0)return;X.save();X.translate(cx,cy);X.rotate(land*.25);X.globalCompositeOperation='screen';for(let i=0;i<14;i++){X.rotate(6.283/14);X.globalAlpha=.13*clamp(land*3);X.fillStyle=col;X.beginPath();X.moveTo(0,0);X.lineTo(-70,-1300);X.lineTo(70,-1300);X.fill()}X.restore();X.globalCompositeOperation='source-over';X.globalAlpha=1}
// ---------- year stamp ----------
function yearStamp(t,t0,s,y=330){const u=t-t0;if(u<0)return;const k=u<.18?lerp(2.2,1,eo(u/.18)):1+.04*Math.exp(-(u-.18)*8)*Math.cos((u-.18)*30);
 X.save();X.translate(540,y);X.rotate(-.05);X.scale(k,k);X.globalAlpha=clamp(u/.08);X.beginPath();X.roundRect(-210,-82,420,164,26);X.fillStyle='#ffd27a';X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();
 X.font='900 120px IT';X.textAlign='center';X.textBaseline='middle';X.fillStyle=INK;X.fillText(s,0,8);X.restore();X.globalAlpha=1}
function stampWord(t,t0,s,x,y,col='#e0404a',rot=-.12,size=120){const u=t-t0;if(u<0)return;const k=u<.16?lerp(2.4,1,eo(u/.16)):1;X.save();X.translate(x,y);X.rotate(rot);X.scale(k,k);X.globalAlpha=clamp(u/.06);
 X.font=`900 ${size}px IT`;const w=X.measureText(s).width+70;X.lineWidth=14;X.strokeStyle=col;X.beginPath();X.roundRect(-w/2,-size*.7,w,size*1.4,20);X.fillStyle='rgba(255,255,255,.9)';X.fill();X.stroke();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,6);X.restore();X.globalAlpha=1}
// ---------- number reveal scene ----------
// o: {from,to,start(count start),land,dec,prefix,suffix,label,sub,theme:'ice'|'gold'|'red'|'green',tower:'ice'|'gold'|'people'|'cash'|null,fmt}
const THEMES={ice:['#3f2a8f','#120a33','#ffffff','#bfeaff','#5fb6ff','rgba(140,210,255,.55)'],gold:['#5a3a10','#1e1006','#fffbe8','#ffe08a','#f2a516','rgba(255,200,90,.5)'],
 red:['#6a1830','#1e0610','#ffffff','#ffc2c2','#ff5f6d','rgba(255,120,120,.45)'],green:['#1d5a4a','#06201a','#ffffff','#c8ffe6','#3fd69a','rgba(110,240,180,.45)']};
function fmtNum(v,o){let s;if(o.dec){s=v.toFixed(o.dec)}else s=Math.round(v).toLocaleString('en-US');if(o.year)s=String(Math.round(v));return(o.prefix||'')+s+(o.suffix||'')}
function reveal(a,b,o){const cs=o.start??a+.15,land=o.land??Math.min(b-.6,cs+2.2);
 sfx(a,'whoosh',.8);sfx(cs,'count',1,{t1:land,from:o.from||0,to:o.to,step:o.step||((o.to-(o.from||0))/26)});sfx(cs,'riser',1,{t1:land});sfx(land,'boom',1);sfx(land+.02,'shimmer',.8);
 if(o.subT)sfx(o.subT,'pop',.6);
 NOCAP.push([a,b]);
 scene(a,b,{reveal:true,tr:'flash'},(t)=>{const th=THEMES[o.theme||'ice'];bgStage(t,th[0],th[1]);
  const p=eio(clamp((t-cs)/(land-cs)));
  if(typeof o.tower==='function')o.tower(p,t,land);
  else if(o.tower){const save=CAM;cam(540,1700,64);const n=Math.floor(p*12);for(let i=0;i<12;i++){if(i>=n)continue;const lvl=Math.floor(i/4),q=i%4,x=(q%2)*1.1-1.1,y=Math.floor(q/2)*1.1-1.1;
    if(o.tower==='ice')box(x,y,lvl*1.0,1.05,1.05,.95,'#9fdcff',{ice:true,lw:3.5});
    else if(o.tower==='gold')box(x,y*.6,lvl*.5,1.05,.62,.46,'#ffc93c',{gold:true,lw:3.5});
    else if(o.tower==='red')box(x,y,lvl*1.0,1.05,1.05,.95,'#ff7a85',{lw:3.5});}CAM=save}
  if(o.people){const save=CAM;cam(540,1450,46);const N=o.people,shown=Math.floor(p*N);for(let i=N-1;i>=0;i--){if(i>=shown)continue;const gx=i%7-3,gy=Math.floor(i/7)-1;person(gx*1.0-gy*.0,gy*1.1+gx*0,0,{s:.75,body:o.hiN!==undefined?(i<o.hiN?o.hiCol||'#e0404a':'#8a8fb0'):['#c94b4b','#3f8f6a','#c08a2a','#6a4fb0','#2d7fb8'][i%5],hat:o.hat,bounce:Math.max(0,Math.sin((t-land)*10+i))*.08*(t>land)})}CAM=save}
  rays(t,land,540,800,th[3]);glow(540,800,520,th[5],.4+.6*p);
  const val=lerp(o.from||0,o.to,p);const L2=t-land;
  const pp=L2>0?1+.22*Math.exp(-L2*9)*Math.cos(L2*30):1+.04*Math.sin(t*40)*p;const sh=L2>0&&L2<.25?(1-L2/.25)*14:0;
  const s=fmtNum(val,o);const full=fmtNum(o.to,o);let fs=o.size||330;X.font=`900 ${fs}px IT`;const fw=Math.max(X.measureText(full).width,X.measureText(s).width);if(fw>900)fs=fs*900/fw;
  X.save();X.translate(540+(hash(Math.floor(t*60))-.5)*sh,800+(hash(Math.floor(t*60)+9)-.5)*sh);X.scale(pp,pp);X.font=`900 ${fs}px IT`;X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=26;X.strokeStyle=INK;X.strokeText(s,0,0);
  const tg=X.createLinearGradient(0,-150,0,150);tg.addColorStop(0,th[2]);tg.addColorStop(.55,th[3]);tg.addColorStop(1,th[4]);X.fillStyle=tg;X.fillText(s,0,0);X.restore();
  const la=eo(clamp((t-a-.1)/.4));X.globalAlpha=la;txt(o.label,540,1010+(1-la)*40,o.labelSize||110,'#fff');X.globalAlpha=1;
  const st=o.subT??land;if(o.sub&&t>st){const q=eo(clamp((t-st)/.35));X.globalAlpha=q;txt(o.sub,540,1125,o.subSize||62,'#ffd27a',{w:800});X.globalAlpha=1}
  if(o.extra)o.extra(t,land);
  sparkles(t,land,540,800)})}
// ---------- captions ----------
const CAPS=[];{const tiny=new Set(['a','an','the','of','to','in','on','at','is','it','and','i','he','was','for','so','by','but','or','his','be','as']);
 const ws=[];L.forEach(l=>l.words.forEach(w=>ws.push(w)));
 for(let i=0;i<ws.length;i++){const w=ws[i],n=ws[i+1];const clean=w.w.replace(/[,.:;!?"]+$/,'').replace(/^"/,'');
  if(n&&tiny.has(norm(w.w))&&!/[,.!?]$/.test(w.w)&&n.s-w.e<.15){CAPS.push({s:w.s,e:n.e,text:(clean+' '+n.w.replace(/[,.:;!?"]+$/,'')).toUpperCase()});i++}
  else CAPS.push({s:w.s,e:w.e,text:clean.toUpperCase()})}
 for(let i=0;i<CAPS.length-1;i++){if(CAPS[i+1].s-CAPS[i].e<.35)CAPS[i].e=CAPS[i+1].s}}

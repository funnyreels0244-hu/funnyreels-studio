// ---------- data-driven scenes (history map engine) ----------
const SC=__SC__;
const CAST=SC.cast||{};
function TW(i,at){if(at==null)return ls(i);if(typeof at==='number')return ls(i)+at;const m=String(at).split('+');return wt(i,m[0],1)+(+m[1]||0)}
function WPOS(p){if(typeof p==='string')return C[p]||[0,0];return WP(p[0],p[1])}
function SPOS(e,t){if(e.screen)return e.screen.slice();const s=S2(WPOS(e.at));return[s[0]+(e.dx||0),s[1]+(e.dy||0)]}
const EL=[];SC.lines.forEach((arr,i)=>{(arr||[]).forEach(e=>{const o=Object.assign({},e);o.li=i;o.t0=TW(i,e.at_word??e.when);
 o.t1=e.until==='end'?DUR+1:(e.until!=null?ls(e.until):(i+1<L.length?ls(i+1):DUR+1));if(e.upto)o.t1=TW(i,e.upto);EL.push(o)})});
// camera keys
const KEYS=[];SC.lines.forEach((arr,i)=>{const c=(SC.cam||[])[i];if(!c)return;(Array.isArray(c[0])?c:[c]).forEach(k=>{const p=WP(k[0],k[1]);KEYS.push({t:k[3]!=null?TW(i,k[3]):ls(i),x:p[0],y:p[1],z:k[2]})})});
KEYS.sort((a,b)=>a.t-b.t);if(!KEYS.length)KEYS.push({t:0,x:0,y:0,z:40});
function camera(t){let i=0;while(i<KEYS.length-1&&KEYS[i+1].t<=t)i++;const k=KEYS[i],p=KEYS[Math.max(0,i-1)];const u=eio((t-k.t)/.7);
 const nx=KEYS[i+1]?KEYS[i+1].t:DUR;const drift=1+.06*clamp((t-k.t)/Math.max(1,nx-k.t));CAM={x:lerp(p.x,k.x,u),y:lerp(p.y,k.y,u),z:lerp(p.z,k.z,u)*drift};
 const sh=EL.find(e=>e.type==='shake'&&t>=e.t0&&t<e.t0+.5);if(sh){const a=(1-(t-sh.t0)/.5)*.15;CAM.x+=(hash(t*99)-.5)*a;CAM.y+=(hash(t*77)-.5)*a}}
// extra character looks
function hatX(hat,hy,o,t){
 if(hat==='crown'||hat==='queen'){if(hat==='queen'){X.fillStyle=o.hair||'#2a160c';X.beginPath();X.ellipse(0,hy+10,64,78,0,0,6.28);X.fill();X.stroke()}
  X.fillStyle='#f2c43a';X.beginPath();X.moveTo(-42,hy-36);X.lineTo(-46,hy-92);X.lineTo(-22,hy-62);X.lineTo(0,hy-100);X.lineTo(22,hy-62);X.lineTo(46,hy-92);X.lineTo(42,hy-36);X.closePath();X.fill();X.stroke();
  X.fillStyle='#c0302a';X.beginPath();X.arc(0,hy-56,8,0,6.28);X.fill()}
 if(hat==='helmet'){X.fillStyle='#b8bcc4';X.beginPath();X.arc(0,hy-6,60,Math.PI,0);X.lineTo(60,hy+30);X.lineTo(-60,hy+30);X.closePath();X.fill();X.stroke();X.fillStyle='#1a1a1a';X.fillRect(-44,hy-12,88,12);X.fillStyle='#c0302a';X.beginPath();X.moveTo(-6,hy-64);X.lineTo(6,hy-64);X.lineTo(4,hy+30);X.lineTo(-4,hy+30);X.fill()}
 if(hat==='mongol'){X.fillStyle='#7a4a22';X.beginPath();X.ellipse(0,hy-40,70,22,0,0,6.28);X.fill();X.stroke();X.fillStyle='#c0302a';X.beginPath();X.moveTo(-40,hy-44);X.quadraticCurveTo(0,hy-130,40,hy-44);X.closePath();X.fill();X.stroke();X.fillStyle='#f2c43a';X.beginPath();X.arc(0,hy-100,9,0,6.28);X.fill();X.stroke()}
 if(hat==='ming'){X.fillStyle='#1a1a1a';X.beginPath();X.ellipse(-78,hy-48,30,9,-.15,0,6.28);X.ellipse(78,hy-48,30,9,.15,0,6.28);X.fill();X.stroke();X.beginPath();X.arc(0,hy-32,52,Math.PI,0);X.closePath();X.fill();X.stroke();X.beginPath();X.ellipse(0,hy-78,30,26,0,0,6.28);X.fill();X.stroke()}
 if(hat==='scholar'){X.fillStyle='#f4f1e8';X.beginPath();X.ellipse(0,hy-42,60,30,0,0,6.28);X.fill();X.stroke();X.beginPath();X.ellipse(0,hy-62,46,24,0,0,6.28);X.fill();X.stroke()}
 if(hat==='veil'){X.fillStyle=o.veil||'#3a6a8a';X.beginPath();X.arc(0,hy-4,64,Math.PI*1.0,Math.PI*2.0);X.lineTo(70,hy+70);X.lineTo(-70,hy+70);X.closePath();X.fill();X.stroke();X.fillStyle=o.skin||'#c08a5a';X.beginPath();X.arc(0,hy+2,42,0,6.28);X.fill()}
 if(hat==='kufi'){X.fillStyle=o.cap||'#fff';X.beginPath();X.arc(0,hy-30,46,Math.PI,0);X.closePath();X.fill();X.stroke()}
 if(hat==='hat'){X.fillStyle='#2a2a2a';X.beginPath();X.ellipse(0,hy-40,74,16,0,0,6.28);X.fill();X.stroke();X.fillRect(-40,hy-96,80,56);X.strokeRect(-40,hy-96,80,56)}
}
function propX(p,t){if(!p)return;X.save();X.translate(70,-70);
 if(p==='cup')cup(0,0,.45,t);
 if(p==='book'){X.fillStyle='#7a2a1e';X.strokeStyle=INK;X.lineWidth=5;X.fillRect(-34,-26,68,52);X.strokeRect(-34,-26,68,52);X.fillStyle='#f3e3bd';X.fillRect(-28,-20,56,40);X.beginPath();X.moveTo(0,-20);X.lineTo(0,20);X.stroke()}
 if(p==='scroll'){X.fillStyle='#f3e3bd';X.strokeStyle=INK;X.lineWidth=5;X.fillRect(-30,-40,60,80);X.strokeRect(-30,-40,60,80);X.fillStyle='#c8a46a';X.fillRect(-38,-48,76,12);X.fillRect(-38,36,76,12)}
 if(p==='sword'){X.rotate(-.6);X.fillStyle='#d8dce4';X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(-6,10);X.lineTo(0,-110);X.lineTo(6,10);X.closePath();X.fill();X.stroke();X.fillStyle='#7a4a22';X.fillRect(-26,10,52,10);X.fillRect(-6,20,12,30)}
 if(p==='beans'){for(let i=0;i<5;i++)bean(-30+i*15,-10-Math.abs(Math.sin(t*6+i))*10,.35,i)}
 if(p==='flag'){X.strokeStyle=INK;X.lineWidth=6;X.beginPath();X.moveTo(0,60);X.lineTo(0,-110);X.stroke();X.fillStyle='#c0302a';X.beginPath();X.moveTo(0,-110);X.quadraticCurveTo(40,-120+Math.sin(t*6)*8,80,-100);X.lineTo(80,-60);X.quadraticCurveTo(40,-80+Math.sin(t*6)*8,0,-70);X.fill();X.stroke()}
 if(p==='gold'){X.fillStyle='#f2c43a';X.strokeStyle=INK;X.lineWidth=4;for(let i=0;i<4;i++){X.beginPath();X.ellipse(-20+i*12,-i*10,22,9,0,0,6.28);X.fill();X.stroke()}}
 if(p==='chess')chessIcon(0,0,.5);
 if(p==='lens'){X.strokeStyle=INK;X.lineWidth=6;X.fillStyle='rgba(180,220,255,.7)';X.beginPath();X.arc(0,-20,26,0,6.28);X.fill();X.stroke();X.beginPath();X.moveTo(18,0);X.lineTo(44,30);X.stroke()}
 X.restore()}
function person(x,y,s,t,e){const c=Object.assign({},CAST[e.who]||{},e);let face=c.face;if(c.face2&&t>=c.f2t)face=c.face2;
 token(x,y,s,t,{who:e.who,hat:['sufi','turban','mamluk','ottoman','hood','pilgrim'].includes(c.hat)?c.hat:null,robe:c.robe,beard:c.beard,skin:c.skin,face,glasses:c.glasses,vib:c.vib,sweat:c.sweat,seed:c.seed||(e.who||'x').length,look:c.look,open:c.open,bob:c.bob,
  prop:()=>{propX(c.prop,t)},hatx:(hy)=>hatX(c.hat,hy,c,t)})}
// icons
function chessIcon(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle=INK;X.lineWidth=6;for(let i=0;i<4;i++)for(let j=0;j<4;j++){X.fillStyle=(i+j)%2?'#5a3a1a':'#f3e3bd';X.fillRect(-80+i*40,-80+j*40,40,40)}X.strokeRect(-80,-80,160,160);
 X.fillStyle='#fff';X.beginPath();X.moveTo(-20,30);X.lineTo(20,30);X.lineTo(14,0);X.quadraticCurveTo(30,-30,0,-50);X.quadraticCurveTo(-30,-40,-20,-10);X.lineTo(-10,-10);X.closePath();X.fill();X.stroke();X.restore()}
function building(x,y,s,kind,t){X.save();X.translate(x,y);X.scale(s,s);X.lineWidth=6;X.strokeStyle=INK;
 if(kind==='dome'||kind==='mosque'||kind==='uni'){X.fillStyle='#e8d0a0';X.fillRect(-70,-70,140,70);X.strokeRect(-70,-70,140,70);X.fillStyle=kind==='uni'?'#3a8a6a':'#4a8ac0';X.beginPath();X.arc(0,-70,44,Math.PI,0);X.fill();X.stroke();
  if(kind==='mosque'){X.fillStyle='#e8d0a0';X.fillRect(80,-130,22,130);X.strokeRect(80,-130,22,130);X.beginPath();X.moveTo(76,-130);X.lineTo(91,-160);X.lineTo(106,-130);X.fill();X.stroke()}
  X.fillStyle='#3a2414';X.beginPath();X.arc(0,-20,16,Math.PI,0);X.lineTo(16,0);X.lineTo(-16,0);X.fill()}
 if(kind==='church'){X.fillStyle='#e0d8c8';X.fillRect(-60,-80,120,80);X.strokeRect(-60,-80,120,80);X.beginPath();X.moveTo(-66,-80);X.lineTo(0,-130);X.lineTo(66,-80);X.closePath();X.fill();X.stroke();X.fillRect(-4,-170,8,40);X.fillRect(-16,-158,32,8)}
 if(kind==='castle'){X.fillStyle='#b8a890';X.fillRect(-80,-80,160,80);X.strokeRect(-80,-80,160,80);for(let i=0;i<5;i++){X.fillRect(-80+i*36,-100,22,20);X.strokeRect(-80+i*36,-100,22,20)}X.fillStyle='#3a2414';X.fillRect(-18,-40,36,40)}
 if(kind==='tent'){X.fillStyle='#e8e0d0';X.beginPath();X.moveTo(-80,0);X.lineTo(0,-90);X.lineTo(80,0);X.closePath();X.fill();X.stroke();X.fillStyle='#3a2414';X.beginPath();X.moveTo(-14,0);X.lineTo(0,-40);X.lineTo(14,0);X.fill()}
 if(kind==='temple'){X.fillStyle='#e8dcc0';X.fillRect(-90,-20,180,20);X.strokeRect(-90,-20,180,20);for(let i=0;i<5;i++){X.fillRect(-80+i*38,-90,16,70);X.strokeRect(-80+i*38,-90,16,70)}X.beginPath();X.moveTo(-100,-90);X.lineTo(0,-140);X.lineTo(100,-90);X.closePath();X.fill();X.stroke()}
 if(kind==='dam'){X.fillStyle='#b8a890';X.beginPath();X.moveTo(-120,0);X.lineTo(-100,-60);X.lineTo(100,-60);X.lineTo(120,0);X.closePath();X.fill();X.stroke();X.fillStyle='#4a8ac0';X.fillRect(-100,-90,200,30);X.strokeRect(-100,-90,200,30)}
 if(kind==='fire'){for(let i=0;i<5;i++){X.fillStyle=['#ff5a1a','#ffb02a','#ffd84a'][i%3];X.beginPath();const h=60+Math.sin(t*12+i*2)*20;X.moveTo(-40+i*20,0);X.quadraticCurveTo(-50+i*20,-h,-30+i*20+Math.sin(t*9+i)*8,-h*1.3);X.quadraticCurveTo(-10+i*20,-h*.6,0+i*20-20,0);X.fill()}}
 if(kind==='book')propX('book',t);
 if(kind==='chess')chessIcon(0,-60,.8);
 if(kind==='zero'){txt('0',0,-70,170,'#f2c43a',{sc:INK,lw:16})}
 if(kind==='box'){X.fillStyle='#3a2a1a';X.fillRect(-90,-110,180,110);X.strokeRect(-90,-110,180,110);X.fillStyle='#fffbe0';X.beginPath();X.arc(-90,-55,8,0,6.28);X.fill();X.globalAlpha=.6;X.fillStyle='#fff6c0';X.beginPath();X.moveTo(-200,-120);X.lineTo(-90,-58);X.lineTo(-90,-52);X.lineTo(-200,10);X.fill();X.globalAlpha=1;
  X.save();X.translate(60,-55);X.scale(1,-1);X.fillStyle='#ffd84a';X.beginPath();X.moveTo(-20,30);X.lineTo(0,-20);X.lineTo(20,30);X.fill();X.restore()}
 if(kind==='ship')ship(0,-20,1,t);
 if(kind==='cup')cup(0,-40,1,t);
 if(kind==='coffeehouse')coffeehouse(0,0,1,t);
 if(kind==='skull'){X.fillStyle='#f4f1e8';X.beginPath();X.arc(0,-60,40,0,6.28);X.fill();X.stroke();X.fillStyle=INK;X.beginPath();X.arc(-14,-62,9,0,6.28);X.arc(14,-62,9,0,6.28);X.fill()}
 if(kind==='horse'){X.fillStyle='#7a4a22';X.beginPath();X.ellipse(0,-50,60,28,0,0,6.28);X.fill();X.stroke();X.beginPath();X.moveTo(40,-60);X.lineTo(80,-100);X.lineTo(96,-88);X.lineTo(60,-50);X.fill();X.stroke();
  for(const lx of[-40,-20,20,40]){X.beginPath();X.moveTo(lx,-30);X.lineTo(lx+Math.sin(t*14+lx)*10,10);X.stroke()}}
 if(['gold','scroll','sword','flag','lens'].includes(kind)){X.save();X.translate(-70,0);X.scale(1.6,1.6);propX(kind,t);X.restore()}
 if(kind==='crown'){X.globalAlpha=.35;X.fillStyle='#fff6b0';X.beginPath();X.arc(0,-60,110,0,6.28);X.fill();X.globalAlpha=1;X.save();X.translate(0,40);X.scale(1.8,1.8);hatX('crown',-60,{},t);X.restore()}
 if(kind==='arrow'){X.strokeStyle=INK;X.lineWidth=6;X.beginPath();X.moveTo(-60,0);X.lineTo(60,0);X.stroke();X.beginPath();X.moveTo(60,0);X.lineTo(40,-12);X.lineTo(40,12);X.closePath();X.fillStyle=INK;X.fill()}
 X.restore()}
function render_el(e,t){const u=t-e.t0;if(t<e.t0||t>=e.t1)return;const P=()=>SPOS(e,t);
 switch(e.type){
 case'night':X.fillStyle='rgba(20,20,70,.38)';X.fillRect(0,0,W,H);X.fillStyle='#fff6d0';X.beginPath();X.arc(860,520,60,0,6.28);X.fill();X.fillStyle='rgba(20,20,70,.65)';X.beginPath();X.arc(885,505,55,0,6.28);X.fill();break;
 case'dim':X.fillStyle=`rgba(20,10,5,${e.a||.4})`;X.fillRect(0,0,W,H);break;
 case'flash':if(u<.3){X.fillStyle=`rgba(255,255,255,${.6*(1-u/.3)})`;X.fillRect(0,0,W,H)}break;
 case'ribbon':ribbon(t,e.t0,e.text,e.y||250,e.color);break;
 case'closeup':{const a=clamp(u/.15);X.save();X.globalAlpha=a;const g=X.createRadialGradient(540,950,120,540,950,1150);g.addColorStop(0,e.bg1||'#6b4630');g.addColorStop(1,e.bg2||'#160d08');X.fillStyle=g;X.fillRect(0,0,W,H);X.fillStyle='rgba(255,228,160,.10)';X.beginPath();X.moveTo(390,0);X.lineTo(690,0);X.lineTo(960,1850);X.lineTo(120,1850);X.closePath();X.fill();X.restore();X.save();X.globalAlpha=a;person(e.x||540,e.y||1720,(e.s||4)*(0.94+0.06*clamp(u/.5)),t,{who:e.who,face:e.face});X.restore();break}
 case'title':title(t,e.l1,e.l2);break;
 case'city':city(e.name,clamp(u/.3),{dy:e.dy??-40,dx:e.dx});break;
 case'label':{const p=P();X.globalAlpha=clamp(u/.3);txt(e.text,p[0],p[1],e.size||48,e.color||'#fff7e0',{sc:INK,lw:10,rot:e.rot});X.globalAlpha=1;break}
 case'token':{let p=P();if(!e.screen&&!e.free){if(p[0]<-200||p[0]>1280||p[1]<-200||p[1]>2120)p=[540,1080];else p=[Math.min(930,Math.max(150,p[0])),Math.min(1620,Math.max(420,p[1]))]}if(e.move){const m=e.move;const ts=TW(e.li,m.at_word)??e.t0;const k=eio((t-ts)/(m.dur||1.5));const q=m.screen?m.screen:(()=>{const s=S2(WPOS(m.to));return[s[0]+(m.dx||0),s[1]+(m.dy||0)]})();p=[lerp(p[0],q[0],k),lerp(p[1],q[1],k)]}
  const sc=(e.s||1)*(e.pop===false?1:pop(t,e.t0,.3));if(e.face2_at)e.f2t=TW(e.li,e.face2_at);person(p[0],p[1],sc,t,e);if(e.zzz)zzz(t,p[0]+90*sc,p[1]-220*sc);if(e.sparkle)sparkles(t,p[0],p[1]-150*sc,200*sc);if(e.name)txt(e.name,p[0],p[1]+50*sc+16,34,'#fff',{lw:7});break}
 case'icon':{const p=P();const n=e.n||1;const nn=e.grow?Math.min(n,1+Math.floor(u*e.grow)):n;for(let i=0;i<nn;i++){const a=hash(i+1)*6.28,r=i?(e.spread||200)*(.4+.6*hash(i+5)):0;building(p[0]+Math.cos(a)*r,p[1]+Math.sin(a)*r*.7,(e.s||1)*pop(t,e.t0+(e.grow?i/e.grow:0),.3),e.kind,t)}if(e.name)txt(e.name,p[0],p[1]+40,34,'#fff',{lw:7});break}
 case'bubble':bubble(t,e.t0,e.t1,e.text,e.x||540,e.y||560,{size:e.size||70,tail:e.tail,col:e.color});break;
 case'stamp':{const ml=String(e.text).replace(/\n/g,' ').length;const sz=Math.min(e.size||100,800/(0.76*Math.max(1,ml)));const sx=Math.min(Math.max(e.x||540,100+0.38*sz*ml),980-0.38*sz*ml);stamp(t,e.t0,e.text,sx,e.y||600,e.color||'#c0302a',e.rot??-.1,sz);break}
 case'route':{const k=clamp(u/(e.dur||2));const q=route(WPOS(e.from),WPOS(e.to),k,e.color||'#7a2a1e',e.bend??-.25);if(q&&e.icon){if(e.icon==='person')person(q[0],q[1]+30,e.s||.8,t,e);else building(q[0],q[1]+20,e.s||.6,e.icon,t)}break}
 case'empire':{const a=clamp(u/.5)*(t>e.t1-.4&&e.until!=='end'&&!e.keep?clamp((e.t1-t)/.4):1);empire(MAP.layers[e.layer]||[],e.color||'#c4302a',a,e.reveal?{reveal:clamp(u/e.reveal)*(e.r||1),from:WPOS(e.from)}:{});break}
 case'count':{const k=clamp(u/(e.dur||1.6));const v=Math.round(lerp(e.from,e.to,eo(k)));txt((e.prefix||'')+v.toLocaleString('en-US')+(e.suffix||''),e.x||540,e.y||1250,e.size||130,'#ffe066',{sc:'#1a0c06',lw:16});break}
 case'card':{card(t,e.t0,e.t1,(uu)=>{const FIT=(s,z)=>Math.min(z,760/(0.66*Math.max(1,s.length)));if(e.title)txt(e.title,0,-380,FIT(e.title,e.tsize||70),'#7a2a1e',{lw:0});if(e.icon){const IS=e.isize||1.8;const P=e.icon==='book';building(P?-70*IS:0,P?-150+70*IS:-60,IS,e.icon,t)}if(e.big)txt(e.big,0,e.bigy??80,FIT(e.big,e.bsize||110),e.bcolor||'#3a2414',{lw:0});
   (e.items||[]).forEach((it,j)=>{const ta=TW(e.li,it[1]);if(t>=ta){X.globalAlpha=clamp((t-ta)/.2);txt(it[0],0,((e.iy??40)>400?(e.iy-960):(e.iy??40))+j*100,it[2]||58,'#3a2414',{lw:0});X.globalAlpha=1}});
   if(e.sub)txt(e.sub,0,360,e.ssize||64,e.scolor||'#c0302a',{lw:0})});break}
 case'vs':{X.fillStyle='rgba(20,10,5,.35)';X.fillRect(0,0,W,H);const sides=[[e.left,290,e.lt],[e.right,790,e.rt]];sides.forEach(([sd,x,at])=>{const k=pop(t,TW(e.li,at),.3);if(k<=0)return;X.save();X.translate(x,860);X.scale(k,k);X.fillStyle=sd.color;X.beginPath();X.roundRect(-230,-330,460,640,30);X.fill();X.lineWidth=10;X.strokeStyle='rgba(0,0,0,.45)';X.stroke();X.restore();
   person(x,1000,1.4*k,t,{who:sd.who});txt(sd.label,x,600,sd.size||76,'#fff',{lw:12})});
   const v=pop(t,TW(e.li,e.rt)+.2,.3);if(v>0){X.save();X.translate(540,860);X.scale(v,v);X.fillStyle='#ffd23a';X.beginPath();X.arc(0,0,90,0,6.28);X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();txt('VS',0,6,80,INK,{lw:0});X.restore()}
   X.font='900 80px IT';const qs=Math.min(e.qsize||80,80*960/Math.max(1,X.measureText(e.q).width));txt(e.q,540,330,qs,'#ffe066',{sc:'#1a0c06',lw:16});if(t>le(e.li)-.15)txt('COMMENT 👇',540,1290,90,'#fff',{sc:'#1a0c06',lw:16});break}
 case'magnifier':{const p=e.screen||[780,1520];magnifier(t,e.t0,e.t1,p[0],p[1],e.r||210,(uu)=>{X.fillStyle='#e8d4a8';X.fillRect(-300,-300,600,600);building(0,60,e.s||1.3,e.kind,t)});break}
 case'zzz':{const p=P();zzz(t,p[0],p[1]);break}
 case'sparkles':{const p=P();sparkles(t,p[0],p[1],e.r||200);break}
 }}
const ORDER={empire:0,night:1,dim:2,route:3,city:4,label:4,icon:5,token:6,count:7,card:8,magnifier:8,vs:8,bubble:9,ribbon:9,title:9,stamp:10,flash:11,zzz:7,sparkles:7};
const ELS=EL.slice().sort((a,b)=>(ORDER[a.type]??5)-(ORDER[b.type]??5));
function opener(t){ // Dec 1: face-off in the first ~2.5 s (research: winners show the conflict + characters at once)
 if(t>2.75)return;const TI=ELS.find(e=>e.type==='title'),V=ELS.find(e=>e.type==='vs');if(!TI||!V||!V.left||!V.right)return;
 const a=t<2.25?1:clamp(1-(t-2.25)/.45);X.save();X.globalAlpha=a;
 [[V.left,300,.02],[V.right,780,.22]].forEach(([sd,x,t0])=>{const k=pop(t,t0,.28);if(k<=0)return;X.save();X.translate(x,1160);X.scale(.74*k,.74*k);X.fillStyle=sd.color;X.beginPath();X.roundRect(-230,-330,460,640,30);X.fill();X.lineWidth=10;X.strokeStyle='rgba(0,0,0,.45)';X.stroke();X.restore();
  person(x,1265,1.05*k,t,{who:sd.who});txt(sd.label,x,955,Math.min(64,sd.size||64),'#fff',{lw:12})});
 const v=pop(t,.45,.25);if(v>0){X.save();X.translate(540,1160);X.scale(.8*v,.8*v);X.fillStyle='#ffd23a';X.beginPath();X.arc(0,0,90,0,6.28);X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();txt('VS',0,6,80,INK,{lw:0});X.restore()}
 X.restore();title(t,TI.l1,TI.l2)}
function frame(t){X.setTransform(1,0,0,1,0,0);camera(t);drawMap(t);
 for(const e of ELS)render_el(e,t);
 opener(t);
 const v=X.createRadialGradient(W/2,H*.45,H*.3,W/2,H*.5,H*.85);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(40,20,5,.5)');X.fillStyle=v;X.fillRect(0,0,W,H);
 X.globalAlpha=.10;X.globalCompositeOperation='multiply';X.drawImage(grain,-hash(Math.floor(t*12))*40,0,W+80,H);X.globalCompositeOperation='source-over';X.globalAlpha=1;
 captions(t);badge(t)}
function badge(t){if(!SC.series)return;const nL=SC.lines.length;if(t<ls(1)||(nL>2&&t>ls(nL-1)))return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.max(0,Math.min(1,(t-ls(1))/0.3));X.font='900 40px IT';const s=SC.series;const w=X.measureText(s).width+56,h=64,x=540-w/2,y=118,r=32;X.fillStyle='rgba(20,12,6,.85)';X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath();X.fill();X.lineWidth=4;X.strokeStyle='#ffd35a';X.stroke();X.fillStyle='#ffd35a';X.textAlign='center';X.textBaseline='middle';X.fillText(s,540,y+h/2+3);X.restore()}
window.__frame=frame;
window.addEventListener('hf-seek',e=>frame(e.detail.time));
document.fonts.load('900 40px IT').then(()=>document.fonts.ready).then(()=>{frame(0);window.__sceneReady()});

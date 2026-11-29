// shared scene helpers
let t0f=0;
function bgSky(t){X.fillStyle=vgrad([[0,'#3d8fe8'],[.55,'#bfe3ff'],[.56,'#9fc98a'],[1,'#5f9a5a']]);X.fillRect(-200,-200,W+400,H+400);glow(820,300,520,'rgba(255,245,200,.9)',1);
 X.filter='blur(5px)';X.fillStyle='#7d93c9';for(let i=0;i<9;i++){const w=90+hash(i)*70,h=160+hash(i+4)*260;X.fillRect(i*130-40,1080-h,w,h)}X.filter='none'}
function bgRoom(t,c1='#f2d7b0',c2='#c99a6a'){X.fillStyle=vgrad([[0,c1],[.62,c1],[.63,c2],[1,shade(c2,.8)]]);X.fillRect(-200,-200,W+400,H+400);glow(540,500,700,'rgba(255,240,210,.6)',1)}
function tv(x,y,w,h,fn){X.save();X.translate(x,y);X.fillStyle='#2a2238';X.beginPath();X.roundRect(-w/2-30,-h/2-30,w+60,h+60,30);X.fill();X.lineWidth=7;X.strokeStyle=INK;X.stroke();
 X.beginPath();X.roundRect(-w/2,-h/2,w,h,14);X.clip();X.fillStyle='#4a8fe0';X.fillRect(-w/2,-h/2,w,h);fn&&fn(w,h);X.restore();
 X.save();X.translate(x,y);line([-60,h/2+30],[-100,h/2+90],INK,12);line([60,h/2+30],[100,h/2+90],INK,12);X.restore()}
function nameTag(t,t0,name,sub,y=1340){const k=pop(t,t0);if(k<=0)return;X.save();X.translate(540,y);X.scale(k,k);X.fillStyle=INK;X.beginPath();X.roundRect(-300,-70,600,140,24);X.fill();txt(name,0,-18,60,'#fff',{stroke:false});txt(sub,0,36,38,'#ffd27a',{stroke:false,w:800});X.restore()}
function speedLines(t,a=.5){X.save();X.globalAlpha=a;X.strokeStyle='#fff';X.lineWidth=6;for(let i=0;i<24;i++){const ang=hash(i)*6.28,r0=380+((t*900+hash(i+3)*600)%500);X.beginPath();X.moveTo(540+Math.cos(ang)*r0,900+Math.sin(ang)*r0);X.lineTo(540+Math.cos(ang)*(r0+140),900+Math.sin(ang)*(r0+140));X.stroke()}X.restore()}
function kidney(x,y,s,face,t,i){X.save();X.translate(x,y+Math.sin(t*12+i)*6);X.scale(s,s);X.beginPath();X.moveTo(0,-120);X.bezierCurveTo(110,-140,140,40,40,110);X.bezierCurveTo(-60,170,-130,40,-60,-10);X.bezierCurveTo(-20,-40,-90,-110,0,-120);X.fillStyle='#e07a8a';X.fill();X.lineWidth=7;X.strokeStyle=INK;X.stroke();
 X.lineWidth=6;line([-20,-30],[10,-15],INK,8);line([60,-30],[30,-15],INK,8);X.beginPath();X.arc(20,0,8,0,6.28);X.arc(40,0,8,0,6.28);X.fillStyle=INK;X.fill();X.beginPath();X.ellipse(25,50,26,18,0,0,6.28);X.fillStyle='#7a1f3a';X.fill();X.restore()}
function split(t,n,tA,tB,drawA,drawB,la,lb){
 const a=eo(clamp((t-tA)/.35)),b=eo(clamp((t-tB)/.35));
 X.fillStyle='#e0404a';X.fillRect(-200,-200,W+400,960+200-(1-a)*0);X.fillStyle='#2d7fb8';X.fillRect(-200,960,W+400,1200);
 X.fillStyle=vgrad([[0,'rgba(255,255,255,.12)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.25)']]);X.fillRect(-200,-200,W+400,H+400);
 X.save();X.translate(-W*(1-a),0);drawA();X.fillStyle='#fff';X.beginPath();X.arc(110,560,62,0,6.28);X.fill();X.lineWidth=8;X.strokeStyle=INK;X.stroke();txt('A',110,566,80,'#e0404a',{stroke:false});fitTxt(la,540,830,62,'#fff');X.restore();
 X.save();X.translate(W*(1-b),0);X.globalAlpha=t>tB?1:.0;drawB();X.fillStyle='#fff';X.beginPath();X.arc(110,1100,62,0,6.28);X.fill();X.lineWidth=8;X.strokeStyle=INK;X.stroke();txt('B',110,1106,80,'#2d7fb8',{stroke:false});fitTxt(lb,540,1400,62,'#fff');X.restore();X.globalAlpha=1;
 line([0,960],[W,960],INK,14);const vk=pop(t,tB,.3);if(vk>0){X.save();X.translate(540,960);X.scale(vk,vk);X.fillStyle='#ffd27a';X.beginPath();X.arc(0,0,78,0,6.28);X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();txt('VS',0,6,70,INK,{stroke:false});X.restore()}
 X.fillStyle=INK;X.beginPath();X.roundRect(330,240,420,96,22);X.fill();txt(typeof n==='string'?n:'ROUND '+n,540,290,62,'#5fe0a0',{stroke:false})}
function countdown(t,times){for(let i=0;i<3;i++){const u=t-times[i];if(u<0||u>.85)continue;const k=u<.15?lerp(2.2,1,eo(u/.15)):1;
 X.save();X.globalAlpha=Math.min(1,(.85-u)*5);X.translate(540,960);X.scale(k,k);X.fillStyle='#1d1230';X.beginPath();X.arc(0,0,190,0,6.28);X.fill();X.lineWidth=14;X.strokeStyle='#5fe0a0';X.stroke();
 X.beginPath();X.arc(0,0,190,-Math.PI/2,-Math.PI/2+6.283*(1-u/.85));X.strokeStyle='#ffd27a';X.lineWidth=14;X.stroke();txt(String(3-i),0,12,240,'#fff',{stroke:false});X.restore()}X.globalAlpha=1}
function bigX(x,y,r,a){if(a<=0)return;X.save();X.translate(x,y);X.globalAlpha=a;line([-r,-r],[r,r],INK,40);line([r,-r],[-r,r],INK,40);line([-r,-r],[r,r],'#e0404a',26);line([r,-r],[-r,r],'#e0404a',26);X.restore()}
function duck(x,y,s,t){X.save();X.translate(x,y+Math.sin(t*5)*6);X.scale(s,s);X.lineWidth=6;X.strokeStyle=INK;
 X.fillStyle='rgba(20,10,40,.25)';X.beginPath();X.ellipse(0,130,170,28,0,0,6.28);X.fill();
 line([-30,90],[-30,130],'#f28c28',14);line([30,90],[30,130],'#f28c28',14);
 X.beginPath();X.ellipse(0,40,150,100,0,0,6.28);X.fillStyle='#ffd83a';X.fill();X.stroke();
 X.beginPath();X.ellipse(-20,40,70,45,-.3,0,6.28);X.fillStyle='#f2c22a';X.fill();X.stroke();
 X.beginPath();X.arc(90,-80,75,0,6.28);X.fillStyle='#ffd83a';X.fill();X.stroke();
 X.beginPath();X.moveTo(150,-80);X.quadraticCurveTo(230,-70,215,-45);X.quadraticCurveTo(180,-40,150,-50);X.closePath();X.fillStyle='#f28c28';X.fill();X.stroke();
 X.fillStyle=INK;X.beginPath();X.arc(110,-100,11,0,6.28);X.fill();line([85,-128],[130,-118],INK,8);X.restore()}
function pennyCoin(x,y,r,t){X.save();X.translate(x,y);X.scale(Math.cos(t*2)*.25+.75,1);X.beginPath();X.arc(0,0,r,0,6.28);X.fillStyle='#c87a3a';X.fill();X.lineWidth=7;X.strokeStyle=INK;X.stroke();
 X.beginPath();X.arc(0,0,r*.8,0,6.28);X.strokeStyle='#a0582a';X.lineWidth=5;X.stroke();txt('1¢',0,6,r*.8,'#ffe0b0',{stroke:false});X.restore()}
function numCard(t,t0,n){const k=pop(t,t0,.35);if(k<=0)return;X.save();X.translate(540,330);X.rotate(-.06);X.scale(k,k);X.fillStyle='#ff7ab8';X.beginPath();X.roundRect(-130,-95,260,190,30);X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();txt('#'+n,0,8,140,INK,{stroke:false});X.restore()}
function qmarks(t){for(let i=0;i<10;i++){const x=(hash(i)*W+t*30*(i%2?1:-1)+W)%W,y=(hash(i+3)*H-t*60+H*3)%H;X.globalAlpha=.25;txt('?',x,y,90+hash(i+5)*80,'#ffb3d9',{stroke:false});X.globalAlpha=1}}
function tree(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.lineWidth=6;X.strokeStyle=INK;X.beginPath();X.roundRect(-22,-40,44,140,10);X.fillStyle='#8a5634';X.fill();X.stroke();
 [[0,-150,110],[-80,-80,80],[80,-80,80],[0,-60,90]].forEach(b=>{X.beginPath();X.arc(b[0],b[1],b[2],0,6.28);X.fillStyle='#3fa86a';X.fill();X.stroke()});X.restore()}

function fitTxt(str,x,y,size,col){X.font=`900 ${size}px IT`;const w=X.measureText(str).width;txt(str,x,y,w>960?size*960/w:size,col)}

function heart(x,y,r,col,beat){X.save();X.translate(x,y);const k=1+.12*beat;X.scale(k,k);X.beginPath();X.moveTo(0,r*.35);X.bezierCurveTo(-r*1.1,-r*.4,-r*.5,-r*1.2,0,-r*.5);X.bezierCurveTo(r*.5,-r*1.2,r*1.1,-r*.4,0,r*.35);X.fillStyle=col;X.fill();X.lineWidth=5;X.strokeStyle=INK;X.stroke();X.restore()}

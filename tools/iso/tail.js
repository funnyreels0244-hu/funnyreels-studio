// ===== frame renderer =====
S.sort((a,b)=>a.a-b.a);
if(!IS_NODE){
const C=document.getElementById('c');X=C.getContext('2d');
var grain=document.createElement('canvas');grain.width=grain.height=512;{const g=grain.getContext('2d'),im=g.createImageData(512,512);for(let i=0;i<im.data.length;i+=4){const v=hash(i*.37)*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}g.putImageData(im,0,0)}
}
function badge(t){const a=eo(clamp((t-.15)/.4));X.save();X.globalAlpha=a;X.translate(-300*(1-a),0);
 X.font='900 46px IT';const tw=Math.max(X.measureText(EP.title).width,(X.font='700 28px IT',X.measureText(EP.series).width))+240;
 X.fillStyle=INK;X.beginPath();X.roundRect(48,96,tw,108,22);X.fill();X.fillStyle=EP.color||'#ffd27a';X.beginPath();X.roundRect(56,104,120,92,16);X.fill();
 X.font='900 54px IT';X.textAlign='center';X.textBaseline='middle';X.fillStyle=INK;X.font=(EP.tag?'900 40px IT':'900 54px IT');X.fillText(EP.tag||('EP.'+EP.n),116,152);
 X.textAlign='left';X.fillStyle='#ffffff';X.font='900 46px IT';X.fillText(EP.title,196,140);X.font='700 28px IT';X.fillStyle='#bba8ff';X.fillText(EP.series,198,180);X.restore()}
function drawCap(t){if(NOCAP.some(([a,b])=>t>=a-.02&&t<b))return;const c=CAPS.find(c=>t>=c.s-.03&&t<c.e);if(!c)return;
 const u=t-c.s,k=1+.12*Math.exp(-Math.max(0,u)*14);X.save();X.translate(540,(typeof CAPY!=='undefined'?CAPY:1585));X.scale(k,k);X.font='900 100px IT';X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=18;X.shadowOffsetY=6;X.lineWidth=14;X.strokeStyle='#0e0612';X.strokeText(c.text,0,0);X.shadowColor='transparent';X.fillStyle='#ffffff';X.fillText(c.text,0,0);X.restore()}
function draw(t){
 const i=Math.max(0,S.findIndex(s=>t>=s.a-1e-4&&t<s.b));const sc=S[i]||S[S.length-1];const u=t-sc.a,d=sc.b-sc.a;
 X.setTransform(1,0,0,1,0,0);X.filter='none';X.fillStyle='#000';X.fillRect(0,0,W,H);
 let pz=0;PUNCH.forEach(([pt,a])=>{const k=t-pt;if(k>=0&&k<1.2)pz+=a*(1-Math.exp(-k*28))*Math.exp(-k*2.2)});
 const z=(sc.o.reveal?1:1+(sc.o.push??.06)*eio(clamp(u/Math.max(d,1))))*(1+pz);const pan=(sc.o.pan||0)*eio(clamp(u/Math.max(d,1)));
 X.save();X.translate(540,960);X.scale(z,z);X.rotate((sc.o.dutch||0)+(-.01*Math.sin(t*.6)));X.translate(-540-pan,-960);
 sc.fn(t,u,d);X.restore();
 // transition: flash on scene start
 if(i>0&&u<.14&&sc.o.tr!=='cut'){X.fillStyle=`rgba(255,250,235,${.7*(1-u/.14)})`;X.fillRect(0,0,W,H)}
 // grade
 const v=X.createRadialGradient(W/2,H*.45,H*.25,W/2,H*.5,H*.8);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(14,4,24,.55)');X.fillStyle=v;X.fillRect(0,0,W,H);
 const st=Math.floor(t*12);X.globalAlpha=.06;X.globalCompositeOperation='overlay';X.drawImage(grain,-hash(st)*60,-hash(st+1)*60,W+120,H+120);X.globalCompositeOperation='source-over';X.globalAlpha=1;
 badge(t);drawCap(t)}
if(!IS_NODE){window.addEventListener('hf-seek',e=>draw(e.detail.time));
 document.fonts.load('900 40px IT').then(()=>document.fonts.ready).then(()=>{draw(0);window.__sceneReady()})}
else{console.log(JSON.stringify({cues:CUES,scenes:S.map(s=>[s.a,s.b]),nocap:NOCAP}))}

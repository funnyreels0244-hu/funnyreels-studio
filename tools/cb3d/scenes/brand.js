import * as K from './lib/cb_core.js'; const { THREE, V, ctx, W, H } = K;
const im = new Image(); im.src = '/scenes/earth.png'; await im.decode(); K.FLAG_DRAW.earth = x => x.drawImage(im, 0, 0, 512, 512); K.setLook(2);
const g = new THREE.Group(); K.scene.add(g); const B = {}; const ball = (k, code, o = {}) => (B[k] = K.makeBall(code, { parent: g, ...o }));
ball('earthJ', 'earth', { eyeS: 1.22, lid: 'rgb(28,104,52)' }); ball('earth', 'earth', { eyeS: 1.22, lid: 'rgb(28,104,52)' }); ball('ye', 'ye', { eyeS: 1.08 }); ball('us', 'us', { eyeS: 1.08 });
for (const c of ['eg', 'de', 'nl', 'uk', 'tr', 'jp', 'it', 'fr']) ball('b_' + c, c); ball('b_ye', 'ye'); ball('b_us', 'us');

Object.assign(K.FLAG_DRAW, {
  ng: x => { ['#008751', '#fbfaf5', '#008751'].forEach((c, i) => { x.fillStyle = c; x.fillRect(Math.round(i * 170.7), 0, 172, 512); }); },
  gh: x => { ['#CE1126', '#FCD116', '#006B3F'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, Math.round(i * 170.7), 512, 172); }); x.fillStyle = '#111'; K.starPath(x, 256, 256, 74); },
  ar: x => { ['#74ACDF', '#fbfaf5', '#74ACDF'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, Math.round(i * 170.7), 512, 172); }); x.fillStyle = '#F6B40E'; K.starPath(x, 256, 256, 56, 0, 14, 0.6); },
  ind: x => { ['#FF9933', '#fbfaf5', '#138808'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, Math.round(i * 170.7), 512, 172); }); x.strokeStyle = '#000080'; x.lineWidth = 10; x.beginPath(); x.arc(256, 256, 58, 0, 7); x.stroke(); x.lineWidth = 4; for (let i = 0; i < 24; i++) { x.beginPath(); x.moveTo(256, 256); x.lineTo(256 + 56 * Math.cos(i / 24 * 6.283), 256 + 56 * Math.sin(i / 24 * 6.283)); x.stroke(); } },
  cn: x => { x.fillStyle = '#DE2910'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#FFDE00'; K.starPath(x, 140, 130, 62); for (const [a, b] of [[228, 62], [262, 104], [262, 158], [228, 198]]) K.starPath(x, a, b, 21); },
  id: x => { x.fillStyle = '#CE1126'; x.fillRect(0, 0, 512, 256); x.fillStyle = '#fbfaf5'; x.fillRect(0, 256, 512, 256); },
  co: x => { x.fillStyle = '#FCD116'; x.fillRect(0, 0, 512, 256); x.fillStyle = '#003893'; x.fillRect(0, 256, 512, 128); x.fillStyle = '#CE1126'; x.fillRect(0, 384, 512, 128); } });
const WORLD = ['ca', 'mx', 'ng', 'jp', 'fr', 'br', 'eg', 'uk', 'ind', 'us', 'it', 'tr', 'ar', 'de', 'ye', 'cn', 'gh', 'se', 'co', 'id', 'nl'];
for (const c of WORLD) ball('w_' + c, c, { eyeS: 1.15 });
function nature() {
  const ink = '#17131a', HY = 640; const g0 = ctx.createLinearGradient(0, 0, 0, HY); g0.addColorStop(0, '#2f9be0'); g0.addColorStop(0.62, '#8fd6f5'); g0.addColorStop(1, '#fdf0c8'); ctx.fillStyle = g0; ctx.fillRect(0, 0, W, H); ctx.lineJoin = ctx.lineCap = 'round';
  const poly = (pts, fill, lw = 8) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = ink; ctx.stroke(); } };
  const cloud = (x, y, s) => { const c = [[-60, 0, 34], [-20, -22, 46], [34, -12, 40], [72, 4, 28]]; for (const p of [1, 0]) { ctx.fillStyle = p ? ink : '#fff'; for (const [a, b, r] of c) { ctx.beginPath(); ctx.arc(x + a * s, y + b * s, r * s + p * 6, 0, 7); ctx.fill(); } ctx.fillRect(x - 60 * s - p * 2, y + 4 * s, 132 * s + p * 4, 30 * s + p * 6); } };
  ctx.fillStyle = 'rgba(255,240,170,0.55)'; ctx.beginPath(); ctx.arc(1770, 470, 118, 0, 7); ctx.fill(); ctx.fillStyle = '#FFD23F'; ctx.beginPath(); ctx.arc(1770, 470, 74, 0, 7); ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = ink; ctx.stroke();
  for (const [x, y, s] of [[360, 120, 1.5], [980, 220, 1.2], [1500, 110, 1.7], [240, 452, 0.62], [1950, 330, 1.3], [1420, 330, 0.9], [640, 300, 1.0]]) cloud(x, y, s);
  const mt = (x, w, h, c, sh) => { const b = HY + 40, t = b - h; poly([[x - w, b], [x, t], [x + w, b]], c); poly([[x, t], [x + w, b], [x + w * 0.25, b]], sh, 0); poly([[x - w * 0.3, t + h * 0.3], [x, t], [x + w * 0.3, t + h * 0.3], [x + w * 0.13, t + h * 0.24], [x, t + h * 0.36], [x - w * 0.14, t + h * 0.25]], '#fff'); };
  mt(-10, 190, 200, '#7f8fb5', '#66759c'); mt(330, 210, 235, '#8b9bc2', '#6f7ea8'); mt(150, 230, 262, '#93a4cc', '#7584b0');
  poly([[1580, HY + 60], [1690, HY - 34], [1830, HY + 8], [1960, HY - 60], [2100, HY + 10], [2100, HY + 160], [1500, HY + 160]], '#f0c878'); poly([[1960, HY - 60], [2100, HY + 10], [2100, HY + 160], [1990, HY + 100]], '#d9ab58', 0);
  const hill = (y, a, ph, f, c) => { const p = [[-20, H + 20]]; for (let x = -20; x <= W + 20; x += 16) p.push([x, y + a * Math.sin(x * f + ph)]); p.push([W + 20, H + 20]); poly(p, c); };
  hill(HY + 20, 22, 0.6, 0.0052, '#6fc65a');
  const pine = (x, y, s) => { poly([[x - 7 * s, y], [x + 7 * s, y], [x + 7 * s, y - 24 * s], [x - 7 * s, y - 24 * s]], '#7a4a26', 5); for (const [d, w] of [[18, 44], [48, 36], [76, 26]]) poly([[x - w * s, y - d * s], [x, y - (d + 52) * s], [x + w * s, y - d * s]], '#2c8a48', 5); };
  for (const [x, y, s] of [[60, 690, 0.95], [235, 676, 0.8], [330, 700, 1.05], [440, 684, 0.75]]) pine(x, y, s);
  const palm = (x, y, s) => { ctx.lineWidth = 22 * s; ctx.strokeStyle = ink; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 10 * s, y - 60 * s, x + 34 * s, y - 116 * s); ctx.stroke(); ctx.lineWidth = 12 * s; ctx.strokeStyle = '#a06a36'; ctx.stroke(); for (const a of [-2.9, -2.3, -1.5, -0.8, -0.2]) { ctx.save(); ctx.translate(x + 34 * s, y - 118 * s); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(40 * s, -26 * s, 82 * s, 12 * s); ctx.quadraticCurveTo(36 * s, 6 * s, 0, 0); ctx.fillStyle = '#35a552'; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = ink; ctx.stroke(); ctx.restore(); } };
  palm(1722, 690, 1.0); palm(1880, 676, 0.85);
  hill(HY + 78, 14, 2.1, 0.007, '#57b04a');
  const sea = [[-20, H + 20]]; for (let x = -20; x <= W + 20; x += 8) sea.push([x, HY + 168 + 12 * Math.abs(Math.sin(x * 0.024))]); sea.push([W + 20, H + 20]); poly(sea, '#2b8fd6'); ctx.strokeStyle = 'rgba(255,255,255,0.75)'; ctx.lineWidth = 7; for (let i = 0; i < 26; i++) { const x = (i * 331) % W, y = HY + 225 + (i * 97) % 250; ctx.beginPath(); ctx.arc(x, y, 20, 3.5, 5.9); ctx.stroke(); }
}
const rays = (a, b, n, cx = W / 2, cy = H / 2) => { ctx.fillStyle = a; ctx.fillRect(0, 0, W, H); ctx.fillStyle = b; for (let i = 0; i < n; i++) { const t0 = i / n * 6.2832, t1 = (i + 0.5) / n * 6.2832; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + 2500 * Math.cos(t0), cy + 2500 * Math.sin(t0)); ctx.lineTo(cx + 2500 * Math.cos(t1), cy + 2500 * Math.sin(t1)); ctx.fill(); } };
K.renderer.setClearColor(0x000000, 0);
function gl() { K.hemi.intensity = 1.9; K.hemi.color.set(0xffffff); K.hemi.groundColor.set(0x9a8a90); K.sun.intensity = 2.4; K.sun.color.set(0xfff0d8); K.sun.position.set(4, 9, 9); K.scene.background = null; K.renderer.render(K.scene, K.camera); ctx.drawImage(K.renderer.domElement, 0, 0, W, H); }
function cam(y, d, f = 24) { K.camera.fov = f; K.camera.aspect = W / H; K.camera.position.set(0, y, d); K.camera.lookAt(0, y, 0); K.camera.updateProjectionMatrix(); K.camera.updateMatrixWorld(); }
const txt = (s, x, y, size, fill, lw = 0, al = 'center', font = 'Anton') => { ctx.font = `${size}px ${font}`; ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = '#17131a'; ctx.strokeText(s, x, y); } ctx.fillStyle = fill; ctx.fillText(s, x, y); };
window.renderAt = function (t, fmt = 'jpeg') {
  for (const k in B) B[k].root.visible = false; const on = (k, p) => { B[k].root.visible = true; K.poseBall(B[k], { sq: 0, ...p }); }; ctx.setTransform(1, 0, 0, 1, 0, 0);
  const o = Math.round(t);
  if (o === 1) { cam(1.0, 6.0); rays('#FFD23F', '#FFC21A', 20); on('earthJ', { mood: 'angry', talk: 1.35, look: { x: 0.15, y: -0.1 } }); gl(); }
  if (o === 2) { cam(1.0, 6.1); rays('#FFD23F', '#FFC21A', 20); on('earth', { mood: 'smug', look: { x: 0.95, y: 0.05 }, lean: 0.06 }); gl(); }
  if (o === 3) { cam(1.02, 9.5); ctx.fillStyle = '#FFD23F'; ctx.fillRect(0, 0, W, H); ctx.fillStyle = '#2FA8E0'; ctx.beginPath(); ctx.moveTo(W * 0.56, 0); ctx.lineTo(W, 0); ctx.lineTo(W, H); ctx.lineTo(W * 0.44, H); ctx.fill(); on('ye', { x: -0.86, z: 0.25, y: 0.12, mood: 'angry', talk: 1.2, look: { x: 0.75, y: 0 }, lean: 0.1 }); on('us', { x: 0.92, z: -0.2, y: -0.1, mood: 'smug', look: { x: -0.8, y: 0 }, lean: 0.06 }); gl(); }
  if (o === 4) { cam(1.0, 21, 24); rays('#FFD23F', '#FFC21A', 40, W / 2, H * 0.5);
    on('b_ye', { x: -3.8, y: 0.06, scale: 0.93, mood: 'angry', talk: 1.2, look: { x: 0.8, y: 0 }, lean: 0.12 }); on('b_us', { x: 3.8, y: 0.06, scale: 0.93, mood: 'smug', look: { x: -0.8, y: 0 }, lean: -0.05 });
    for (const [k, x, m, l] of [['b_nl', -6.45, 'nervous', 0.7], ['b_eg', 6.45, 'angry', -0.8]]) on(k, { x, y: 0.12, scale: 0.86, mood: m, look: { x: l, y: 0 } }); gl(); }
  if (o === 4) { txt('FUNNYREELS', W / 2, H / 2 - 40, 146, '#fff', 26); txt('COUNTRIES FIGHTING OVER TRUE HISTORY', W / 2, H / 2 + 74, 45, '#17131a'); }
  if (o === 5) { cam(1.0, 21, 24); nature(); on('earthJ', { x: -3.5, y: -0.04, scale: 1.06, mood: 'angry', talk: 1.35, look: { x: 0.35, y: -0.05 }, lean: 0.05 }); gl(); txt('FUNNYREELS', 1200, H / 2 - 38, 172, '#fff', 32); txt('COUNTRIES FIGHTING OVER TRUE HISTORY', 1200, H / 2 + 92, 52, '#FFE27A', 16); }
  if (o === 6) { cam(1.0, 21, 24); nature(); WORLD.slice(0, 18).forEach((c, i) => on('w_' + c, { x: (i - 8.5) * 0.935, y: 0.07 * (i % 2) - 0.24, z: 0, scale: 0.4, mood: ['angry', 'shock', 'smug', 'laugh', 'angry', 'nervous'][i % 6], talk: i % 6 === 0 || i % 6 === 4 ? 1.2 : 0, look: { x: i % 2 ? -0.8 : 0.8, y: 0 }, lean: i % 2 ? -0.1 : 0.1 })); gl(); txt('FUNNYREELS', W / 2, H / 2 - 80, 140, '#fff', 26); txt('COUNTRIES FIGHTING OVER TRUE HISTORY', W / 2, H / 2 + 20, 42, '#FFE27A', 14); }
  return K.toURL(fmt); };
window.ready = true;

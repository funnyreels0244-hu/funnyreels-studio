// _heist.js: shared drawings for the 2-part Scotland v England stone heist (our own drawings, no real photos or logos)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { THREE, M, toon, rbox, canvasTex, rng } = K;
export const EN = [-1.3, 0.8], SC = [1.3, 0.6], JD = [0, 3.5, -4.35];

export function miniBall(x, code, cx, cy, r, mood = 'smile', look = 0) {   // drawn flag ball for the cards
  x.save(); x.beginPath(); x.arc(cx, cy, r, 0, 7); x.clip(); x.drawImage(K.flagCanvas(code), cx - r, cy - r, 2 * r, 2 * r); x.restore();
  x.lineWidth = r * 0.09; x.strokeStyle = '#1a1420'; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.stroke();
  for (const s of [-1, 1]) { x.fillStyle = '#fff'; x.beginPath(); x.ellipse(cx + s * r * 0.33, cy - r * 0.08, r * 0.23, r * 0.28, 0, 0, 7); x.fill(); x.lineWidth = r * 0.06; x.stroke();
    x.fillStyle = '#111'; if (mood === 'happy') { x.lineWidth = r * 0.08; x.beginPath(); x.arc(cx + s * r * 0.33, cy - r * 0.02, r * 0.12, Math.PI, 0); x.stroke(); } else { x.beginPath(); x.arc(cx + s * r * 0.33 + look * r * 0.09, cy - r * 0.06, r * 0.11, 0, 7); x.fill(); } }
  x.lineWidth = r * 0.07; x.beginPath(); if (mood === 'nervous') { x.moveTo(cx - r * 0.2, cy + r * 0.45); x.lineTo(cx + r * 0.2, cy + r * 0.42); } else x.arc(cx, cy + r * 0.28, r * 0.24, 0.15 * Math.PI, 0.85 * Math.PI); x.stroke();
}
function heart(x, cx, cy, s, c = '#ff4d6d') { x.fillStyle = c; x.strokeStyle = '#1a1420'; x.lineWidth = s * 0.12; x.beginPath(); x.moveTo(cx, cy + s * 0.7); x.bezierCurveTo(cx - s * 1.3, cy - s * 0.2, cx - s * 0.6, cy - s, cx, cy - s * 0.3); x.bezierCurveTo(cx + s * 0.6, cy - s, cx + s * 1.3, cy - s * 0.2, cx, cy + s * 0.7); x.fill(); x.stroke(); }
function car(x, cx, cy, w, col) {
  const h = w * 0.3; x.strokeStyle = '#1a1420'; x.lineWidth = w * 0.025; x.fillStyle = col;
  x.beginPath(); x.roundRect(cx - w * 0.3, cy - h * 1.75, w * 0.58, h * 1.1, w * 0.08); x.fill(); x.stroke();
  x.beginPath(); x.roundRect(cx - w / 2, cy - h * 0.85, w, h * 0.85, w * 0.07); x.fill(); x.stroke();
  x.fillStyle = '#ffe9a8'; x.beginPath(); x.roundRect(cx - w * 0.25, cy - h * 1.62, w * 0.48, h * 0.72, w * 0.05); x.fill(); x.stroke();
  for (const s of [-0.29, 0.29]) { x.fillStyle = '#1e1e22'; x.beginPath(); x.arc(cx + w * s, cy, w * 0.105, 0, 7); x.fill(); x.fillStyle = '#c9c9cf'; x.beginPath(); x.arc(cx + w * s, cy, w * 0.045, 0, 7); x.fill(); }
}
function night(x, W, H) {
  const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#142149'); g.addColorStop(1, '#3a4a86'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  const r = rng(11); x.fillStyle = '#fff'; for (let i = 0; i < 60; i++) { x.globalAlpha = 0.4 + r() * 0.6; x.beginPath(); x.arc(r() * W, r() * H * 0.7, 1.5 + r() * 3, 0, 7); x.fill(); } x.globalAlpha = 1;
  x.fillStyle = '#ffe9a8'; x.beginPath(); x.arc(W * 0.86, H * 0.13, W * 0.055, 0, 7); x.fill();
  x.fillStyle = '#0d1530'; for (const tx of [0.2, 0.42]) { x.fillRect(W * tx, H * 0.2, W * 0.13, H * 0.6); for (let k = 0; k < 3; k++) { x.beginPath(); x.moveTo(W * (tx + k * 0.0433), H * 0.2); x.lineTo(W * (tx + 0.0216 + k * 0.0433), H * 0.13); x.lineTo(W * (tx + 0.0433 + k * 0.0433), H * 0.2); x.fill(); } }
  x.fillRect(W * 0.3, H * 0.36, W * 0.16, H * 0.44); x.beginPath(); x.moveTo(W * 0.32, H * 0.36); x.lineTo(W * 0.375, H * 0.27); x.lineTo(W * 0.43, H * 0.36); x.fill();
  x.fillStyle = '#ffcf5a'; for (const [a, b] of [[0.245, 0.34], [0.465, 0.34], [0.245, 0.5], [0.465, 0.5]]) { x.beginPath(); x.roundRect(W * a, H * b, W * 0.04, H * 0.08, W * 0.02); x.fill(); }
  x.beginPath(); x.arc(W * 0.375, H * 0.46, W * 0.035, 0, 7); x.fill();
  x.fillStyle = '#e9eefc'; x.fillRect(0, H * 0.78, W, H * 0.22);
}
export function heistCard() {   // userData.mode('cop' | 'date')
  const g = K.board(3.4, 2.7, () => {}, { depth: 0.08, back: 0x5a3a1c, pw: 1100 }); let cur = '';
  g.userData.mode = m => { if (m === cur) return; cur = m; K.redraw(g, (x, W, H) => {
    night(x, W, H);
    if (m === 'cop') {
      car(x, W * 0.33, H * 0.9, W * 0.44, '#2f6fb0'); miniBall(x, 'sco', W * 0.27, H * 0.76, W * 0.045, 'nervous', 1); miniBall(x, 'sco', W * 0.38, H * 0.76, W * 0.045, 'nervous', 1);
      x.fillStyle = 'rgba(255,240,160,0.5)'; x.beginPath(); x.moveTo(W * 0.74, H * 0.74); x.lineTo(W * 0.5, H * 0.62); x.lineTo(W * 0.5, H * 0.92); x.closePath(); x.fill();
      miniBall(x, 'en', W * 0.84, H * 0.74, W * 0.115, 'smile', -1);
      x.fillStyle = '#16203f'; x.strokeStyle = '#1a1420'; x.lineWidth = 6; x.beginPath(); x.ellipse(W * 0.84, H * 0.63, W * 0.095, H * 0.1, 0, Math.PI, 0); x.fill(); x.stroke(); x.fillRect(W * 0.735, H * 0.625, W * 0.21, H * 0.025); x.fillStyle = '#f4d36a'; K.starPath(x, W * 0.84, H * 0.585, W * 0.02);
      x.fillStyle = '#3a3a44'; x.fillRect(W * 0.72, H * 0.72, W * 0.05, H * 0.04);
    } else {
      car(x, W * 0.5, H * 0.9, W * 0.74, '#2f6fb0'); miniBall(x, 'sco', W * 0.42, H * 0.665, W * 0.082, 'happy'); miniBall(x, 'sco', W * 0.56, H * 0.665, W * 0.082, 'happy');
      heart(x, W * 0.49, H * 0.42, W * 0.05); heart(x, W * 0.62, H * 0.33, W * 0.032); heart(x, W * 0.36, H * 0.3, W * 0.026);
    }
  }); };
  g.userData.mode('cop'); return g;
}
export function stone() {   // the stone as two halves; userData.split(k): 0 = whole, 1 = broken apart
  const g = new THREE.Group();
  const tex = canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#c29a6a'; x.fillRect(0, 0, w, h); const r = rng(3); for (let i = 0; i < 300; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '120,80,50' : '230,200,160'},0.25)`; x.fillRect(r() * w, r() * h, 2 + r() * 5, 2 + r() * 5); } });
  const mk = (pts, ringX) => { const s = new THREE.Shape(); pts.forEach(([a, b], i) => i ? s.lineTo(a, b) : s.moveTo(a, b)); s.closePath(); const geo = new THREE.ExtrudeGeometry(s, { depth: 1.05, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04, bevelSegments: 2 }); geo.translate(0, 0, -0.525);
    const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 0.5 + 0.5, uv.getY(i) * 0.8); const h = new THREE.Group(); h.add(M(geo, toon(0xffffff, { map: tex }), { outline: 0.03 }));
    const ring = M(new THREE.TorusGeometry(0.22, 0.05, 10, 24), toon(0x3a3a40), { outline: 0.012 }); ring.position.set(ringX, 0.42, 0); ring.rotation.y = Math.PI / 2; h.add(ring); return h; };
  const crack = [[0.22, 0], [0.36, 0.2], [0.18, 0.4], [0.34, 0.58], [0.24, 0.78]];
  const L = mk([[-0.95, 0], ...crack, [-0.95, 0.78]], -1.02), R = mk([[0.95, 0], [0.95, 0.78], ...[...crack].reverse()], 1.02);
  g.add(L); g.add(R); g.userData.split = k => { L.position.x = -0.34 * k; L.rotation.z = 0.1 * k; R.position.x = 0.4 * k; R.rotation.z = -0.16 * k; }; g.userData.split(0); return g;
}
export function friendsPhoto() {   // France + Scotland hugging: THE AULD ALLIANCE, 1295
  return K.board(2.9, 2.5, (x, W, H) => { x.fillStyle = '#fbf6ea'; x.fillRect(0, 0, W, H); x.fillStyle = '#a9d3ef'; x.fillRect(W * 0.06, H * 0.06, W * 0.88, H * 0.7); x.fillStyle = '#7fb86a'; x.fillRect(W * 0.06, H * 0.6, W * 0.88, H * 0.16);
    miniBall(x, 'fr', W * 0.37, H * 0.47, W * 0.17, 'happy'); miniBall(x, 'sco', W * 0.64, H * 0.47, W * 0.17, 'happy'); heart(x, W * 0.505, H * 0.2, W * 0.055);
    x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.font = `${W * 0.085}px Anton`; x.fillText('BEST MATES · 1295', W / 2, H * 0.9); }, { depth: 0.05, back: 0xd8ccb0, pw: 900 });
}
export function museumCard() {
  return K.board(3.2, 2.5, (x, W, H) => { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#23405e'); g.addColorStop(1, '#3f6d96'); x.fillStyle = g; x.fillRect(0, 0, W, H); x.fillStyle = '#d8c39a'; x.fillRect(0, H * 0.8, W, H * 0.2);
    x.fillStyle = '#fff6e0'; x.strokeStyle = '#1a1420'; x.lineWidth = 7; x.beginPath(); x.roundRect(W * 0.18, H * 0.05, W * 0.64, H * 0.17, 14); x.fill(); x.stroke(); x.fillStyle = '#0065BD'; x.textAlign = 'center'; x.font = `${W * 0.085}px Anton`; x.fillText('PERTH, SCOTLAND', W / 2, H * 0.175);
    x.fillStyle = '#7a5230'; x.fillRect(W * 0.28, H * 0.68, W * 0.44, H * 0.2); x.strokeRect(W * 0.28, H * 0.68, W * 0.44, H * 0.2);
    x.fillStyle = '#c29a6a'; x.beginPath(); x.roundRect(W * 0.33, H * 0.5, W * 0.34, H * 0.17, 10); x.fill(); x.stroke();
    x.fillStyle = 'rgba(190,230,255,0.28)'; x.strokeStyle = '#e8f6ff'; x.lineWidth = 9; x.beginPath(); x.rect(W * 0.28, H * 0.3, W * 0.44, H * 0.38); x.fill(); x.stroke(); x.strokeStyle = 'rgba(255,255,255,0.8)'; x.lineWidth = 6; x.beginPath(); x.moveTo(W * 0.33, H * 0.44); x.lineTo(W * 0.41, H * 0.34); x.stroke(); }, { depth: 0.08, back: 0x5a3a1c, pw: 1000 });
}
export function papers() { return K.board(1.0, 1.25, (x, W, H) => { x.fillStyle = '#fbf6ea'; x.fillRect(0, 0, W, H); x.fillStyle = '#CE1124'; x.textAlign = 'center'; x.font = `${W * 0.24}px Anton`; x.fillText('APPEAL', W / 2, H * 0.26); x.fillStyle = '#8a8478'; for (let i = 0; i < 9; i++) x.fillRect(W * 0.12, H * (0.36 + i * 0.062), W * (i % 3 === 2 ? 0.5 : 0.76), 8); }, { depth: 0.03, back: 0xd8ccb0, pw: 420 }); }
export function gavelRot(t, hits) { let gr = 0; for (const g of hits) { const kk = (t - g + 0.17) / 0.4; if (kk >= 0 && kk <= 1) gr = kk < 0.33 ? -0.8 * K.easeOut(kk / 0.33) : (kk < 0.42 ? K.lerp(-0.8, 0.5, (kk - 0.33) / 0.09) : (kk < 0.6 ? 0.5 : K.lerp(0.5, 0, (kk - 0.6) / 0.4))); } return gr; }
export function gavelShake(t, hits) { let s = 0; for (const g of hits) { const k = t - g; if (k > 0 && k < 0.35) s = Math.max(s, 0.14 * Math.pow(1 - k / 0.35, 2)); } return s; }

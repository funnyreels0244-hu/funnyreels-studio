// _op.js: shared props and sets for the 5-second opening tests (op_*.js). All our own designs.
import * as K from '../lib/cb_core.js';
const { THREE, M, toon, rbox, glow, canvasTex, V, rng, board, clamp, smooth, easeOut, bump } = K;
export const tx = (g, m, x, y, z) => { m.position.set(x, y, z); g.add(m); return m; };
export function mount(c, g, key = 'st') { g.userData.key = key; K.scene.add(g); c.SETS[key] = g; return g; }
const grad = (a, b, d) => canvasTex(256, 512, (x, w, h) => { const q = x.createLinearGradient(0, 0, 0, h); q.addColorStop(0, a); q.addColorStop(0.62, b); q.addColorStop(1, d || b); x.fillStyle = q; x.fillRect(0, 0, w, h); });
export function room(o = {}) {
  const g = new THREE.Group(); g.userData.light = { hemi: 1.5, hemiC: 0xfff0dc, groundC: 0x5a4a4c, sun: 2.3, sunC: 0xffe6c0, ...(o.light || {}) };
  const fl = M(new THREE.PlaneGeometry(50, 50), toon(0xffffff, { map: canvasTex(1024, 1024, (x, w, h) => { x.fillStyle = o.floor || '#b98a5a'; x.fillRect(0, 0, w, h); x.strokeStyle = o.floorLine || 'rgba(60,30,10,0.35)'; x.lineWidth = 5; for (let i = 0; i <= 16; i++) { x.beginPath(); x.moveTo(0, i * 64); x.lineTo(w, i * 64); x.stroke(); if (o.tiles) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, h); x.stroke(); } } }) }), { cast: false }); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const wt = canvasTex(1024, 512, (x, w, h) => { x.fillStyle = o.wall || '#2f7f86'; x.fillRect(0, 0, w, h); if (o.stripe) { x.fillStyle = o.stripe; for (let i = 0; i < 16; i += 2) x.fillRect(i * w / 16, 0, w / 16, h); } x.fillStyle = o.base || '#6b4226'; x.fillRect(0, h * 0.8, w, h * 0.2); x.fillStyle = 'rgba(0,0,0,0.25)'; x.fillRect(0, h * 0.8, w, 8); });
  const wall = M(new THREE.PlaneGeometry(26, 13), toon(0xffffff, { map: wt }), { cast: false }); tx(g, wall, 0, 6.5, -5.5);
  return g;
}
export function outdoors(o = {}) {
  const g = new THREE.Group(); g.userData.light = { hemi: 1.6, hemiC: 0xfff0dc, groundC: 0x7a6a4c, sun: 2.6, sunC: 0xffe2b0, ...(o.light || {}) };
  const fl = M(new THREE.PlaneGeometry(90, 60), toon(o.ground ?? 0xe2bd82), { cast: false }); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const r = rng(5); for (let i = 0; i < 70; i++) { const s = new THREE.Mesh(new THREE.CircleGeometry(0.06 + r() * 0.16, 10), toon(o.speck ?? 0xcfa568)); s.rotation.x = -Math.PI / 2; s.position.set(-8 + r() * 16, 0.004, -4 + r() * 9); g.add(s); }
  tx(g, new THREE.Mesh(new THREE.PlaneGeometry(120, 60), new THREE.MeshBasicMaterial({ map: grad(...(o.sky || ['#4fa6e6', '#bfe4f7', '#fdeccb'])) })), 0, 14, -22);
  return g;
}
// old-town tower house: brown brick, white painted window frames
export function tower(h = 5, w = 2, o = {}) {
  const g = new THREE.Group(); tx(g, M(rbox(w, h, w * 0.8, 0.05), toon(o.c ?? 0xb0703a), { outline: 0.035 }), 0, h / 2, 0);
  const wh = toon(0xfbf3e2), n = Math.floor(h / 1.05);
  for (let j = 0; j < n; j++) { const y = 0.75 + j * 1.05; tx(g, M(rbox(w + 0.05, 0.07, w * 0.8 + 0.05, 0.02), wh), 0, y + 0.52, 0);
    for (const s of w > 1.5 ? [-0.27, 0.27] : [0]) { tx(g, M(rbox(w * 0.24, 0.52, 0.06, 0.03), wh), s * w, y, w * 0.4 + 0.02); const a = M(new THREE.CircleGeometry(w * 0.12, 18, 0, Math.PI), wh); tx(g, a, s * w, y + 0.25, w * 0.4 + 0.05); tx(g, new THREE.Mesh(new THREE.PlaneGeometry(w * 0.15, 0.36), toon([0x3a6ea8, 0x2f8f6a, 0xc8502c][(j + (s > 0 ? 1 : 0)) % 3])), s * w, y - 0.02, w * 0.4 + 0.06); } }
  for (const s of [-1, 0, 1]) tx(g, M(rbox(w * 0.16, 0.22, w * 0.3, 0.03), wh, { outline: 0.012 }), s * w * 0.38, h + 0.08, w * 0.2);
  return g;
}
export function port() {
  const g = outdoors({}); const sea = M(new THREE.PlaneGeometry(90, 9), toon(0x2f8fc4), { cast: false }); sea.rotation.x = -Math.PI / 2; tx(g, sea, 0, 0.01, -11);
  for (const [x, z, h, w, c0] of [[-4.6, -5.6, 7.4, 2.5, 0xa9683a], [-2.1, -6.6, 5.6, 2.1, 0xc08246], [4.4, -5.4, 8.0, 2.6, 0xb0703a], [2.0, -6.8, 6.2, 2.0, 0xa56234], [-7.2, -7, 6, 2.4, 0xc08246], [7.2, -7, 5.4, 2.4, 0xb87840]]) tx(g, tower(h, w, { c: c0 }), x, 0, z);
  return g;
}
export function sack(label = 'COFFEE') { const g = new THREE.Group(); const b = M(new THREE.SphereGeometry(0.62, 26, 18), toon(0xc9a066), { outline: 0.03 }); b.scale.set(0.9, 1.05, 0.7); tx(g, b, 0, 0.58, 0); tx(g, M(new THREE.CylinderGeometry(0.3, 0.2, 0.22, 16), toon(0xb58a50), { outline: 0.02 }), 0, 1.22, 0);
  const l = board(0.8, 0.3, (x, w, h) => { x.fillStyle = '#c9a066'; x.fillRect(0, 0, w, h); x.fillStyle = '#4a2a14'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '120px Anton'; x.fillText(label, w / 2, h / 2); }, { outline: 0 }); tx(g, l, 0, 0.62, 0.46); return g; }
export function coffeeTree(s = 1) { const g = new THREE.Group(); tx(g, M(new THREE.CylinderGeometry(0.07, 0.1, 1.0, 12), toon(0x6e4526), { outline: 0.02 }), 0, 0.5, 0);
  const lm = [toon(0x2f8f46), toon(0x3faa58)], r = rng(8);
  for (let i = 0; i < 22; i++) { const a = i * 2.4, y = 0.75 + (i / 22) * 1.15, q = 0.62 * (1 - (i / 22) * 0.75); const l = M(new THREE.SphereGeometry(0.3, 16, 10), lm[i % 2], { outline: 0.018 }); l.scale.set(1.15, 0.28, 0.55); l.rotation.set(0.3 * Math.sin(a), -a, 0.35); tx(g, l, Math.cos(a) * q, y, Math.sin(a) * q); }
  for (let i = 0; i < 12; i++) { const a = i * 2.1, y = 0.8 + r() * 0.9; tx(g, M(new THREE.SphereGeometry(0.085, 12, 10), toon(0xd42a2a), { outline: 0.012 }), Math.cos(a) * 0.55, y, Math.abs(Math.sin(a)) * 0.6); }
  g.scale.setScalar(s); return g; }
export function coat(ch, col = 0x3a4a7a) { const g = new THREE.Group(); const m = M(new THREE.CylinderGeometry(0.93, 1.38, 0.52, 44, 1, true), toon(col, { side: THREE.DoubleSide }), { outline: 0.03 }); tx(g, m, 0, -0.79, 0);
  tx(g, M(new THREE.TorusGeometry(0.92, 0.09, 12, 44), toon(0x2a3660), { outline: 0.02 }), 0, -0.54, 0).rotation.x = Math.PI / 2; for (const y of [-0.68, -0.86, -1.0]) tx(g, M(new THREE.SphereGeometry(0.07, 12, 10), toon(0xf4bf2a), { outline: 0.012 }), 0, y, 0.97 + (-0.54 - y) * 0.87 + 0.03);
  g.scale.setScalar(ch.R); ch.body.add(g); return g; }
export function cup() { const g = new THREE.Group(); const p = M(new THREE.CylinderGeometry(0.95, 0.68, 1.9, 40), toon(0xfdfaf2), { outline: 0.045 }); tx(g, p, 0, 0.95, 0);
  tx(g, M(new THREE.CylinderGeometry(0.93, 0.79, 0.95, 40), toon(0x7a4a2a), { outline: 0.02 }), 0, 0.98, 0).scale.set(1.03, 1, 1.03);
  tx(g, board(1.2, 0.46, (x, w, h) => { x.fillStyle = '#7a4a2a'; x.fillRect(0, 0, w, h); x.fillStyle = '#ffe9c4'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '160px Anton'; x.fillText('MOCHA', w / 2, h / 2 + 6); }, { outline: 0 }), 0, 1.0, 0.93);
  const cm = toon(0xfffaf0); for (const [r0, y, q] of [[0.36, 1.95, 0.52], [0.34, 2.12, 0.3]]) for (let i = 0; i < 7; i++) { const a = i / 7 * 6.283; tx(g, M(new THREE.SphereGeometry(r0, 18, 14), cm, { outline: 0.02 }), Math.cos(a) * q, y, Math.sin(a) * q); } tx(g, M(new THREE.SphereGeometry(0.3, 18, 14), cm, { outline: 0.02 }), 0, 2.35, 0); return g; }
export function gnome() { const g = new THREE.Group(); tx(g, M(new THREE.CylinderGeometry(0.2, 0.3, 0.42, 20), toon(0x2f6fd2), { outline: 0.02 }), 0, 0.24, 0); tx(g, M(new THREE.SphereGeometry(0.2, 18, 14), toon(0xf2c9b0), { outline: 0.02 }), 0, 0.56, 0); const b = M(new THREE.SphereGeometry(0.2, 18, 14), toon(0xffffff), { outline: 0.015 }); b.scale.set(1, 1.1, 0.6); tx(g, b, 0, 0.44, 0.13); tx(g, M(new THREE.SphereGeometry(0.055, 10, 8), toon(0xe89a80)), 0, 0.58, 0.21); tx(g, M(new THREE.ConeGeometry(0.23, 0.55, 22), toon(0xd6262e), { outline: 0.02 }), 0, 0.93, 0); return g; }
export function helmet(ch) { const g = new THREE.Group(); const d = M(new THREE.SphereGeometry(1.06, 36, 18, 0, 6.284, 0, Math.PI * 0.36), toon(0x5c6b45), { outline: 0.03 }); g.add(d); const rim = M(new THREE.TorusGeometry(0.98, 0.075, 10, 40), toon(0x4a5738), { outline: 0.02 }); rim.rotation.x = Math.PI / 2; tx(g, rim, 0, 0.44, 0); g.scale.setScalar(ch.R); ch.body.add(g); return g; }
export function torch() { const g = new THREE.Group(); const b = M(new THREE.CylinderGeometry(0.07, 0.07, 0.36, 12), toon(0x2a2a30), { outline: 0.012 }); b.rotation.z = Math.PI / 2; g.add(b); const h = new THREE.Mesh(new THREE.ConeGeometry(0.75, 2.6, 26, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff0a8, transparent: true, opacity: 0.2, depthWrite: false, side: THREE.DoubleSide })); h.rotation.z = Math.PI / 2; h.position.x = 1.45; g.add(h); return g; }
export function bust() {   // simple painted head of a queen: our own cartoon, tall flat blue crown
  const g = new THREE.Group(), sk = toon(0xc98a5a), bl = toon(0x2456a8), go = toon(0xf4bf2a);
  tx(g, M(new THREE.CylinderGeometry(0.36, 0.5, 0.2, 26), toon(0xe9dfc8), { outline: 0.02 }), 0, 0.1, 0); tx(g, M(new THREE.CylinderGeometry(0.15, 0.24, 0.5, 20), sk, { outline: 0.02 }), 0, 0.42, 0.02); const col = M(new THREE.TorusGeometry(0.26, 0.07, 10, 28), go, { outline: 0.014 }); col.rotation.x = Math.PI / 2; tx(g, col, 0, 0.27, 0);
  const f = M(new THREE.SphereGeometry(0.33, 28, 20), sk, { outline: 0.022 }); f.scale.set(0.86, 1.12, 0.9); tx(g, f, 0, 0.88, 0.05); const cr = M(new THREE.CylinderGeometry(0.52, 0.3, 0.72, 30), bl, { outline: 0.028 }); tx(g, cr, 0, 1.42, -0.08).rotation.x = -0.2; const bd = M(new THREE.CylinderGeometry(0.42, 0.385, 0.14, 30), go, { outline: 0.014 }); tx(g, bd, 0, 1.42, -0.08).rotation.x = -0.2;
  for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(0.055, 12, 8), new THREE.MeshBasicMaterial({ color: 0x1a1210 })); e.scale.set(1.3, 0.45, 0.4); tx(g, e, s * 0.115, 0.93, 0.335); } const li = new THREE.Mesh(new THREE.SphereGeometry(0.055, 12, 8), toon(0xb0382c)); li.scale.set(1.2, 0.5, 0.5); tx(g, li, 0, 0.73, 0.335); return g; }
export function glassCase() { const g = new THREE.Group(); tx(g, M(rbox(1.6, 1.15, 1.3, 0.05), toon(0x3a2f4a), { outline: 0.03 }), 0, 0.575, 0); const gl = new THREE.Mesh(new THREE.BoxGeometry(1.45, 2.2, 1.15), new THREE.MeshBasicMaterial({ color: 0xbfe8ff, transparent: true, opacity: 0.07, depthWrite: false })); tx(g, gl, 0, 2.27, 0); const em = toon(0xd8c890);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) tx(g, M(rbox(0.055, 2.2, 0.055, 0.015), em, { outline: 0.01 }), sx * 0.725, 2.27, sz * 0.575); for (const sz of [-1, 1]) tx(g, M(rbox(1.5, 0.07, 0.07, 0.02), em, { outline: 0.01 }), 0, 3.38, sz * 0.575); for (const sx of [-1, 1]) tx(g, M(rbox(0.07, 0.07, 1.2, 0.02), em, { outline: 0.01 }), sx * 0.725, 3.38, 0); return g; }
export function sign(lines, w, h, o = {}) { return board(w, h, (x, W, H) => { x.fillStyle = o.bg || '#fff6e0'; x.fillRect(0, 0, W, H); x.strokeStyle = o.bd || '#1a1420'; x.lineWidth = 14; x.strokeRect(9, 9, W - 18, H - 18); x.fillStyle = o.fg || '#c8202c'; x.textAlign = 'center'; x.textBaseline = 'middle'; const s = H * 0.76 / lines.length; lines.forEach((l, i) => { let z = s * 0.95; x.font = `${z}px Anton`; while (x.measureText(l).width > W * 0.88 && z > 14) { z -= 2; x.font = `${z}px Anton`; } x.fillText(l, W / 2, H * 0.12 + s * (i + 0.5) + 3); }); }, { outline: 0.02, depth: o.depth ?? 0.08 }); }
export function utensil(kind) { const g = new THREE.Group(), st = toon(0xd9e0e6); tx(g, M(rbox(0.13, 0.8, 0.09, 0.03), toon(0x7a2a2a), { outline: 0.016 }), 0, 0.4, 0); if (kind === 'fork') { tx(g, M(rbox(0.09, 0.7, 0.06, 0.02), st, { outline: 0.014 }), 0, 1.1, 0); tx(g, M(rbox(0.5, 0.12, 0.06, 0.02), st, { outline: 0.014 }), 0, 1.46, 0); for (const s of [-0.2, 0, 0.2]) tx(g, M(rbox(0.08, 0.48, 0.05, 0.02), st, { outline: 0.012 }), s, 1.74, 0); } else { const b = M(rbox(0.26, 1.2, 0.05, 0.02), st, { outline: 0.016 }); tx(g, b, 0.04, 1.38, 0); } return g; }
export const hook = (t, a, b, o = {}) => { const end = o.end ?? 1.9; if (t < end) K.hookText([a, `*${b}*`], { y: 285, size: 118, a: 1 - smooth(end - 0.15, end, t), pop: 1 + 0.09 * Math.max(0, 1 - t / 0.2) }); };
export const show = c => { for (const k in c.balls) c.balls[k].root.visible = true; };

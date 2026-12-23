// _street.js: USA's street for the New Year neighbors series (our own designs): house fronts, plates that shatter, sofa, party hat
import * as K from '../lib/cb_core.js';
const { THREE, M, toon, rbox, glow, rng, clamp, easeOut } = K;
const lite = c => (glow ? glow(c) : new THREE.MeshBasicMaterial({ color: c }));
export function house(o = {}) {   // front wall at z=0, door centred at x=0; o: wall, door, roof, name, upWin (x of an open upstairs window)
  const g = new THREE.Group(); const W = o.w || 5.6, H = o.h || 6.4;
  const wall = M(rbox(W, H, 1.2, 0.05), toon(o.wall ?? 0xe7d3b0), { outline: 0.04 }); wall.position.set(0, H / 2, -0.6); g.add(wall);
  for (let i = 0; i < Math.floor(H / 0.62); i++) { const l = new THREE.Mesh(new THREE.BoxGeometry(W - 0.1, 0.025, 0.02), toon(o.line ?? 0xc9b48f)); l.position.set(0, 0.55 + i * 0.62, 0.01); g.add(l); }
  const step = M(rbox(2.5, 0.22, 1.1, 0.05), toon(0x9a96a0), { outline: 0.03 }); step.position.set(0, 0.11, 0.5); g.add(step);
  const frame = M(rbox(1.9, 3.1, 0.16, 0.04), toon(0xf7f3ea), { outline: 0.03 }); frame.position.set(0, 1.72, 0.05); g.add(frame);
  const door = M(rbox(1.5, 2.8, 0.16, 0.04), toon(o.door ?? 0xb22234), { outline: 0.03 }); door.position.set(0, 1.62, 0.13); g.add(door);
  for (const [px, py] of [[-0.36, 2.25], [0.36, 2.25], [-0.36, 1.05], [0.36, 1.05]]) { const p = M(rbox(0.52, 0.9, 0.05, 0.02), toon(o.panel ?? 0x8e1a28)); p.position.set(px, py, 0.22); g.add(p); }
  const knob = M(new THREE.SphereGeometry(0.075, 14, 10), toon(0xf4bf2a), { outline: 0.012 }); knob.position.set(0.6, 1.55, 0.28); g.add(knob);
  const wr = M(new THREE.TorusGeometry(0.33, 0.1, 10, 28), toon(0x2e7d3c), { outline: 0.02 }); wr.position.set(0, 2.2, 0.32); g.add(wr);
  const win = (x, y, open) => { const f = M(rbox(1.25, 1.35, 0.14, 0.04), toon(0xf7f3ea), { outline: 0.03 }); f.position.set(x, y, 0.05); g.add(f);
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 1.1), open ? toon(0x3a2a22) : lite(0xffd98a)); gl.position.set(x, y, 0.13); g.add(gl);
    if (!open) for (const [bw, bh] of [[0.06, 1.1], [1.0, 0.06]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, 0.04), toon(0xf7f3ea)); b.position.set(x, y, 0.15); g.add(b); }
    const sill = M(rbox(1.45, 0.14, 0.34, 0.04), toon(0xf4f8ff), { outline: 0.02 }); sill.position.set(x, y - 0.74, 0.18); g.add(sill); };
  for (const x of [-1.85, 1.85]) win(x, 1.95); for (const x of [-1.6, 1.6]) if (x !== o.upWin) win(x, 4.7); if (o.upWin !== undefined) win(o.upWin, 4.7, true);
  const roof = M(rbox(W + 0.7, 0.42, 1.9, 0.12), toon(0xf4f8ff), { outline: 0.04 }); roof.position.set(0, H + 0.15, -0.4); g.add(roof);
  const s = K.board(1.5, 0.46, (x, w, h) => { x.fillStyle = '#fff6e0'; x.fillRect(0, 0, w, h); x.strokeStyle = '#1a1420'; x.lineWidth = 12; x.strokeRect(6, 6, w - 12, h - 12); x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `${h * 0.62}px Anton`; x.fillText(o.name || 'HOME', w / 2, h * 0.54); }, { depth: 0.05, back: 0x5a3a1c, pw: 500 });
  s.position.set(0, 3.6, 0.16); g.add(s); return g;
}
export function plate(r = 0.36, rim = 0x2f6fd2) {
  const g = new THREE.Group(); const p = M(new THREE.CylinderGeometry(r, r * 0.62, 0.07, 32), toon(0xffffff), { outline: 0.018 }); g.add(p);
  const e = new THREE.Mesh(new THREE.TorusGeometry(r * 0.86, 0.022, 8, 32), toon(rim)); e.rotation.x = Math.PI / 2; e.position.y = 0.036; g.add(e); return g;
}
export function plateStack(n = 11) { const g = new THREE.Group(); const r = rng(5); for (let i = 0; i < n; i++) { const p = plate(0.42, [0x2f6fd2, 0xc8102e, 0x2e8b3e][i % 3]); p.position.set((r() - 0.5) * 0.08, i * 0.085, (r() - 0.5) * 0.08); g.add(p); } return g; }
const shardGeo = (r) => { const s = new THREE.Shape(); const n = 3 + Math.floor(r() * 2); for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + r() * 0.5, q = 0.1 + r() * 0.12; i ? s.lineTo(Math.cos(a) * q, Math.sin(a) * q) : s.moveTo(Math.cos(a) * q, Math.sin(a) * q); } s.closePath(); return new THREE.ExtrudeGeometry(s, { depth: 0.035, bevelEnabled: false }); };
export function shardPile(n = 60, R = 1.5) {   // userData.fill(k) shows k of the pile
  const g = new THREE.Group(), r = rng(17), it = []; const cols = [0xffffff, 0xf2f6ff, 0x2f6fd2, 0xffffff, 0xc8102e];
  for (let i = 0; i < n; i++) { const m = M(shardGeo(r), toon(cols[Math.floor(r() * 5)]), { outline: 0.014 }); const a = r() * 6.28, q = Math.sqrt(r()) * R; const h = 0.5 * Math.pow(1 - q / R, 1.2) * r(); m.position.set(Math.cos(a) * q, 0.05 + h, Math.sin(a) * q * 0.45); m.rotation.set(-1.2 + r() * 0.9, r() * 6, r() * 6); m.scale.setScalar(1.15); g.add(m); it.push(m); }
  g.userData.fill = k => it.forEach((m, i) => { m.visible = i < k * n; }); return g;
}
export class Throws {   // list of {t, from:[x,y,z], to:[x,y,z]}: plate flies for fl s, hits at t, bursts
  constructor(parent, hits, fl = 0.3) { this.fl = fl; this.h = hits.map((h, i) => { const p = plate(0.42, [0x2f6fd2, 0xc8102e, 0x2e8b3e][i % 3]); parent.add(p); const r = rng(100 + i); const sh = Array.from({ length: 12 }, () => { const m = M(shardGeo(r), toon(0xffffff), { outline: 0.014 }); parent.add(m); const a = r() * 6.28; return { m, v: [Math.cos(a) * (1.5 + r() * 2.6), 0.6 + r() * 3.0, 1.2 + r() * 2.6], w: [r() * 12, r() * 12, r() * 12] }; }); return { ...h, p, sh }; }); }
  at(t, on = true) { for (const h of this.h) { const k = (t - (h.t - this.fl)) / this.fl; h.p.visible = on && k >= 0 && k < 1; if (h.p.visible) { h.p.position.set(...[0, 1, 2].map(q => K.lerp(h.from[q], h.to[q], k))); h.p.position.y += 0.7 * Math.sin(Math.PI * k) * (h.arc ?? 1); h.p.rotation.set(1.2, 0, k * 14); }
    const d = t - h.t; for (const s of h.sh) { s.m.visible = on && d >= 0 && d < 0.75; if (s.m.visible) { s.m.position.set(h.to[0] + s.v[0] * d, Math.max(0.06, h.to[1] + s.v[1] * d - 7.5 * d * d), h.to[2] + s.v[2] * d * 0.7); s.m.rotation.set(s.w[0] * d, s.w[1] * d, s.w[2] * d); } } } }
  shake(t, a = 0.09) { let s = 0; for (const h of this.h) { const d = t - h.t; if (d > 0 && d < 0.25) s = Math.max(s, a * (1 - d / 0.25)); } return s; }
}
export function sofa(c = 0x2e8b57, c2 = 0x3fae6e) {
  const g = new THREE.Group(); const b = (x, y, z, px, py, pz, col) => { const m = M(rbox(x, y, z, 0.12), toon(col), { outline: 0.035 }); m.position.set(px, py, pz); g.add(m); };
  b(2.5, 0.5, 1.1, 0, 0.45, 0, c); b(2.5, 1.15, 0.36, 0, 0.95, -0.45, c); for (const s of [-1, 1]) { b(0.36, 0.85, 1.15, s * 1.22, 0.72, 0.02, c); b(1.0, 0.24, 0.85, s * 0.52, 0.8, 0.1, c2); const f = M(new THREE.CylinderGeometry(0.07, 0.05, 0.22, 10), toon(0x5a3a1c)); f.position.set(s * 1.05, 0.1, 0.35); g.add(f); }
  return g;
}
export function partyHat(ch) {
  const g = new THREE.Group(); const cone = M(new THREE.ConeGeometry(0.38, 0.95, 28), toon(0xf4bf2a), { outline: 0.03 }); cone.position.y = 0.45; g.add(cone);
  const r = rng(3); for (let i = 0; i < 8; i++) { const a = i * 0.9, h = 0.15 + (i % 4) * 0.17, q = 0.38 * (1 - h / 0.95); const d = new THREE.Mesh(new THREE.SphereGeometry(0.055, 10, 8), toon([0xc8102e, 0x2f6fd2, 0x2e8b3e][i % 3])); d.position.set(Math.sin(a) * q, h, Math.cos(a) * q); g.add(d); }
  const pom = M(new THREE.SphereGeometry(0.13, 14, 10), toon(0xffffff), { outline: 0.02 }); pom.position.y = 0.95; g.add(pom);
  g.position.set(0.1, 0.92, -0.05); g.rotation.set(-0.12, 0, -0.2); g.scale.setScalar(ch.R); ch.body.add(g); return g;
}
export function broom() { const g = new THREE.Group(); const h = M(new THREE.CylinderGeometry(0.045, 0.045, 2.3, 12), toon(0xa8743a), { outline: 0.015 }); h.position.y = 1.35; g.add(h); const b = M(new THREE.ConeGeometry(0.34, 0.6, 14), toon(0xe0b04a), { outline: 0.02 }); b.position.y = 0.3; g.add(b); return g; }
export function toilet() {
  const g = new THREE.Group(), w = toon(0xfafafa); const base = M(new THREE.CylinderGeometry(0.3, 0.42, 0.55, 24), w, { outline: 0.03 }); base.position.set(0, 0.28, 0.1); g.add(base);
  const bowl = M(new THREE.CylinderGeometry(0.55, 0.36, 0.42, 28), w, { outline: 0.03 }); bowl.position.set(0, 0.7, 0.16); g.add(bowl); const seat = M(new THREE.TorusGeometry(0.44, 0.1, 10, 28), toon(0xe9b949), { outline: 0.02 }); seat.rotation.x = Math.PI / 2; seat.position.set(0, 0.94, 0.16); g.add(seat);
  const tank = M(rbox(1.0, 0.95, 0.4, 0.1), w, { outline: 0.03 }); tank.position.set(0, 1.3, -0.42); g.add(tank); const lid = M(rbox(1.1, 0.12, 0.5, 0.05), toon(0xe9b949), { outline: 0.02 }); lid.position.set(0, 1.82, -0.42); g.add(lid); return g;
}
export function oldFridge() {
  const g = new THREE.Group(); const b = M(rbox(1.5, 2.7, 1.2, 0.2), toon(0x7fc9c4), { outline: 0.04 }); b.position.y = 1.4; g.add(b); const l = M(rbox(1.4, 0.05, 0.05, 0.01), toon(0x4a8f8b)); l.position.set(0, 1.95, 0.6); g.add(l);
  for (const y of [2.25, 1.5]) { const h = M(rbox(0.09, 0.42, 0.1, 0.03), toon(0xdfe6ea), { outline: 0.015 }); h.position.set(0.55, y, 0.66); g.add(h); } return g;
}
export function shorts(R = 1, col = 0xe01f2d, dot = 0xffffff) {   // big red cartoon shorts that hug the lower half of a ball of radius R
  const g = new THREE.Group(), red = toon(col); const s = M(new THREE.SphereGeometry(R * 1.05, 40, 20, 0, Math.PI * 2, Math.PI * 0.64, Math.PI * 0.36), red, { outline: 0.03 }); g.add(s);
  const y = Math.cos(Math.PI * 0.64) * R * 1.05, r = Math.sin(Math.PI * 0.64) * R * 1.06; const band = M(new THREE.TorusGeometry(r, R * 0.07, 10, 48), toon(0xffffff), { outline: 0.02 }); band.rotation.x = Math.PI / 2; band.position.y = y; g.add(band); for (const [a, b] of [[-0.55, -0.74], [0.55, -0.74], [0, -0.86], [-0.95, -0.66], [0.95, -0.66]]) { const v = new THREE.Vector3(Math.sin(a) * Math.sqrt(1 - b * b), b, Math.cos(a) * Math.sqrt(1 - b * b)); const d = new THREE.Mesh(new THREE.SphereGeometry(R * 0.1, 12, 8), toon(dot)); d.position.copy(v.multiplyScalar(R * 1.04)); d.lookAt(v.clone().multiplyScalar(3)); d.scale.z = 0.3; g.add(d); } return g;
}
export function shortsProp() {   // the thrown pair (flat front view, extruded)
  const s = new THREE.Shape(); [[-0.75, 0.5], [0.75, 0.5], [0.95, -0.45], [0.28, -0.55], [0, -0.05], [-0.28, -0.55], [-0.95, -0.45]].forEach(([a, b], i) => i ? s.lineTo(a, b) : s.moveTo(a, b)); s.closePath();
  const g = new THREE.Group(); const m = M(new THREE.ExtrudeGeometry(s, { depth: 0.3, bevelEnabled: true, bevelSize: 0.08, bevelThickness: 0.08, bevelSegments: 3 }), toon(0xe01f2d), { outline: 0.035 }); m.position.z = -0.15; g.add(m);
  const b = M(rbox(1.68, 0.2, 0.5, 0.06), toon(0xffffff), { outline: 0.02 }); b.position.y = 0.5; g.add(b); const h = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 8), toon(0xffffff)); for (const [x, y] of [[-0.5, 0.05], [0.45, 0.15], [-0.62, -0.32], [0.62, -0.28]]) { const d = h.clone(); d.scale.z = 0.3; d.position.set(x, y, 0.25); g.add(d); }
  const gold = toon(0xf4bf2a); for (const k of [-1, 1]) { const w = M(new THREE.SphereGeometry(0.2, 16, 10), gold, { outline: 0.02 }); w.scale.set(1.25, 0.8, 0.5); w.position.set(k * 0.24, 0.55, 0.36); w.rotation.z = k * 0.35; g.add(w); } const kn = M(new THREE.SphereGeometry(0.11, 12, 8), gold, { outline: 0.015 }); kn.position.set(0, 0.54, 0.42); g.add(kn);
  const tag = K.board(0.62, 0.36, (x, W, H) => { x.fillStyle = '#fff6e0'; x.fillRect(0, 0, W, H); x.strokeStyle = '#1a1420'; x.lineWidth = 14; x.strokeRect(7, 7, W - 14, H - 14); x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `${H * 0.68}px Anton`; x.fillText('NEW', W / 2, H * 0.55); }, { depth: 0.03, pw: 360 }); tag.position.set(0.72, 0.12, 0.42); tag.rotation.z = -0.25; g.add(tag); return g;
}
export function clockTower() {   // our own simple bell tower; userData.hands(deg) turns the minute hand, userData.ring(k) swings the bell
  const g = new THREE.Group(); const st = toon(0xe9c9a0); const b = M(rbox(2.5, 6.2, 2.0, 0.08), st, { outline: 0.045 }); b.position.y = 3.1; g.add(b);
  const cor = M(rbox(2.9, 0.3, 2.4, 0.06), toon(0xc65a4a), { outline: 0.035 }); cor.position.y = 6.3; g.add(cor);
  for (const s of [-1, 1]) for (const z of [-0.75, 0.75]) { const c = M(new THREE.CylinderGeometry(0.13, 0.15, 1.5, 14), st, { outline: 0.025 }); c.position.set(s * 0.95, 7.15, z); g.add(c); }
  const roof = M(new THREE.ConeGeometry(1.75, 1.2, 4), toon(0xc65a4a), { outline: 0.04 }); roof.rotation.y = Math.PI / 4; roof.position.y = 8.5; g.add(roof);
  const bell = new THREE.Group(); bell.position.set(0, 7.75, 0.2); const bb = M(new THREE.LatheGeometry([[0, 0], [0.2, -0.02], [0.3, -0.2], [0.36, -0.55], [0.52, -0.8]].map(([x, y]) => new THREE.Vector2(x, y)), 28), toon(0xf4bf2a, { side: THREE.DoubleSide }), { outline: 0.02 }); bell.add(bb); g.add(bell);
  const f = K.board(2.0, 2.0, (x, W, H) => { x.fillStyle = '#e9c9a0'; x.fillRect(0, 0, W, H); x.fillStyle = '#fffbe8'; x.strokeStyle = '#1a1420'; x.lineWidth = 26; x.beginPath(); x.arc(W / 2, H / 2, W * 0.45, 0, 7); x.fill(); x.stroke(); x.fillStyle = '#1a1420'; for (let i = 0; i < 12; i++) { x.save(); x.translate(W / 2, H / 2); x.rotate(i * Math.PI / 6); x.fillRect(-W * 0.018, -H * 0.41, W * 0.036, H * (i % 3 ? 0.06 : 0.1)); x.restore(); } }, { depth: 0.05, back: 0xe9c9a0, pw: 700 }); f.position.set(0, 4.9, 1.04); g.add(f);
  const hand = (l, w) => { const h = new THREE.Group(); const m = new THREE.Mesh(new THREE.BoxGeometry(w, l, 0.03), toon(0x1a1420)); m.position.y = l / 2 - 0.08; h.add(m); h.position.set(0, 4.9, 1.12); g.add(h); return h; }; const h1 = hand(0.5, 0.1), h2 = hand(0.75, 0.07);
  g.userData.hands = a => { h1.rotation.z = -a / 12; h2.rotation.z = -a; }; g.userData.ring = k => { bell.rotation.z = 0.45 * k; }; return g;
}
export function grape(r = 0.17, c = 0x9bc53d) { const g = new THREE.Group(); const m = M(new THREE.SphereGeometry(r, 18, 14), toon(c), { outline: 0.022 }); m.scale.y = 1.15; g.add(m); const h = new THREE.Mesh(new THREE.SphereGeometry(r * 0.22, 8, 6), toon(0xffffff)); h.position.set(-r * 0.35, r * 0.5, r * 0.8); g.add(h); return g; }
export function grapeBunch() { const g = new THREE.Group(); let y = 0; [4, 5, 4, 3, 2, 1].forEach((n, k) => { for (let i = 0; i < n; i++) { const a = i / n * 6.28 + k * 0.6, r = n === 1 ? 0 : 0.1 + n * 0.055; const p = grape(0.2); p.position.set(Math.cos(a) * r, y, Math.sin(a) * r); g.add(p); } y -= 0.27; }); const s = M(new THREE.CylinderGeometry(0.04, 0.05, 0.5, 8), toon(0x7a5230), { outline: 0.012 }); s.position.y = 0.35; g.add(s); const l = M(new THREE.SphereGeometry(0.28, 14, 8), toon(0x3f9a45), { outline: 0.02 }); l.scale.set(1.3, 0.18, 0.8); l.position.set(0.25, 0.3, 0.1); l.rotation.z = 0.3; g.add(l); return g; }
export function templeBell() {   // big bronze bell in a wooden frame
  const g = new THREE.Group(); const wd = toon(0x8a4b2a); for (const s of [-1, 1]) { const p = M(rbox(0.26, 3.7, 0.26, 0.04), wd, { outline: 0.03 }); p.position.set(s * 1.35, 1.85, 0); g.add(p); }
  const t = M(rbox(3.4, 0.3, 0.4, 0.05), wd, { outline: 0.03 }); t.position.y = 3.75; g.add(t); const r = M(rbox(3.9, 0.16, 0.9, 0.05), toon(0x3a4a46), { outline: 0.03 }); r.position.y = 4.0; g.add(r);
  const b = new THREE.Group(); b.position.y = 3.6; const br = toon(0x6f8f7c, { side: THREE.DoubleSide }); b.add(M(new THREE.LatheGeometry([[0, -0.35], [0.45, -0.4], [0.68, -0.65], [0.76, -1.2], [0.8, -2.1], [0.9, -2.45], [0.84, -2.5]].map(([x, y]) => new THREE.Vector2(x, y)), 36), br, { outline: 0.035 }));
  for (const y of [-0.95, -1.75]) { const q = M(new THREE.TorusGeometry(0.79, 0.035, 8, 40), toon(0x4f6d5c)); q.rotation.x = Math.PI / 2; q.position.y = y; b.add(q); } const loop = M(new THREE.TorusGeometry(0.16, 0.06, 8, 18), toon(0x4f6d5c), { outline: 0.015 }); loop.position.y = -0.2; b.add(loop); g.add(b); g.userData.ring = k => { b.rotation.z = 0.09 * k; }; return g;
}
export function burger() {
  const g = new THREE.Group(); const lay = (r, h, y, c, sy = 1) => { const m = M(new THREE.CylinderGeometry(r, r, h, 28), toon(c), { outline: 0.02 }); m.position.y = y; m.scale.y = sy; g.add(m); };
  lay(0.5, 0.16, 0.08, 0xd9923b); lay(0.55, 0.07, 0.2, 0x5fae3c); lay(0.5, 0.14, 0.3, 0x5a2f1a); lay(0.54, 0.05, 0.4, 0xf4bf2a);
  const top = M(new THREE.SphereGeometry(0.52, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xe0a04a), { outline: 0.02 }); top.scale.y = 0.72; top.position.y = 0.43; g.add(top);
  for (let i = 0; i < 9; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.03, 8, 6), toon(0xfff3d6)); const a = i * 2.4, r = 0.1 + (i % 3) * 0.13; s.position.set(Math.cos(a) * r, 0.43 + 0.374 * Math.sqrt(1 - (r / 0.52) ** 2) + 0.005, Math.sin(a) * r); g.add(s); }
  return g;
}
export function fries() { const g = new THREE.Group(); const r = rng(9), y = toon(0xf6cf4a); for (let i = 0; i < 16; i++) { const h = 0.75 + r() * 0.45; const f = M(rbox(0.12, h, 0.12, 0.02), y, { outline: 0.014 }); f.position.set(-0.36 + (i % 8) * 0.103, 0.55 + h / 2 - 0.1, (i < 8 ? -0.07 : 0.09)); f.rotation.z = (r() - 0.5) * 0.25; g.add(f); } const b = M(rbox(1.0, 0.85, 0.45, 0.08), toon(0x3b7dd8), { outline: 0.03 }); b.position.y = 0.43; g.add(b); const st = M(rbox(1.02, 0.16, 0.47, 0.03), toon(0xffffff)); st.position.y = 0.45; g.add(st); return g; }
export function shopBag(c = 0xe85a9b) { const g = new THREE.Group(); const b = M(rbox(0.8, 0.95, 0.4, 0.04), toon(c), { outline: 0.03 }); b.position.y = 0.48; g.add(b); const h = M(new THREE.TorusGeometry(0.2, 0.035, 8, 20, Math.PI), toon(0xffffff), { outline: 0.012 }); h.position.y = 0.95; g.add(h); return g; }
export function wave(w = 5) {   // cartoon wave: curls toward -x; origin at its foot; userData.foam wobble via t
  const s = new THREE.Shape(); s.moveTo(2.6, 0); s.bezierCurveTo(1.4, 0.15, 1.0, 1.35, 0.15, 1.8); s.bezierCurveTo(-0.45, 2.05, -1.15, 1.75, -1.2, 1.15); s.bezierCurveTo(-0.95, 1.4, -0.45, 1.35, -0.3, 0.9); s.bezierCurveTo(-0.2, 0.5, -0.45, 0.2, -0.95, 0); s.closePath();
  const g = new THREE.Group(); const m = M(new THREE.ExtrudeGeometry(s, { depth: w, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 2, curveSegments: 18 }), toon(0x2f9fe0), { outline: 0.045 }); m.position.z = -w / 2; g.add(m);
  const r = rng(21); for (let i = 0; i < 16; i++) { const f = M(new THREE.SphereGeometry(0.2 + r() * 0.16, 14, 10), toon(0xffffff), { outline: 0.025 }); const k = i % 4; f.position.set([-1.12, -0.75, -0.2, 0.3][k] + (r() - 0.5) * 0.16, [1.2, 1.72, 1.92, 1.72][k], -w / 2 + (Math.floor(i / 4) + 0.5) * w / 4 + (r() - 0.5) * 0.3); g.add(f); }
  return g;
}
export function water(w = 40, d = 16) { const geo = new THREE.PlaneGeometry(w, d, 60, 20); geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, toon(0x3fb4ea, { transparent: true, opacity: 0.86 })); const p0 = geo.attributes.position.array.slice(); m.userData.tick = t => { const a = geo.attributes.position; for (let i = 0; i < a.count; i++) a.setY(i, 0.07 * Math.sin(p0[i * 3] * 1.3 + t * 3) + 0.05 * Math.sin(p0[i * 3 + 2] * 2.1 + t * 2.3)); a.needsUpdate = true; geo.computeVertexNormals(); }; return m; }
export function palm() { const g = new THREE.Group(); let y = 0; for (let i = 0; i < 7; i++) { const c = M(new THREE.CylinderGeometry(0.17 - i * 0.008, 0.21 - i * 0.008, 0.6, 14), toon(i % 2 ? 0xa8743a : 0x946230), { outline: 0.02 }); c.position.set(0.05 * i * i * 0.35, y + 0.3, 0); c.rotation.z = -0.04 * i; g.add(c); y += 0.56; } const tx = 0.05 * 36 * 0.35 + 0.1;
  for (let k = 0; k < 7; k++) { const s = new THREE.Shape(); s.moveTo(0, -0.07); s.quadraticCurveTo(0.9, 0.55, 1.9, -0.35); s.quadraticCurveTo(0.9, 0.1, 0, 0.1); s.closePath(); const l = M(new THREE.ExtrudeGeometry(s, { depth: 0.08, bevelEnabled: false }), toon(k % 2 ? 0x3f9a45 : 0x2e8b3e), { outline: 0.025 }); l.position.set(tx, y, 0); l.rotation.y = k * 0.9; g.add(l); } for (const [a, b] of [[0.16, 0.1], [-0.12, 0.14], [0.02, -0.16]]) { const c = M(new THREE.SphereGeometry(0.16, 12, 10), toon(0x6b4423), { outline: 0.02 }); c.position.set(tx + a, y - 0.12, b); g.add(c); } return g; }
export function surfboard() { const g = new THREE.Group(); const m = M(new THREE.SphereGeometry(1, 32, 16), toon(0xff7a59), { outline: 0.03 }); m.scale.set(1.7, 0.09, 0.5); g.add(m); const s = M(new THREE.SphereGeometry(1, 32, 16), toon(0xffffff)); s.scale.set(1.5, 0.1, 0.1); g.add(s); return g; }
export function sunDisc() { const g = new THREE.Group(); const d = new THREE.Mesh(new THREE.CircleGeometry(1.1, 40), new THREE.MeshBasicMaterial({ color: 0xffd23f })); g.add(d); for (let i = 0; i < 12; i++) { const r = new THREE.Mesh(new THREE.PlaneGeometry(0.22, 0.55), new THREE.MeshBasicMaterial({ color: 0xffb52e, side: THREE.DoubleSide })); const a = i / 12 * 6.283; r.position.set(Math.cos(a) * 1.55, Math.sin(a) * 1.55, 0); r.rotation.z = a + Math.PI / 2; g.add(r); } return g; }
export class Puff {   // snow blast when something heavy lands at time t0
  constructor(parent, t0, x, z, n = 22) { this.t0 = t0; const r = rng(Math.floor(x * 31 + z * 17 + 400)); this.p = Array.from({ length: n }, () => { const m = M(new THREE.SphereGeometry(0.16 + r() * 0.24, 12, 8), toon(0xffffff), { outline: 0.02 }); parent.add(m); const a = r() * 6.283, v = 1.6 + r() * 3.4; return { m, x: x + Math.cos(a) * 0.8, z: z + Math.sin(a) * 0.4, vx: Math.cos(a) * v, vz: Math.sin(a) * v * 0.6 + 0.6, vy: 1.6 + r() * 3.6 }; }); }
  at(t, on = true) { const d = t - this.t0; for (const p of this.p) { p.m.visible = on && d > 0 && d < 0.85; if (!p.m.visible) continue; const k = d / 0.85; p.m.position.set(p.x + p.vx * d * (1 - 0.35 * k), Math.max(0.1, 0.2 + p.vy * d - 4.6 * d * d), p.z + p.vz * d); p.m.scale.setScalar(Math.max(0.05, (1 - k * k) * 1.1)); } }
}

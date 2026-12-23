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

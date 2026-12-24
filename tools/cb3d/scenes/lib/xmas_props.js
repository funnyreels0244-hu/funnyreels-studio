// xmas_props.js — Christmas-week props (all original, no logos). Every builder returns a THREE.Group with its
// base on y=0, sized in ball units (cast ball R=1). Animated parts are exposed in userData.
import { THREE, M, toon, rbox, canvasTex, rng, V, glow, board, starPath, hex, makeBall } from './cb_core.js';

const ink = '#1A1420';
function paperDraw(lines, { bg = '#f6ecd0', fg = '#3a2606', big = 0, font = 'Anton', border = '#8a6a30' } = {}) {
  return (x, w, h) => {
    x.fillStyle = bg; x.fillRect(0, 0, w, h); x.strokeStyle = border; x.lineWidth = w * 0.02; x.strokeRect(w * 0.04, w * 0.04, w - w * 0.08, h - w * 0.08);
    x.fillStyle = fg; x.textAlign = 'center'; x.textBaseline = 'middle';
    const n = lines.length; lines.forEach((ln, i) => { const s = (i === big ? 0.24 : 0.13) * w; x.font = `${s}px ${font}`; let ss = s; while (x.measureText(ln).width > w * 0.86 && ss > 10) { ss -= 2; x.font = `${ss}px ${font}`; } x.fillText(ln, w / 2, h * (i + 0.5) / n + (i === big ? 0 : 0)); });
  };
}
export function xmasTree(h = 3.2, o = {}) {
  const g = new THREE.Group(); const gm = toon(o.green ?? 0x2f7d3a), dark = toon(0x235f2d);
  const trunk = M(new THREE.CylinderGeometry(h * 0.06, h * 0.07, h * 0.18, 12), toon(0x6b4226), { outline: 0.02 }); trunk.position.y = h * 0.09; g.add(trunk);
  if (o.pot !== false) { const pot = M(new THREE.CylinderGeometry(h * 0.14, h * 0.11, h * 0.16, 20), toon(0xc8322a), { outline: 0.02 }); pot.position.y = h * 0.08; g.add(pot); }
  const tiers = 4; const balls = [];
  for (let k = 0; k < tiers; k++) {
    const r = h * (0.36 - k * 0.07), hh = h * 0.34, y = h * (0.3 + k * 0.17);
    const c = M(new THREE.ConeGeometry(r, hh, 14), k % 2 ? dark : gm, { outline: 0.03 }); c.position.y = y; g.add(c);
    if (o.bare) continue;
    const n = 7 - k; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + k * 0.7; const b = M(new THREE.SphereGeometry(h * 0.035, 10, 8), toon([0xd6262e, 0xf4bf2a, 0x2f6fd2, 0xf7f5f0][(i + k) % 4]), { outline: 0.01 }); b.position.set(Math.cos(a) * r * 0.78, y - hh * 0.32, Math.sin(a) * r * 0.78); g.add(b); balls.push(b); }
  }
  if (!o.bare) {   // light garland spiral
    const pts = []; for (let i = 0; i <= 60; i++) { const u = i / 60; const yy = h * (0.18 + 0.68 * u), rr = h * 0.34 * (1 - u * 0.85) + 0.02; pts.push(V(Math.cos(u * 18) * rr, yy, Math.sin(u * 18) * rr)); }
    const bulbs = new THREE.SphereGeometry(h * 0.018, 8, 6); pts.forEach((p, i) => { if (i % 3) return; const m = new THREE.Mesh(bulbs, glow([0xffe27a, 0xff6a6a, 0x7affb0, 0x7ac8ff][i % 4])); m.position.copy(p); g.add(m); });
    const st = new THREE.Shape(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 0.42 : 1; const a = Math.PI / 2 + i * Math.PI / 5; i ? st.lineTo(Math.cos(a) * r, Math.sin(a) * r) : st.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
    const star = M(new THREE.ExtrudeGeometry(st, { depth: 0.3, bevelEnabled: false }), toon(0xffd23f, { emissive: 0x6a5000 }), { outline: 0.06 }); star.scale.setScalar(h * 0.08); star.position.set(0, h * 0.95, -h * 0.012); g.add(star); g.userData.star = star;
  }
  return g;
}
export function scroll(lines, w = 1.2, h = 1.5, o = {}) {
  const g = new THREE.Group();
  const b = board(w, h, paperDraw(lines, o), { pw: 512, outline: 0 }); g.add(b);
  for (const s of [-1, 1]) { const r = M(new THREE.CylinderGeometry(0.07, 0.07, w + 0.16, 14), toon(0xe4d4a8), { outline: 0.015 }); r.rotation.z = Math.PI / 2; r.position.set(0, s * h / 2, 0.02); g.add(r); }
  g.userData.board = b; return g;
}
export function receipt(lines, w = 1.0, h = 1.5, o = {}) {
  const g = new THREE.Group();
  const tex = canvasTex(512, Math.round(512 * h / w), (x, W, H) => { x.fillStyle = '#ffffff'; x.beginPath(); x.moveTo(0, 0); x.lineTo(W, 0); x.lineTo(W, H - 24); for (let i = 0; i <= 16; i++) x.lineTo(W - i * W / 16, H - (i % 2 ? 0 : 24)); x.closePath(); x.fill(); x.strokeStyle = '#1a1420'; x.lineWidth = 8; x.stroke(); paperDraw(lines, { bg: 'rgba(0,0,0,0)', fg: o.fg || '#1a1420', big: o.big ?? 1, border: 'rgba(0,0,0,0)' })(x, W, H - 30); });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide })); g.add(p);
  return g;
}
export function plaque(lines, w = 1.3, h = 0.8) {
  return board(w, h, (x, W, H) => { const gr = x.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#e8b860'); gr.addColorStop(1, '#a87428'); x.fillStyle = gr; x.fillRect(0, 0, W, H); x.strokeStyle = '#5a3a10'; x.lineWidth = 14; x.strokeRect(10, 10, W - 20, H - 20); paperDraw(lines, { bg: 'rgba(0,0,0,0)', fg: '#3a2206', big: 1, border: 'rgba(0,0,0,0)' })(x, W, H); }, { depth: 0.06, back: 0x8a5a20 });
}
export function reliquary() {   // closed ornate gold box (never opened, nothing inside shown)
  const g = new THREE.Group(); const gold = toon(0xf2b632), dk = toon(0xb07818);
  const base = M(rbox(1.3, 0.7, 0.85, 0.06), gold, { outline: 0.025 }); base.position.y = 0.45; g.add(base);
  const plinth = M(rbox(1.45, 0.14, 1.0, 0.04), dk, { outline: 0.02 }); plinth.position.y = 0.07; g.add(plinth);
  const lid = M(new THREE.CylinderGeometry(0.43, 0.43, 1.3, 24, 1, false, 0, Math.PI), gold, { outline: 0.025 }); lid.rotation.z = Math.PI / 2; lid.rotation.y = Math.PI / 2; lid.rotation.set(0, 0, Math.PI / 2); lid.position.y = 0.8; lid.scale.set(1, 1, 1); g.add(lid);
  const cross = new THREE.Group(); const cb = M(rbox(0.08, 0.38, 0.08, 0.02), dk, { outline: 0.012 }); cross.add(cb); const cb2 = M(rbox(0.26, 0.08, 0.08, 0.02), dk, { outline: 0.012 }); cb2.position.y = 0.06; cross.add(cb2); cross.position.y = 1.42; g.add(cross);
  for (let i = 0; i < 3; i++) { const gem = M(new THREE.SphereGeometry(0.07, 12, 8), toon([0xd6262e, 0x2f6fd2, 0x3ba55d][i]), { outline: 0.01 }); gem.position.set(-0.4 + i * 0.4, 0.48, 0.44); g.add(gem); }
  return g;
}
export function shipModel() {
  const g = new THREE.Group(); const hull = M(rbox(1.4, 0.35, 0.45, 0.12), toon(0x8a5a2b), { outline: 0.02 }); hull.position.y = 0.3; g.add(hull);
  const mast = M(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 8), toon(0x5a3a1c), { outline: 0.01 }); mast.position.y = 1.0; g.add(mast);
  const sail = M(new THREE.PlaneGeometry(0.7, 0.75), toon(0xf3efe4, { side: THREE.DoubleSide }), { outline: 0.01 }); sail.position.set(0.05, 1.05, 0.02); g.add(sail);
  const stand = M(rbox(0.6, 0.12, 0.3, 0.03), toon(0x3a2a1c), { outline: 0.015 }); stand.position.y = 0.06; g.add(stand);
  return g;
}
export function storybook(title, sub = '', o = {}) {
  const g = new THREE.Group(); const w = o.w ?? 1.2, h = o.h ?? 1.5;
  const body = M(rbox(w, h, 0.18, 0.03), toon(0xf3efe4), { outline: 0.02 }); g.add(body);
  const cover = board(w * 0.96, h * 0.96, (x, W, H) => { x.fillStyle = o.bg || '#c8202c'; x.fillRect(0, 0, W, H); x.fillStyle = '#ffd23f'; x.fillRect(16, 16, W - 32, 10); x.fillRect(16, H - 26, W - 32, 10); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#fff'; let s = W * 0.2; x.font = `${s}px Anton`; while (x.measureText(title).width > W * 0.84) { s -= 2; x.font = `${s}px Anton`; } x.fillText(title, W / 2, H * 0.36); x.font = `${W * 0.1}px Anton`; x.fillStyle = '#ffd23f'; x.fillText(sub, W / 2, H * 0.62); if (o.nose) { x.fillStyle = '#ff2a2a'; x.beginPath(); x.arc(W / 2, H * 0.82, W * 0.07, 0, 7); x.fill(); x.strokeStyle = '#1a1420'; x.lineWidth = 6; x.stroke(); } }, { pw: 400, outline: 0 });
  cover.position.z = 0.095; g.add(cover);
  return g;
}
export function timeMachine() {   // "Timeline Machine": console + big lever + dials + glowing WHAT IF? screen
  const g = new THREE.Group();
  const body = M(rbox(2.6, 1.9, 1.4, 0.12), toon(0x4a5a7a), { outline: 0.03 }); body.position.y = 0.95; g.add(body);
  const trim = M(rbox(2.7, 0.14, 1.5, 0.05), toon(0xf4bf2a), { outline: 0.02 }); trim.position.y = 1.92; g.add(trim);
  const scr = board(2.0, 1.05, (x, W, H) => { x.fillStyle = '#10243a'; x.fillRect(0, 0, W, H); x.strokeStyle = '#3affc8'; x.lineWidth = 6; for (let i = 0; i < 6; i++) { x.globalAlpha = 0.25; x.beginPath(); x.moveTo(0, H * (i + 0.5) / 6); x.lineTo(W, H * (i + 0.5) / 6); x.stroke(); } x.globalAlpha = 1; x.fillStyle = '#3affc8'; x.font = `${W * 0.2}px Anton`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('WHAT IF?', W / 2, H / 2); }, { depth: 0.12, back: 0x2a3448 });
  scr.position.set(0, 2.62, -0.2); scr.rotation.x = -0.12; g.add(scr); g.userData.screen = scr;
  const post = M(new THREE.CylinderGeometry(0.08, 0.08, 0.6, 10), toon(0x2a3448), { outline: 0.015 }); post.position.set(0, 2.1, -0.3); g.add(post);
  for (let i = 0; i < 3; i++) { const d = M(new THREE.CylinderGeometry(0.2, 0.2, 0.08, 24), toon(0xf3efe4), { outline: 0.015 }); d.rotation.x = Math.PI / 2; d.position.set(-0.8 + i * 0.5, 1.35, 0.71); g.add(d); const n = M(rbox(0.03, 0.16, 0.02, 0.01), toon(0xd6262e)); n.position.set(-0.8 + i * 0.5, 1.4, 0.76); n.rotation.z = i - 1; g.add(n); }
  for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.09, 10, 8), glow([0xff4a4a, 0x4ade80, 0xffd23f, 0x5ab0ff][i])); b.position.set(-0.9 + i * 0.4, 0.8, 0.71); g.add(b); }
  const lever = new THREE.Group(); lever.position.set(1.05, 1.2, 0.72);
  const arm = M(new THREE.CylinderGeometry(0.06, 0.06, 1.0, 10), toon(0xc0c6cc), { outline: 0.015 }); arm.position.y = 0.5; lever.add(arm);
  const knob = M(new THREE.SphereGeometry(0.16, 16, 12), toon(0xd6262e), { outline: 0.02 }); knob.position.y = 1.02; lever.add(knob);
  lever.rotation.x = -0.5; g.add(lever); g.userData.lever = lever;
  return g;
}
export function gps(lines) {
  const g = new THREE.Group(); const body = M(rbox(1.3, 0.9, 0.16, 0.08), toon(0x26262c), { outline: 0.025 }); g.add(body);
  const s = board(1.12, 0.72, (x, W, H) => { x.fillStyle = '#9fd8a8'; x.fillRect(0, 0, W, H); x.strokeStyle = '#3a7a4a'; x.lineWidth = 14; x.beginPath(); x.moveTo(W * 0.15, H * 0.9); x.lineTo(W * 0.4, H * 0.5); x.lineTo(W * 0.4, H * 0.2); x.lineTo(W * 0.15, H * 0.2); x.stroke(); x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.textBaseline = 'middle'; lines.forEach((l, i) => { x.font = `${W * 0.085}px Anton`; x.fillText(l, W * 0.62, H * (0.3 + i * 0.2)); }); }, { pw: 512, outline: 0 });
  s.position.z = 0.085; g.add(s); return g;
}
export function signBoard(lines, w = 2.4, h = 1.2, o = {}) {
  const g = new THREE.Group();
  const b = board(w, h, (x, W, H) => { x.fillStyle = o.bg || '#fff6e0'; x.fillRect(0, 0, W, H); x.strokeStyle = o.border || ink; x.lineWidth = W * 0.025; x.strokeRect(W * 0.02, W * 0.02, W - W * 0.04, H - W * 0.04); x.fillStyle = o.fg || '#c8202c'; x.textAlign = 'center'; x.textBaseline = 'middle'; const n = lines.length; lines.forEach((ln, i) => { let s = H / n * 0.7; x.font = `${s}px Anton`; while (x.measureText(ln).width > W * 0.88) { s -= 2; x.font = `${s}px Anton`; } x.fillText(ln, W / 2, H * (i + 0.5) / n + s * 0.04); }); if (o.strike) { x.strokeStyle = '#d6262e'; x.lineWidth = H * 0.08; x.beginPath(); x.arc(W / 2, H / 2, H * 0.42, 0, 7); x.stroke(); x.beginPath(); x.moveTo(W / 2 - H * 0.3, H / 2 - H * 0.3); x.lineTo(W / 2 + H * 0.3, H / 2 + H * 0.3); x.stroke(); } }, { depth: 0.08, back: o.back ?? 0x5a3a1c, pw: 640 });
  b.position.y = (o.post ?? 0) + h / 2; g.add(b);
  if (o.post) { for (const s of (o.posts2 ? [-w * 0.35, w * 0.35] : [0])) { const p = M(new THREE.CylinderGeometry(0.06, 0.07, o.post + 0.1, 10), toon(0x5a3a1c), { outline: 0.015 }); p.position.set(s, (o.post + 0.1) / 2, -0.08); g.add(p); } }
  g.userData.board = b; return g;
}
export function stoneOfScone() {   // sandstone block with two iron rings and a carved cross
  const g = new THREE.Group(); const tex = canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#c29a6a'; x.fillRect(0, 0, w, h); const r = rng(3); for (let i = 0; i < 300; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '120,80,50' : '230,200,160'},0.25)`; x.fillRect(r() * w, r() * h, 2 + r() * 5, 2 + r() * 5); } x.strokeStyle = '#8a6440'; x.lineWidth = 8; x.beginPath(); x.moveTo(128, 70); x.lineTo(128, 190); x.moveTo(80, 110); x.lineTo(176, 110); x.stroke(); });
  const s = M(rbox(1.7, 0.7, 1.05, 0.08), toon(0xffffff, { map: tex }), { outline: 0.03 }); s.position.y = 0.35; g.add(s);
  for (const sx of [-1, 1]) { const ring = M(new THREE.TorusGeometry(0.22, 0.045, 10, 24), toon(0x3a3a40), { outline: 0.012 }); ring.position.set(sx * 0.88, 0.4, 0); ring.rotation.y = Math.PI / 2; g.add(ring); }
  return g;
}
export function tinyCar(color = 0x3a6ea8) {
  const g = new THREE.Group(); const pm = toon(color);
  const body = M(rbox(2.2, 0.6, 1.1, 0.25), pm, { outline: 0.03 }); body.position.y = 0.55; g.add(body);
  const cab = M(rbox(1.2, 0.55, 1.0, 0.22), pm, { outline: 0.03 }); cab.position.set(-0.1, 1.05, 0); g.add(cab);
  const glass = toon(0xbfe3f2); for (const s of [-1, 1]) { const w = M(rbox(0.9, 0.36, 0.02, 0.05), glass); w.position.set(-0.1, 1.08, s * 0.51); g.add(w); }
  const wf = M(rbox(0.02, 0.36, 0.85, 0.05), glass); wf.position.set(0.5, 1.08, 0); g.add(wf);
  const tm = toon(0x1e1e22); for (const sx of [-0.7, 0.7]) for (const sz of [-0.55, 0.55]) { const w = M(new THREE.CylinderGeometry(0.28, 0.28, 0.2, 18), tm, { outline: 0.02 }); w.rotation.x = Math.PI / 2; w.position.set(sx, 0.28, sz); g.add(w); }
  for (const sz of [-0.32, 0.32]) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.1, 10, 8), glow(0xfff2b0)); l.position.set(1.1, 0.62, sz); g.add(l); }
  return g;
}
export function rotaryPhone() {
  const g = new THREE.Group(); const red = toon(0xd02a2a);
  const base = M(rbox(0.9, 0.42, 0.75, 0.14), red, { outline: 0.02 }); base.position.y = 0.21; g.add(base);
  const dial = M(new THREE.CylinderGeometry(0.24, 0.24, 0.05, 24), toon(0xf3efe4), { outline: 0.01 }); dial.position.set(0, 0.36, 0.25); dial.rotation.x = Math.PI / 2 - 0.6; g.add(dial);
  const hs = new THREE.Group(); const bar = M(new THREE.CylinderGeometry(0.07, 0.07, 0.9, 12), red, { outline: 0.015 }); bar.rotation.z = Math.PI / 2; hs.add(bar);
  for (const s of [-1, 1]) { const cup = M(new THREE.CylinderGeometry(0.13, 0.1, 0.16, 14), red, { outline: 0.015 }); cup.position.set(s * 0.42, -0.08, 0); hs.add(cup); }
  hs.position.set(0, 0.55, -0.05); g.add(hs); g.userData.handset = hs;
  return g;
}
export function mapBoard(o = {}) {   // big glass plotting map with a drawn sleigh route
  const g = new THREE.Group();
  const b = board(4.4, 2.6, (x, W, H) => { x.fillStyle = '#0e2a3a'; x.fillRect(0, 0, W, H); x.strokeStyle = 'rgba(120,220,255,0.25)'; x.lineWidth = 3; for (let i = 0; i < 12; i++) { x.beginPath(); x.moveTo(i * W / 12, 0); x.lineTo(i * W / 12, H); x.stroke(); } for (let j = 0; j < 7; j++) { x.beginPath(); x.moveTo(0, j * H / 7); x.lineTo(W, j * H / 7); x.stroke(); }
    x.fillStyle = 'rgba(120,220,160,0.55)'; x.beginPath(); x.moveTo(W * 0.08, H * 0.2); x.bezierCurveTo(W * 0.3, H * 0.05, W * 0.45, H * 0.3, W * 0.4, H * 0.55); x.bezierCurveTo(W * 0.35, H * 0.8, W * 0.2, H * 0.9, W * 0.12, H * 0.7); x.closePath(); x.fill();
    x.beginPath(); x.moveTo(W * 0.55, H * 0.15); x.bezierCurveTo(W * 0.85, H * 0.1, W * 0.95, H * 0.4, W * 0.8, H * 0.6); x.bezierCurveTo(W * 0.7, H * 0.75, W * 0.55, H * 0.5, W * 0.55, H * 0.15); x.fill();
    x.setLineDash([18, 14]); x.strokeStyle = '#ff5a5a'; x.lineWidth = 8; x.beginPath(); x.moveTo(W * 0.5, H * 0.05); x.quadraticCurveTo(W * 0.3, H * 0.3, W * 0.28, H * 0.55); x.stroke(); x.setLineDash([]);
    x.fillStyle = '#ffd23f'; x.font = `${W * 0.05}px Anton`; x.textAlign = 'center'; x.fillText(o.label || 'SLEIGH TRACK', W * 0.5, H * 0.94);
    x.fillStyle = '#ff5a5a'; x.beginPath(); x.arc(W * 0.28, H * 0.55, 16, 0, 7); x.fill(); }, { depth: 0.1, back: 0x1a2a30, pw: 900 });
  b.position.y = 2.9; g.add(b);
  for (const s of [-1.9, 1.9]) { const p = M(new THREE.CylinderGeometry(0.06, 0.06, 1.7, 10), toon(0x2a2a30), { outline: 0.015 }); p.position.set(s, 0.85, -0.06); g.add(p); }
  return g;
}
export function radar() {
  const g = new THREE.Group(); const cab = M(rbox(1.8, 1.4, 1.0, 0.1), toon(0x5a6a5a), { outline: 0.025 }); cab.position.y = 0.7; g.add(cab);
  const tex = canvasTex(512, 512, () => {}); const c = tex.userData.canvas;
  const scr = new THREE.Mesh(new THREE.CircleGeometry(0.62, 40), new THREE.MeshBasicMaterial({ map: tex })); scr.position.set(0, 1.0, 0.51); g.add(scr);
  const bezel = M(new THREE.TorusGeometry(0.64, 0.06, 10, 40), toon(0x2a2a30), { outline: 0.01 }); bezel.position.copy(scr.position); g.add(bezel);
  g.userData.update = (t, blip = null) => { const x = c.getContext('2d'), W = 512; x.fillStyle = '#062a12'; x.fillRect(0, 0, W, W); x.strokeStyle = 'rgba(80,255,140,0.4)'; x.lineWidth = 3; for (let r = 60; r < 256; r += 60) { x.beginPath(); x.arc(256, 256, r, 0, 7); x.stroke(); } x.beginPath(); x.moveTo(0, 256); x.lineTo(W, 256); x.moveTo(256, 0); x.lineTo(256, W); x.stroke();
    const a = t * 3; const gr = x.createConicGradient ? x.createConicGradient(a, 256, 256) : null; if (gr) { gr.addColorStop(0, 'rgba(80,255,140,0.55)'); gr.addColorStop(0.12, 'rgba(80,255,140,0)'); gr.addColorStop(1, 'rgba(80,255,140,0)'); x.fillStyle = gr; x.beginPath(); x.arc(256, 256, 250, 0, 7); x.fill(); }
    if (blip) { x.fillStyle = '#ff5a5a'; x.beginPath(); x.arc(256 + blip[0] * 200, 256 + blip[1] * 200, 16 + 4 * Math.sin(t * 12), 0, 7); x.fill(); }
    tex.needsUpdate = true; };
  return g;
}
export function cookies() {
  const g = new THREE.Group(); const plate = M(new THREE.CylinderGeometry(0.5, 0.42, 0.06, 28), toon(0xf3efe4), { outline: 0.015 }); plate.position.y = 0.03; g.add(plate);
  const cm = toon(0xc88a4a); for (let i = 0; i < 4; i++) { const c = M(new THREE.CylinderGeometry(0.16, 0.16, 0.06, 18), cm, { outline: 0.01 }); c.position.set(Math.cos(i * 1.7) * 0.22, 0.09 + i * 0.03, Math.sin(i * 1.7) * 0.22); g.add(c); }
  const glassM = M(new THREE.CylinderGeometry(0.12, 0.1, 0.4, 16), toon(0xf7f7ff), { outline: 0.01 }); glassM.position.set(0.55, 0.2, 0); g.add(glassM);
  return g;
}
export function bucket(o = {}) {   // generic red/white striped chicken bucket, no logo
  const g = new THREE.Group(); const tex = canvasTex(512, 256, (x, w, h) => { for (let i = 0; i < 12; i++) { x.fillStyle = i % 2 ? '#f7f5f0' : '#d0262e'; x.fillRect(i * w / 12, 0, w / 12 + 1, h); } x.fillStyle = '#f7f5f0'; x.fillRect(0, h * 0.34, w, h * 0.32); x.fillStyle = '#d0262e'; x.font = `${h * 0.22}px Anton`; x.textAlign = 'center'; x.textBaseline = 'middle'; for (let k = 0; k < 2; k++) x.fillText(o.label || 'CHICKEN', w * (0.25 + k * 0.5), h * 0.51); });
  const b = M(new THREE.CylinderGeometry(0.5, 0.38, 0.85, 28, 1, true), toon(0xffffff, { map: tex, side: THREE.DoubleSide }), { outline: 0.02 }); b.position.y = 0.425; g.add(b);
  const bot = M(new THREE.CircleGeometry(0.38, 24), toon(0xd0262e)); bot.rotation.x = -Math.PI / 2; bot.position.y = 0.01; g.add(bot);
  const cm = toon(0xc8843a); for (let i = 0; i < 6; i++) { const d = M(new THREE.SphereGeometry(0.16, 12, 10), cm, { outline: 0.012 }); d.scale.set(1, 0.8, 1.2); d.position.set(Math.cos(i) * 0.25, 0.86 + (i % 2) * 0.08, Math.sin(i) * 0.25); g.add(d); }
  return g;
}
export function turkey() {
  const g = new THREE.Group(); const plate = M(new THREE.CylinderGeometry(0.8, 0.7, 0.07, 30), toon(0xf3efe4), { outline: 0.015 }); plate.position.y = 0.035; g.add(plate);
  const bm = toon(0xc0702e); const body = M(new THREE.SphereGeometry(0.55, 24, 16), bm, { outline: 0.025 }); body.scale.set(1.15, 0.75, 0.9); body.position.y = 0.45; g.add(body);
  for (const s of [-1, 1]) { const leg = M(new THREE.CapsuleGeometry(0.12, 0.32, 6, 10), bm, { outline: 0.015 }); leg.position.set(0.5, 0.62, s * 0.24); leg.rotation.z = -0.9; g.add(leg); const bone = M(new THREE.SphereGeometry(0.07, 8, 6), toon(0xf3efe4), { outline: 0.01 }); bone.position.set(0.7, 0.78, s * 0.24); g.add(bone); }
  return g;
}
export function fridge(open = 0, fill = null) {
  const g = new THREE.Group(); const wm = toon(0xe8eef2);
  const body = M(rbox(1.5, 3.0, 1.2, 0.12), wm, { outline: 0.03 }); body.position.y = 1.5; g.add(body);
  const inside = M(rbox(1.3, 2.7, 0.05, 0.02), toon(0xbfe6f5)); inside.position.set(0, 1.5, 0.58); g.add(inside);
  const light = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 2.6), glow(0xeaf8ff)); light.position.set(0, 1.5, 0.585); g.add(light);
  for (let k = 0; k < 3; k++) { const sh = M(rbox(1.3, 0.04, 0.9, 0.01), toon(0xd8f0fa)); sh.position.set(0, 0.55 + k * 0.85, 0.2); g.add(sh); }
  if (fill) for (let k = 0; k < 3; k++) for (let i = 0; i < 2; i++) { const b = fill(); b.scale.setScalar(0.55); b.position.set(-0.32 + i * 0.64, 0.58 + k * 0.85, 0.45); g.add(b); }
  const doorP = new THREE.Group(); doorP.position.set(-0.75, 0, 0.62); g.add(doorP);
  const door = M(rbox(1.5, 3.0, 0.14, 0.1), wm, { outline: 0.03 }); door.position.set(0.75, 1.5, 0); doorP.add(door);
  const handle = M(rbox(0.08, 0.7, 0.1, 0.03), toon(0x8a96a0), { outline: 0.01 }); handle.position.set(1.35, 1.9, 0.1); doorP.add(handle);
  doorP.rotation.y = -open * 1.9; g.userData.door = doorP;
  return g;
}
export function tinyOven() {
  const g = new THREE.Group(); const b = M(rbox(1.1, 0.75, 0.8, 0.08), toon(0xe8e4dc), { outline: 0.025 }); b.position.y = 0.38; g.add(b);
  const win = M(rbox(0.6, 0.38, 0.02, 0.04), toon(0x2a2a30)); win.position.set(-0.1, 0.38, 0.41); g.add(win);
  for (let i = 0; i < 2; i++) { const k = M(new THREE.CylinderGeometry(0.07, 0.07, 0.06, 12), toon(0x26262c)); k.rotation.x = Math.PI / 2; k.position.set(0.38, 0.5 - i * 0.22, 0.42); g.add(k); }
  return g;
}
export function radio() {
  const g = new THREE.Group(); const b = M(rbox(1.0, 0.7, 0.45, 0.12), toon(0x8a5a2b), { outline: 0.025 }); b.position.y = 0.35; g.add(b);
  const sp = M(new THREE.CylinderGeometry(0.22, 0.22, 0.04, 24), toon(0xe8d8b0), { outline: 0.01 }); sp.rotation.x = Math.PI / 2; sp.position.set(-0.2, 0.36, 0.23); g.add(sp);
  const dial = M(rbox(0.3, 0.14, 0.03, 0.02), toon(0xf4bf2a)); dial.position.set(0.25, 0.42, 0.23); g.add(dial);
  const ant = M(new THREE.CylinderGeometry(0.015, 0.015, 0.8, 6), toon(0xb0b0b8)); ant.position.set(0.35, 1.0, 0); ant.rotation.z = -0.4; g.add(ant);
  return g;
}
export function poinsettia(s = 1) {
  const g = new THREE.Group(); const pot = M(new THREE.CylinderGeometry(0.42, 0.32, 0.55, 22), toon(0xc8a040), { outline: 0.02 }); pot.position.y = 0.27; g.add(pot);
  const soil = M(new THREE.CylinderGeometry(0.4, 0.4, 0.04, 20), toon(0x4a3020)); soil.position.y = 0.53; g.add(soil);
  const leafS = new THREE.Shape(); leafS.moveTo(0, 0); leafS.quadraticCurveTo(0.22, 0.3, 0, 0.75); leafS.quadraticCurveTo(-0.22, 0.3, 0, 0);
  const lg = new THREE.ShapeGeometry(leafS); const red = toon(0xd61f2c, { side: THREE.DoubleSide }), grn = toon(0x2f7d3a, { side: THREE.DoubleSide });
  for (let ring = 0; ring < 3; ring++) for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2 + ring * 0.4; const l = M(lg, ring === 0 ? grn : red, { outline: 0.012 }); l.position.set(0, 0.62 + ring * 0.08, 0); l.rotation.set(0, a, 0); l.rotateX(-(1.25 - ring * 0.3)); l.scale.setScalar(1.15 - ring * 0.2); g.add(l); }
  for (let i = 0; i < 5; i++) { const b = M(new THREE.SphereGeometry(0.035, 8, 6), toon(0xf4d23f)); b.position.set(Math.cos(i * 1.3) * 0.06, 0.86, Math.sin(i * 1.3) * 0.06); g.add(b); }
  g.scale.setScalar(s); return g;
}
export function evidenceBoard(items) {   // items: [{title, coat:'#c00', label}] — our own drawings of Santa styles
  const g = new THREE.Group();
  const b = board(3.6, 2.2, (x, W, H) => { x.fillStyle = '#c9a06a'; x.fillRect(0, 0, W, H); const r = rng(4); for (let i = 0; i < 200; i++) { x.fillStyle = 'rgba(90,60,30,0.2)'; x.fillRect(r() * W, r() * H, 6, 3); }
    items.forEach((it, i) => { const cx = W * (i + 0.5) / items.length, cy = H * 0.46, pw = W * 0.27, ph = H * 0.66; x.fillStyle = '#fbf6ea'; x.save(); x.translate(cx, cy); x.rotate((i - 1) * 0.05); x.fillRect(-pw / 2, -ph / 2, pw, ph); x.strokeStyle = '#1a1420'; x.lineWidth = 5; x.strokeRect(-pw / 2, -ph / 2, pw, ph);
      x.fillStyle = it.coat; x.beginPath(); x.arc(0, ph * 0.05, pw * 0.3, 0, 7); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(0, ph * 0.17, pw * 0.22, pw * 0.15, 0, 0, 7); x.fill(); x.fillStyle = '#f2c9b0'; x.fillRect(-pw * 0.16, -ph * 0.06, pw * 0.32, pw * 0.12); x.fillStyle = it.coat; x.beginPath(); x.moveTo(-pw * 0.22, -ph * 0.1); x.lineTo(pw * 0.25, -ph * 0.36); x.lineTo(pw * 0.2, -ph * 0.08); x.closePath(); x.fill(); x.fillStyle = '#d33'; x.beginPath(); x.arc(0, -ph * 0.4, 9, 0, 7); x.fill();
      x.fillStyle = '#1a1420'; x.font = `${W * 0.045}px Anton`; x.textAlign = 'center'; x.fillText(it.label, 0, ph * 0.43); x.restore(); x.fillStyle = '#d6262e'; x.beginPath(); x.arc(cx, cy - ph / 2 + 6, 10, 0, 7); x.fill(); });
    x.fillStyle = '#1a1420'; x.font = `${W * 0.06}px Anton`; x.textAlign = 'center'; x.fillText('EXHIBIT A: SANTA', W / 2, H * 0.94); }, { depth: 0.1, back: 0x5a3a1c, pw: 900 });
  b.position.y = 2.4; g.add(b);
  const easel = toon(0x5a3a1c); for (const s of [-1.2, 1.2]) { const l = M(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 8), easel, { outline: 0.012 }); l.position.set(s, 1.2, -0.15); l.rotation.z = -s * 0.06; g.add(l); }
  return g;
}
export function sodaBottle(color = 0xc8202c) {
  const g = new THREE.Group(); const prof = [[0.001, 0], [0.2, 0], [0.22, 0.1], [0.2, 0.45], [0.23, 0.7], [0.12, 1.0], [0.07, 1.2], [0.075, 1.3], [0.001, 1.3]];
  const b = M(new THREE.LatheGeometry(prof.map(p => new THREE.Vector2(p[0], p[1])), 24), toon(color), { outline: 0.015 }); g.add(b);
  const lab = M(new THREE.CylinderGeometry(0.215, 0.215, 0.22, 24, 1, true), toon(0xf7f5f0, { side: THREE.DoubleSide })); lab.position.y = 0.32; g.add(lab);
  const cap = M(new THREE.CylinderGeometry(0.08, 0.08, 0.06, 14), toon(0xf4bf2a)); cap.position.y = 1.32; g.add(cap);
  return g;
}
export function musicStand(title = 'SHCHEDRYK') {
  const g = new THREE.Group(); const pole = M(new THREE.CylinderGeometry(0.04, 0.04, 2.2, 8), toon(0x26262c), { outline: 0.01 }); pole.position.y = 1.1; g.add(pole);
  const sheet = board(1.1, 0.8, (x, W, H) => { x.fillStyle = '#fbf6ea'; x.fillRect(0, 0, W, H); x.strokeStyle = '#1a1420'; x.lineWidth = 3; for (let s = 0; s < 3; s++) for (let l = 0; l < 5; l++) { x.beginPath(); x.moveTo(20, 90 + s * 110 + l * 14); x.lineTo(W - 20, 90 + s * 110 + l * 14); x.stroke(); } x.fillStyle = '#1a1420'; for (let n = 0; n < 18; n++) { x.beginPath(); x.ellipse(40 + n * 26, 100 + (n % 3) * 110 + ((n * 7) % 5) * 7, 8, 6, -0.4, 0, 7); x.fill(); } x.font = '44px Anton'; x.textAlign = 'center'; x.fillText(title, W / 2, 46); }, { pw: 512, depth: 0.04, back: 0x26262c });
  sheet.position.set(0, 2.3, 0.05); sheet.rotation.x = -0.25; g.add(sheet); return g;
}
export function bells() {
  const g = new THREE.Group(); const gold = toon(0xf2b632); const prof = [[0.001, 0.62], [0.08, 0.6], [0.16, 0.45], [0.2, 0.2], [0.3, 0.02], [0.32, 0], [0.001, 0]].reverse().map(p => new THREE.Vector2(p[0], p[1]));
  for (const s of [-1, 1]) { const k = M(new THREE.SphereGeometry(0.07, 14, 10), toon(0xb8801a), { outline: 0.012 }); k.position.set(s * 0.22, 0.03, 0.02); g.add(k); const b = M(new THREE.LatheGeometry(prof, 24), gold, { outline: 0.02 }); b.position.set(s * 0.22, 0.05, 0); b.rotation.z = s * 0.3; g.add(b); }
  const bow = M(rbox(0.4, 0.2, 0.1, 0.04), toon(0xd6262e), { outline: 0.015 }); bow.position.y = 0.72; g.add(bow);
  return g;
}
export function fireplace() {   // cartoon hearth; flames stay in the hearth (never on a character)
  const g = new THREE.Group(); const brick = canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#9a3a2a'; x.fillRect(0, 0, w, h); x.strokeStyle = '#e8d8c0'; x.lineWidth = 4; for (let j = 0; j < 8; j++) { x.beginPath(); x.moveTo(0, j * 32); x.lineTo(w, j * 32); x.stroke(); for (let i = 0; i < 5; i++) { x.beginPath(); x.moveTo(i * 64 + (j % 2) * 32, j * 32); x.lineTo(i * 64 + (j % 2) * 32, j * 32 + 32); x.stroke(); } } });
  const bm = toon(0xffffff, { map: brick });
  for (const s of [-1, 1]) { const p = M(rbox(0.6, 2.0, 0.8, 0.04), bm, { outline: 0.025 }); p.position.set(s * 1.2, 1.0, 0); g.add(p); }
  const top = M(rbox(3.2, 0.3, 1.0, 0.05), toon(0x6e3d1f), { outline: 0.025 }); top.position.y = 2.15; g.add(top);
  const back = M(rbox(1.8, 2.0, 0.2, 0.02), toon(0x2a1a14)); back.position.set(0, 1.0, -0.35); g.add(back);
  const flames = []; for (let i = 0; i < 4; i++) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.2 - i * 0.02, 0.7, 10), glow([0xff8a2a, 0xffc23a, 0xff6a1a, 0xffe07a][i])); f.position.set(-0.36 + i * 0.24, 0.45, -0.05); g.add(f); flames.push(f); }
  const logs = M(new THREE.CylinderGeometry(0.1, 0.1, 1.1, 10), toon(0x5a3a1c), { outline: 0.015 }); logs.rotation.z = Math.PI / 2; logs.position.set(0, 0.12, 0); g.add(logs);
  for (let i = 0; i < 3; i++) { const st = M(rbox(0.32, 0.55, 0.1, 0.05), toon([0xd6262e, 0x2f7d3a, 0xd6262e][i]), { outline: 0.015 }); st.position.set(-0.9 + i * 0.9, 1.75, 0.52); g.add(st); const cuff = M(rbox(0.36, 0.14, 0.12, 0.04), toon(0xf7f5f0)); cuff.position.set(-0.9 + i * 0.9, 1.98, 0.53); g.add(cuff); }
  g.userData.update = t => flames.forEach((f, i) => { f.scale.set(1, 0.8 + 0.3 * Math.abs(Math.sin(t * 9 + i * 1.7)), 1); f.position.y = 0.4 + 0.12 * f.scale.y; });
  return g;
}
export function strawGoat(s = 1) {   // Yule goat: straw body with red ribbons
  const g = new THREE.Group(); const tex = canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#d9b24a'; x.fillRect(0, 0, w, h); const r = rng(8); for (let i = 0; i < 500; i++) { x.strokeStyle = r() < 0.5 ? 'rgba(150,110,30,0.6)' : 'rgba(250,220,120,0.6)'; x.lineWidth = 2; const px = r() * w, py = r() * h; x.beginPath(); x.moveTo(px, py); x.lineTo(px + 18 + r() * 10, py + (r() - 0.5) * 4); x.stroke(); } });
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping; const sm = toon(0xffffff, { map: tex }), rm = toon(0xd6262e);
  const body = M(new THREE.CapsuleGeometry(0.8, 2.0, 8, 16), sm, { outline: 0.04 }); body.rotation.z = Math.PI / 2; body.position.y = 2.2; g.add(body);
  for (const sx of [-0.9, 0.9]) for (const sz of [-0.45, 0.45]) { const l = M(new THREE.CylinderGeometry(0.22, 0.18, 1.8, 12), sm, { outline: 0.03 }); l.position.set(sx, 0.9, sz); g.add(l); }
  const neck = M(new THREE.CylinderGeometry(0.4, 0.5, 1.5, 14), sm, { outline: 0.035 }); neck.position.set(1.55, 3.2, 0); neck.rotation.z = -0.5; g.add(neck);
  const head = M(new THREE.CapsuleGeometry(0.42, 0.7, 6, 12), sm, { outline: 0.035 }); head.position.set(2.1, 3.95, 0); head.rotation.z = -1.2; g.add(head);
  for (const sz of [-0.25, 0.25]) { const hc = new THREE.CatmullRomCurve3([V(0, 0, 0), V(-0.3, 0.5, sz * 0.5), V(-0.8, 0.7, sz), V(-1.1, 0.4, sz * 1.3)]); const h = M(new THREE.TubeGeometry(hc, 16, 0.14, 8), sm, { outline: 0.03 }); h.position.set(2.0, 4.3, sz); g.add(h); }
  for (const x0 of [-0.6, 0.6]) { const rb = M(new THREE.TorusGeometry(0.84, 0.08, 8, 32), rm, { outline: 0.015 }); rb.rotation.y = Math.PI / 2; rb.position.set(x0, 2.2, 0); g.add(rb); }
  const nb = M(new THREE.TorusGeometry(0.45, 0.08, 8, 24), rm, { outline: 0.015 }); nb.position.set(1.6, 3.1, 0); nb.rotation.set(Math.PI / 2, 0.5, 0); g.add(nb);
  const tail = M(new THREE.ConeGeometry(0.2, 0.6, 8), sm, { outline: 0.02 }); tail.position.set(-1.85, 2.6, 0); tail.rotation.z = 0.8; g.add(tail);
  g.userData.headTop = V(2.1, 4.5, 0); g.scale.setScalar(s); return g;
}
export function fence(len = 6, n = 7) {
  const g = new THREE.Group(); const wm = toon(0xe8e4dc);
  for (let i = 0; i < n; i++) { const p = M(rbox(0.16, 1.2, 0.1, 0.03), wm, { outline: 0.015 }); p.position.set(-len / 2 + i * len / (n - 1), 0.6, 0); g.add(p); }
  for (const y of [0.4, 0.9]) { const r = M(rbox(len + 0.2, 0.1, 0.08, 0.02), wm, { outline: 0.012 }); r.position.set(0, y, -0.06); g.add(r); }
  return g;
}
export function securityCam() {
  const g = new THREE.Group(); const pole = M(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 8), toon(0x3a3a40), { outline: 0.012 }); pole.position.y = 1.3; g.add(pole);
  const cam = M(rbox(0.6, 0.3, 0.3, 0.06), toon(0xe8eef2), { outline: 0.015 }); cam.position.set(0.25, 2.65, 0); cam.rotation.z = -0.3; g.add(cam);
  const led = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), glow(0xff2a2a)); led.position.set(0.5, 2.6, 0.16); g.add(led);
  return g;
}
export function coinJar(label = 'TIPS') {
  const g = new THREE.Group(); const jar = M(new THREE.CylinderGeometry(0.35, 0.35, 0.7, 20), toon(0xbfe3f2, { transparent: true, opacity: 0.6 }), { outline: 0.015 }); jar.position.y = 0.35; g.add(jar);
  const coins = M(new THREE.CylinderGeometry(0.32, 0.32, 0.35, 20), toon(0xf4bf2a)); coins.position.y = 0.2; g.add(coins);
  const lid = M(new THREE.CylinderGeometry(0.37, 0.37, 0.08, 20), toon(0x8a96a0), { outline: 0.01 }); lid.position.y = 0.74; g.add(lid);
  return g;
}
export function oldBook(title = 'A CHRISTMAS CAROL') {
  return storybook(title, '1843', { bg: '#7a2a24', w: 1.1, h: 1.45 });
}
export function teacup() {
  const g = new THREE.Group(); const c = M(new THREE.CylinderGeometry(0.22, 0.16, 0.26, 18), toon(0xf7f5f0), { outline: 0.012 }); c.position.y = 0.13; g.add(c);
  const tea = M(new THREE.CircleGeometry(0.2, 18), toon(0x9a5a2a)); tea.rotation.x = -Math.PI / 2; tea.position.y = 0.24; g.add(tea);
  const h = M(new THREE.TorusGeometry(0.08, 0.025, 6, 12), toon(0xf7f5f0), { outline: 0.008 }); h.position.set(0.24, 0.14, 0); g.add(h);
  const sau = M(new THREE.CylinderGeometry(0.32, 0.28, 0.03, 20), toon(0xf7f5f0), { outline: 0.01 }); g.add(sau); return g;
}
export function minceP() {
  const g = new THREE.Group(); const p = M(new THREE.CylinderGeometry(0.28, 0.22, 0.16, 16), toon(0xd8a050), { outline: 0.012 }); p.position.y = 0.08; g.add(p);
  const st = M(new THREE.CylinderGeometry(0.1, 0.1, 0.02, 5), toon(0xf0c070)); st.position.y = 0.17; g.add(st); return g;
}
export function drum() {
  const g = new THREE.Group(); const b = M(new THREE.CylinderGeometry(0.6, 0.6, 0.7, 24), toon(0xd6262e), { outline: 0.02 }); b.position.y = 0.35; g.add(b);
  for (const y of [0.02, 0.68]) { const r = M(new THREE.TorusGeometry(0.6, 0.05, 8, 24), toon(0xf4bf2a)); r.rotation.x = Math.PI / 2; r.position.y = y; g.add(r); }
  const top = M(new THREE.CircleGeometry(0.58, 24), toon(0xf7f0e0)); top.rotation.x = -Math.PI / 2; top.position.y = 0.705; g.add(top); return g;
}
export function guitar(s = 1) {
  const g = new THREE.Group(); const wm = toon(0xc8843a);
  const b1 = M(new THREE.CylinderGeometry(0.36, 0.36, 0.14, 24), wm, { outline: 0.015 }); b1.rotation.x = Math.PI / 2; g.add(b1);
  const b2 = M(new THREE.CylinderGeometry(0.27, 0.27, 0.14, 24), wm, { outline: 0.015 }); b2.rotation.x = Math.PI / 2; b2.position.y = 0.42; g.add(b2);
  const hole = M(new THREE.CircleGeometry(0.1, 16), toon(0x2a1a10)); hole.position.set(0, 0.18, 0.072); g.add(hole);
  const neck = M(rbox(0.1, 0.9, 0.06, 0.02), toon(0x5a3a1c), { outline: 0.01 }); neck.position.y = 1.05; g.add(neck);
  g.scale.setScalar(s); return g;
}
export function sticks() {
  const g = new THREE.Group(); const m = toon(0x7a5a3a); for (let i = 0; i < 7; i++) { const s = M(new THREE.CylinderGeometry(0.03, 0.04, 1.6, 6), m, { outline: 0.008 }); s.rotation.z = (i - 3) * 0.06; s.position.x = (i - 3) * 0.05; s.position.y = 0.8; g.add(s); }
  const tie = M(new THREE.TorusGeometry(0.18, 0.04, 6, 16), toon(0xd6262e)); tie.rotation.x = Math.PI / 2; tie.position.y = 0.6; g.add(tie); return g;
}
export function desk(w = 3.2) {
  const g = new THREE.Group(); const wm = toon(0x8a5a2b);
  const top = M(rbox(w, 0.14, 1.3, 0.04), wm, { outline: 0.02 }); top.position.y = 1.3; g.add(top);
  const front = M(rbox(w, 1.2, 0.1, 0.03), toon(0x6e4422), { outline: 0.02 }); front.position.set(0, 0.65, 0.55); g.add(front);
  return g;
}
export function rockWithTinsel() {
  const g = new THREE.Group(); const r = M(new THREE.DodecahedronGeometry(1.0, 1), toon(0x8d8579), { outline: 0.03 }); r.scale.set(1.2, 0.9, 1); r.position.y = 0.85; g.add(r);
  const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pts.push(V(Math.cos(u * 12) * 1.15 * (1 - u * 0.4), 0.3 + u * 1.2, Math.sin(u * 12) * 1.0 * (1 - u * 0.4))); }
  g.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.05, 6), toon(0xf4bf2a, { emissive: 0x403000 })));
  return g;
}
export function snowman(s = 1) {
  const g = new THREE.Group(); const sm = toon(0xf4f8ff);
  [[0.7, 0.7], [0.5, 1.75], [0.36, 2.5]].forEach(([r, y]) => { const b = M(new THREE.SphereGeometry(r, 20, 14), sm, { outline: 0.03 }); b.position.y = y; g.add(b); });
  const nose = M(new THREE.ConeGeometry(0.07, 0.35, 8), toon(0xf08a2a), { outline: 0.01 }); nose.rotation.x = Math.PI / 2; nose.position.set(0, 2.5, 0.48); g.add(nose);
  for (const s2 of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), glow(0x1a1420)); e.position.set(s2 * 0.13, 2.62, 0.32); g.add(e); }
  const sc = M(new THREE.TorusGeometry(0.4, 0.09, 8, 20), toon(0xd6262e), { outline: 0.012 }); sc.rotation.x = Math.PI / 2; sc.position.y = 2.18; g.add(sc);
  g.scale.setScalar(s); return g;
}
export function present(w = 0.8, c = 0xd6262e, rib = 0xf4bf2a) {
  const g = new THREE.Group(); const b = M(rbox(w, w * 0.8, w, 0.04), toon(c), { outline: 0.02 }); b.position.y = w * 0.4; g.add(b);
  for (const r of [0, Math.PI / 2]) { const rb = M(rbox(w * 0.16, w * 0.82, w * 1.02, 0.01), toon(rib)); rb.rotation.y = r; rb.position.y = w * 0.4; g.add(rb); }
  for (const s of [-1, 1]) { const l = M(new THREE.TorusGeometry(w * 0.14, w * 0.05, 6, 12), toon(rib), { outline: 0.01 }); l.position.set(s * w * 0.12, w * 0.86, 0); l.rotation.y = Math.PI / 2; l.rotation.z = s * 0.6; g.add(l); }
  return g;
}

// ---- props added for the full Monday episodes
export function bonfire(withTree = true) {   // cartoon bonfire (no character near it); flames animated via userData.update
  const g = new THREE.Group(); const wm = toon(0x6b4226);
  for (let i = 0; i < 7; i++) { const arm = new THREE.Group(); arm.rotation.y = i / 7 * Math.PI * 2; const l = M(new THREE.CylinderGeometry(0.1, 0.13, 1.5, 10), wm, { outline: 0.015 }); l.position.set(0.42, 0.62, 0); l.rotation.z = 0.55; arm.add(l); g.add(arm); }
  const stones = toon(0x7a7a80); for (let i = 0; i < 10; i++) { const s = M(new THREE.DodecahedronGeometry(0.2, 0), stones, { outline: 0.012 }); const a = i / 10 * Math.PI * 2; s.position.set(Math.cos(a) * 1.0, 0.12, Math.sin(a) * 1.0); g.add(s); }
  if (withTree) { const tr = xmasTree(1.6, { pot: false }); tr.position.set(0.15, 0.35, -0.1); tr.rotation.z = 0.35; g.add(tr); }
  const flames = []; for (let i = 0; i < 9; i++) { const f = M(new THREE.ConeGeometry(0.42 - (i % 3) * 0.08, 1.9 - (i % 3) * 0.3, 10), glow([0xff5a10, 0xffa020, 0xffe060][i % 3]), { outline: i % 3 === 0 ? 0.02 : 0, cast: false, olc: 0x7a1a00 }); const a = i / 9 * Math.PI * 2; f.position.set(Math.cos(a) * 0.35 * (i % 2), 0.8, Math.sin(a) * 0.35 * (i % 2)); g.add(f); flames.push(f); }
  g.userData.update = t => flames.forEach((f, i) => { const k = 0.75 + 0.35 * Math.abs(Math.sin(t * 8 + i * 1.9)); f.scale.set(1, k, 1); f.position.y = 0.45 + 0.65 * k; });
  return g;
}
export function sarcophagus() {   // plain closed stone tomb shape (nothing inside shown)
  const g = new THREE.Group(); const sm = toon(0xcfc3a8), dk = toon(0xa8987a);
  const b = M(rbox(2.2, 0.9, 1.0, 0.06), sm, { outline: 0.03 }); b.position.y = 0.45; g.add(b);
  const lid = M(new THREE.CylinderGeometry(0.55, 0.55, 2.3, 4, 1), dk, { outline: 0.03 }); lid.rotation.set(0, 0, Math.PI / 2); lid.rotation.x = Math.PI / 4; lid.scale.set(1, 1, 0.6); lid.position.y = 1.05; g.add(lid);
  for (let i = 0; i < 3; i++) { const p = M(rbox(0.5, 0.5, 0.04, 0.02), dk); p.position.set(-0.7 + i * 0.7, 0.45, 0.51); g.add(p); }
  return g;
}
export function sleigh(withSanta = true) {
  const g = new THREE.Group(); const red = toon(0xc8202c), gold = toon(0xf4bf2a);
  const body = M(rbox(2.0, 0.8, 1.1, 0.25), red, { outline: 0.03 }); body.position.y = 0.75; g.add(body);
  const back = M(rbox(0.25, 1.0, 1.1, 0.1), red, { outline: 0.03 }); back.position.set(-0.9, 1.2, 0); g.add(back);
  for (const sz of [-0.5, 0.5]) { const pts = [V(-1.1, 0.15, sz), V(0.9, 0.15, sz), V(1.3, 0.35, sz), V(1.35, 0.7, sz), V(1.15, 0.85, sz)]; g.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, 0.05, 8), gold, { outline: 0.012 })); for (const x of [-0.7, 0.5]) { const s = M(new THREE.CylinderGeometry(0.04, 0.04, 0.5, 6), gold); s.position.set(x, 0.38, sz); g.add(s); } }
  const sack = M(new THREE.SphereGeometry(0.5, 14, 10), toon(0x8a5a2b), { outline: 0.02 }); sack.position.set(-0.4, 1.35, 0); sack.scale.y = 0.9; g.add(sack);
  if (withSanta) { const s = makeBall('santa', { R: 0.55, parent: g }); s.root.position.set(0.35, 1.1, 0); g.userData.santa = s; }
  return g;
}
export function shovel() {
  const g = new THREE.Group(); const h = M(new THREE.CylinderGeometry(0.05, 0.05, 1.8, 8), toon(0x8a5a2b), { outline: 0.012 }); h.position.y = 0.9; g.add(h);
  const grip = M(new THREE.TorusGeometry(0.14, 0.04, 6, 12), toon(0x26262c), { outline: 0.01 }); grip.position.y = 1.9; g.add(grip);
  const blade = M(rbox(0.7, 0.6, 0.06, 0.05), toon(0x5a8ac8), { outline: 0.015 }); blade.position.y = -0.2; g.add(blade);
  return g;
}

// ---- finisher additions (Dec 20): readable hero props
export function shipBig(label = '1087') {   // chunky cartoon sailing ship on its own wave; big sail with the year painted on
  const g = new THREE.Group(); const boat = new THREE.Group(); g.add(boat);
  const wood = toon(0x8a5524), woodD = toon(0x5e3714), gold = toon(0xf4bf2a);
  const hull = M(rbox(2.5, 0.62, 0.9, 0.22), wood, { outline: 0.03 }); hull.position.y = 0.42; boat.add(hull);
  const bow = M(new THREE.ConeGeometry(0.45, 0.8, 4), wood, { outline: 0.03 }); bow.rotation.set(0, Math.PI / 4, -Math.PI / 2); bow.scale.set(1, 1, 0.9); bow.position.set(1.55, 0.5, 0); boat.add(bow);
  const stern = M(rbox(0.6, 0.5, 0.92, 0.1), woodD, { outline: 0.025 }); stern.position.set(-1.05, 0.92, 0); boat.add(stern);
  const stripe = M(rbox(2.56, 0.09, 0.94, 0.04), gold); stripe.position.y = 0.56; boat.add(stripe);
  for (let i = 0; i < 4; i++) { const w = M(new THREE.CylinderGeometry(0.07, 0.07, 0.04, 14), toon(0x2a1c10)); w.rotation.x = Math.PI / 2; w.position.set(-0.6 + i * 0.45, 0.4, 0.46); boat.add(w); }
  const mast = M(new THREE.CylinderGeometry(0.05, 0.06, 2.6, 10), woodD, { outline: 0.015 }); mast.position.set(0.15, 1.95, 0); boat.add(mast);
  const yard = M(new THREE.CylinderGeometry(0.035, 0.035, 1.9, 8), woodD, { outline: 0.012 }); yard.rotation.z = Math.PI / 2; yard.position.set(0.15, 2.85, 0.05); boat.add(yard);
  const sail = board(1.8, 1.5, (x, W, H) => { x.fillStyle = '#f6ecd0'; x.fillRect(0, 0, W, H); x.fillStyle = '#e3d2a8'; for (let i = 1; i < 4; i++) x.fillRect(i * W / 4 - 3, 0, 6, H); x.strokeStyle = '#8a6a30'; x.lineWidth = 12; x.strokeRect(6, 6, W - 12, H - 12); x.fillStyle = '#c8202c'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `${W * 0.36}px Anton`; x.fillText(label, W / 2, H * 0.55); }, { pw: 512, outline: 0.03 });
  sail.position.set(0.15, 2.05, 0.1); boat.add(sail);
  const pen = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.7, 3), toon(0xc8202c, { side: THREE.DoubleSide })); pen.rotation.z = -Math.PI / 2; pen.scale.z = 0.15; pen.position.set(0.5, 3.2, 0); boat.add(pen);
  const jib = new THREE.Mesh(new THREE.ConeGeometry(0.5, 1.4, 3), toon(0xf6ecd0)); jib.scale.z = 0.08; jib.position.set(1.05, 1.5, 0.02); jib.rotation.z = -0.35; ol(jib, 0.02); boat.add(jib);
  // wave strip with foam caps
  const wave = new THREE.Group(); g.add(wave); const wm = toon(0x2f7fd0), fm = toon(0xf4f8ff);
  const wb = M(rbox(4.0, 0.42, 1.3, 0.18), wm, { outline: 0.03 }); wb.position.y = 0.12; wave.add(wb);
  const caps = []; for (let i = 0; i < 9; i++) { const c = M(new THREE.SphereGeometry(0.2, 12, 8), fm, { outline: 0.02 }); c.scale.y = 0.6; c.position.set(-1.8 + i * 0.45, 0.36, 0.55); wave.add(c); caps.push(c); }
  g.userData.update = t => { boat.position.y = 0.18 + 0.08 * Math.sin(t * 5); boat.rotation.z = 0.06 * Math.sin(t * 4); boat.rotation.x = 0.03 * Math.sin(t * 3); caps.forEach((c, i) => { c.position.y = 0.36 + 0.06 * Math.sin(t * 7 + i); }); };
  return g;
}
function ol(m, w) { const o = new THREE.Mesh(m.geometry, new THREE.MeshBasicMaterial({ color: 0x17131a, side: THREE.BackSide })); o.scale.setScalar(1 + w * 3); m.add(o); return m; }
export function tombStone() {   // grey Lycian-style stone sarcophagus, closed: block texture, gabled lid, corner horns, moss, crack
  const g = new THREE.Group();
  const stoneT = canvasTex(512, 256, (x, w, h) => { x.fillStyle = '#9a958f'; x.fillRect(0, 0, w, h); const r = rng(9); for (let i = 0; i < 900; i++) { x.fillStyle = r() < 0.5 ? 'rgba(60,55,50,0.18)' : 'rgba(255,255,255,0.14)'; x.fillRect(r() * w, r() * h, 2 + r() * 5, 2 + r() * 5); }
    x.strokeStyle = 'rgba(40,36,34,0.55)'; x.lineWidth = 5; for (let row = 0; row < 3; row++) { x.beginPath(); x.moveTo(0, row * h / 3); x.lineTo(w, row * h / 3); x.stroke(); for (let k = 0; k < 4; k++) { const xx = (k + (row % 2) * 0.5) * w / 3.5; x.beginPath(); x.moveTo(xx, row * h / 3); x.lineTo(xx, (row + 1) * h / 3); x.stroke(); } }
    x.strokeStyle = 'rgba(30,26,24,0.8)'; x.lineWidth = 4; x.beginPath(); x.moveTo(w * 0.7, 0); x.lineTo(w * 0.66, h * 0.3); x.lineTo(w * 0.72, h * 0.5); x.lineTo(w * 0.68, h * 0.75); x.stroke();
    x.fillStyle = 'rgba(80,130,60,0.7)'; for (let i = 0; i < 26; i++) { x.beginPath(); x.arc(r() * w, h - r() * h * 0.25, 6 + r() * 12, 0, 7); x.fill(); } });
  const sm = toon(0xffffff, { map: stoneT }), dk = toon(0x7c7772), lt = toon(0xb3aea7);
  const plinth = M(rbox(2.7, 0.22, 1.35, 0.05), dk, { outline: 0.03 }); plinth.position.y = 0.11; g.add(plinth);
  const b = M(rbox(2.4, 1.1, 1.1, 0.06), sm, { outline: 0.035 }); b.position.y = 0.77; g.add(b);
  const panel = M(rbox(1.5, 0.62, 0.05, 0.03), lt, { outline: 0.015 }); panel.position.set(0, 0.8, 0.56); g.add(panel);
  const ring = M(new THREE.TorusGeometry(0.2, 0.05, 8, 24), dk); ring.position.set(0, 0.8, 0.6); g.add(ring);
  const lidB = M(rbox(2.55, 0.16, 1.25, 0.04), lt, { outline: 0.03 }); lidB.position.y = 1.4; g.add(lidB);
  const lid = M(new THREE.CylinderGeometry(0.72, 0.72, 2.5, 3, 1), sm, { outline: 0.035 }); lid.rotation.set(0, 0, Math.PI / 2); lid.rotation.x = Math.PI / 2; lid.scale.set(1, 1, 0.55); lid.position.y = 1.62; g.add(lid);
  for (const sx of [-1.1, 1.1]) for (const sz of [-0.5, 0.5]) { const hn = M(rbox(0.22, 0.3, 0.22, 0.05), lt, { outline: 0.02 }); hn.position.set(sx, 1.6, sz); g.add(hn); }
  // little dig flag: red pennant with the year (reads in 3D, not just the chip)
  const pole = M(new THREE.CylinderGeometry(0.03, 0.03, 1.3, 8), toon(0x5a3a1c), { outline: 0.012 }); pole.position.set(0.3, 2.45, 0.05); g.add(pole);
  const flag = board(0.7, 0.42, (x, W, H) => { x.fillStyle = '#d6262e'; x.fillRect(0, 0, W, H); x.fillStyle = '#fff'; x.font = `${H * 0.62}px Anton`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('2024', W / 2, H / 2 + 2); }, { pw: 256, outline: 0.015 });
  flag.position.set(0.67, 2.9, 0.05); g.add(flag); g.userData.flag = flag;
  return g;
}
export function pithHelmet() {   // explorer / archaeologist helmet (attach to ch.body, scale by R)
  const g = new THREE.Group(); const k = toon(0xd9c48c), kd = toon(0x9c7c44);
  const dome = M(new THREE.SphereGeometry(0.62, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), k, { outline: 0.03 }); g.add(dome);
  const brim = M(new THREE.CylinderGeometry(0.98, 1.02, 0.05, 32), k, { outline: 0.025 }); g.add(brim);
  const band = M(new THREE.CylinderGeometry(0.63, 0.63, 0.12, 28), kd); band.position.y = 0.06; g.add(band);
  const nub = M(new THREE.SphereGeometry(0.08, 10, 8), kd, { outline: 0.01 }); nub.position.y = 0.62; g.add(nub);
  return g;
}

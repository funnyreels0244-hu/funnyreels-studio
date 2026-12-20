// sets.js — reusable sets for Funnyreels 3D: courtroom, garage (+ re-dresses), street (+ variants), church.
// Each builder returns a THREE.Group at the origin (floor y=0, back wall at z≈-7) with userData.light =
// { hemi, hemiC, groundC, sun, sunC, night } so the scene driver can light it. Ball units: a cast ball is R=1.
import { THREE, M, toon, rbox, canvasTex, rng, V, glow, board, hex, starPath } from './cb_core.js';

// ---------- textures
export function floorTex(kind, rep = 4) {
  const t = canvasTex(1024, 1024, (x, w, h) => {
    const r = rng(kind.length * 31 + 7);
    if (kind === 'concrete') {
      x.fillStyle = '#9a9a96'; x.fillRect(0, 0, w, h);
      for (let i = 0; i < 2200; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '60,60,58' : '200,200,195'},${0.05 + r() * 0.06})`; x.fillRect(r() * w, r() * h, 3 + r() * 8, 3 + r() * 8); }
      x.strokeStyle = 'rgba(60,60,60,0.5)'; x.lineWidth = 4; for (let i = 0; i <= 2; i++) { x.beginPath(); x.moveTo(i * w / 2, 0); x.lineTo(i * w / 2, h); x.stroke(); x.beginPath(); x.moveTo(0, i * h / 2); x.lineTo(w, i * h / 2); x.stroke(); }
    } else if (kind === 'cobble' || kind === 'cobble_night') {
      x.fillStyle = kind === 'cobble' ? '#6f6253' : '#3b3a4a'; x.fillRect(0, 0, w, h);
      const s = 64; for (let yy = 0; yy < h / s * 2; yy++) for (let xx = -1; xx < w / s + 1; xx++) {
        const cx = xx * s + (yy % 2) * s / 2 + (r() - 0.5) * 6, cy = yy * s / 2 + (r() - 0.5) * 6;
        const v = (kind === 'cobble' ? 140 : 88) + r() * 40 | 0; x.fillStyle = kind === 'cobble' ? `rgb(${v},${v - 12},${v - 28})` : `rgb(${v - 6},${v - 4},${v + 14})`; x.strokeStyle = kind === 'cobble' ? '#3c342b' : '#22222e'; x.lineWidth = 4;
        x.beginPath(); x.ellipse(cx, cy, s * 0.44, s * 0.2, 0, 0, 7); x.fill(); x.stroke();
      }
    } else if (kind === 'planks') {
      for (let i = 0; i < 8; i++) { const v = r(); x.fillStyle = `rgb(${150 + v * 30 | 0},${95 + v * 20 | 0},${55 + v * 12 | 0})`; x.fillRect(0, i * h / 8, w, h / 8); x.fillStyle = 'rgba(60,30,10,0.6)'; x.fillRect(0, i * h / 8, w, 5); const off = r() * w; x.fillRect(off, i * h / 8, 5, h / 8); }
    } else if (kind === 'snow') {
      x.fillStyle = '#eef3fb'; x.fillRect(0, 0, w, h);
      for (let i = 0; i < 500; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '190,205,230' : '255,255,255'},${0.25 + r() * 0.35})`; x.beginPath(); x.ellipse(r() * w, r() * h, 20 + r() * 60, 8 + r() * 20, r() * 3, 0, 7); x.fill(); }
    } else if (kind === 'tiles') {
      x.fillStyle = '#e9e4da'; x.fillRect(0, 0, w, h); const s = 128; for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { x.fillStyle = (i + j) % 2 ? '#d84a3a' : '#f3efe6'; x.fillRect(i * s, j * s, s, s); }
    } else if (kind === 'stone') {
      x.fillStyle = '#8d8579'; x.fillRect(0, 0, w, h); const s = 128; for (let j = 0; j < 8; j++) for (let i = -1; i < 9; i++) { const v = 120 + r() * 30 | 0; x.fillStyle = `rgb(${v},${v - 6},${v - 16})`; x.fillRect(i * s + (j % 2) * 64 + 4, j * s + 4, s - 8, s - 8); }
    }
  });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t;
}
function floor(g, kind, rep = 4, size = 50) { const f = M(new THREE.PlaneGeometry(size, size), toon(0xffffff, { map: floorTex(kind, rep) }), { cast: false }); f.rotation.x = -Math.PI / 2; g.add(f); return f; }
function wallPlane(g, w, h, tex, pos, rotY = 0, lit = true) { const p = M(new THREE.PlaneGeometry(w, h), lit ? toon(0xffffff, { map: tex }) : new THREE.MeshBasicMaterial({ map: tex }), { cast: false }); p.position.copy(pos); p.rotation.y = rotY; g.add(p); return p; }
function skyTex(top, mid, bot, stars = 0) {
  return canvasTex(512, 1024, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(0.6, mid); gr.addColorStop(1, bot); x.fillStyle = gr; x.fillRect(0, 0, w, h); const r = rng(9); x.fillStyle = '#fff'; for (let i = 0; i < stars; i++) { x.globalAlpha = 0.4 + r() * 0.6; x.beginPath(); x.arc(r() * w, r() * h * 0.6, 1 + r() * 2.2, 0, 7); x.fill(); } x.globalAlpha = 1; });
}

// ---------- string lights (emissive bulbs on a sagging wire)
export function stringLights(a, b, n = 14, sag = 0.5, cols = [0xff4a4a, 0xffd23f, 0x4ade80, 0x5ab0ff, 0xff8ad8]) {
  const g = new THREE.Group(); const pts = [];
  for (let i = 0; i <= 40; i++) { const k = i / 40; const p = a.clone().lerp(b, k); p.y -= sag * 4 * k * (1 - k); pts.push(p); }
  g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 0.02, 5), glow(0x1a1a1a)));
  const bulb = new THREE.SphereGeometry(0.09, 10, 8);
  for (let i = 0; i < n; i++) { const k = (i + 0.5) / n; const p = a.clone().lerp(b, k); p.y -= sag * 4 * k * (1 - k) + 0.08; const m = new THREE.Mesh(bulb, glow(cols[i % cols.length])); m.position.copy(p); g.add(m); }
  return g;
}
export function garland(len, { y = 0, sag = 0.25, n = 7 } = {}) {
  const g = new THREE.Group(); const gm = toon(0x2f7d3a), rm = toon(0xd6262e), gold = toon(0xf4bf2a);
  for (let i = 0; i < n; i++) {
    const x0 = -len / 2 + i * len / n, x1 = x0 + len / n;
    const pts = []; for (let k = 0; k <= 10; k++) { const u = k / 10; pts.push(V(x0 + (x1 - x0) * u, y - sag * 4 * u * (1 - u), 0)); }
    g.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 12, 0.09, 8), gm, { outline: 0.02, cast: false }));
    const bow = M(new THREE.SphereGeometry(0.13, 12, 8), i % 2 ? rm : gold, { outline: 0.015 }); bow.position.set(x0, y, 0.05); g.add(bow);
  }
  return g;
}
export function wreath(r = 0.8) {
  const g = new THREE.Group(); g.add(M(new THREE.TorusGeometry(r, r * 0.28, 12, 32), toon(0x2f7d3a), { outline: 0.03 }));
  const rr = rng(3); for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; const b = M(new THREE.SphereGeometry(r * 0.1, 10, 8), toon(i % 3 ? 0xd6262e : 0xf4bf2a), { outline: 0.012 }); b.position.set(Math.cos(a) * r, Math.sin(a) * r, r * 0.22); g.add(b); }
  const bow = M(rbox(r * 0.6, r * 0.32, 0.1, 0.05), toon(0xd6262e), { outline: 0.02 }); bow.position.set(0, -r, r * 0.25); g.add(bow);
  return g;
}

// ---------- courtroom
function courtWall(wood = ['#7b4a28', '#87542f'], plaster = '#efe3c8') {
  return canvasTex(2048, 1024, (x, w, h) => {
    x.fillStyle = plaster; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 12; i++) { x.fillStyle = wood[i % 2]; x.fillRect(i * w / 12, h * 0.42, w / 12, h * 0.58); x.strokeStyle = '#4a2a14'; x.lineWidth = 8; x.strokeRect(i * w / 12 + 22, h * 0.48, w / 12 - 44, h * 0.44); }
    x.fillStyle = '#5a3218'; x.fillRect(0, h * 0.4, w, 30);
    for (let i = 0; i < 7; i++) { x.fillStyle = 'rgba(0,0,0,0.06)'; x.fillRect(80 + i * 300, 60, 34, h * 0.33); }
  });
}
function emblemTex() {
  return canvasTex(512, 512, (x) => {
    x.fillStyle = '#d9a93a'; x.beginPath(); x.arc(256, 256, 240, 0, 7); x.fill(); x.lineWidth = 16; x.strokeStyle = '#6b4a10'; x.stroke();
    x.beginPath(); x.arc(256, 256, 200, 0, 7); x.lineWidth = 6; x.stroke();
    x.strokeStyle = '#4a3208'; x.fillStyle = '#4a3208'; x.lineWidth = 14; x.lineCap = 'round';
    x.beginPath(); x.moveTo(256, 120); x.lineTo(256, 380); x.stroke(); x.beginPath(); x.moveTo(140, 170); x.lineTo(372, 170); x.stroke();
    for (const cx of [150, 362]) { x.beginPath(); x.moveTo(cx, 170); x.lineTo(cx - 50, 280); x.moveTo(cx, 170); x.lineTo(cx + 50, 280); x.lineWidth = 6; x.stroke(); x.beginPath(); x.ellipse(cx, 285, 62, 22, 0, 0, Math.PI); x.fill(); }
    x.beginPath(); x.moveTo(196, 395); x.lineTo(316, 395); x.lineWidth = 18; x.stroke();
    x.font = '40px Anton'; x.textAlign = 'center'; x.fillText('COUNTRY COURT', 256, 460);
  });
}
export function makeGavel(candy = false) {
  const g = new THREE.Group();
  if (candy) {
    const tx = canvasTex(256, 64, (x, w, h) => { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.fillStyle = '#d6262e'; for (let i = -2; i < 12; i++) { x.beginPath(); x.moveTo(i * 28, 0); x.lineTo(i * 28 + 14, 0); x.lineTo(i * 28 + 34, h); x.lineTo(i * 28 + 20, h); x.closePath(); x.fill(); } });
    tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(1, 3);
    const m = toon(0xffffff, { map: tx });
    const pts = [V(0, 0, 0), V(0, 0.9, 0), V(0.05, 1.15, 0), V(0.25, 1.3, 0), V(0.45, 1.2, 0), V(0.5, 1.0, 0)];
    g.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 30, 0.09, 12), m, { outline: 0.02 }));
    return g;
  }
  const wood = toon(0x7a4422), band = toon(0xd9b04a);
  const handle = M(new THREE.CylinderGeometry(0.05, 0.06, 1.1, 14), wood, { outline: 0.018 }); handle.position.y = 0.55; g.add(handle);
  const head = M(new THREE.CylinderGeometry(0.17, 0.17, 0.62, 22), wood, { outline: 0.02 }); head.rotation.z = Math.PI / 2; head.position.y = 1.1; g.add(head);
  for (const s of [-1, 1]) { const b = M(new THREE.CylinderGeometry(0.18, 0.18, 0.05, 22), band); b.rotation.z = Math.PI / 2; b.position.set(s * 0.2, 1.1, 0); g.add(b); }
  return g;
}
// opts: xmas (garland, wreath, lights), plaster, wood, candyGavel, jury (jury box at left)
export function court(o = {}) {
  const g = new THREE.Group(); g.userData.light = { hemi: 1.55, hemiC: 0xfff0dc, groundC: 0x5e4a5c, sun: 2.4, sunC: 0xffdcb4 };
  floor(g, 'planks', 5);
  const wt = courtWall(o.wood, o.plaster);
  wallPlane(g, 22, 11, wt, V(0, 5.5, -7));
  const room = new THREE.Mesh(new THREE.BoxGeometry(34, 18, 30), toon(0xe9dcc0, { side: THREE.BackSide })); room.position.set(0, 8.9, 0); g.add(room);
  for (const sx of [-11, 11]) wallPlane(g, 22, 11, wt, V(sx, 5.5, 3), -Math.sign(sx) * Math.PI / 2);
  const em = new THREE.Mesh(new THREE.CircleGeometry(1.25, 48), toon(0xffffff, { map: emblemTex() })); em.position.set(0, 7.9, -6.95); g.add(em);
  const woodD = toon(0x6e3d1f), woodL = toon(0x9a6136);
  const bench = M(rbox(4.6, 3.8, 1.3, 0.08), woodD, { outline: 0.035 }); bench.position.set(0, 1.9, -3.7); g.add(bench);
  const top = M(rbox(4.9, 0.16, 1.6, 0.05), woodL, { outline: 0.03 }); top.position.set(0, 3.83, -3.65); g.add(top);
  const inlay = M(rbox(3.4, 2.5, 0.05, 0.04), woodL); inlay.position.set(0, 1.9, -3.03); g.add(inlay);
  const block = M(new THREE.CylinderGeometry(0.3, 0.34, 0.14, 24), woodL, { outline: 0.02 }); block.position.set(-1.55, 3.98, -3.3); g.add(block);
  const gavel = makeGavel(!!o.candyGavel); const gp = new THREE.Group(); gp.position.set(-1.55, 4.05, -3.6); gp.add(gavel); gavel.rotation.set(Math.PI / 2 - 0.3, 0, 0); g.add(gp); g.userData.gavel = gp;
  const rail = M(rbox(9, 0.14, 0.18, 0.05), woodL, { outline: 0.025 }); rail.position.set(0, 1.25, -1.9); g.add(rail);
  for (let i = -4; i <= 4; i++) { if (Math.abs(i) < 1) continue; const b = M(new THREE.CylinderGeometry(0.06, 0.07, 1.2, 10), woodD, { outline: 0.015 }); b.position.set(i * 1.05, 0.6, -1.9); g.add(b); }
  if (o.xmas !== false) {
    const ga = garland(4.8, { y: 0, sag: 0.3, n: 6 }); ga.position.set(0, 3.7, -2.95); g.add(ga);
    const wr = wreath(0.55); wr.position.set(0, 5.6, -6.9); g.add(wr); em.position.y = 8.2;
    g.add(stringLights(V(-10, 9.5, -6.8), V(10, 9.5, -6.8), 26, 0.9));
    g.add(stringLights(V(-10, 7.2, -6.8), V(10, 7.2, -6.8), 26, 0.6));
  }
  if (o.jury) {   // jury box on the left wall, facing the room
    const jb = M(rbox(3.6, 1.5, 2.2, 0.06), woodD, { outline: 0.03 }); jb.position.set(-3.4, 0.75, -2.6); g.add(jb);
    const jt = M(rbox(3.8, 0.12, 2.4, 0.04), woodL, { outline: 0.02 }); jt.position.set(-3.4, 1.55, -2.6); g.add(jt);
  }
  g.userData.judgeAt = V(0, 2.75, -4.35);
  return g;
}

// ---------- garage (+ re-dresses)
function garageWall(kind) {
  return canvasTex(2048, 1024, (x, w, h) => {
    const r = rng(kind.length * 17 + 3);
    if (kind === 'garage') {
      x.fillStyle = '#b9c7cf'; x.fillRect(0, 0, w, h); x.fillStyle = '#6f8796'; x.fillRect(0, h * 0.72, w, h * 0.28); x.fillStyle = '#e2a532'; x.fillRect(0, h * 0.7, w, 18);
      x.fillStyle = '#d8dde0'; x.fillRect(80, 120, 820, h * 0.72 - 120); x.strokeStyle = '#8f9aa1'; x.lineWidth = 6; for (let y = 150; y < h * 0.72; y += 46) { x.beginPath(); x.moveTo(80, y); x.lineTo(900, y); x.stroke(); }
      x.strokeStyle = '#4b5258'; x.lineWidth = 12; x.strokeRect(80, 120, 820, h * 0.72 - 120);
      x.fillStyle = '#c69a62'; x.fillRect(1180, 200, 700, 420); x.strokeStyle = '#6b4a24'; x.lineWidth = 10; x.strokeRect(1180, 200, 700, 420);
      x.fillStyle = 'rgba(80,50,20,0.5)'; for (let i = 0; i < 18; i++) for (let j = 0; j < 11; j++) { x.beginPath(); x.arc(1210 + i * 37, 230 + j * 37, 4, 0, 7); x.fill(); }
    } else if (kind === 'command') {
      x.fillStyle = '#2f4a52'; x.fillRect(0, 0, w, h); x.fillStyle = '#243a40'; x.fillRect(0, h * 0.7, w, h * 0.3); x.fillStyle = '#c9a24a'; x.fillRect(0, h * 0.68, w, 12);
      for (let i = 0; i < 6; i++) { x.fillStyle = '#1d2e33'; x.fillRect(60 + i * 340, 700, 260, 240); x.fillStyle = '#7de08a'; for (let j = 0; j < 8; j++) { x.globalAlpha = 0.5 + r() * 0.5; x.fillRect(80 + i * 340 + (j % 4) * 58, 730 + Math.floor(j / 4) * 70, 30, 30); } x.globalAlpha = 1; }
    } else if (kind === 'kitchen') {
      x.fillStyle = '#f1e9d8'; x.fillRect(0, 0, w, h); for (let i = 0; i < 32; i++) for (let j = 0; j < 7; j++) { x.strokeStyle = 'rgba(120,110,90,0.35)'; x.lineWidth = 4; x.strokeRect(i * 64, h * 0.45 + j * 64, 64, 64); }
      x.fillStyle = '#7fb3c8'; x.fillRect(0, h * 0.42, w, 20);
      x.fillStyle = '#9fd0f0'; x.fillRect(1300, 120, 420, 300); x.strokeStyle = '#5a4630'; x.lineWidth = 16; x.strokeRect(1300, 120, 420, 300); x.beginPath(); x.moveTo(1510, 120); x.lineTo(1510, 420); x.stroke();
    } else if (kind === 'hq') {
      x.fillStyle = '#5a4a3c'; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? '#4d3f33' : '#5f4f40'; x.fillRect(i * 128, 0, 128, h); }
    } else if (kind === 'interview') {
      x.fillStyle = '#d9e4ea'; x.fillRect(0, 0, w, h); x.fillStyle = '#8fa8b6'; x.fillRect(0, h * 0.72, w, h * 0.28);
    }
  });
}
export function garage(o = {}) {
  const kind = o.kind || 'garage';
  const g = new THREE.Group(); g.userData.light = { hemi: kind === 'command' ? 1.2 : 1.55, hemiC: kind === 'command' ? 0xcfe6ff : 0xfff0dc, groundC: 0x4a4a5c, sun: kind === 'command' ? 1.6 : 2.4, sunC: kind === 'command' ? 0xd8f0ff : 0xffe0b8 };
  floor(g, kind === 'kitchen' ? 'tiles' : (kind === 'hq' ? 'planks' : 'concrete'), kind === 'kitchen' ? 6 : 4);
  wallPlane(g, 20, 10, garageWall(kind), V(0, 5, -7.5));
  const sideC = { garage: 0x9fb0ba, command: 0x273f46, kitchen: 0xe6dcc6, hq: 0x4d3f33, interview: 0xc5d3db }[kind];
  for (const sx of [-8, 8]) { const s = M(new THREE.PlaneGeometry(20, 10), toon(sideC), { cast: false }); s.position.set(sx, 5, 0); s.rotation.y = -Math.sign(sx) * Math.PI / 2; g.add(s); }
  const ceil = M(new THREE.PlaneGeometry(20, 20), toon(sideC), { cast: false }); ceil.rotation.x = Math.PI / 2; ceil.position.y = 10; g.add(ceil);
  if (kind === 'garage' || kind === 'interview') {
    const shelf = M(rbox(2.6, 0.12, 0.7, 0.03), toon(0x8b5a2b), { outline: 0.02 }); shelf.position.set(4.6, 2.2, -6.9); g.add(shelf);
    for (let i = 0; i < 5; i++) { const can = M(new THREE.CylinderGeometry(0.16, 0.16, 0.42, 16), toon([0xd2402f, 0x2f7fd2, 0xe6b52c, 0x3ba55d, 0xd2402f][i]), { outline: 0.015 }); can.position.set(3.6 + i * 0.48, 2.48, -6.85); g.add(can); }
    const toolbox = M(rbox(1.3, 0.8, 0.7, 0.06), toon(0xc8322a), { outline: 0.025 }); toolbox.position.set(4.3, 0.4, -6.4); g.add(toolbox);
    const tyreM = toon(0x26262b); for (let i = 0; i < 3; i++) { const ty = M(new THREE.TorusGeometry(0.55, 0.2, 14, 32), tyreM, { outline: 0.025 }); ty.rotation.x = Math.PI / 2; ty.position.set(-4.6, 0.2 + i * 0.4, -6.2); g.add(ty); }
  }
  const lamp = M(new THREE.CylinderGeometry(0.5, 0.8, 0.4, 24, 1, true), toon(0x2d6e4e, { side: THREE.DoubleSide }), { outline: 0.02 }); lamp.position.set(0.6, 7.2, -2); g.add(lamp);
  if (o.xmas !== false) g.add(stringLights(V(-7.8, 7.6, -7.3), V(7.8, 7.6, -7.3), 22, 0.7));
  return g;
}

// ---------- street (+ variants)
// variant: 'day' (cobble, warm facades), 'night' (London night, lit windows), 'tokyo' (lanterns, night),
// 'snow' (snowy town square, dusk), 'vienna' (night with parade lights)
function facadeTex(v) {
  const night = v !== 'day';
  return canvasTex(2048, 1024, (x, w, h) => {
    const r = rng(v.length * 13 + 5);
    x.fillStyle = night ? '#1c2340' : '#d8c7a6'; x.fillRect(0, 0, w, h);
    const pal = { day: ['#c9a77d', '#b88d6a', '#d6bd8f', '#a88468', '#c59e74'], night: ['#6b4a52', '#4f5a78', '#7a5a46', '#5a4a6a', '#6a6a5a'], tokyo: ['#4a3a4a', '#3a4458', '#5a3a3a', '#3e4a4a', '#4a4058'], snow: ['#b4746a', '#7a8fb0', '#c2a070', '#8a6a8a', '#a0786a'], vienna: ['#8a6a5a', '#6a6a8a', '#9a8060', '#7a5a6a', '#8a7a5a'] }[v];
    for (let b = 0; b < 5; b++) {
      const bx = b * 420 - 30, col = pal[b], top = 40 + (b % 2) * 70;
      x.fillStyle = col; x.fillRect(bx, top, 400, h); x.strokeStyle = night ? '#141428' : '#5b4330'; x.lineWidth = 8; x.strokeRect(bx, top, 400, h);
      if (v === 'snow' || v === 'vienna') { x.fillStyle = '#f4f8ff'; x.beginPath(); x.moveTo(bx - 10, top + 6); x.lineTo(bx + 410, top + 6); x.lineTo(bx + 380, top + 34); x.lineTo(bx + 20, top + 30); x.closePath(); x.fill(); }
      for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
        const lit = night && r() < 0.75; x.fillStyle = lit ? (r() < 0.5 ? '#ffd77a' : '#ffbf5a') : (night ? '#2a3050' : '#3e4a55');
        const wx = bx + 50 + i * 120, wy = top + 120 + j * 230; x.fillRect(wx, wy, 70, 130); x.strokeStyle = night ? '#3a2a24' : '#f1e6cf'; x.lineWidth = 10; x.strokeRect(wx, wy, 70, 130);
        if (lit) { x.fillStyle = 'rgba(255,220,120,0.18)'; x.fillRect(wx - 20, wy - 20, 110, 170); }
      }
      if (v === 'tokyo') { x.fillStyle = '#e8e0d0'; x.fillRect(bx + 330, top + 80, 50, 300); x.fillStyle = '#c8202c'; x.font = '44px Anton'; x.textAlign = 'center'; for (let k = 0; k < 4; k++) x.fillRect(bx + 340, top + 100 + k * 70, 30, 40); }
    }
    if (v === 'day') { x.fillStyle = '#3d6b3f'; for (let i = 0; i < 5; i++) { x.fillRect(i * 420 + 60, h - 260, 280, 40); } }
  });
}
export function street(o = {}) {
  const v = o.variant || 'day', night = v !== 'day';
  const g = new THREE.Group();
  g.userData.light = night ? { hemi: v === 'snow' ? 1.35 : 1.15, hemiC: v === 'snow' ? 0xdfe6ff : 0xb8c4ff, groundC: 0x3a3450, sun: v === 'snow' ? 1.5 : 1.25, sunC: v === 'snow' ? 0xffd8b0 : 0xc8d4ff, night: true } : { hemi: 1.7, hemiC: 0xfff0dc, groundC: 0x6a5a4c, sun: 2.5, sunC: 0xffe2b0 };
  floor(g, v === 'snow' || v === 'vienna' ? 'snow' : (night ? 'cobble_night' : 'cobble'), v === 'snow' ? 3 : 9);
  wallPlane(g, 26, 12, facadeTex(v), V(0, 6, -7.5), 0, !night);
  for (const sx of [-12.5, 12.5]) { const s = wallPlane(g, 18, 12, facadeTex(v), V(sx, 6, 0), -Math.sign(sx) * Math.PI / 2, !night); }
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(80, 40), new THREE.MeshBasicMaterial({ map: night ? skyTex(v === 'snow' ? '#2a2f5e' : '#0d1030', v === 'snow' ? '#5a5a96' : '#1e2650', v === 'snow' ? '#e0a080' : '#3a3a6a', 140) : skyTex('#7fb8ea', '#b8dcf5', '#f3e8d0') }));
  sky.position.set(0, 18, -9); g.add(sky);
  const iron = toon(0x2a2a2a);
  for (const lx of [-4.2, 4.2]) {
    const post = M(new THREE.CylinderGeometry(0.07, 0.1, 4.4, 12), iron, { outline: 0.02 }); post.position.set(lx, 2.2, -4.5); g.add(post);
    const lampH = M(rbox(0.5, 0.6, 0.5, 0.05), night ? glow(0xffe29a) : toon(0xf5e3a0), { outline: 0.02 }); lampH.position.set(lx, 4.6, -4.5); g.add(lampH);
  }
  if (night || o.lights) { for (let k = 0; k < 3; k++) g.add(stringLights(V(-11, 8.4 - k * 1.3, -7.2 + k * 0.2), V(11, 8.4 - k * 1.3, -7.2 + k * 0.2), 28, 0.8)); }
  if (v === 'tokyo') {   // paper lanterns
    for (let i = 0; i < 7; i++) { const l = M(new THREE.SphereGeometry(0.32, 16, 12), glow(i % 2 ? 0xff5a4a : 0xffb45a), { outline: 0.02 }); l.scale.y = 1.3; l.position.set(-6 + i * 2, 5.6 + Math.sin(i) * 0.2, -6.4); g.add(l); }
  }
  if (v === 'snow' || v === 'vienna') {
    const r = rng(41); for (let i = 0; i < 9; i++) { const s = M(new THREE.SphereGeometry(0.6 + r() * 0.5, 16, 10), toon(0xf4f8ff), { outline: 0.03 }); s.scale.y = 0.45; s.position.set(-9 + r() * 18, 0.05, -6.5 + r() * 2); g.add(s); }
  }
  return g;
}

// ---------- church / altar (stone)
export function church(o = {}) {
  const g = new THREE.Group(); g.userData.light = { hemi: 1.35, hemiC: 0xfff0d8, groundC: 0x4a4038, sun: 2.0, sunC: 0xffe0b0 };
  floor(g, 'stone', 5);
  const wt = canvasTex(2048, 1024, (x, w, h) => {
    x.fillStyle = '#9b9384'; x.fillRect(0, 0, w, h); const r = rng(5);
    for (let j = 0; j < 16; j++) for (let i = -1; i < 24; i++) { const v = 130 + r() * 30 | 0; x.fillStyle = `rgb(${v},${v - 6},${v - 18})`; x.fillRect(i * 96 + (j % 2) * 48 + 3, j * 64 + 3, 90, 58); }
    for (const cx of [520, 1024, 1528]) { x.fillStyle = '#2a2a3a'; x.beginPath(); x.moveTo(cx - 110, 700); x.lineTo(cx - 110, 300); x.arc(cx, 300, 110, Math.PI, 0); x.lineTo(cx + 110, 700); x.closePath(); x.fill();
      const cols = ['#d6262e', '#2f6fd2', '#f4bf2a', '#3ba55d']; for (let k = 0; k < 12; k++) { x.fillStyle = cols[k % 4]; x.globalAlpha = 0.9; x.fillRect(cx - 95 + (k % 3) * 64, 220 + Math.floor(k / 3) * 120, 58, 112); } x.globalAlpha = 1; }
  });
  wallPlane(g, 22, 11, wt, V(0, 5.5, -7));
  for (const sx of [-11, 11]) wallPlane(g, 22, 11, wt, V(sx, 5.5, 3), -Math.sign(sx) * Math.PI / 2);
  const room = new THREE.Mesh(new THREE.BoxGeometry(34, 18, 30), toon(0x8a8274, { side: THREE.BackSide })); room.position.set(0, 8.9, 0); g.add(room);
  const altar = M(rbox(4.2, 1.6, 1.6, 0.06), toon(0xcfc6b4), { outline: 0.03 }); altar.position.set(0, 0.8, -3.2); g.add(altar);
  const cloth = M(rbox(4.4, 0.06, 1.8, 0.02), toon(0xf3efe4), { outline: 0.015 }); cloth.position.set(0, 1.63, -3.2); g.add(cloth);
  for (const s of [-1, 1]) { const c = M(new THREE.CylinderGeometry(0.08, 0.08, 0.7, 12), toon(0xf3efe4), { outline: 0.015 }); c.position.set(s * 1.8, 2.0, -3.4); g.add(c); const fl = new THREE.Mesh(new THREE.SphereGeometry(0.07, 8, 6), glow(0xffd77a)); fl.scale.y = 1.6; fl.position.set(s * 1.8, 2.43, -3.4); g.add(fl); }
  g.userData.altarTop = V(0, 1.66, -3.2);
  return g;
}

// ---------- open snowy field / night sky (for sleigh shots, intro cards)
export function snowField(o = {}) {
  const g = new THREE.Group(); g.userData.light = { hemi: 1.45, hemiC: 0xe0e8ff, groundC: 0x6a7090, sun: 1.7, sunC: 0xffd6b0, night: true };
  floor(g, 'snow', 3, 120);
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(140, 60), new THREE.MeshBasicMaterial({ map: skyTex('#141a48', '#3a3f86', '#c98aa0', 220) })); sky.position.set(0, 20, -30); g.add(sky);
  const r = rng(12); const tm = toon(0x2f6b45), sn = toon(0xf4f8ff);
  for (let i = 0; i < 16; i++) { const tr = new THREE.Group(); const h = 1.8 + r() * 2.5; for (let k = 0; k < 3; k++) { const c = M(new THREE.ConeGeometry(h * (0.5 - k * 0.12), h * 0.5, 10), tm, { outline: 0.03 }); c.position.y = h * (0.35 + k * 0.25); tr.add(c); const cap = M(new THREE.ConeGeometry(h * (0.3 - k * 0.08), h * 0.18, 10), sn); cap.position.y = h * (0.52 + k * 0.25); tr.add(cap); } tr.position.set((r() - 0.5) * 34, 0, -10 - r() * 14); g.add(tr); }
  const moon = new THREE.Mesh(new THREE.CircleGeometry(2.2, 40), glow(0xfff6d8)); moon.position.set(8, 17, -29); g.add(moon);
  return g;
}

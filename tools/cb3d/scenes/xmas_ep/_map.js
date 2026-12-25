// _map.js: OUR stage. A toy world map cut like a wooden puzzle; every ball stands on its own country (Dec 25).
// mapSet(c, key, {lon, lat, s, box}) builds the map with that point at the origin, s = units per degree. P(lon, lat) gives the spot of any place on it.
import * as K from '../lib/cb_core.js';
const { THREE, M, toon, V, rng, clamp, glow } = K;
const DATA = await (await fetch(new URL('./_mapdata.json', import.meta.url))).json();
const PAL = [0xff8f66, 0xffd15c, 0x6fd08c, 0xa98bff, 0xff9ccb], SIDE = 0x3a2a4a;
const merc = la => 180 / Math.PI * Math.log(Math.tan(Math.PI / 4 + la * Math.PI / 360));
export const TOP = 0.24;
export function mapSet(c, key, { lon, lat, s = 0.3, box = 30, over = {}, light = {}, depth = TOP } = {}) {
  const g = new THREE.Group(); g.userData.light = { hemi: 1.75, hemiC: 0xffffff, groundC: 0x9fc4e8, sun: 2.5, sunC: 0xfff0d0, ...light };
  const m0 = merc(lat), P = (lo, la, y = TOP) => [(lo - lon) * s, y, -(merc(la) - m0) * s], px = q => [(q[0] - lon) * s, (merc(q[1]) - m0) * s]; g.userData.P = P;
  const sea = M(new THREE.PlaneGeometry(260, 260), toon(0x2f9be8), { cast: false }); sea.rotation.x = -Math.PI / 2; g.add(sea);
  const shore = toon(0x86d6ff), mats = PAL.map(h => toon(h)), side = toon(SIDE);
  for (const o of DATA.p) { const r = o.r.map(px); let a = 1e9, b = -1e9, d = 1e9, e = -1e9; for (const [x, y] of r) { a = Math.min(a, x); b = Math.max(b, x); d = Math.min(d, y); e = Math.max(e, y); } if (a > box || b < -box || d > box * 1.3 || e < -box * 0.8) continue;
    const sh = new THREE.Shape(r.map(q => new THREE.Vector2(q[0], q[1]))); for (const h of o.h) sh.holes.push(new THREE.Path(h.map(px).map(q => new THREE.Vector2(q[0], q[1]))));
    const bs = Math.min(0.05, (b - a) * 0.05, (e - d) * 0.05); const geo = new THREE.ExtrudeGeometry(sh, { depth: depth - 0.05, bevelEnabled: true, bevelThickness: 0.05, bevelSize: bs, bevelOffset: -bs * 1.25, bevelSegments: 1, curveSegments: 1 });
    const n = DATA.c[o.n] % PAL.length, mt = over[o.n] !== undefined ? toon(over[o.n]) : mats[n]; const m = new THREE.Mesh(geo, [mt, side]); m.castShadow = false; m.receiveShadow = true; m.rotation.x = -Math.PI / 2; m.userData.n = o.n; g.add(m);
    if ((b - a) * (e - d) > 0.5) { const k = new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape(r.map(q => new THREE.Vector2(q[0], q[1]))), { depth: 0.004, bevelEnabled: true, bevelThickness: 0.004, bevelSize: 0.16, bevelOffset: 0, bevelSegments: 1, curveSegments: 1 }), shore); k.rotation.x = -Math.PI / 2; k.position.y = 0.012; k.receiveShadow = false; g.add(k); } }
  const R = rng(11), wv = []; for (let i = 0; i < 46; i++) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.22 + R() * 0.12, 0.028, 6, 14, Math.PI * 0.8), glow(0xc9efff)); w.rotation.x = -Math.PI / 2; w.position.set(-13 + R() * 26, 0.006, -16 + R() * 26); g.add(w); wv.push(w); } g.userData.wv = wv;
  c.SETS[key] = g; g.userData.key = key; K.scene.add(g); return g;
}
// country names painted on the ground
export function label(g, txt, at, size = 0.42, rot = 0, col = '#ffffff') { const t = K.canvasTex(1024, 160, (x, w, h) => { x.clearRect(0, 0, w, h); x.font = '128px Anton'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round'; x.lineWidth = 26; x.strokeStyle = '#2a1c3a'; x.strokeText(txt, w / 2, h / 2 + 4); x.fillStyle = col; x.fillText(txt, w / 2, h / 2 + 4); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size * 6.4, size), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.rotation.z = rot; m.position.set(at[0], TOP + 0.02, at[2]); m.renderOrder = 2; g.add(m); (g.userData.lab = g.userData.lab || []).push(m); return m; }
export function waves(g, t) { g.userData.wv.forEach((w, i) => { const k = 0.5 + 0.5 * Math.sin(t * 1.6 + i * 1.7); w.scale.setScalar(0.55 + 0.5 * k); }); }
// a country name fades out while the big words pass over it (call after the camera is set)
export function fadeLabels(g, capsY = 1375) { for (const m of g.userData.lab || []) { const p = m.getWorldPosition(new THREE.Vector3()), [x, y] = K.scr(p); const near = Math.max(Math.abs(y - capsY) - 120, (Math.abs(x - 540) - 640) * 0.8); m.material.opacity = clamp(near / 70); } }

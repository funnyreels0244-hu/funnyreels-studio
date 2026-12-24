// opening test: Egypt wants its queen back. 0 EG Germany locked my QUEEN in a box | 1 DE that? cheap PLASTER | 2 EG she's a QUEEN
import * as K from '../lib/cb_core.js'; import * as O from './_op.js'; const { clamp, bump, THREE } = K;
export default { look: 2,
  build(c) { const st = O.mount(c, O.room({ wall: '#4a5a96', base: '#1f2748', floor: '#8d7a68', tiles: true, light: { hemi: 1.6, sun: 2.4 } })); const cs = O.glassCase(); c.add(st, cs, 0.05, 0, -1.7); const q = O.bust(); c.add(st, q, 0.05, 1.16, -1.7); q.scale.setScalar(1.18); const tag = O.sign(['CHEAP PLASTER'], 1.9, 0.52, { fg: '#1a1420' }); c.add(st, tag, 0.05, 3.85, -1.3);
    const cone = new THREE.Mesh(new THREE.ConeGeometry(1.8, 7, 40, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff0b8, transparent: true, opacity: 0.07, depthWrite: false, side: THREE.DoubleSide })); c.add(st, cone, 0.05, 4.4, -1.7); for (const x of [-3.7, 3.8]) c.add(st, O.sign(['', ''], 1.8, 2.3, { bg: '#c9a066', bd: '#8a5a1c' }), x, 4.4, -5.3);
    const eg = c.ball('eg'), de = c.ball('de'); return { eg, de, q, cone, tag }; },
  shots(L, E, T, c) { const S = c.S; return [
    { t0: 0, t1: S(1) - 0.05, set: 'st', A: { pivot: [0, 1.7, 0], az: 0, el: 3, d: 15.4, sy: 1230 }, B: { d: 14.2 }, punch: [{ t: c.W(0, /QUEEN/) - 0.03, z: 1.06 }] },
    { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'st', A: { pivot: [0.85, 1.5, -0.3], az: 5, el: 3, d: 11.8, sy: 1340 }, B: { d: 10.8 }, snap: true, punch: [{ t: c.W(1, /PLASTER/) - 0.03, z: 1.05 }] },
    { t0: S(2) - 0.05, t1: T + 1, set: 'st', A: { pivot: [-0.45, 2.0, -0.8], az: -5, el: 2, d: 11.6, sy: 1210 }, B: { d: 10.4 }, snap: true, punch: [{ t: c.W(2, /QUEEN/) - 0.03, z: 1.1 }] } ]; },
  pose(t, s, c) { O.show(c); const S = c.S, i = Math.max(0, c.lineAt(t)); s.cone.material.opacity = i === 2 ? 0.14 : 0.06; s.q.rotation.y = i === 2 ? 0.25 * Math.sin((t - S(2)) * 3) : 0; s.tag.rotation.z = i === 2 ? -0.55 * clamp((t - c.W(2, /QUEEN/)) / 0.12) : 0;
    s.tag.position.y = 3.85 - (i === 2 ? 0.45 * clamp((t - c.W(2, /QUEEN/)) / 0.12) : 0); K.poseBall(s.eg, { x: -1.5, z: 0.35, hop: 0.35 * bump(t, c.W(i === 2 ? 2 : 0, /QUEEN/) - 0.05, 0.35), mood: 'angry', talk: c.talk('eg', t), t, look: { x: i === 0 ? 0.3 : 0.9, y: i === 0 ? 0.25 : 0 }, lean: 0.12 });
    K.poseBall(s.de, { x: 1.58, z: 0.35, mood: i === 0 ? 'nervous' : i === 1 ? 'smug' : 'nervous', talk: c.talk('de', t), t, look: { x: i === 1 ? -0.5 : 0.85, y: i === 0 ? 0.6 : 0.1 }, blink: c.blink(t, [S(1) + 0.5]) }); },
  bubble(i) { return i === 0 ? { cx: 430, yb: 700 } : i === 1 ? { cx: 620, yb: 560 } : { cx: 400, yb: 560 }; },
  overlay(t) { O.hook(t, 'EGYPT WANTS', 'ITS QUEEN BACK'); } };

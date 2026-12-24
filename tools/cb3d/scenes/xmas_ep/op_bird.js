// opening test: Turkey is sick of the bird. 0 US time to eat TURKEY | 1 TR excuse ME?! | 2 US ...the other one
import * as K from '../lib/cb_core.js'; import * as O from './_op.js'; const { clamp, bump, THREE } = K;
export default { look: 2,
  build(c) { const st = O.mount(c, O.room({ wall: '#e9c98a', stripe: '#f1d9a4', base: '#a8542f', floor: '#c98a5a', tiles: true })); const tb = K.M(new THREE.CylinderGeometry(1.35, 1.35, 0.14, 44), K.toon(0xc8202c), { outline: 0.035 }); c.add(st, tb, 0.08, 0.36, 1.55); c.add(st, K.M(new THREE.CylinderGeometry(0.25, 0.42, 0.34, 20), K.toon(0x8b5a2b), { outline: 0.025 }), 0.08, 0.17, 1.55); const bird = c.P.turkey(); c.add(st, bird, 0.08, 0.44, 1.55);
    const win = new THREE.Group(); O.tx(win, K.M(K.rbox(2.6, 2.4, 0.12, 0.04), K.toon(0xffffff), { outline: 0.03 }), 0, 0, 0); O.tx(win, new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.0), K.glow(0x9fd8f5)), 0, 0, 0.08); c.add(st, win, -2.6, 5.0, -5.4); c.add(st, O.sign(['DINNER'], 2.2, 0.8), 2.5, 5.3, -5.3);
    const us = c.ball('us'), tr = c.ball('tr'); const fk = O.utensil('fork'), kn = O.utensil('knife'); st.add(fk); st.add(kn); return { us, tr, bird, fk, kn }; },
  shots(L, E, T, c) { const S = c.S; return [
    { t0: 0, t1: S(1) - 0.08, set: 'st', A: { pivot: [0.05, 1.45, 0.3], az: 0, el: 5, d: 14.4, sy: 1240 }, B: { d: 13.2 }, punch: [{ t: c.W(0, /TURKEY/) - 0.03, z: 1.07 }] },
    { t0: S(1) - 0.08, t1: S(2) - 0.05, set: 'st', A: { pivot: [1.45, 1.2, -0.2], az: 0, el: 1, d: 8.2, sy: 1220 }, B: { d: 7.2 }, snap: true, punch: [{ t: c.W(1, /ME/) - 0.03, z: 1.1 }] },
    { t0: S(2) - 0.05, t1: T + 1, set: 'st', A: { pivot: [-0.4, 1.45, 0.3], az: 3, el: 4, d: 12.6, sy: 1240 }, B: { d: 11.8 }, snap: true } ]; },
  pose(t, s, c) { O.show(c); const S = c.S, i = Math.max(0, c.lineAt(t)); const st = 0.35 * bump(t, c.W(0, /TURKEY/) - 0.08, 0.4);
    K.poseBall(s.us, { x: -1.45, z: 0, mood: i === 0 ? 'happy' : i === 1 ? 'shock' : 'nervous', talk: c.talk('us', t), t, look: { x: i === 2 ? 0.95 : 0.6, y: i === 0 ? -0.3 : 0 }, lean: i === 0 ? 0.14 : -0.05 });
    K.poseBall(s.tr, { x: 1.5, z: -0.2, mood: i === 0 ? 'neutral' : 'angry', talk: c.talk('tr', t), t, look: { x: i === 1 ? -0.2 : -0.85, y: i === 0 ? -0.2 : 0 }, hop: 0.3 * bump(t, S(1) - 0.06, 0.35), lean: i === 2 ? -0.15 : 0, blink: c.blink(t, [0.95]) });
    s.fk.position.set(-0.5 + st, 0.95 + 0.2 * (i === 0), 0.95); s.fk.rotation.set(0, 0, i === 2 ? 0.35 : -0.55 - st); s.kn.position.set(-2.35, 0.95, 0.75); s.kn.rotation.set(0, 0, 0.25 + 0.1 * Math.sin(t * 8)); s.bird.position.y = 0.44 + 0.12 * bump(t, S(1) - 0.08, 0.35); },
  bubble(i) { return i === 0 ? { cx: 420, yb: 760 } : i === 1 ? { cx: 560, yb: 600 } : { cx: 470, yb: 760 }; },
  overlay(t) { O.hook(t, 'TURKEY IS SICK', 'OF THE BIRD'); } };

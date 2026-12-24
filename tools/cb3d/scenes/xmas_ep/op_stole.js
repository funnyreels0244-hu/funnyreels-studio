// opening test: the coffee smuggler, version 2 (straight accusation). 0 YE he STOLE my coffee | 1 NL what coffee? | 2 YE the one on your HEAD
import * as K from '../lib/cb_core.js'; import * as O from './_op.js'; const { clamp, easeOut, bump } = K;
export default { look: 2,
  build(c) { const st = O.mount(c, O.port()); const ye = c.ball('ye'), nl = c.ball('nl'); const tree = O.coffeeTree(1.05); nl.body.add(tree); tree.position.set(0.02, 0.62, -0.05); const ch = K.M(new K.THREE.SphereGeometry(0.13, 14, 12), K.toon(0xd42a2a), { outline: 0.018 }); st.add(ch);
    const e = O.sack('EMPTY'); e.scale.set(1, 0.6, 1); c.add(st, e, -2.7, 0, -1.4); c.add(st, O.sack(), 3.1, 0, -2.2); return { ye, nl, tree, ch }; },
  shots(L, E, T, c) { const S = c.S; return [
    { t0: 0, t1: S(1) - 0.05, set: 'st', A: { pivot: [0.15, 1.6, 0], az: 0, el: 2, d: 14.6, sy: 1230 }, B: { d: 13.4 }, punch: [{ t: c.W(0, /STOLE/) - 0.03, z: 1.07 }] },
    { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'st', A: { pivot: [1.3, 1.95, 0], az: 3, el: 2, d: 11.2, sy: 1210 }, B: { d: 10.6 }, snap: true },
    { t0: S(2) - 0.05, t1: T + 1, set: 'st', A: { pivot: [0.15, 1.6, 0], az: -2, el: 2, d: 13.8, sy: 1230 }, B: { d: 12.8 }, snap: true, punch: [{ t: c.W(2, /HEAD/) - 0.03, z: 1.08 }] } ]; },
  pose(t, s, c) { O.show(c); const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)); K.poseBall(s.ye, { x: -1.3, z: 0.2 + 0.3 * bump(t, 0, 0.45), hop: 0.35 * bump(t, c.W(0, /STOLE/) - 0.05, 0.35), mood: 'angry', talk: c.talk('ye', t), t, look: { x: 0.95, y: i === 2 ? 0.75 : 0.1 }, lean: 0.17 });
    const wob = 0.05 * Math.sin(t * 5); s.tree.rotation.z = wob + 0.12 * bump(t, E(2) - 0.2, 0.5); K.poseBall(s.nl, { x: 1.4, z: 0, mood: i === 0 ? 'smug' : i === 1 ? 'neutral' : 'nervous', talk: c.talk('nl', t), t, look: { x: i === 1 ? 0 : 0.85, y: i === 2 ? 0.9 : 0.35 }, blink: c.blink(t, [S(1) + 0.75, S(2) - 0.1]) });
    const f = E(2) - 0.12, k = (t - f) / 0.38; s.ch.visible = k > 0; if (s.ch.visible) { const q = clamp(k); s.ch.position.set(1.75 + 0.15 * q, Math.max(0.13, 2.9 - 2.8 * q * q + (k > 1 ? 0.35 * Math.abs(Math.sin((k - 1) * 5)) * Math.exp(-(k - 1) * 2.2) : 0)), 1.15); } },
  bubble(i) { return i === 0 ? { cx: 420, yb: 800 } : i === 1 ? { cx: 560, yb: 610, tail: false } : { cx: 400, yb: 830 }; },
  overlay(t) { O.hook(t, "WHO STOLE", "YEMEN'S COFFEE?"); } };

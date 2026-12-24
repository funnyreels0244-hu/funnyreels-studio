// opening test: the coffee smuggler, version 1. 0 YE what's under your COAT | 1 NL ...I ate a lot | 2 YE your belly has LEAVES (tree bursts out)
import * as K from '../lib/cb_core.js'; import * as O from './_op.js'; const { clamp, easeOut, bump } = K;
export default { look: 2,
  build(c) { const st = O.mount(c, O.port()); const ye = c.ball('ye'), nl = c.ball('nl'); O.coat(nl); const tree = O.coffeeTree(1.15); nl.body.add(tree); const bits = [-0.95, -0.5, 0.55, 0.98].map((x, i) => { const l = K.M(new K.THREE.SphereGeometry(0.24, 14, 10), K.toon(i % 2 ? 0x2f8f46 : 0x3faa58), { outline: 0.018 }); l.scale.set(0.5, 1.1, 0.35); l.position.set(x, -0.4, 0.42 - Math.abs(x) * 0.2); l.rotation.z = -x * 0.6; nl.body.add(l); return l; });
    c.add(st, O.sack(), -2.35, 0, -1.6); c.add(st, O.sack(), -3.1, 0, -2.3); c.add(st, O.sack(), 3.0, 0, -2.2); return { ye, nl, tree, bits }; },
  shots(L, E, T, c) { const S = c.S; return [
    { t0: 0, t1: S(1) - 0.05, set: 'st', A: { pivot: [0.1, 1.15, 0], az: 0, el: 3, d: 14.2, sy: 1230 }, B: { d: 12.8 }, punch: [{ t: c.W(0, /COAT/) - 0.03, z: 1.07 }] },
    { t0: S(1) - 0.05, t1: S(2) - 0.18, set: 'st', A: { pivot: [1.35, 1.15, 0], az: 3, el: 2, d: 9.4, sy: 1230 }, B: { d: 8.9 }, snap: true },
    { t0: S(2) - 0.18, t1: T + 1, set: 'st', A: { pivot: [0.45, 1.75, 0], az: 0, el: 2, d: 15.6, sy: 1230 }, B: { d: 14.6 }, snap: true, punch: [{ t: c.W(2, /LEAVES/) - 0.03, z: 1.06 }] } ]; },
  shake(t) { const d = t - this.P; return d > 0 && d < 0.35 ? 0.22 * (1 - d / 0.35) : 0; },
  pose(t, s, c, sh) { O.show(c); const S = c.S, i = Math.max(0, c.lineAt(t)); this.P = S(2) - 0.16; const k = clamp((t - this.P) / 0.16), up = easeOut(k) * (1 + 0.18 * Math.exp(-6 * Math.max(0, t - this.P - 0.16)) * Math.sin(22 * Math.max(0, t - this.P - 0.16)));
    s.tree.visible = k > 0; s.tree.position.set(0, -0.6 + 1.25 * up, -0.35); s.tree.scale.setScalar(1.15 * Math.max(0.05, up)); s.bits.forEach((b, j) => { b.rotation.z += 0; b.position.y = -0.4 + 0.05 * Math.sin(t * 9 + j * 2); });
    const pt = c.talk('ye', t); K.poseBall(s.ye, { x: -1.3, z: 0.25 + 0.25 * bump(t, S(0), 0.4), mood: i === 2 ? 'shock' : 'angry', talk: pt, t, look: { x: 0.95, y: i === 0 ? -0.35 : i === 2 ? 0.6 : 0 }, lean: 0.16 });
    K.poseBall(s.nl, { x: 1.4, z: 0, mood: i === 2 ? 'nervous' : i === 1 ? 'smug' : 'nervous', talk: c.talk('nl', t), t, look: { x: i === 0 ? 0.9 : i === 1 ? -0.5 : 0, y: i === 0 ? 0.5 : 0 }, lean: -0.05, hop: 0.5 * bump(t, this.P, 0.4), blink: c.blink(t, [S(1) - 0.02]) }); },
  bubble(i) { return i === 0 ? { cx: 400, yb: 830 } : i === 1 ? { cx: 560, yb: 800 } : { cx: 360, yb: 880 }; },
  overlay(t) { O.hook(t, 'THE', 'COFFEE THIEF'); } };

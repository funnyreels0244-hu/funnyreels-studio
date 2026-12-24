// ny_firstfoot: finale, Scotland. 0 US nobody ELSE | 1 SCO first foot | 2 US your FOOT | 3 SCO luck + COAL | 4 US BAD kids | 5 SCO WARM
// 6 SCO never a VIKING | 7 DK Happy New Year (twist, callback) | 8 SCO DOOMED | 9 US I love this STREET (everybody) | 10 SCO ALL moving in (-> 0)
import * as K from '../lib/cb_core.js';
import * as Q from './_street.js';
import * as THREE from 'three';
const { clamp, smooth, easeOut, bump, lerp } = K;
const US = [0.55, 1.25], SC = [-3.4, 1.6], DOOR = [0, 1.62, -1.02];
const CREW = { es: [-1.95, 0.25], br: [-0.4, 0.0], jp: [1.3, 0.0], it: [2.85, 0.25] };
// planks nailed over USA's door: [y, tilt, length]
const PL = [[2.55, 0.16, 2.35], [1.75, -0.2, 2.5], [0.95, 0.12, 2.3]], KN = [0.02, 0.2, 0.38];
function plank([, , len]) { const g = new THREE.Group(); const m = K.M(new THREE.BoxGeometry(len, 0.34, 0.1), K.toon(0xc08a4c), { outline: 0.03 }); g.add(m);
  for (const sx of [-1, 1]) for (const y of [-0.07, 0.07]) { const n = new THREE.Mesh(new THREE.SphereGeometry(0.035, 8, 6), K.toon(0x4a4a52)); n.position.set(sx * (len / 2 - 0.16), y, 0.06); g.add(n); }
  const l = new THREE.Mesh(new THREE.BoxGeometry(len * 0.6, 0.025, 0.02), K.toon(0x9a6a34)); l.position.set(0.1, 0.03, 0.055); g.add(l); return g; }
export default {
  look: 2,
  build(c) {
    const S = c.S, E = c.EN; const st = c.set('st', 'street', { variant: 'snow' });
    c.add(st, Q.house({ name: 'USA', door: 0xb22234, wall: 0xdfe6f2, line: 0xb9c4d6 }), 0, 0, -1.4); c.add(st, Q.house({ name: 'SCOTLAND', door: 0x0065bd, panel: 0x00509a, wall: 0x9aa7b5, line: 0x7f8d9c }), -6.4, 0, -1.4); c.add(st, Q.house({ name: 'DENMARK', door: 0x2a2a30, panel: 0x1c1c22, wall: 0xc65a4a, line: 0xa64436 }), 6.4, 0, -1.4);
    const us = c.ball('us'), sco = c.ball('sco'), dk = c.ball('dk'); Q.vikingHelmet(dk); K.scarf(sco, 0x0a3d7a, 0x7fb3e6);
    const crew = {}; for (const k in CREW) { crew[k] = c.ball(k, { R: 0.8 }); } K.scarf(crew.br, 0xff5d8f, 0xffd23f); Q.partyHat(crew.es); Q.partyHat(crew.it); Q.partyHat(crew.jp);
    const hole = c.add(st, Q.doorHole(), DOOR[0], DOOR[1], DOOR[2]), hits = [{ t: S(7) - 0.05, from: [3.5, 2.2, 1.6], to: [0.9, 2.3, -1.05] }, { t: E(7) + 0.1, from: [0.5, 1.8, -0.9], to: [-1.9, 1.9, -1.05] }, { t: E(7) + 0.45, from: [-1.6, 3.4, 1.4], to: [-1.9, 0.15, 1.7], arc: 0.2 }];
    return { st, us, sco, dk, crew, hole, planks: PL.map(q => c.add(st, plank(q), 0, q[0], -0.95)), th: new Q.Throws(st, hits), stack: c.add(st, Q.plateStack(8), 0, 0, 0), puff: new Q.Puff(st, S(7) - 0.33, 0.1, 0.2, 26), coal: c.add(st, Q.coal(1.5), 0, 0, 0), sofa: c.add(st, Q.sofa(), 2.85, 0, 0.2, -0.15), bags: [c.add(st, Q.suitcase(), -4.75, 0, 1.75, 0.2), c.add(st, Q.suitcase(0xc8102e), -5.0, 0, 1.2, -0.1), c.add(st, Q.suitcase(0x009739), -2.1, 0, 2.0, 0.15)], bunch: c.add(st, Q.grapeBunch(), 0, 0, 0), board: c.add(st, Q.surfboard(), 0, 0, 0) };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W; this.T = T; this.BURST = S(7) - 0.33;
    const u = (az, d) => ({ pivot: [US[0], 1.25, US[1]], az, el: 1, d, sy: 1230 }), s = (az, d) => ({ pivot: [SC[0] + 0.1, 1.2, SC[1]], az, el: 1, d, sy: 1230 });
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'st', A: { ...u(-3, 11.4), pivot: [0.75, 1.3, 1.1] }, B: { d: 9.8 }, punch: [{ t: Wd(0, /ELSE/) - 0.03, z: 1.07 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'st', sc: true, A: s(8, 10.6), B: { d: 9.2 }, snap: true, punch: [{ t: Wd(1, /FOOT/) - 0.03, z: 1.07 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'st', A: u(2, 8.6), B: { d: 7.6 }, snap: true, punch: [{ t: Wd(2, /FOOT/) - 0.03, z: 1.09, kick: 0.05 }] },
      { t0: S(3) - 0.05, t1: S(4) - 0.3, set: 'st', sc: true, coal: 's', A: { ...s(-4, 10.8), pivot: [SC[0] + 0.55, 1.2, SC[1]] }, B: { d: 9.8 }, snap: true, punch: [{ t: Wd(3, /COAL/) - 0.03, z: 1.07 }] },
      { t0: S(4) - 0.3, t1: S(5) - 0.05, set: 'st', coal: 'u', A: u(0, 9.0), B: { d: 8.0 }, snap: true },
      { t0: S(5) - 0.05, t1: S(6) - 0.25, set: 'st', sc: true, A: s(5, 9.4), B: { d: 8.8 }, snap: true, punch: [{ t: Wd(5, /WARM/) - 0.03, z: 1.06 }] },
      { t0: S(6) - 0.25, t1: S(7) - 0.4, set: 'st', sc: true, dark: true, A: s(-3, 8.2), B: { d: 6.4 }, snap: true },
      { t0: S(7) - 0.4, t1: S(8) - 0.42, set: 'st', dk: true, A: { pivot: [0.3, 1.5, 0.6], az: -4, el: 2, d: 13.6, sy: 1200 }, B: { d: 11.4 }, snap: true, punch: [{ t: Wd(7, /NEIGHBOR/) - 0.03, z: 1.06 }] },
      { t0: S(8) - 0.42, t1: EN(8) + 0.12, set: 'st', sc: true, doom: true, A: { ...s(0, 9.2), pivot: [SC[0] + 0.5, 1.2, SC[1]] }, B: { d: 8.4 }, snap: true },
      { t0: EN(8) + 0.12, t1: S(10) - 0.12, set: 'st', all: true, noBubble: [8], A: { pivot: [0.45, 1.75, 0.6], az: 0, el: 3, d: 20.5, sy: 1040 }, B: { d: 17.6 }, snap: true },
      { t0: S(10) - 0.12, t1: T - 0.32, set: 'st', sc: true, bags: true, A: { ...s(4, 11.0), pivot: [SC[0] - 0.15, 1.2, SC[1]] }, B: { d: 10.0 }, snap: true, punch: [{ t: Wd(10, /ALL/) - 0.03, z: 1.06 }] },
      { t0: T - 0.32, t1: T + 1, set: 'st', last: true, A: { ...u(-3, 11.8), pivot: [0.75, 1.3, 1.1] }, B: { d: 11.4 }, snap: true },
    ];
  },
  shake(t) { const d = t - this.BURST; let b = d > 0 && d < 0.45 ? 0.32 * (1 - d / 0.45) : 0; if (t < 0.5) b = Math.max(b, ...[0.02, 0.2, 0.38].map(k => t >= k && t < k + 0.14 ? 0.16 * (1 - (t - k) / 0.14) : 0)); return Math.max(b, this._th ? this._th.shake(t, 0.05) : 0); },
  pose(t, s, c, sh) {
    this._th = s.th; const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)), bt = t - this.BURST; s.th.at(t, !!sh.dk || !!sh.doom); s.puff.at(t, !!sh.dk);
    const isU = !sh.sc; s.us.root.visible = isU; s.sco.root.visible = !!sh.sc || !!sh.all; s.dk.root.visible = !!sh.dk || !!sh.all; s.stack.visible = !!sh.dk; for (const k in s.crew) s.crew[k].root.visible = !!sh.all;
    s.hole.visible = bt > 0 && !sh.last;
    const T0 = this.T - 0.3, kn = Math.max(...KN.map(k => bump(t, k, 0.13)), ...KN.map(k => bump(t, T0 + k, 0.13))); // the door bulges on every knock
    s.planks.forEach((g, q) => { const [y, tilt] = PL[q], f = sh.last ? 0 : clamp(bt / 0.7); g.visible = f < 1; const d = q - 1;
      g.position.set((d || 0.3) * 4.5 * f, y + (2.2 + q * 0.6) * f - 5.5 * f * f, -0.95 + 0.16 * kn + 5 * f); g.rotation.set(5 * f, 0, tilt + 0.09 * kn * (q % 2 ? -1 : 1) + (4 + q) * f); }); s.sofa.visible = !sh.all; s.bags.forEach(b => { b.visible = !!sh.bags; }); s.bunch.visible = s.board.visible = !!sh.all;
    const fl = sh.dk && bt > 0 ? clamp(bt / 0.5) : 0, joy = sh.all ? Math.abs(Math.sin((t - E(8)) * 6)) : 0;
    if (isU) K.poseBall(s.us, { x: (sh.all ? 0.45 : US[0]) + 1.35 * (sh.dk ? easeOut(fl) : 0), z: US[1] + (sh.all ? 1.35 : 0), mood: sh.last || t < 0.6 ? 'shock' : i === 0 ? 'angry' : i === 2 ? 'shock' : i === 4 ? 'smug' : sh.dk ? 'shock' : sh.all ? (t < S(9) ? 'shock' : 'happy') : 'neutral', talk: c.talk('us', t), t, look: i === 0 ? { x: t < 0.9 ? -0.8 : 0, y: 0 } : i === 4 ? { x: t < S(4) + 0.2 ? -0.5 : 0, y: t < S(4) + 0.2 ? -0.6 : 0 } : sh.dk ? { x: -0.8, y: 0.2 } : { x: 0, y: 0 }, hop: t < 0.5 ? 0.3 * Math.abs(Math.sin(t * 17)) : (sh.dk ? 0.9 * bump(t, this.BURST, 0.5) : 0) + (sh.last ? 0.2 * bump(t, this.T - 0.3, 0.25) : 0), lean: sh.dk ? 0.5 * bump(t, this.BURST, 0.6) : 0, blink: c.blink(t, [1.4, S(4) + 0.55, S(9) - 0.15, S(9) + 0.9]) });
    if (sh.sc || sh.all) K.poseBall(s.sco, { x: sh.all ? -1.5 : SC[0], z: sh.all ? 1.7 : SC[1], mood: i === 6 ? 'nervous' : sh.doom ? 'neutral' : i === 1 || i === 9 || sh.all ? 'happy' : 'smug', talk: c.talk('sco', t), t, look: i === 6 ? { x: 0, y: 0 } : sh.doom ? { x: t < S(8) + 0.6 ? 0.85 : 0, y: 0 } : { x: i === 10 ? 0 : 0.5, y: 0 }, hop: sh.all ? 0.35 * joy : 0.3 * bump(t, S(1) - 0.05, 0.3), lean: i === 6 ? 0.1 : 0, blink: c.blink(t, [S(3) + 0.7, S(5) + 0.9, S(8) - 0.15, S(10) + 0.8]) });
    if (sh.dk || sh.all) K.poseBall(s.dk, { x: sh.all ? 2.4 : lerp(5.2, 0.0, easeOut(clamp((t - this.BURST + 0.12) / 0.26))), y: sh.all ? 0 : 0.25, z: sh.all ? 1.7 : lerp(2.2, -0.35, easeOut(clamp((t - this.BURST + 0.12) / 0.26))), mood: 'happy', talk: c.talk('dk', t), t, look: { x: 0, y: 0 }, hop: sh.all ? 0.35 * (1 - joy) : 0.25 * bump(t, c.W(7, /NEIGHBOR/) - 0.05, 0.3), lean: sh.dk ? -0.35 * (1 - fl) : 0, blink: c.blink(t, [S(7) + 0.7]) });
    s.stack.position.set(-1.35, 0.05, 0.7);
    let q = 0; for (const k in s.crew) { const p = CREW[k], a = easeOut(clamp((t - (E(8) + 0.12) - q * 0.09) / 0.28)); if (sh.all) K.poseBall(s.crew[k], { x: p[0] + (p[0] > 0 ? 4 : -4) * (1 - a), y: 1.55, z: p[1], mood: 'happy', t, look: { x: p[0] > 0 ? -0.5 : 0.5, y: 0 }, hop: 0.4 * Math.abs(Math.sin((t - E(8)) * 6 + q * 1.3)) }); q++; }
    if (sh.all) { s.bunch.position.set(-2.75, 3.3, 0.9); s.bunch.scale.setScalar(0.6); s.board.position.set(0.45, 2.9, -0.6); s.board.rotation.z = 1.45; }
    s.coal.visible = !!sh.coal; if (sh.coal === 's') { const a = easeOut(clamp((t - (c.W(3, /COAL/) - 0.15)) / 0.15)); s.coal.visible = a > 0.02; s.coal.position.set(SC[0] + 1.45, 0.35 + 0.25 * a, SC[1] + 0.55); s.coal.scale.setScalar(1.5 * a); } else if (sh.coal) { s.coal.position.set(US[0] - 1.15, 0.05, US[1] + 0.75); s.coal.scale.setScalar(1.5); }
  },
  bubble(i, sh) { return sh.all ? { yb: 560, cx: 540, tail: false } : null; },
  under(t, s, c, sh) { if (sh.dark) { K.ctx.save(); K.ctx.fillStyle = `rgba(8,12,40,${0.42 * smooth(c.S(6) - 0.2, c.S(6) + 0.5, t)})`; K.ctx.fillRect(0, 0, 1080, 1920); K.ctx.restore(); } if (sh.all) { const t0 = c.EN(8) + 0.35; Q.fireworks(t, t0); Q.fireworks(t, t0 + 1.0); Q.fireworks(t, t0 + 2.0); } },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t); K.snow(t, 0.75, 90);
    if (t < 0.55) for (const [k, x, y] of [[0.02, 260, 760], [0.2, 330, 930], [0.38, 230, 1080]]) if (t >= k) K.burst(x, y, clamp((t - k) / 0.4), 'BANG!', { s: 1.15, fs: 74 });
    if (t < 1.9) K.hookText(["DON'T OPEN", '*THE DOOR*'], { y: 290, size: 128, a: 1 - smooth(1.75, 1.9, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (i === 3 && t > c.W(3, /LUCK/)) K.stamp('FIRST FOOTING', t, c.W(3, /LUCK/), { y: 300, size: 130, rot: -5, sub: 'REAL SCOTTISH NEW YEAR TRADITION' });
    if (i === 6 && t > c.W(6, /VIKING/)) K.stamp('BAD LUCK', t, c.W(6, /VIKING/), { y: 300, size: 140, rot: -5, sub: 'A BLOND FIRST VISITOR · REAL SUPERSTITION' });
    if (sh.all && t > S(9)) K.stamp('HAPPY NEW YEAR', t, S(9), { y: 260, size: 120, rot: -4, sub: 'FROM THE WHOLE STREET' });
  },
};

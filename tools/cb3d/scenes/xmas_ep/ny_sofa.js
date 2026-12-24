// ny_sofa: USA's new neighbors, night 2: Italy. 0 US a SOFA fell | 1 IT tradition | 2 US a TOILET | 3 IT an UGLY toilet | 4 US nobody does this
// 5 IT mostly STOPPED | 6 US MOSTLY?! (fridge) | 7 IT red UNDERWEAR (twist) | 8 US something NORMAL | 9 IT a GIFT, catch | 10 US I want the SOFA back (-> 0)
import * as K from '../lib/cb_core.js';
import * as Q from './_street.js';
const { clamp, smooth, easeOut, bump } = K;
const US = [0.2, 1.1], IT = [4.8, 4.0, -0.75], SOFA = [2.75, 1.0], WC = [-2.05, 1.5], FR = [-1.75, 0.35];
const fall = (o, t, land, x, y, z, rz = 0.5, from = 9, dur = 0.42) => { const k = clamp((t - (land - dur)) / dur), d = t - land; o.visible = k > 0; const b = d > 0 ? 0.35 * Math.exp(-d * 7) * Math.abs(Math.sin(d * 14)) : 0; o.position.set(x, y + from * (1 - k * k) + b, z); o.rotation.z = rz * (1 - k); };
export default {
  look: 2,
  build(c) {
    const st = c.set('st', 'street', { variant: 'snow' });
    c.add(st, Q.house({ name: 'USA', door: 0xb22234, wall: 0xdfe6f2, line: 0xb9c4d6 }), 0, 0, -1.4); c.add(st, Q.house({ name: 'ITALY', door: 0x109a4f, panel: 0x0c7a3e, wall: 0xf0c48a, line: 0xd9a868, upWin: -1.6 }), 6.4, 0, -1.4); c.add(st, Q.house({ name: 'DENMARK', door: 0x2a2a30, panel: 0x1c1c22, wall: 0xc65a4a, line: 0xa64436 }), -6.4, 0, -1.4);
    const us = c.ball('us'), it = c.ball('it', { R: 0.62 }); const sh = Q.shorts(0.62); it.body.add(sh);
    const hat = Q.shortsProp(); hat.scale.setScalar(1.05); us.body.add(hat); hat.position.set(0, 0.98, 0.18); hat.rotation.set(-0.35, 0, 0.12);
    const pile = c.add(st, Q.shardPile(40, 1.8), -0.4, 0, 0.3); pile.userData.fill(0.7);
    return { st, us, it, sh, hat, sofa: c.add(st, Q.sofa(), 0, 0, 0), wc: c.add(st, Q.toilet(), 0, 0, 0), fr: c.add(st, Q.oldFridge(), 0, 0, 0), fly: c.add(st, Q.shortsProp(), 0, 0, 0), hand: c.add(st, Q.toilet(), 0, 0, 0, 0, 0.55), puffs: [new Q.Puff(st, 0.14, SOFA[0], SOFA[1] + 0.3, 24), new Q.Puff(st, c.S(2) - 0.18, WC[0], WC[1] + 0.3, 18), new Q.Puff(st, c.EN(6) + 0.24, FR[0], FR[1] + 0.5, 26)] };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W; this.L0 = 0.14; this.L1 = S(2) - 0.18; this.L2 = EN(6) + 0.24; this.T = T;
    const it = (d, az = -8) => ({ pivot: [IT[0] + 0.1, 4.7, -1.0], az, el: -8, d, sy: 1230 });
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'st', A: { pivot: [1.45, 1.2, 1.0], az: 0, el: 2, d: 14.8, sy: 1230 }, B: { d: 13.8 }, punch: [{ t: Wd(0, /SOFA/) - 0.03, z: 1.06 }] },
      { t0: S(1) - 0.05, t1: EN(1) + 0.16, set: 'st', itOn: true, A: it(9.4), B: { d: 8.6 }, snap: true, punch: [{ t: Wd(1, /TRADITION/) - 0.03, z: 1.07 }] },
      { t0: EN(1) + 0.16, t1: S(3) - 0.3, set: 'st', A: { pivot: [-0.8, 1.2, 1.2], az: 0, el: 2, d: 12.4, sy: 1230 }, B: { d: 11.6 }, snap: true, punch: [{ t: Wd(2, /TOILET/) - 0.03, z: 1.06 }] },
      { t0: S(3) - 0.3, t1: S(4) - 0.05, set: 'st', itOn: true, A: it(8.4, -4), B: { d: 7.6 }, snap: true },
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'st', A: { pivot: [0.25, 1.15, 1.1], az: 2, el: 2, d: 13.4, sy: 1240 }, B: { d: 12.2 }, snap: true },
      { t0: S(5) - 0.05, t1: S(6) - 0.3, set: 'st', itOn: true, A: it(9.0, -10), B: { d: 7.8 }, snap: true, punch: [{ t: Wd(5, /STOPPED/) - 0.03, z: 1.06 }] },
      { t0: S(6) - 0.3, t1: S(7) - 0.12, set: 'st', fr: true, A: { pivot: [0.1, 1.4, 1.1], az: 0, el: 1, d: 9.6, sy: 1260 }, B: { d: 12.6 }, snap: true },
      { t0: S(7) - 0.12, t1: S(8) - 0.05, set: 'st', itOn: true, red: true, A: { ...it(8.8, -6), pivot: [IT[0] + 0.1, 4.75, -1.0] }, B: { d: 8.0 }, snap: true, punch: [{ t: Wd(7, /UNDERWEAR/) - 0.03, z: 1.1, kick: 0.05 }] },
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'st', fr: true, A: { pivot: [-0.2, 1.25, 1.1], az: -3, el: 1, d: 11.4, sy: 1240 }, B: { d: 10.0 }, snap: true },
      { t0: S(9) - 0.05, t1: EN(9) + 0.1, set: 'st', itOn: true, A: it(9.0, -6), B: { d: 8.2 }, snap: true, punch: [{ t: Wd(9, /GIFT/) - 0.03, z: 1.06 }] },
      { t0: EN(9) + 0.1, t1: T + 1, set: 'st', fr: true, hat: true, A: { pivot: [0.2, 1.35, 1.1], az: 0, el: 1, d: 9.0, sy: 1250 }, B: { d: 10.6 }, snap: true },
    ];
  },
  shake(t) { let b = 0; for (const l of [this.L0, this.L1, this.L2]) { const d = t - l; if (d > 0 && d < 0.4) b = Math.max(b, 0.32 * (1 - d / 0.4)); } return b; },
  pose(t, s, c, sh) {
    const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)); s.puffs.forEach(p => p.at(t, !sh.itOn)); const j = Math.max(...[this.L0, this.L1, this.L2].map(l => t > l ? bump(t, l, 0.35) : 0));
    s.us.root.visible = !sh.itOn; s.it.root.visible = !!sh.itOn;
    const hatOn = !!sh.hat && t > S(10) - 0.33; s.hat.visible = hatOn;
    if (!sh.itOn) K.poseBall(s.us, { x: US[0], z: US[1], mood: ['shock', 'shock', 'angry', 'shock', 'smug', 'shock', 'shock', 'shock', 'happy', 'shock', 'sad'][i], talk: c.talk('us', t), t, hop: 0.4 * j, look: i === 0 ? { x: 0.85, y: -0.1 } : i === 2 ? { x: t < this.L1 ? -0.4 : -0.85, y: t < this.L1 ? 0.8 : -0.1 } : i === 6 && t > this.L2 ? { x: -0.9, y: 0.1 } : { x: 0, y: 0 }, blink: Math.max(c.blink(t, [S(4) + 0.4, S(8) - 0.02, S(8) + 1.0]), hatOn ? bump(t, S(10) - 0.2, 0.25) : 0) });
    else { const say = c.talk('it', t); s.sh.visible = !!sh.red; const up = sh.red ? 0.42 * easeOut(clamp((t - (c.W(7, /red/) - 0.1)) / 0.25)) : 0;
      const thr = Math.max(bump(t, E(1) - 0.15, 0.4), bump(t, E(9) - 0.12, 0.4)); K.poseBall(s.it, { x: IT[0], y: IT[1] + up, z: IT[2] + (sh.red ? 0.35 : 0), mood: i === 3 ? 'neutral' : i === 7 || i === 9 ? 'smug' : i === 1 ? 'angry' : 'happy', talk: say, t, look: { x: 0, y: i === 7 ? 0 : -0.25 }, lean: 0.05 * Math.sin(t * 8) * (say > 0.1) - 0.2 * thr, blink: c.blink(t, [S(3) - 0.12, S(5) + 0.9]) }); }
    // falling things: sofa on frame 0 (already 70% down at t=0), toilet before line 2, fridge right after MOSTLY
    fall(s.sofa, t, this.L0, SOFA[0], 0, SOFA[1], 0.3, 9, 0.42); s.sofa.rotation.y = -0.2; if (sh.itOn) s.sofa.visible = false;
    fall(s.wc, t, this.L1, WC[0], 0, WC[1], -0.6); if (sh.fr) s.wc.visible = false; s.wc.rotation.y = 0.35; if (sh.itOn || t < S(1) || sh.fr) s.wc.visible = false;
    fall(s.fr, t, this.L2, FR[0], 0, FR[1], 0.25); if (!sh.fr) s.fr.visible = false;
    s.hand.visible = !!sh.itOn && i === 1; if (s.hand.visible) { const k = clamp((t - (E(1) - 0.05)) / 0.3); s.hand.position.set(IT[0] + 0.95 - 0.6 * k, 4.15 + 1.2 * Math.sin(k * 2.2) - 2.4 * k * k, 0.1 + 1.6 * k); s.hand.rotation.z = -1.5 * k; }
    s.fly.visible = !!sh.itOn && i === 9 && t > c.W(9, /Catch/) - 0.5; if (s.fly.visible) { const k = clamp((t - (E(9) - 0.12)) / 0.24); s.fly.position.set(IT[0] + 0.95 - 1.5 * k, 4.75 - 0.8 * k, 0.3 + 3.2 * k); s.fly.rotation.set(0.2, 0, 0.15 * Math.sin(t * 12) - 2 * k); s.fly.scale.setScalar(0.62); }
  },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t); K.snow(t, 0.75, 90);
    if (t < 1.7) K.hookText(['NIGHT 2:', '*ITALY MOVES IN*'], { y: 290, size: 112, a: 1 - smooth(1.55, 1.7, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (i === 5 && t > c.W(5, /Naples/)) K.stamp('NAPLES', t, c.W(5, /Naples/) + 0.1, { y: 300, size: 150, rot: -5, sub: 'REAL OLD NEW YEAR TRADITION' });
    if (i === 7 && t > c.W(7, /UNDERWEAR/)) K.stamp('LUCKY RED UNDERWEAR', t, c.W(7, /UNDERWEAR/), { y: 250, size: 92, rot: -5, sub: 'STILL REAL IN ITALY' });
    if (i === 10 && sh.hat && t > S(10) + 0.2) K.stamp('TOMORROW: SPAIN', t, S(10) + 0.2, { y: 310, size: 112, rot: -5, sub: 'NEW NEIGHBOR EVERY NIGHT' });
  },
};

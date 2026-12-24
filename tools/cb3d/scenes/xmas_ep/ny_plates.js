// ny_plates: USA's new neighbors, night 1: Denmark. 0 US plates | 1 DK happy new year | 2 US police | 3 DK police threw TWO | 4 US hates me
// 5 DK more plates = more FRIENDS (twist) | 6 US popular | 7 EN swept my step for NOTHING | 8 US MORE | 9 IT FURNITURE (sofa) | 10 US nobody throws ANYTHING (-> plate -> 0)
import * as K from '../lib/cb_core.js';
import * as Q from './_street.js';
const { clamp, smooth, easeOut, bump } = K;
const US = [1.55, 0.95], DK = [-3.9, 2.0], COP = [-5.75, 1.7], DOORZ = -1.05;
export default {
  look: 2,
  build(c) {
    const S = c.S, E = c.EN, Wd = c.W; const st = c.set('st', 'street', { variant: 'snow' }), sb = c.set('en', 'street', { variant: 'snow' });
    c.add(st, Q.house({ name: 'USA', door: 0xb22234, wall: 0xdfe6f2, line: 0xb9c4d6 }), 0, 0, -1.4); c.add(st, Q.house({ name: 'ITALY', door: 0x109a4f, panel: 0x0c7a3e, wall: 0xf0c48a, line: 0xd9a868, upWin: -1.6 }), 6.4, 0, -1.4); c.add(st, Q.house({ name: 'DENMARK', door: 0x2a2a30, panel: 0x1c1c22, wall: 0xc65a4a, line: 0xa64436 }), -6.4, 0, -1.4);
    c.add(sb, Q.house({ name: 'ENGLAND', door: 0x1f3a5f, panel: 0x16294a, wall: 0xb9685a, line: 0x9a5146 }), 0, 0, -1.4);
    const us = c.ball('us'), dk = c.ball('dk'), en = c.ball('en'), it = c.ball('it', { R: 0.62 }), cop = c.ball('dk', { key: 'cop', R: 0.62 });
    Q.partyHat(dk); K.topHat(en); K.officerCap(cop); cop.noAct = true;
    const d = [-0.15, 1.75, DOORZ], f = [-4.4, 2.0, 2.0];
    const hits = [{ t: 0.03, from: f, to: [0.2, 1.9, DOORZ] }, { t: Wd(0, /PLATES/) + 0.25, from: f, to: [-0.5, 2.5, DOORZ] }, { t: E(0) + 0.0, from: f, to: [0.1, 1.2, DOORZ] }, { t: E(1) + 0.12, from: f, to: d },
      { t: Wd(3, /TWO/) + 0.25, from: [COP[0], 1.5, COP[1]], to: [-1.9, 1.9, DOORZ] }, { t: E(3) + 0.12, from: [COP[0], 1.5, COP[1]], to: [-1.5, 2.6, DOORZ] },
      { t: Wd(8, /plates/), from: f, to: [-0.6, 2.4, DOORZ] }, { t: Wd(8, /BIGGER/), from: f, to: [0.3, 1.3, DOORZ] }, { t: E(8), from: f, to: [-0.3, 2.9, DOORZ] }, { t: E(8) + 0.1, from: f, to: [2.7, 2.3, DOORZ] }, { t: E(10) + 0.5, from: f, to: [0.2, 1.9, DOORZ] }];
    return { st, us, dk, en, it, cop, th: new Q.Throws(st, hits), stack: c.add(st, Q.plateStack(), 0, 0, 0), pile: c.add(st, Q.shardPile(80, 2.1), -0.35, 0, 0.75), sofa: c.add(st, Q.sofa(), 0, 0, 0), puff: new Q.Puff(st, S(10) - 0.32, 4.35, 1.4, 30), broom: c.add(sb, Q.broom(), 1.35, 0, 0.9, 0, 1) };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W; this.LAND = S(10) - 0.32; this.T = T;
    const u = (az, d) => ({ pivot: [US[0] - 0.2, 1.25, US[1]], az, el: 1, d, sy: 1210 });
    const dk = (az, d, x = DK[0]) => ({ pivot: [x, 1.3, DK[1]], az, el: 1, d, sy: 1230 });
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'st', A: u(-4, 10.0), B: { d: 8.8 }, punch: [{ t: Wd(0, /PLATES/) - 0.03, z: 1.08 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'st', dkOn: true, A: dk(10, 10.2, DK[0] + 0.45), B: { d: 9.4 }, snap: true, punch: [{ t: Wd(1, /NEIGHBOR/) - 0.03, z: 1.06 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.34, set: 'st', A: { ...u(-2, 7.4), pivot: [US[0], 1.15, US[1]] }, B: { d: 6.5 }, snap: true, punch: [{ t: Wd(2, /POLICE/) - 0.03, z: 1.1 }] },
      { t0: S(3) - 0.34, t1: S(4) - 0.05, set: 'st', dkOn: true, copOn: true, A: dk(6, 13.0, -4.65), B: { d: 12.2 }, snap: true, punch: [{ t: Wd(3, /TWO/) - 0.03, z: 1.06 }] },
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'st', A: { pivot: [1.0, 1.0, 0.9], az: -3, el: 3, d: 11.2, sy: 1250 }, B: { d: 10.4 }, snap: true },
      { t0: S(5) - 0.05, t1: S(6) - 0.38, set: 'st', dkOn: true, A: dk(8, 10.0, DK[0] + 0.45), B: { d: 8.8 }, snap: true, punch: [{ t: Wd(5, /FRIENDS/) - 0.03, z: 1.1, kick: 0.05 }] },
      { t0: S(6) - 0.38, t1: S(7) - 0.36, set: 'st', grin: true, A: { pivot: [1.2, 1.05, 0.9], az: 0, el: 2, d: 11.0, sy: 1240 }, B: { d: 8.6 }, snap: true },
      { t0: S(7) - 0.36, t1: S(8) - 0.05, set: 'en', A: { pivot: [0.2, 1.3, 0.6], az: 3, el: 2, d: 11.8, sy: 1230 }, B: { d: 10.6 }, snap: true },
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'st', grin: true, party: true, A: u(-4, 10.4), B: { d: 9.6 }, snap: true, punch: [{ t: Wd(8, /BIGGER/) - 0.03, z: 1.07 }] },
      { t0: S(9) - 0.05, t1: EN(9) + 0.08, set: 'st', itOn: true, A: { pivot: [5.25, 4.75, -1.0], az: -8, el: -8, d: 10.4, sy: 1230 }, B: { d: 9.6 }, snap: true, punch: [{ t: Wd(9, /FURNITURE/) - 0.03, z: 1.08, kick: 0.05 }] },
      { t0: EN(9) + 0.08, t1: T - 0.34, set: 'st', sofaOn: true, A: { pivot: [2.75, 1.2, 0.9], az: 0, el: 2, d: 14.2, sy: 1230 }, B: { d: 11.4 }, snap: true, punch: [{ t: this.LAND, z: 1.0, kick: 0.16 }, { t: Wd(10, /ANYTHING/) - 0.03, z: 1.07 }] },
      { t0: T - 0.34, t1: T + 1, set: 'st', A: u(-4, 10.4), B: u(-4, 10.0), last: true, snap: true },
    ];
  },
  shake(t) { const d = t - this.LAND; const b = d > 0 && d < 0.4 ? 0.36 * (1 - d / 0.4) : 0; return Math.max(b, this._th ? this._th.shake(t, 0.06) : 0); },
  pose(t, s, c, sh) {
    this._th = s.th; const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)), T = this.T; const main = sh.set === 'st';
    s.th.at(t, main); s.puff.at(t, !!sh.sofaOn); s.pile.userData.fill(clamp(0.12 + 0.1 * (t > S(1)) + 0.2 * (t > S(3)) + 0.18 * (t > S(4)) + 0.4 * (t > S(8)) * smooth(S(8), E(8), t)));
    if (main) {
      const land = t - this.LAND, party = !!sh.party;
      s.us.root.visible = !sh.dkOn && !sh.itOn; const mu = i === 0 || i === 9 ? 'shock' : i === 2 ? 'angry' : i === 4 ? 'sad' : i === 6 ? (t > c.W(6, /POPULAR/) - 0.1 ? 'smug' : 'neutral') : i === 8 ? 'happy' : i === 10 ? (sh.last || t < c.W(10, /Nobody/) ? 'shock' : 'angry') : 'shock';
      if (s.us.root.visible) K.poseBall(s.us, { x: US[0], z: US[1], y: i === 8 || i === 9 ? 0 : 0, mood: mu, talk: c.talk('us', t), t, look: i === 0 ? { x: -0.6, y: 0 } : i === 6 ? (t < c.W(6, /POPULAR/) - 0.1 ? { x: -0.8, y: -0.5 } : { x: 0, y: 0 }) : i === 4 ? { x: -0.5, y: -0.5 } : sh.sofaOn ? (land < 0 ? { x: 0.5, y: 0.9 } : t < c.W(10, /Nobody/) ? { x: 0.9, y: -0.1 } : { x: 0, y: 0 }) : { x: 0, y: 0 },
        hop: party ? 0.5 * Math.abs(Math.sin((t - S(8)) * 8)) : 0.45 * Math.max(bump(t, 0.03, 0.3), land > 0 ? bump(t, this.LAND, 0.35) : 0), lean: party ? 0.14 * Math.sin((t - S(8)) * 8) : i === 0 ? 0.1 : 0, blink: c.blink(t, [S(3) - 0.1, S(6) + 0.1, S(10) + 0.1]) });
      s.dk.root.visible = !!sh.dkOn; s.stack.visible = !!sh.dkOn;
      const thr = Math.max(bump(t, E(1) - 0.25, 0.4), 0);
      if (sh.dkOn) { K.poseBall(s.dk, { x: DK[0], z: DK[1], mood: i === 3 ? 'smug' : 'happy', talk: c.talk('dk', t), t, look: { x: i === 5 ? 0 : 0.6, y: 0 }, lean: -0.22 * thr, hop: 0.3 * bump(t, c.W(5, /FRIENDS/) - 0.04, 0.3), blink: c.blink(t, [S(3) - 0.1, S(5) + 1.1]) }); s.stack.position.set(DK[0] + 1.35, 0.12, DK[1] + 0.35); }
      s.cop.root.visible = !!sh.copOn; if (sh.copOn) { const q = Math.max(bump(t, c.W(3, /TWO/) - 0.12, 0.35), bump(t, E(3) - 0.2, 0.35)); K.poseBall(s.cop, { x: COP[0], z: COP[1], mood: q > 0.2 ? 'happy' : 'neutral', t, look: { x: 0.7, y: 0 }, hop: 0.45 * q, lean: -0.25 * q }); }
      s.it.root.visible = !!sh.itOn; if (sh.itOn) K.poseBall(s.it, { x: 4.8, y: 4.0, z: -0.75, mood: 'angry', talk: c.talk('it', t), t, look: { x: 0, y: -0.2 }, lean: 0.06 * Math.sin(t * 9), hop: 0.12 * bump(t, c.W(9, /FURNITURE/) - 0.04, 0.3) });
      // sofa: wedged on the sill while Italy shouts, then falls next to USA
      s.sofa.visible = !!sh.itOn || !!sh.sofaOn;
      if (sh.itOn) { const p = smooth(c.W(9, /used/), E(9) + 0.05, t); s.sofa.position.set(6.35 - 0.3 * p, 4.35, 0.2 + 0.5 * p); s.sofa.rotation.set(0.25 * p, -0.35, -0.12); s.sofa.scale.setScalar(0.72); }
      else if (sh.sofaOn) { const k = clamp((t - (this.LAND - 0.42)) / 0.42); s.sofa.visible = k > 0; const b = land > 0 ? 0.35 * Math.exp(-land * 7) * Math.abs(Math.sin(land * 14)) : 0; s.sofa.position.set(4.6, 8 * (1 - k * k) + b, 1.0); s.sofa.rotation.set(0, -0.2, 0.35 * (1 - k)); s.sofa.scale.setScalar(1.0); }
    } else { s.en.root.visible = true; const say = c.talk('en', t); K.poseBall(s.en, { x: -0.25, z: 0.95, mood: 'sad', talk: say, t, look: { x: t < S(7) ? 0.5 : 0, y: -0.4 }, blink: c.blink(t, [S(7) - 0.15]) }); const dr = clamp((t - E(7) - 0.12) / 0.32), dq = dr * dr; s.broom.rotation.z = K.lerp(-0.16 + 0.03 * Math.sin(t * 2), -1.5, dq) + (dr >= 1 ? 0.07 * Math.exp(-(t - E(7) - 0.44) * 9) * Math.abs(Math.sin((t - E(7) - 0.44) * 20)) : 0); }
  },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t); K.snow(t, 0.75, 90);
    if (t < 1.6) K.hookText(["THEY'RE THROWING", '*PLATES AT USA*'], { y: 290, size: 112, a: 1 - smooth(1.45, 1.6, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (i === 5 && t > c.W(5, /plates/)) K.stamp('IT MEANS LOVE', t, c.W(5, /plates/), { y: 300, size: 124, rot: -5, sub: 'REAL DANISH NEW YEAR TRADITION' });
    if (i === 7 && sh.set === 'en') K.stamp('0 PLATES', t, S(7) + 0.1, { y: 310, size: 150, rot: -5, sub: 'ENGLAND' });
    if (i === 3 && sh.copOn && t > c.W(3, /TWO/)) K.stamp('x2', t, c.W(3, /TWO/), { y: 320, size: 170, rot: -5 });
    if (i === 10 && t > c.W(10, /ANYTHING/)) K.stamp('TOMORROW: ITALY', t, c.W(10, /ANYTHING/), { y: 310, size: 112, rot: -5, sub: 'NEW NEIGHBOR EVERY NIGHT' });
  },
};

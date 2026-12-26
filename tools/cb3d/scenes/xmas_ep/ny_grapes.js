// ny_grapes: USA's new neighbors, night 3: Spain. 0 US a GRAPE in my mouth | 1 ES eleven more | 2 US easy | 3 ES lose your LUCK | 4 US slow DOWN
// 5 ES waits for NOBODY | 6 US all TWELVE | 7 ES the REHEARSAL (twist) | 8 US nobody rehearses GRAPES | 9 ES Madrid does | 10 JP 108 | 11 US no more GRAPES (-> 0)
import * as K from '../lib/cb_core.js';
import * as Q from './_street.js';
const { clamp, smooth, easeOut, bump, lerp } = K;
const US = [-0.2, 1.2], ES = [3.3, 1.5], JP = [-7.4, 1.5], TW = [2.6, -1.2];
export default {
  look: 2,
  build(c) {
    const S = c.S, E = c.EN; const st = c.set('st', 'street', { variant: 'snow' });
    c.add(st, Q.house({ name: 'USA', door: 0xb22234, wall: 0xdfe6f2, line: 0xb9c4d6 }), -1.9, 0, -1.6); c.add(st, Q.house({ name: 'JAPAN', door: 0x3a2a22, panel: 0x2a1c16, wall: 0xf4ead6, line: 0xd8cbb0 }), -8.3, 0, -1.6); c.add(st, Q.house({ name: 'SPAIN', door: 0xc60b1e, panel: 0x9a0816, wall: 0xffd24a, line: 0xe0b030 }), 7.2, 0, -1.6);
    const tower = c.add(st, Q.clockTower(), TW[0], 0, TW[1] - 0.6); tower.userData.hands(0);
    const us = c.ball('us'), es = c.ball('es'), jp = c.ball('jp'); Q.partyHat(es);
    const g = [0.04, E(1) + 0.1, E(2) + 0.02, E(2) + 0.3, S(3) + 0.72, E(3) + 0.06, S(4) + 0.3, S(4) + 0.62, E(4) + 0.04, E(5) - 0.35, E(5) + 0.06, S(6) - 0.12];
    this.G = g; this.B = [E(1) + 0.03, E(2), S(3) + 0.7, E(3) + 0.03, S(4) + 0.6, E(4), E(5) + 0.05, S(10) - 0.4, E(11) + 0.1];
    return { st, tower, us, es, jp, bunch: c.add(st, Q.grapeBunch(), 0, 0, 0), bell: c.add(st, Q.templeBell(), -5.35, 0, 0.4), gr: g.map(() => c.add(st, Q.grape(0.2), 0, 0, 0)), last: c.add(st, Q.grape(0.22), 0, 0, 0), pop: Array.from({ length: 11 }, () => c.add(st, Q.grape(0.22), 0, 0, 0)) };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W; this.T = T;
    const u = (az, d) => ({ pivot: [US[0], 1.15, US[1]], az, el: 1, d, sy: 1230 }), e = (az, d) => ({ pivot: [ES[0] - 0.35, 1.3, ES[1]], az, el: 1, d, sy: 1230 });
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'st', A: { ...u(4, 11.0), pivot: [0.35, 1.2, 1.2] }, B: { d: 9.6 }, punch: [{ t: Wd(0, /GRAPE/) - 0.03, z: 1.07 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.3, set: 'st', es: true, A: e(-6, 10.4), B: { d: 9.6 }, snap: true, punch: [{ t: Wd(1, /BELL/) - 0.03, z: 1.07 }] },
      { t0: S(2) - 0.3, t1: S(3) - 0.05, set: 'st', A: u(-3, 9.0), B: { d: 8.2 }, snap: true },
      { t0: S(3) - 0.05, t1: S(4) - 0.3, set: 'st', es: true, A: e(4, 9.6), B: { d: 8.8 }, snap: true, punch: [{ t: Wd(3, /LUCK/) - 0.03, z: 1.08 }] },
      { t0: S(4) - 0.3, t1: S(5) - 0.05, set: 'st', A: { ...u(0, 9.4), pivot: [US[0] + 0.1, 1.15, US[1]] }, B: { d: 7.8 }, snap: true, punch: [{ t: Wd(4, /DOWN/) - 0.03, z: 1.08, kick: 0.05 }] },
      { t0: S(5) - 0.05, t1: S(6) - 0.36, set: 'st', es: true, A: { pivot: [3.0, 2.5, 0.8], az: -6, el: -3, d: 15.5, sy: 1130 }, B: { d: 13.8 }, snap: true, punch: [{ t: Wd(5, /NOBODY/) - 0.03, z: 1.06 }] },
      { t0: S(6) - 0.36, t1: S(7) - 0.42, set: 'st', A: { ...u(-2, 10.4), pivot: [US[0], 1.2, US[1]] }, B: { d: 9.6 }, snap: true, punch: [{ t: Wd(6, /TWELVE/) - 0.03, z: 1.07 }] },
      { t0: S(7) - 0.42, t1: S(8) - 0.05, set: 'st', es: true, A: e(0, 8.6), B: { d: 7.4 }, snap: true },
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'st', A: u(2, 8.6), B: { d: 7.8 }, snap: true, punch: [{ t: Wd(8, /GRAPES/) - 0.03, z: 1.09, kick: 0.05 }] },
      { t0: S(9) - 0.05, t1: S(10) - 0.48, set: 'st', es: true, A: e(-5, 9.8), B: { d: 9.0 }, snap: true },
      { t0: S(10) - 0.48, t1: S(11) - 0.4, set: 'st', jp: true, A: { pivot: [-6.0, 1.75, 1.0], az: 3, el: 1, d: 14.6, sy: 1200 }, B: { d: 13.6 }, snap: true, punch: [{ t: Wd(10, /HUNDRED/) - 0.03, z: 1.06, kick: 0.05 }] },
      { t0: S(11) - 0.4, t1: T + 1, set: 'st', end: true, A: u(-2, 9.0), B: { ...u(4, 10.6), pivot: [0.35, 1.2, 1.2] }, snap: true },
    ];
  },
  count(t) { return this.G ? this.G.filter(g => t >= g).length : 0; },
  shake(t) { let b = 0; for (const x of this.B || []) { const d = t - x; if (d > 0 && d < 0.3) b = Math.max(b, 0.06 * (1 - d / 0.3)); } return b; },
  pose(t, s, c, sh) {
    const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)), n = this.count(t), T = this.T; const isU = !sh.es && !sh.jp;
    const ring = Math.max(0, ...this.B.map(b => t > b ? Math.exp(-(t - b) * 2.2) * Math.sin((t - b) * 11) : 0)); s.tower.userData.ring(ring); s.bell.userData.ring(Math.max(0, ...this.B.slice(7).map(b => t > b ? Math.exp(-(t - b) * 1.5) * Math.sin((t - b) * 6) : 0)));
    const spit = clamp((t - c.W(8, /GRAPES/)) / 0.3); const fill = clamp((n - 1) / 11) * (1 - 0.85 * spit), last = this.G.reduce((a, g) => t >= g ? Math.max(a, bump(t, g, 0.25)) : a, 0);
    s.us.root.visible = isU || !!sh.jp && false; s.es.root.visible = !!sh.es; s.jp.root.visible = !!sh.jp; s.bunch.visible = !!sh.es;
    if (isU) { K.poseBall(s.us, { x: US[0], z: US[1], mood: ['shock', 'shock', 'smug', 'shock', 'nervous', 'shock', 'happy', 'happy', 'angry', 'angry', 'shock', 'sad'][i], talk: c.talk('us', t), t, look: i === 0 ? { x: 0.8, y: 0.1 } : i === 4 ? { x: 0.8, y: 0.7 } : sh.end ? { x: t < S(11) ? -0.9 : 0, y: 0 } : { x: 0, y: 0 }, hop: 0.24 * last + (i === 6 ? 0.4 * Math.abs(Math.sin((t - S(6)) * 7)) : 0), blink: c.blink(t, [S(2) + 0.7, S(8) - 0.04, S(11) - 0.2]) });
      const w = 1 + 0.5 * fill + 0.09 * last + (i === 4 ? 0.02 * Math.sin(t * 38) : 0); s.us.sq.scale.x *= w; s.us.sq.scale.z *= w; s.us.sq.scale.y *= 1 + 0.04 * fill; }
    if (sh.es) { const thr = this.G.reduce((a, g) => Math.max(a, bump(t, g - 0.3, 0.3)), 0); K.poseBall(s.es, { x: ES[0], z: ES[1], mood: i === 7 ? 'neutral' : i === 9 ? 'smug' : 'happy', talk: c.talk('es', t), t, look: { x: i === 7 || i === 9 ? -0.3 : -0.8, y: 0 }, lean: 0.2 * thr, hop: i === 7 ? 0 : 0.12 * Math.abs(Math.sin(t * 6)), blink: c.blink(t, [S(7) - 0.15, S(9) + 0.6]) }); s.bunch.position.set(ES[0] - 1.55, 1.75 + 0.06 * Math.sin(t * 7), ES[1] + 0.4); s.bunch.rotation.z = 0.12 * Math.sin(t * 5); s.bunch.scale.setScalar(1.0); }
    if (sh.jp) { const d = easeOut(clamp((t - (S(10) - 0.48)) / 0.2)); K.poseBall(s.jp, { x: JP[0], z: JP[1], mood: 'smug', talk: c.talk('jp', t), t, look: { x: i === 10 && t > c.W(10, /HUNDRED/) ? 0 : 0.6, y: 0 }, blink: c.blink(t, [S(10) - 0.1, S(10) + 1.6]) }); s.bell.position.y = 3.5 * (1 - d); } else s.bell.position.y = 0;
    // grapes fly from Spain (or off screen right) into USA's mouth
    this.G.forEach((g, k) => { const q = clamp((t - (g - 0.28)) / 0.28), p = s.gr[k]; p.visible = q > 0 && q < 1 && !sh.jp && t < S(7); if (!p.visible) return; const from = sh.es ? [ES[0] - 1.5, 1.5, ES[1] + 0.5] : [US[0] + 3.2, 2.6, US[1] + 1.2]; p.position.set(lerp(from[0], sh.es ? US[0] + 0.6 : US[0], q), lerp(from[1], 0.8, q) + 0.7 * Math.sin(Math.PI * q), lerp(from[2], US[1] + 1.05, q)); p.rotation.z = q * 8; });
    const lq = clamp((t - (T - 0.28)) / 0.28); s.last.visible = !!sh.end && lq > 0; s.last.position.set(lerp(US[0] + 3.2, US[0], lq), lerp(2.6, 0.8, lq) + 0.7 * Math.sin(Math.PI * lq), lerp(US[1] + 1.2, US[1] + 1.05, lq));
    s.pop.forEach((g, k) => { const pq = t - c.W(8, /GRAPES/) - 0.028 * k; g.visible = isU && i === 8 && pq > 0 && pq < 0.95; if (!g.visible) return; const a = (k * 2.399) % 6.283, v = 1.1 + (k % 4) * 0.45; g.position.set(US[0] + Math.cos(a) * v * 1.5 * pq, 0.9 + (2.0 + Math.sin(a) * 1.5) * pq - 3.6 * pq * pq, US[1] + 1.15 + (3.2 + (k % 3) * 0.7) * pq); g.rotation.z = 9 * pq; });
  },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t), n = this.count(t); K.snow(t, 0.75, 90);
    if (t < 1.5) K.hookText(['EAT 12 GRAPES OR', '*LOSE YOUR LUCK*'], { y: 290, size: 108, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t >= 1.5 && t < S(7) - 0.42) { const l = this.G.reduce((a, g) => Math.max(a, t >= g ? bump(t, g, 0.25) : 0), 0); K.chip(`${n} / 12 GRAPES`, 540, 330, { bg: n >= 12 ? '#9bc53d' : '#fff6e0', size: 74, rot: -0.04, s: 1 + 0.18 * l }); }
    if (i === 4) for (let k = 0; k < 3; k++) K.drawSweat(300 + k * 240, 1010 + (k % 2) * 60 + 70 * clamp((t - S(4)) / 1.2), 1.1);
    if (i === 9 && t > c.W(9, /THIRTIETH/) - 0.5) { const q = easeOut(clamp((t - c.W(9, /THIRTIETH/) + 0.5) / 0.15)); K.chip('THE GRAPE REHEARSAL', 540, 270, { bg: '#c60b1e', fg: '#fff', size: 84, rot: -0.05, s: q }); K.chip('REAL · MADRID, DEC 30', 540, 400, { bg: '#1a1420', fg: '#ffd23f', size: 52, rot: -0.05, s: q }); }
    if (i === 10 && t > c.W(10, /HUNDRED/)) K.stamp('108 BELLS', t, c.W(10, /HUNDRED/), { y: 300, size: 150, rot: -5, sub: 'REAL NEW YEAR TRADITION IN JAPAN' });
    if (sh.end && t > S(11) - 0.1) K.stamp((c.D3 && c.D3.next) || 'TOMORROW: JAPAN', t, S(11) - 0.1, { y: 310, size: 112, rot: -5, sub: (c.D3 && c.D3.nextSub) || 'NEW NEIGHBOR EVERY NIGHT' });
  },
};

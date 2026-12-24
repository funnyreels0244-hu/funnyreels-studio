// ny_bells: USA's new neighbors, night 4: Japan. 0 US a giant BELL | 1 JP that was ONE | 2 US nobody needs | 3 JP every bad DESIRE | 4 US don't want FRIES (twist)
// 5 US take them ALL | 6 JP 107, CLEAN | 7 US so CALM | 8 JP last one | 9 US I want FRIES again | 10 JP from the TOP (-> bell -> 0)
import * as K from '../lib/cb_core.js';
import * as Q from './_street.js';
const { clamp, smooth, easeOut, bump, lerp, ctx } = K;
import * as THREE from 'three';
const US = [-1.15, 1.35], BELL = [1.75, 0.1], JP = [4.35, 1.45];
const IT = [[-0.1, 0, 2.4], [-2.5, 0, 1.75], [-2.2, 0, 0.35], [0.05, 0, 0.55]];
export default {
  look: 2,
  build(c) {
    const S = c.S, E = c.EN; const st = c.set('st', 'street', { variant: 'snow' });
    c.add(st, Q.house({ name: 'USA', door: 0xb22234, wall: 0xdfe6f2, line: 0xb9c4d6 }), -1.9, 0, -1.6); c.add(st, Q.house({ name: 'JAPAN', door: 0x3a2a22, panel: 0x2a1c16, wall: 0xf4ead6, line: 0xd8cbb0 }), 4.5, 0, -1.6);
    const us = c.ball('us'), jp = c.ball('jp'); const it = [Q.fries(), Q.burger(), Q.shopBag(), Q.shopBag(0x7a5cd6)]; it.forEach((o, i) => c.add(st, o, ...IT[i], 0.15 * (i % 2 ? -1 : 1)));
    this.B = [0.0, E(3) + 0.02, ...[0.05, 0.3, 0.55, 0.8, 1.0].map(x => E(5) + x), E(8) + 0.05];
    const waves = Array.from({ length: 6 }, () => { const m = new THREE.Mesh(new THREE.TorusGeometry(1, 0.035, 8, 48), new THREE.MeshBasicMaterial({ color: 0xffe08a, transparent: true })); return c.add(st, m, 0, 0, 0); });
    return { st, us, jp, it, waves, bell: c.add(st, Q.templeBell(), BELL[0], 0, BELL[1]) };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W; this.T = T;
    const u = (az, d) => ({ pivot: [US[0], 1.2, US[1]], az, el: 1, d, sy: 1230 }), two = (d, az = 0) => ({ pivot: [0.0, 1.7, 0.9], az, el: 1, d, sy: 1190 }), j = (d, az = -4) => ({ pivot: [3.6, 1.55, 1.1], az, el: 1, d, sy: 1200 });
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'st', A: two(14.6), B: { d: 13.2 }, punch: [{ t: Wd(0, /BELL/) - 0.03, z: 1.06 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'st', jp: true, A: j(12.6), B: { d: 11.4 }, snap: true, punch: [{ t: Wd(1, /SEVEN/) - 0.03, z: 1.06 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'st', A: u(-3, 9.6), B: { d: 8.4 }, snap: true, punch: [{ t: Wd(2, /BELLS/) - 0.03, z: 1.07, kick: 0.05 }] },
      { t0: S(3) - 0.05, t1: EN(3) + 0.0, set: 'st', jp: true, A: j(11.6, 2), B: { d: 10.4 }, snap: true },
      { t0: EN(3) + 0.0, t1: S(5) - 0.05, set: 'st', A: two(13.8, -2), B: { ...u(0, 9.4) }, snap: true },
      { t0: S(5) - 0.05, t1: EN(5) + 0.0, set: 'st', A: u(-2, 9.6), B: { d: 8.8 }, snap: true, punch: [{ t: Wd(5, /ALL/) - 0.03, z: 1.07 }] },
      { t0: EN(5) + 0.0, t1: S(6) - 0.12, set: 'st', A: two(14.0, 3), B: { d: 12.4 }, snap: true },
      { t0: S(6) - 0.12, t1: S(7) - 0.05, set: 'st', jp: true, A: j(11.4, -6), B: { d: 10.6 }, snap: true },
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'st', A: u(3, 10.4), B: { d: 9.0 }, snap: true },
      { t0: S(8) - 0.05, t1: EN(8) + 0.0, set: 'st', jp: true, A: j(11.8, 0), B: { d: 11.0 }, snap: true },
      { t0: EN(8) + 0.0, t1: S(9) - 0.2, set: 'st', boom: true, A: two(13.6), B: { d: 15.0 }, snap: true },
      { t0: S(9) - 0.2, t1: S(10) - 0.05, set: 'st', back: true, A: u(-2, 9.0), B: { d: 8.0 }, snap: true },
      { t0: S(10) - 0.05, t1: T - 0.22, set: 'st', jp: true, back: true, A: j(11.6, -3), B: { d: 10.4 }, snap: true, punch: [{ t: Wd(10, /TOP/) - 0.03, z: 1.06 }] },
      { t0: T - 0.22, t1: T + 1, set: 'st', back: true, noBubble: [10], A: two(14.6), B: two(14.6), snap: true },
    ];
  },
  num(t, c) { const E = c.EN; if (t < E(3)) return 1; if (t < E(5)) return 2; const k = clamp((t - E(5)) / 1.05); if (t < E(8)) return Math.round(lerp(2, 107, k * k)); return 108; },
  shake(t) { let b = 0; for (const x of this.B || []) { const d = t - x; if (d > 0 && d < 0.35) b = Math.max(b, (x === this.B[this.B.length - 1] ? 0.2 : 0.09) * (1 - d / 0.35)); } return b; },
  pose(t, s, c, sh) {
    const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)); const B = this.B;
    const sw = B.reduce((a, b) => t >= b ? Math.exp(-(t - b) * 1.3) * Math.sin((t - b) * 6.5) * 1.4 : a, 0) + (t < 0.1 ? 0 : 0); s.bell.userData.ring(sw - 1.6 * smooth(this.T - 0.3, this.T, t));
    const hit = B.reduce((a, b) => Math.max(a, t >= b ? bump(t, b, 0.3) : 0), 0);
    const last = B.reduce((a, b) => t >= b ? b : a, 0); // sound rings roll out of the bell on every hit
    s.waves.forEach((m, k) => { const q = (t - last - 0.1 * k) / 0.7; m.visible = q > 0 && q < 1; if (!m.visible) return; m.position.set(BELL[0], 2.2, BELL[1] + 0.9); m.scale.setScalar(0.7 + 5.5 * easeOut(q)); m.material.opacity = 0.75 * (1 - q); });
    const aU = K.act(t, { hits: [...B.map((b, k) => [b + 0.02, k === B.length - 1 ? 0.75 : k < 2 ? 0.55 : 0.32]), [c.W(2, /BELLS/) - 0.05, 0.22], [c.W(5, /ALL/) - 0.05, 0.4], [S(9) + 0.02, 0.18]], talk: c.talk('us', t), seed: 1, sway: 0.06 });
    const aJ = K.act(t, { hits: [[S(1) - 0.02, 0.4], [c.W(1, /SEVEN/) - 0.05, 0.22], [c.W(3, /DESIRE/) - 0.05, 0.2], [S(6) - 0.1, 0.25], [c.W(6, /CLEAN/) - 0.05, 0.18], [c.W(8, /YEAR/) - 0.05, 0.5], [c.W(10, /TOP/) - 0.05, 0.55]], talk: c.talk('jp', t), seed: 2, sway: 0.05 });
    const push = 0.28 * hit;
    const zen = t > S(6) - 0.12 && t < E(8) ? 1 : 0, lift = zen ? 0.35 + 0.1 * Math.sin(t * 2.2) : 0;
    s.us.root.visible = !sh.jp; s.jp.root.visible = !!sh.jp;
    if (!sh.jp) K.poseBall(s.us, { x: US[0] - push, sq: aU.sq, y: lift, z: US[1], mood: ['shock', 'shock', 'angry', 'shock', 'shock', 'happy', 'happy', 'happy', 'happy', 'sad', 'shock'][i], talk: c.talk('us', t), t, look: i === 0 ? { x: 0.85, y: 0.3 } : i === 4 ? { x: 0, y: 0 } : i === 9 ? { x: -0.7, y: -0.4 } : sh.boom ? { x: 0.4, y: 0.8 } : { x: 0, y: 0 }, hop: aU.hop, lean: aU.lean - 0.22 * hit + (zen ? 0.1 * Math.sin(t * 1.8) : 0), blink: i === 7 ? 0.95 : c.blink(t, [1.6, S(4) - 0.15, S(4) + 1.2, S(9) - 0.1]) });
    else K.poseBall(s.jp, { x: JP[0], sq: aJ.sq, hop: aJ.hop, z: JP[1], mood: i === 8 ? 'happy' : 'smug', talk: c.talk('jp', t), t, look: { x: i === 3 || i === 10 ? 0 : -0.5, y: 0 }, lean: aJ.lean + (i === 10 ? -0.16 * smooth(c.W(10, /TOP/), E(10) + 0.1, t) : 0), blink: c.blink(t, [S(1) + 1.2, S(6) + 0.8, S(10) + 0.9]) });
    // desires: item 0 (fries) leaves on bell 2, the rest on the fast bells; all drop back after the last bell
    const out = [B[1] + 0.05, B[2], B[3], B[4]], bk = S(9) - 0.2;
    s.it.forEach((o, k) => { const q = clamp((t - out[k]) / 0.5), r = clamp((t - bk - k * 0.06) / 0.22), b = IT[k]; const gone = q >= 1 && t < bk; o.visible = !gone; const up = t < bk ? q : 1 - r; if (t < bk) { o.position.set(b[0] + (k % 2 ? 2.5 : -2.5) * up, b[1] + 6 * up * up + 0.8 * up, b[2]); o.rotation.z = 7 * up; } else { o.position.set(b[0], 6 * (up * up), b[2]); o.rotation.z = 0; } });
  },
  overlay(t, s, c, sh) {
    const S = c.S, E = c.EN, i = c.lineAt(t), B = this.B; K.snow(t, 0.75, 90);
    if (sh.boom || (sh.back && t < S(9) + 0.4)) { const t0 = E(8) + 0.12; for (const [x, y, d, col] of [[240, 330, 0, '#ffd23f'], [820, 260, 0.12, '#ff5d73'], [540, 180, 0.24, '#7fe0ff'], [160, 620, 0.34, '#9be564'], [930, 560, 0.42, '#ffd23f']]) { const k = (t - t0 - d) / 0.8; if (k <= 0 || k >= 1) continue; ctx.save(); ctx.globalAlpha = 1 - k; ctx.strokeStyle = col; ctx.lineWidth = 9; ctx.lineCap = 'round'; for (let a = 0; a < 14; a++) { const an = a / 14 * 6.283, r1 = 40 + 170 * easeOut(k), r0 = r1 * 0.62; ctx.beginPath(); ctx.moveTo(x + Math.cos(an) * r0, y + Math.sin(an) * r0); ctx.lineTo(x + Math.cos(an) * r1, y + Math.sin(an) * r1); ctx.stroke(); } ctx.restore(); } }
    if (t < 1.6) K.hookText(['THIS BELL STEALS', '*YOUR FRIES*'], { y: 290, size: 116, a: 1 - smooth(1.45, 1.6, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    const st3 = i === 3 && t > c.W(3, /DESIRE/) - 0.4, st8 = sh.boom, endS = i === 10 && t > c.W(10, /TOP/) - 0.5;
    if (t >= 1.6 && !st3 && !st8 && !endS && t < S(10)) { const n = this.num(t, c), l = B.reduce((a, b) => Math.max(a, t >= b ? bump(t, b, 0.25) : 0), 0); K.chip(`BELL ${n} / 108`, 540, 300, { bg: n >= 107 ? '#ffd23f' : '#fff6e0', size: 78, rot: -0.04, s: 1 + 0.16 * l }); }
    if (st3) K.stamp('108 DESIRES', t, c.W(3, /DESIRE/) - 0.4, { y: 300, size: 140, rot: -5, sub: "REAL · JAPAN'S NEW YEAR BELL" });
    if (st8) K.stamp('BELL 108', t, E(8) + 0.05, { y: 420, size: 150, rot: -5, sub: 'THE LAST ONE RINGS IN THE NEW YEAR' });
    if (endS) K.stamp('TOMORROW: BRAZIL', t, c.W(10, /TOP/) - 0.5, { y: 300, size: 108, rot: -5, sub: 'NEW NEIGHBOR EVERY NIGHT' });
  },
  flash(t) { const b = this.B && this.B[this.B.length - 1]; const k = (t - b) * 30; return k >= 0 && k < 3 ? 0.4 : 0; },
};

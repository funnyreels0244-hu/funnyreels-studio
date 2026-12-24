// ny_waves: USA's new neighbors, night 5: Brazil. 0 US underwater | 1 BR the BEACH | 2 US freezing | 3 BR SUMMER | 4 BR white + seven WAVES
// 5 US COTTON SWAB | 6 US normal NEIGHBORS | 7 US wishes for a BIGGER one (turn) | 8 BR you used SEVEN on THAT | 9 US jump ANYTHING | 10 BR not THIS one (giant wave -> 0)
import * as K from '../lib/cb_core.js';
import * as Q from './_street.js';
const { clamp, smooth, easeOut, bump, lerp } = K;
const US = [-0.4, 1.3], BR = [4.6, 1.5], LV = 0.42;
export default {
  look: 2,
  build(c) {
    const S = c.S, E = c.EN; const st = c.set('st', 'street', { variant: 'snow' });
    c.add(st, Q.house({ name: 'USA', door: 0xb22234, wall: 0xdfe6f2, line: 0xb9c4d6 }), -1.4, 0, -1.6); c.add(st, Q.house({ name: 'BRAZIL', door: 0x009739, panel: 0x007a2e, wall: 0xffe27a, line: 0xe6c14e }), 5.0, 0, -1.6);
    const us = c.ball('us'), br = c.ball('br'); const wh = Q.shorts(1, 0xffffff, 0xdfe8f2); us.body.add(wh); K.scarf(us, 0xffffff, 0xeaf1f8); const sc = us.hats && us.hats.scarf; const cap = K.M(new K.THREE.SphereGeometry(1.07, 40, 16, 0, Math.PI * 2, 0, Math.PI * 0.27), K.toon(0xffffff), { outline: 0.035 }); us.body.add(cap); const pom = K.M(new K.THREE.SphereGeometry(0.24, 18, 12), K.toon(0xffffff), { outline: 0.03 }); pom.position.y = 1.2; cap.add(pom); K.scarf(br, 0xff5d8f, 0xffd23f);
    const ice = K.M(new K.THREE.ConeGeometry(0.07, 0.4, 10), K.toon(0xbfe9ff), { outline: 0.015 }); ice.rotation.x = Math.PI; ice.position.set(0, -0.22, 1.05); us.body.add(ice);
    // wave hits: [time it reaches USA, size]
    this.W = [[0.0, 1.15], [E(5) + 0.5, 0.65], [E(5) + 1.05, 0.75], [E(6) + 0.12, 1.0], [E(6) + 0.5, 0.7], [E(6) + 0.88, 0.8], [E(6) + 1.26, 0.9]];
    return { st, us, br, wh, sc, cap, ice, water: c.add(st, Q.water(), 0, LV, 1), palm: c.add(st, Q.palm(), 6.5, 0, 0.4), board: c.add(st, Q.surfboard(), BR[0], LV, BR[1]), sun: c.add(st, Q.sunDisc(), 5.6, 7.0, -3.2), wv: this.W.map(() => c.add(st, Q.wave(5.5), 0, 0, 0)), big: c.add(st, Q.wave(11), 0, 0, 0) };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W; this.T = T; this.S9 = S(8); this.END = EN(10);
    const u = (az, d) => ({ pivot: [US[0], 1.35, US[1]], az, el: 3, d, sy: 1230 }), b = (az, d) => ({ pivot: [BR[0] + 0.15, 1.6, BR[1]], az, el: 3, d, sy: 1230 });
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'st', A: u(-3, 11.6), B: { d: 10.2 }, punch: [{ t: Wd(0, /STREET/) - 0.03, z: 1.07 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'st', br: true, A: b(6, 12.0), B: { d: 10.8 }, snap: true, punch: [{ t: Wd(1, /OCEAN/) - 0.03, z: 1.07 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'st', A: u(2, 9.2), B: { d: 8.0 }, snap: true, punch: [{ t: Wd(2, /DECEMBER/) - 0.03, z: 1.08, kick: 0.05 }] },
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'st', br: true, sun: true, A: { ...b(-6, 14.5), pivot: [BR[0] + 0.3, 2.6, BR[1]], sy: 1080 }, B: { d: 13.2 }, snap: true },
      { t0: S(4) - 0.05, t1: S(5) - 0.38, set: 'st', br: true, sun: true, A: b(4, 10.6), B: { d: 9.6 }, snap: true, punch: [{ t: Wd(4, /waves/) - 0.03, z: 1.06 }] },
      { t0: S(5) - 0.38, t1: EN(5) + 0.04, set: 'st', A: u(0, 9.6), B: { d: 8.0 }, snap: true },
      { t0: EN(5) + 0.04, t1: S(7) - 0.14, set: 'st', jump: true, A: u(-2, 12.6), B: { d: 11.0 }, snap: true, punch: [{ t: Wd(6, /NEIGHBORS/) - 0.03, z: 1.06 }, { t: EN(6) + 0.12, z: 1.05, kick: 0.05 }] },
      { t0: S(7) - 0.14, t1: S(8) - 0.05, set: 'st', fun: true, A: { ...u(4, 10.0), el: 8 }, B: { d: 8.8 }, snap: true, punch: [{ t: Wd(7, /BIGGER/) - 0.03, z: 1.06 }] },
      { t0: S(8) - 0.05, t1: S(9) - 0.2, set: 'st', br: true, dark: true, A: b(0, 10.4), B: { d: 9.0 }, snap: true, punch: [{ t: Wd(8, /SEVEN/) - 0.03, z: 1.07 }] },
      { t0: S(9) - 0.2, t1: EN(10) + 0.62, set: 'st', giant: true, A: { pivot: [US[0], 2.2, US[1] - 0.2], az: 0, el: 0, d: 12.6, sy: 1130 }, B: { d: 14.2 }, snap: true },
      { t0: EN(10) + 0.62, t1: T + 1, set: 'st', sunk: true, noBubble: [10], A: { pivot: [US[0], 1.5, US[1]], az: 0, el: 6, d: 12.4, sy: 1200 }, B: { d: 11.6 }, snap: true },
    ];
  },
  num(t) { return Math.min(6, Math.max(1, this.W.slice(1).filter(w => t >= w[0] - 0.1).length)); },
  shake(t) { let b = 0; for (const [x, z] of this.W) { const d = t - x; if (d > 0 && d < 0.3) b = Math.max(b, 0.1 * z * (1 - d / 0.3)); } const e = t - this.END; if (e > -0.6) b = Math.max(b, 0.05 + 0.12 * clamp((e + 0.6) / 0.9)); return b; },
  pose(t, s, c, sh) {
    const S = c.S, E = c.EN, i = Math.max(0, c.lineAt(t)), T = this.T; s.water.userData.tick(t); const bob = 0.1 * Math.sin(t * 2.6);
    const white = t > S(5) - 0.36, drop = easeOut(clamp((t - (S(5) - 0.36)) / 0.16)); s.wh.visible = white; if (s.sc) s.sc.visible = white; s.cap.visible = white; s.cap.position.y = 2.2 * (1 - drop); s.wh.position.y = 1.6 * (1 - drop); s.ice.visible = i === 2 && !sh.br;
    s.us.root.visible = !sh.br; s.br.root.visible = !!sh.br; s.board.visible = !!sh.br; s.sun.visible = !!sh.sun; if (sh.sun) { s.sun.rotation.z = t * 0.5; s.sun.position.y = lerp(4.5, 7.4, easeOut(clamp((t - S(3)) / 0.45))); }
    const hit = this.W.reduce((a, w) => Math.max(a, t >= w[0] - 0.12 ? bump(t, w[0] - 0.12, 0.42) * w[1] : 0), 0);
    if (!sh.br) K.poseBall(s.us, { x: US[0], z: US[1], y: LV - 0.55 + bob * 0.7 + (i === 5 ? 0.62 : sh.fun ? 0.3 : 0), mood: ['shock', 'shock', 'angry', 'shock', 'shock', sh.jump ? 'shock' : 'sad', t < E(6) + 0.05 ? 'angry' : this.num(t) < 4 ? 'shock' : this.num(t) < 5 ? 'neutral' : 'happy', 'happy', 'happy', t > E(9) - 0.35 ? 'shock' : 'smug', 'shock'][i], talk: c.talk('us', t), t, look: sh.giant && i === 10 ? { x: 0.6, y: 0.9 } : i === 0 ? { x: 0.3, y: 0 } : sh.giant && t > E(9) - 0.35 ? { x: 0.6, y: 0.9 } : sh.jump && i === 5 ? { x: 0.8, y: 0.1 } : { x: 0, y: 0 }, hop: t < 0.3 ? 0.5 : (sh.jump ? (this.num(t) > 4 ? 1.55 : 1.2) * hit : 0) + (sh.fun ? 0.12 : 0), lean: sh.fun ? 0.2 + 0.08 * Math.sin(t * 2.4) : i === 2 ? 0.035 * Math.sin(t * 55) : 0.05 * Math.sin(t * 2.1) + 0.2 * hit, blink: c.blink(t, [S(2) + 0.6, S(5) - 0.1, S(5) + 0.8, S(7) + 0.1]) });
    if (sh.sunk) { // punchline: he floats up feet first
      const q = easeOut(clamp((t - (E(10) + 0.62)) / 0.4)), R0 = 1.05; K.poseBall(s.us, { x: US[0], z: US[1], y: LV - 0.9 + (0.75 + R0 * 1.15) * q + bob, t, mood: 'shock', sq: 0.1 * bump(t, E(10) + 0.62, 0.5), lean: Math.PI + 0.12 * Math.sin(t * 3), look: { x: 0, y: 0 } }); }
    if (sh.br) { const inn = sh.br && i === 1 ? easeOut(clamp((t - (S(1) - 0.05)) / 0.4)) : 1, x = BR[0] + 4 * (1 - inn); K.poseBall(s.br, { x, z: BR[1], y: LV + 0.06 + bob, mood: i === 8 ? 'neutral' : 'happy', talk: c.talk('br', t), t, look: { x: i === 8 ? 0.5 : -0.25, y: i === 8 ? 0.3 : 0 }, lean: 0.09 * Math.sin(t * 2.6 + 0.6), blink: c.blink(t, [S(3) + 0.8, S(4) + 1.4]) }); s.board.position.set(x, LV + 0.04 + bob, BR[1] + 0.25); s.board.rotation.z = 0.09 * Math.sin(t * 2.6 + 0.6); }
    // waves roll in from the right and pass under / over USA
    this.W.forEach(([w, z], k) => { const q = t - w, o = s.wv[k]; o.visible = !sh.br && q > -0.5 && q < 0.75; if (!o.visible) return; o.position.set(US[0] + 0.55 - q * 6.2, LV - 0.45, US[1] - 0.25); o.scale.setScalar(z * 0.92); o.scale.y = z * 0.92 * (1 + 0.08 * Math.sin(t * 9 + k)); });
    const g = clamp((t - (E(9) - 0.55)) / (E(10) + 0.62 - E(9) + 0.55)); s.big.visible = !!sh.giant && g > 0; if (s.big.visible) { const y = easeOut(clamp(g / 0.55)), f = smooth(0.62, 1, g); s.big.scale.set(3.0, 3.6 * y, 1); s.big.position.set(US[0] + 4.6 - 3.8 * f, LV - 0.5, US[1] - 1.2 + 1.2 * f); s.big.rotation.z = 0.05 * Math.sin(t * 5) * (1 - f) + 0.38 * f; s.big.scale.x = 3.0 * (1 + 0.05 * Math.sin(t * 6)); s.big.position.y += 0.18 * Math.sin(t * 5.5) * (1 - f); }
  },
  bubble(i, sh) { return i === 10 ? { yb: 1050, cx: 430, tail: false } : null; },
  under(t, s, c, sh) {
    const S = c.S, E = c.EN;
    if (sh.dark || sh.giant) { const a = sh.dark ? 0.32 * smooth(S(8) + 0.4, E(8), t) : 0.32; K.ctx.save(); K.ctx.fillStyle = `rgba(8,18,52,${a})`; K.ctx.fillRect(0, 0, 1080, 1920); K.ctx.restore(); }
  },
  overlay(t, s, c, sh) {
    const S = c.S, E = c.EN, i = c.lineAt(t); K.snow(t, 0.75, 70);
    if (t < 1.6) K.hookText(['NIGHT 5:', '*BRAZIL MOVES IN*'], { y: 290, size: 108, a: 1 - smooth(1.45, 1.6, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (i === 3 && t > c.W(3, /SUMMER/) - 0.1) K.stamp('SUMMER', t, c.W(3, /SUMMER/) - 0.1, { y: 300, size: 160, rot: -5, sub: 'DECEMBER IN BRAZIL · REAL' });
    if (i === 4 && t > c.W(4, /seven/)) K.stamp('7 WAVES, 7 WISHES', t, c.W(4, /seven/), { y: 300, size: 104, rot: -5, sub: 'REAL BRAZILIAN NEW YEAR TRADITION' });
    if ((sh.jump || sh.fun) && t < S(8)) { const n = this.num(t), l = this.W.slice(1).reduce((a, w) => Math.max(a, t >= w[0] ? bump(t, w[0], 0.25) : 0), 0); K.chip(`WAVE ${n} / 7`, 540, 300, { bg: '#fff6e0', size: 78, rot: -0.04, s: 1 + 0.16 * l }); }
    if ((sh.giant || sh.sunk) && t > E(10) - 0.15) K.stamp('TOMORROW: SCOTLAND', t, E(10) - 0.15, { y: 300, size: 98, rot: -5, sub: "NEW YEAR'S EVE · THE FINALE" });
    if (i === 5) for (let k = 0; k < 2; k++) K.drawSweat(310 + k * 460, 1000 + 60 * clamp((t - S(5)) / 1.2), 1.1);
  },
};

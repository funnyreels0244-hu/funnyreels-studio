// xmas_santanames: 15 s length test. Snowy square, big tree. USA is sure everyone says SANTA; everybody disagrees; asks the viewer.
// 0 US his name is SANTA | 1 EN Father Christmas, ACTUALLY | 2 FR PÈRE NOËL | 3 DE WEIHNACHTSMANN | 4 US ...bless you | 5 IS THIRTEEN of them | 6 US what do YOU call him?
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { clamp, smooth, easeOut, bump } = K;
const POS = { en: [-2.7, 0.2], us: [0, 1.3], de: [2.75, 0.2], fr: [-5.3, -0.9], is: [5.5, -0.7] };
let LAD = 99;
export default {
  build(c) {
    const st = c.set('sq', 'street', { variant: 'snow' });
    c.add(st, P.xmasTree(6.4), 0.3, 0, -4.6); c.add(st, P.present(0.8), -1.7, 0, -3.2, 0.3); c.add(st, P.present(0.6, 0x2f6fd2), 2.1, 0, -3.1, -0.4);
    const b = {}; for (const k of ['us', 'en', 'fr', 'de', 'is']) { b[k] = c.ball(k); }
    K.santaHat(b.us); K.topHat(b.en); K.scarf(b.fr, 0x2156b0, 0xec3d33); K.scarf(b.de, 0x1b1b20, 0xf4c531);
    const lads = Array.from({ length: 12 }, (_, i) => { const l = c.ball('is', { key: 'l' + i, R: 0.42 }); K.santaHat(l); l.noAct = i > 3; return l; });
    return { st, b, lads };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W; LAD = Wd(5, /THIRTEEN/) - 0.15;
    const cl = (k, az, d) => ({ pivot: [POS[k][0], 1.1, POS[k][1]], az, el: 1, d, sy: 1230 });
    const wide = { pivot: [0, 1.2, 0.6], az: 0, el: 3, d: 14.6, sy: 1220 };
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'sq', A: { ...cl('us', 5, 9.6) }, B: { d: 8.4, az: 0 }, punch: [{ t: Wd(0, /SANTA/) - 0.03, z: 1.12 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'sq', A: cl('en', -16, 8.4), B: { d: 7.8 }, snap: true, punch: [{ t: Wd(1, /ACTUALLY/) - 0.03, z: 1.08 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'sq', A: cl('fr', 14, 7.6), B: { d: 7.0 }, snap: true, punch: [{ t: S(2), z: 1.1 }] },
      { t0: S(3) - 0.05, t1: S(4) - 0.35, set: 'sq', A: cl('de', -12, 7.4), B: { d: 5.9 }, snap: true, punch: [{ t: S(3) + 0.05, z: 1.18, kick: 0.07 }] },
      { t0: S(4) - 0.35, t1: S(5) - 0.05, set: 'sq', wet: true, A: cl('us', -3, 7.4), B: { d: 6.8 }, snap: true },
      { t0: S(5) - 0.05, t1: S(6) - 0.3, set: 'sq', lads: true, A: { pivot: [5.2, 1.0, 0], az: 6, el: 7, d: 9.6, sy: 1230 }, B: { d: 12.4 }, snap: true, punch: [{ t: LAD + 0.12, z: 1.08, kick: 0.04 }] },
      { t0: S(6) - 0.3, t1: T - 0.25, set: 'sq', ask: true, A: wide, B: { ...wide, d: 11.4 }, snap: true, punch: [{ t: Wd(6, /YOU/) - 0.03, z: 1.1 }] },
      { t0: T - 0.25, t1: T + 1, set: 'sq', A: { ...cl('us', 5, 9.8) }, B: cl('us', 5, 9.6), snap: true },
    ];
  },
  shake(t) { return 0; },
  pose(t, s, c, sh) {
    const S = c.S, i = Math.max(0, c.lineAt(t)), ask = !!sh.ask;
    const m = { us: ['smug', 'shock', 'shock', 'shock', 'neutral', 'shock', 'neutral'][i], en: ask ? 'smug' : 'smug', fr: ask ? 'angry' : 'happy', de: ask ? 'smug' : 'angry', is: 'happy' };
    for (const k of ['us', 'en', 'fr', 'de', 'is']) { const [x0, z0] = POS[k]; const gx = ask ? { en: -2.2, us: 0, de: 2.25, fr: -1.35, is: 1.5 }[k] : x0, gz = ask ? { en: 0, us: 1.5, de: 0, fr: -2.0, is: -2.1 }[k] : z0;
      s.b[k].root.visible = true; const say = c.talk(k, t), y = ask && (k === 'fr' || k === 'is') ? 1.0 : k === 'is' ? 0.75 * easeOut(clamp((t - LAD) / 0.25)) : 0;
      const start = { en: S(1), fr: S(2), de: S(3), is: S(5) }[k];
      K.poseBall(s.b[k], { x: gx, y, z: gz, mood: m[k], talk: say, t, look: k === 'us' ? (ask || i === 0 ? { x: 0, y: 0 } : { x: 0.8, y: 0.1 }) : ask ? { x: -Math.sign(gx) * 0.7, y: -0.1 } : { x: k === 'de' || k === 'is' ? -0.4 : 0.4, y: 0 }, hop: start ? 0.35 * bump(t, start, 0.3) : 0.35 * bump(t, c.W(0, /SANTA/) - 0.04, 0.3), lean: ask && k === 'us' ? 0.05 * Math.sin(t * 5) : 0, blink: k === 'us' ? Math.max(c.blink(t, [1.4, 9.3]), i === 4 ? bump(t, S(4) - 0.25, 0.22) : 0) : 0 }); }
    s.lads.forEach((l, k) => { const r = Math.floor(k / 4), q = k % 4, a = easeOut(clamp((t - LAD - k * 0.025) / 0.2)); l.root.visible = a > 0.02 && (!!sh.lads || ask) ;
      const x = ask ? (k % 2 ? 1 : -1) * (3.4 + (k % 3) * 0.75) : 3.3 + q * 1.2 + (r % 2) * 0.4, z = ask ? -1.6 - Math.floor(k / 6) * 0.9 : 1.5 - r * 0.2 + (r === 1 ? 0.8 : 0) - (r === 2 ? 2.6 : 0);
      if (l.root.visible) K.poseBall(l, { x, z, mood: 'happy', t, look: { x: -0.3, y: 0.3 }, hop: 0.28 * Math.abs(Math.sin(t * 7 + k)) * a, scale: a }); });
  },
  bubble(i, sh) { return sh.ask ? { yb: 830 } : null; },
  overlay(t, s, c, sh) {
    const S = c.S; K.snow(t, 0.75, 90);
    if (t < 1.4) K.hookText(["WHAT'S HIS", '*REAL NAME?*'], { y: 290, size: 112, a: 1 - smooth(1.25, 1.4, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    const nm = [null, ['FATHER CHRISTMAS', 'ENGLAND'], ['PÈRE NOËL', 'FRANCE'], ['WEIHNACHTSMANN', 'GERMANY'], null, ['13 YULE LADS', 'ICELAND · REAL'], null], i = c.lineAt(t), n = nm[i];
    if (n && !sh.wet && !sh.ask) K.stamp(n[0], t, S(i) + 0.12, { y: 300, size: n[0].length > 13 ? 104 : 128, rot: -5, sub: n[1] });
    if (sh.wet) for (let k = 0; k < 4; k++) K.drawSweat(330 + k * 135, 1010 + (k % 2) * 50 + 60 * clamp((t - sh.t0) / 0.8), 1.0);
    if (sh.ask && t > c.W(6, /YOU/)) K.stamp('YOUR COUNTRY?', t, c.W(6, /YOU/), { y: 380, size: 126, rot: -5, sub: 'WHAT DO YOU CALL HIM' });
  },
  flash(t) { return 0; },
};

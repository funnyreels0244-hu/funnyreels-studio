// xmas_santanames: ~16 s length test. Snowy square. USA is sure the name is SANTA; three countries disagree; the Netherlands ends it twice.
// 0 US his name is SANTA | 1 EN Father Christmas | 2 FR PÈRE NOËL | 3 DE WEIHNACHTSMANN | 4 US Santa's AMERICAN | 5 NL Santa's a DUTCH word
// 6 US I got it from NEW YORK | 7 NL you mean New AMSTERDAM? | 8 US then what IS his name? (-> line 0 answers it)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { clamp, easeOut, smooth, bump } = K;
const POS = { en: [-2.7, 0.2], us: [0, 1.3], de: [2.75, 0.2], fr: [-5.3, -0.9], nl: [2.15, 1.5] };
export default {
  build(c) {
    const st = c.set('sq', 'street', { variant: 'snow' });
    c.add(st, P.xmasTree(6.4), 0.3, 0, -4.6); c.add(st, P.present(0.8), -1.7, 0, -3.2, 0.3); c.add(st, P.present(0.6, 0x2f6fd2), 2.1, 0, -3.1, -0.4);
    const b = {}; for (const k of ['us', 'en', 'fr', 'de', 'nl']) b[k] = c.ball(k);
    K.santaHat(b.us); K.topHat(b.en); K.scarf(b.fr, 0x2156b0, 0xec3d33); K.scarf(b.de, 0x1b1b20, 0xf4c531); K.scarf(b.nl, 0xf07d1a, 0xffa94a);
    return { st, b };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    const cl = (k, az, d) => ({ pivot: [POS[k][0], 1.1, POS[k][1]], az, el: 1, d, sy: 1230 });
    const duo = { pivot: [1.08, 1.1, 1.4], az: 2, el: 2, d: 14.2, sy: 1230 };
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'sq', A: cl('us', 5, 9.6), B: { d: 8.4, az: 0 }, punch: [{ t: Wd(0, /SANTA/) - 0.03, z: 1.12 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'sq', A: cl('en', -16, 8.4), B: { d: 7.8 }, snap: true, punch: [{ t: Wd(1, /ACTUALLY/) - 0.03, z: 1.08 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'sq', A: cl('fr', 14, 7.6), B: { d: 7.0 }, snap: true, punch: [{ t: S(2), z: 1.1 }] },
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'sq', A: cl('de', -12, 7.4), B: { d: 6.2 }, snap: true, punch: [{ t: S(3) + 0.05, z: 1.14, kick: 0.07 }] },
      { t0: S(4) - 0.05, t1: S(5) - 0.38, set: 'sq', A: cl('us', -4, 8.2), B: { d: 7.4 }, snap: true, punch: [{ t: Wd(4, /AMERICAN/) - 0.03, z: 1.1 }] },
      { t0: S(5) - 0.38, t1: S(6) - 0.05, set: 'sq', duo: true, A: duo, B: { d: 13.2 }, snap: true, punch: [{ t: Wd(5, /DUTCH/) - 0.03, z: 1.06 }] },
      { t0: S(6) - 0.05, t1: EN(6) + 0.08, set: 'sq', duo: true, A: { ...cl('us', 3, 7.6), pivot: [0.15, 1.1, 1.3] }, B: { d: 6.4 }, snap: true, punch: [{ t: Wd(6, /NEW/) - 0.03, z: 1.1 }] },
      { t0: EN(6) + 0.08, t1: EN(7) + 0.1, set: 'sq', duo: true, A: { ...cl('nl', -6, 8.2) }, B: { d: 6.8 }, snap: true, punch: [{ t: Wd(7, /AMSTERDAM/) - 0.03, z: 1.12, kick: 0.05 }] },
      { t0: EN(7) + 0.1, t1: T - 0.1, set: 'sq', duo: true, sad: true, A: { ...cl('us', 5, 8.4) }, B: { d: 9.5 }, snap: true },
      { t0: T - 0.1, t1: T + 1, set: 'sq', A: cl('us', 5, 9.6), B: cl('us', 5, 9.6) },
    ];
  },
  pose(t, s, c, sh) {
    const S = c.S, i = Math.max(0, c.lineAt(t)); const pop = easeOut(clamp((t - (S(5) - 0.32)) / 0.22));
    const mood = { us: ['smug', 'shock', 'shock', 'shock', 'angry', 'shock', 'angry', 'shock', 'sad'][i], en: 'smug', fr: 'happy', de: 'angry', nl: 'smug' };
    const start = { en: S(1), fr: S(2), de: S(3) };
    for (const k of ['us', 'en', 'fr', 'de', 'nl']) {
      const [x, z] = POS[k], b = s.b[k]; b.root.visible = k === 'nl' ? !!sh.duo && pop > 0.02 : !(sh.duo && k === 'de'); if (!b.root.visible) continue;
      const look = k === 'us' ? (i === 0 || i === 4 || sh.sad || t > c.T - 0.1 ? { x: 0, y: 0 } : sh.duo ? { x: 0.85, y: 0.05 } : { x: 0.8, y: 0.1 }) : k === 'nl' ? { x: i === 7 && t > c.W(7, /AMSTERDAM/) ? 0 : -0.8, y: 0 } : { x: k === 'de' ? -0.4 : 0.4, y: 0 };
      K.poseBall(b, { x, y: k === 'nl' ? 0 : 0, z, mood: mood[k], talk: c.talk(k, t), t, look, scale: k === 'nl' ? Math.max(0.02, pop) : 1,
        hop: start[k] ? 0.35 * bump(t, start[k], 0.3) : k === 'us' ? 0.35 * Math.max(bump(t, c.W(0, /SANTA/) - 0.04, 0.3), bump(t, c.W(4, /AMERICAN/) - 0.04, 0.3)) : k === 'nl' ? 0.25 * bump(t, S(5) - 0.32, 0.35) : 0,
        lean: sh.duo && k === 'us' && i === 6 ? 0.12 : 0, blink: k === 'us' ? c.blink(t, [1.4, S(5) + 0.9, S(8) - 0.25]) : k === 'nl' ? c.blink(t, [S(5) - 0.05, S(7) - 0.2]) : 0 });
    }
  },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t); K.snow(t, 0.75, 90);
    if (t < 1.4) K.hookText(["WHAT'S HIS", '*REAL NAME?*'], { y: 290, size: 112, a: 1 - smooth(1.25, 1.4, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    const nm = { 1: ['FATHER CHRISTMAS', 'ENGLAND'], 2: ['PÈRE NOËL', 'FRANCE'], 3: ['WEIHNACHTSMANN', 'GERMANY'] }[i];
    if (nm && !sh.duo) K.stamp(nm[0], t, S(i) + 0.12, { y: 300, size: nm[0].length > 13 ? 104 : 128, rot: -5, sub: nm[1] });
    if (i === 5 && t > c.W(5, /DUTCH/)) K.stamp('SINTERKLAAS', t, c.W(5, /DUTCH/), { y: 320, size: 140, rot: -5, sub: 'THE ORIGINAL SANTA CLAUS' });
    if (i === 7 && t > c.W(7, /AMSTERDAM/) && !sh.sad) K.stamp('NEW AMSTERDAM', t, c.W(7, /AMSTERDAM/), { y: 320, size: 112, rot: -5, sub: "NEW YORK'S NAME UNTIL 1664" });
  },
};

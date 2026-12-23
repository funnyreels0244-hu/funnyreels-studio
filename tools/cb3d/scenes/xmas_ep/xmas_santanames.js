// xmas_santanames v3: ~17 s length test. Snowy square. USA claims Santa, then hamburgers, then New York, and loses all three.
// 0 US his name is SANTA | 1 FR PÈRE NOËL | 2 DE WEIHNACHTSMANN | 3 US Santa's AMERICAN! Like hamburgers! | 4 DE HAMBURG. Germany. Nice try.
// 5 NL also, Santa's DUTCH | 6 US he's from NEW YORK | 7 NL New AMSTERDAM. You're welcome. | 8 US ...fine. What's his REAL name? (-> line 0 answers)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
import * as THREE from 'three';
const { clamp, easeOut, smooth, bump, M, toon } = K;
const POS = { us: [0, 1.3], de: [-2.2, 1.0], fr: [-5.3, -0.9], nl: [2.2, 1.35] };
function burger() {
  const g = new THREE.Group(); const lay = (r, h, y, c, sy = 1) => { const m = M(new THREE.CylinderGeometry(r, r, h, 28), toon(c), { outline: 0.02 }); m.position.y = y; m.scale.y = sy; g.add(m); };
  lay(0.5, 0.16, 0.08, 0xd9923b); lay(0.55, 0.07, 0.2, 0x5fae3c); lay(0.5, 0.14, 0.3, 0x5a2f1a); lay(0.54, 0.05, 0.4, 0xf4bf2a);
  const top = M(new THREE.SphereGeometry(0.52, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xe0a04a), { outline: 0.02 }); top.scale.y = 0.72; top.position.y = 0.43; g.add(top);
  for (let i = 0; i < 9; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.03, 8, 6), toon(0xfff3d6)); const a = i * 2.4, r = 0.1 + (i % 3) * 0.13; s.position.set(Math.cos(a) * r, 0.43 + 0.374 * Math.sqrt(1 - (r / 0.52) ** 2) + 0.005, Math.sin(a) * r); g.add(s); }
  return g;
}
export default {
  build(c) {
    const st = c.set('sq', 'street', { variant: 'snow' });
    c.add(st, P.xmasTree(6.4), 0.3, 0, -4.6); c.add(st, P.present(0.8), -1.7, 0, -3.2, 0.3); c.add(st, P.present(0.6, 0x2f6fd2), 2.1, 0, -3.1, -0.4);
    const b = {}; for (const k of ['us', 'fr', 'de', 'nl']) b[k] = c.ball(k);
    K.santaHat(b.us); K.scarf(b.fr, 0x2156b0, 0xec3d33); K.scarf(b.de, 0x1b1b20, 0xf4c531); K.scarf(b.nl, 0xf07d1a, 0xffa94a);
    return { st, b, bg: c.add(st, burger(), 0, 0, 0, 0, 1.15) };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    const cl = (k, az, d) => ({ pivot: [POS[k][0], 1.1, POS[k][1]], az, el: 1, d, sy: 1230 });
    const de0 = { pivot: [-2.2, 1.1, 1.0], az: -10, el: 1, d: 7.4, sy: 1230 };
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'sq', A: cl('us', 5, 9.6), B: { d: 8.4, az: 0 }, solo: true, punch: [{ t: Wd(0, /SANTA/) - 0.03, z: 1.12 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'sq', A: cl('fr', 14, 7.6), B: { d: 7.0 }, solo: true, snap: true, punch: [{ t: S(1), z: 1.1 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'sq', A: de0, B: { d: 6.2 }, snap: true, punch: [{ t: S(2) + 0.05, z: 1.14, kick: 0.07 }] },
      { t0: S(3) - 0.05, t1: EN(3) + 0.1, set: 'sq', burger: true, A: { ...cl('us', -3, 10.4), pivot: [0.25, 1.1, 1.3] }, B: { d: 9.6 }, snap: true, punch: [{ t: Wd(3, /AMERICAN/) - 0.03, z: 1.08 }] },
      { t0: EN(3) + 0.1, t1: S(5) - 0.22, set: 'sq', burger: true, A: { pivot: [-1.15, 1.1, 1.2], az: -2, el: 2, d: 13.6, sy: 1230 }, B: { d: 12.0 }, snap: true, punch: [{ t: Wd(4, /HAMBURG/) - 0.03, z: 1.08 }] },
      { t0: S(5) - 0.22, t1: S(6) - 0.05, set: 'sq', duo: true, noBubble: [4], A: { pivot: [1.1, 1.1, 1.3], az: 2, el: 2, d: 14.0, sy: 1230 }, B: { d: 13.0 }, snap: true, punch: [{ t: Wd(5, /DUTCH/) - 0.03, z: 1.06 }] },
      { t0: S(6) - 0.05, t1: EN(6) + 0.08, set: 'sq', duo: true, A: { ...cl('us', 3, 7.6), pivot: [0.15, 1.1, 1.3] }, B: { d: 6.4 }, snap: true, punch: [{ t: Wd(6, /NEW/) - 0.03, z: 1.1 }] },
      { t0: EN(6) + 0.08, t1: EN(7) + 0.1, set: 'sq', duo: true, A: cl('nl', -6, 8.2), B: { d: 6.9 }, snap: true, punch: [{ t: Wd(7, /AMSTERDAM/) - 0.03, z: 1.1, kick: 0.05 }] },
      { t0: EN(7) + 0.1, t1: T - 0.1, set: 'sq', duo: true, sad: true, noBubble: [7], A: { ...cl('us', 0, 8.2) }, B: { d: 13.4 }, snap: true },
      { t0: T - 0.1, t1: T + 1, set: 'sq', solo: true, A: cl('us', 5, 9.6), B: cl('us', 5, 9.6) },
    ];
  },
  pose(t, s, c, sh) {
    const S = c.S, i = Math.max(0, c.lineAt(t)); const pop = easeOut(clamp((t - (S(5) - 0.2)) / 0.2));
    const mood = { us: ['smug', 'shock', 'shock', 'happy', 'shock', 'shock', 'angry', 'shock', 'sad'][i], fr: 'happy', de: i === 2 ? 'angry' : 'smug', nl: 'smug' };
    for (const k of ['us', 'fr', 'de', 'nl']) {
      const [x, z] = POS[k], b = s.b[k]; b.root.visible = k === 'us' ? true : k === 'nl' ? !!sh.duo && pop > 0.02 : k === 'de' ? !sh.solo && !(sh.burger && i === 3) : !sh.burger && !sh.duo; if (!b.root.visible) continue;
      const look = k === 'us' ? (i === 0 || i === 3 || sh.sad || sh.solo ? { x: 0, y: 0 } : i === 4 ? { x: -0.85, y: 0 } : { x: 0.85, y: 0.05 }) : k === 'nl' ? { x: i === 7 ? 0 : -0.8, y: 0 } : k === 'de' ? { x: i === 2 ? 0 : 0.7, y: i === 4 ? -0.15 : 0 } : { x: 0.4, y: 0 };
      K.poseBall(b, { x, z, mood: mood[k], talk: c.talk(k, t), t, look, scale: k === 'nl' ? Math.max(0.02, pop) : 1,
        hop: k === 'fr' ? 0.35 * bump(t, S(1), 0.3) : k === 'de' ? 0.35 * bump(t, S(2), 0.3) : k === 'us' ? 0.35 * Math.max(bump(t, c.W(0, /SANTA/) - 0.04, 0.3), bump(t, c.W(3, /AMERICAN/) - 0.04, 0.3)) : 0.25 * bump(t, S(5) - 0.2, 0.35),
        lean: k === 'us' && i === 6 ? 0.12 : k === 'de' && i === 4 ? -0.1 : 0, blink: k === 'us' ? c.blink(t, [1.4, S(4) - 0.2, S(8) - 0.25]) : k === 'nl' ? c.blink(t, [S(7) - 0.2]) : k === 'de' ? c.blink(t, [S(4) - 0.22]) : 0 });
    }
    // the hamburger USA waves around: up on "hamburgers", frozen while Germany stares at it
    const h = easeOut(clamp((t - (c.W(3, /hamburgers/) - 0.15)) / 0.18)); s.bg.visible = !!sh.burger && h > 0.02;
    const wv = i === 3 ? 0.12 * Math.sin(t * 13) : 0; s.bg.position.set(i === 3 ? 1.0 : -0.98, (i === 3 ? 0.0 : 0.25) + 0.55 * h + wv, 2.15); s.bg.rotation.set(0.22, t * 0.3, i === 3 ? wv : 0.05);
  },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t); K.snow(t, 0.75, 90);
    if (t < 1.4) K.hookText(["WHAT'S HIS", '*REAL NAME?*'], { y: 290, size: 112, a: 1 - smooth(1.25, 1.4, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    const nm = { 1: ['PÈRE NOËL', 'FRANCE'], 2: ['WEIHNACHTSMANN', 'GERMANY'] }[i];
    if (nm) K.stamp(nm[0], t, S(i) + 0.12, { y: 300, size: nm[0].length > 13 ? 104 : 128, rot: -5, sub: nm[1] });
    if (i === 5 && t > c.W(5, /DUTCH/)) K.stamp('SINTERKLAAS', t, c.W(5, /DUTCH/), { y: 320, size: 140, rot: -5, sub: 'THE ORIGINAL SANTA CLAUS' });
    if (i === 7 && t > c.W(7, /AMSTERDAM/) && !sh.sad) K.stamp('NEW AMSTERDAM', t, c.W(7, /AMSTERDAM/), { y: 320, size: 112, rot: -5, sub: "NEW YORK'S NAME UNTIL 1664" });
  },
};

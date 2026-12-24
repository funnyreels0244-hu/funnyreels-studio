// xmas_scone1: "The Christmas Day heist" (Fri Dec 25, part 1 of 2). Courtroom, Judge FRANCE (wig). ENGLAND vs SCOTLAND.
// 0 EN robbed my church on Christmas | 1 SCO my rock, 1296 | 2 EN police caught you | 3 SCO we were on a DATE | 4 FR as France, I respect this
// 5 EN just give me my rock | 6 SCO it's in two bits (TWIST) | 7 EN you BROKE it | 8 FR ruling | 9 EN I APPEAL, tomorrow (loop + reason to follow)
import * as K from '../lib/cb_core.js';
import * as H from './_heist.js';
const { clamp, smooth, easeOut, bump, THREE } = K;
const { EN, SC, JD } = H; let GAV = 99, BRK = 99, DATE = 99;
export default {
  build(c) {
    const ct = c.set('court', 'court', { xmas: true });
    const card = c.add(ct, H.heistCard(), 0.1, 2.35, -1.5), st1 = c.add(ct, H.stone(), 0, 0, 0);
    const fr = c.ball('fr', { R: 1.1 }); K.judgeWig(fr);
    return { ct, card, st1, fr, en: c.ball('en'), sco: c.ball('sco') };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W; GAV = S(8) - 0.18; BRK = Wd(6, /two/) - 0.05; DATE = Wd(3, /told/);
    const two = { pivot: [0, 1.25, 0.7], az: 4, el: 0, d: 14.2, sy: 1230 };
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'court', nofr: true, A: two, B: { az: -1, d: 13.2 }, punch: [{ t: Wd(0, /CHRISTMAS/) - 0.03, z: 1.09, d: 0.4 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'court', nofr: true, A: { pivot: [SC[0], 1.15, SC[1]], az: -14, el: -4, d: 8.0, sy: 1230 }, B: { d: 7.3 }, snap: true, punch: [{ t: Wd(1, /MY/) - 0.02, z: 1.12 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'court', nofr: true, card: 'cop', A: { pivot: [0.1, 2.35, -1.5], az: 5, el: 1, d: 10.4, sy: 850 }, B: { d: 9.7, az: 1 }, snap: true, punch: [{ t: Wd(2, /RIGHT/) - 0.03, z: 1.07, d: 0.4 }] },
      { t0: S(3) - 0.05, t1: DATE, set: 'court', nofr: true, A: { pivot: [SC[0], 1.0, SC[1]], az: -6, el: 4, d: 7.6, sy: 1230 }, B: { d: 7.2 }, snap: true },
      { t0: DATE, t1: S(4) - 0.3, set: 'court', nofr: true, card: 'date', A: { pivot: [0.1, 2.35, -1.5], az: -5, el: 0, d: 9.4, sy: 850 }, B: { d: 8.2, az: 0 }, snap: true, punch: [{ t: Wd(3, /DATE/) - 0.03, z: 1.1 }] },
      { t0: S(4) - 0.3, t1: S(5) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.4, -4.2], az: 7, el: -5, d: 8.6, sy: 1060, roll: 4 }, B: { d: 7.6, roll: 1 }, snap: true },
      { t0: S(5) - 0.05, t1: S(6) - 0.4, set: 'court', nofr: true, A: { pivot: [0, 1.25, 0.7], az: 14, el: 3, d: 13.4, sy: 1230 }, B: { d: 12.6, az: 10 }, snap: true },
      { t0: S(6) - 0.4, t1: S(7) - 0.05, set: 'court', nofr: true, rock: true, A: { pivot: [0.95, 0.95, 1.2], az: -8, el: 9, d: 9.4, sy: 1200 }, B: { d: 8.4 }, snap: true, punch: [{ t: BRK, z: 1.12, kick: 0.07 }] },
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'court', nofr: true, A: { pivot: [EN[0], 1.0, EN[1]], az: -2, el: 0, d: 6.6, sy: 1210 }, B: { d: 5.8 }, snap: true, punch: [{ t: Wd(7, /BROKE/) - 0.03, z: 1.15, kick: 0.05 }] },
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'court', ruling: true, A: { pivot: [0, 2.6, -1.2], az: 0, el: 14, d: 15.6, sy: 900 }, B: { d: 14.4 }, snap: true, punch: [{ t: Wd(8, /Scotland/) - 0.03, z: 1.06, d: 0.5 }] },
      { t0: S(9) - 0.05, t1: T - 0.35, set: 'court', nofr: true, appeal: true, A: { pivot: [EN[0], 1.05, EN[1]], az: 10, el: -4, d: 9.4, sy: 1300 }, B: { d: 8.0, az: 4 }, snap: true, punch: [{ t: Wd(9, /APPEAL/) - 0.03, z: 1.12, kick: 0.05 }] },
      { t0: T - 0.35, t1: T + 1, set: 'court', nofr: true, A: { ...two, d: 14.0 }, B: two, snap: true },
    ];
  },
  shake(t) { return H.gavelShake(t, [GAV, BRK]); },
  pose(t, s, c, sh) {
    const S = c.S, i = Math.max(0, c.lineAt(t)), hide = sh.judge || sh.card;
    s.en.root.visible = s.sco.root.visible = !hide; s.fr.root.visible = !sh.nofr; s.card.visible = !!sh.card; if (sh.card) s.card.userData.mode(sh.card);
    s.card.rotation.z = 0.015 * Math.sin(t * 2.2);
    const up = i === 8, end = i === 9;
    const mE = ['angry', 'shock', 'smug', 'smug', 'shock', 'neutral', 'shock', 'shock', 'shock', 'angry'][i], mS = ['smug', 'angry', 'nervous', 'happy', 'happy', 'nervous', 'nervous', 'nervous', 'happy', 'smug'][i];
    K.poseBall(s.en, { x: EN[0], z: EN[1], yaw: up || end ? 0 : 0.35, mood: mE, talk: c.talk('en', t), t, look: up ? { x: 0.3, y: 0.9 } : end ? { x: 0, y: 0 } : { x: 0.8, y: 0 }, lean: i === 0 ? 0.12 : 0, hop: 0.4 * bump(t, c.W(0, /robbed/), 0.3) + 0.45 * bump(t, c.W(7, /BROKE/) - 0.05, 0.3) + 0.4 * bump(t, c.W(9, /APPEAL/) - 0.05, 0.32), blink: c.blink(t, [3.1, 10.4, 17.2]) });
    K.poseBall(s.sco, { x: SC[0], z: SC[1], yaw: up ? 0 : -0.3, mood: mS, talk: c.talk('sco', t), t, look: up ? { x: -0.3, y: 0.9 } : i === 5 || i === 0 ? { x: 0.9, y: 0.1 } : { x: -0.7, y: 0 }, hop: 0.35 * bump(t, c.W(1, /MY/) - 0.05, 0.3) + (up ? 0.3 * Math.abs(Math.sin((t - S(8)) * 7)) * smooth(c.W(8, /Scotland/), c.W(8, /Scotland/) + 0.2, t) : 0), lean: i === 5 ? 0.12 : 0, blink: c.blink(t, [5.2, 13.8, 21.5]) });
    K.poseBall(s.fr, { x: JD[0], y: JD[1], z: JD[2], mood: i === 4 ? 'happy' : i === 8 ? 'smug' : 'neutral', talk: c.talk('fr', t), t, look: { x: 0, y: -0.35 }, lean: i === 4 ? 0.1 * Math.sin(t * 2.4) : 0, sq: -0.08 * bump(t, GAV, 0.2) });
    // the stone: hidden behind Scotland, then in front of everyone in two bits
    const out = smooth(S(6) - 0.4, S(6) - 0.05, t); s.st1.visible = !hide && !(sh.appeal || i === 1 || i === 7);
    if (i < 6 && t < S(6) - 0.4) { s.st1.position.set(0.05, 0, -0.75); s.st1.rotation.y = -0.12; s.st1.scale.setScalar(1.25); } else { s.st1.position.set(0.55, 0, 2.1 + 0.2 * (1 - out)); s.st1.rotation.y = -0.1; s.st1.scale.setScalar(0.82); }
    s.st1.userData.split(easeOut(clamp((t - BRK) / 0.22)));
    if (t > T_(c) - 0.35) { s.st1.position.set(0.05, 0, -0.75); s.st1.rotation.y = -0.12; s.st1.scale.setScalar(1.25); s.st1.userData.split(0); }
    s.ct.userData.gavel.rotation.x = H.gavelRot(t, [GAV]);
  },
  bubble(i, sh) {
    if (i === 7) return { yb: 330, cx: 540 };
    if (sh.judge) return { yb: 1480 }; if (sh.card) return { yb: 1440, cx: 540 }; if (sh.ruling) return { yb: 770, cx: 540 }; return null;
  },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (t < 1.6) K.hookText(['THE CHRISTMAS', '*DAY HEIST*'], { y: 400, size: 108, a: 1 - smooth(1.45, 1.6, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t > c.W(0, /CHRISTMAS/) && t < S(1) - 0.05 && t > 1.6) K.stamp('TRUE STORY', t, Math.max(1.6, c.W(0, /CHRISTMAS/)), { y: 430, size: 120, rot: -6 });
    if (i === 1 && t > c.W(1, /stole/)) K.stamp('ALSO TRUE', t, c.W(1, /stole/), { y: 400, size: 130, rot: -6, sub: 'AN ENGLISH KING TOOK IT FROM SCOTLAND' });
    if (sh.card === 'cop') K.chip('WESTMINSTER ABBEY · 4 AM', 540, 330, { bg: '#142149', fg: '#fff', size: 48, rot: -0.03 });
    if (sh.card === 'date') K.stamp('TRUE STORY', t, DATE + 0.1, { y: 360, size: 120, rot: -5, sub: '1950 · HE LET THEM GO' });
    if (sh.rock && t > BRK) { K.burst(560, 1500, clamp((t - BRK) / 0.5), 'CRACK!', { s: 0.9 }); }
    if (sh.ruling && t > c.W(8, /jail/)) K.stamp('NOBODY WAS PROSECUTED', t, c.W(8, /jail/), { y: 905, size: 72, rot: -4, sub: 'REAL LIFE, 1951' });
    if (sh.appeal && t > c.W(9, /Tomorrow/)) K.stamp('PART 2 TOMORROW', t, c.W(9, /Tomorrow/), { y: 340, size: 126, rot: -5, sub: 'ENGLAND APPEALS' });
    if (!sh.judge && !sh.card) { if (i === 0 || i === 9) K.symbolsFor(s.en, 'angry', t); if (i === 7) K.symbolsFor(s.en, 'shock', t); }
  },
  flash(t) { for (const g of [GAV, BRK]) { const k = (t - g) * 30; if (k >= 0 && k < 2) return 0.3; } return 0; },
};
const T_ = c => c.T;

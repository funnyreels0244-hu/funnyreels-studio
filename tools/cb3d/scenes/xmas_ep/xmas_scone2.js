// xmas_scone2: "England appeals the Christmas heist" (Sat Dec 26, part 2 of 2). Courtroom, Judge FRANCE. ENGLAND vs SCOTLAND.
// 0 EN I APPEAL | 1 SCO gave it back | 2 EN so it's mine | 3 FR Scotland wins | 4 EN haven't even STARTED | 5 SCO cheers, mate | 6 EN best mates since 1295 (TWIST)
// 7 FR we were young | 8 SCO you gave me the rock, 1996 | 9 EN being polite | 10 FR final ruling | 11 SCO appeal again | 12 EN I APPEAL (loop)
import * as K from '../lib/cb_core.js';
import * as H from './_heist.js';
const { clamp, smooth, easeOut, bump } = K;
const { EN, SC, JD } = H; let G1 = 99, G2 = 99, SLAM = 99, PHO = 99, MUS = 99;
export default {
  build(c) {
    const ct = c.set('court', 'court', { xmas: true });
    const pap = c.add(ct, H.papers(), 0, 0, 0), pho = c.add(ct, H.friendsPhoto(), 0.1, 2.4, -1.5), mus = c.add(ct, H.museumCard(), 0.1, 2.35, -1.5), rock = c.add(ct, H.stone(), 0, 0, 0);
    const fr = c.ball('fr', { R: 1.1 }); K.judgeWig(fr);
    return { ct, pap, pho, mus, rock, fr, en: c.ball('en'), sco: c.ball('sco') };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W; SLAM = Wd(0, /APPEAL/) - 0.03; G1 = S(3) - 0.18; G2 = S(10) - 0.18; PHO = Wd(6, /two/) + 0.15; MUS = Wd(10, /England/);
    const two = { pivot: [0, 1.25, 0.7], az: -5, el: 0, d: 14.0, sy: 1230 };
    return [
      { t0: 0, t1: S(1) - 0.05, set: 'court', nofr: true, A: two, B: { az: 0, d: 12.8 }, punch: [{ t: SLAM, z: 1.12, kick: 0.05 }] },
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'court', nofr: true, A: { pivot: [SC[0], 1.1, SC[1]], az: -10, el: -4, d: 7.8, sy: 1230 }, B: { d: 7.0 }, snap: true, punch: [{ t: Wd(1, /BACK/) - 0.02, z: 1.12 }] },
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'court', nofr: true, A: { pivot: [EN[0], 1.0, EN[1]], az: 24, el: 4, d: 8.8, sx: 480, sy: 1230 }, B: { d: 8.0, az: 18 }, snap: true, punch: [{ t: Wd(2, /MINE/) - 0.02, z: 1.08 }] },
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.4, -4.2], az: -8, el: -6, d: 8.6, sy: 1060, roll: -6 }, B: { d: 8.0, roll: -3 }, snap: true },
      { t0: S(4) - 0.05, t1: S(5) - 0.3, set: 'court', nofr: true, A: { pivot: [EN[0], 1.0, EN[1]], az: -2, el: 0, d: 6.4, sy: 1210 }, B: { d: 5.7 }, snap: true, punch: [{ t: Wd(4, /STARTED/) - 0.03, z: 1.14, kick: 0.05 }] },
      { t0: S(5) - 0.3, t1: S(6) - 0.05, set: 'court', wink: true, A: { pivot: [0.7, 2.5, -1.4], az: -12, el: 5, d: 13.6, sy: 1010 }, B: { d: 12.6 }, snap: true },
      { t0: S(6) - 0.05, t1: PHO, set: 'court', nofr: true, A: { pivot: [EN[0], 1.05, EN[1]], az: 12, el: -5, d: 7.6, sy: 1230 }, B: { d: 7.0 }, snap: true, punch: [{ t: Wd(6, /Objection/) - 0.02, z: 1.14 }] },
      { t0: PHO, t1: Wd(6, /1295/) - 0.05, set: 'court', nofr: true, card: 'pho', A: { pivot: [0.1, 2.4, -1.5], az: 14, el: 0, d: 10.4, sy: 800, roll: 5 }, B: { d: 8.6, az: 2, roll: 0 }, snap: true, punch: [{ t: PHO, z: 1.0, kick: 0.12 }] },
      { t0: Wd(6, /1295/) - 0.05, t1: S(7) - 0.35, set: 'court', nofr: true, card: 'pho', A: { pivot: [0.1, 2.55, -1.5], az: -9, el: 2, d: 7.4, sy: 860, roll: -5 }, B: { d: 6.6, az: -3, roll: -2 }, snap: true, punch: [{ t: Wd(6, /1295/) - 0.03, z: 1.06, kick: 0.06 }] },
      { t0: S(7) - 0.35, t1: S(8) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.4, -4.2], az: 3, el: -2, d: 7.4, sy: 1060 }, B: { d: 6.6 }, snap: true },
      { t0: S(8) - 0.05, t1: S(9) - 0.3, set: 'court', nofr: true, rock: true, A: { pivot: [0.9, 1.0, 1.0], az: -14, el: 5, d: 10.4, sy: 1210 }, B: { d: 9.4, az: -9 }, snap: true, punch: [{ t: Wd(8, /1996/) - 0.03, z: 1.07, d: 0.4 }] },
      { t0: S(9) - 0.3, t1: S(10) - 0.05, set: 'court', nofr: true, A: { pivot: [EN[0], 1.0, EN[1]], az: 6, el: 9, d: 6.8, sy: 1230 }, B: { d: 6.2 }, snap: true },
      { t0: S(10) - 0.05, t1: MUS, set: 'court', ruling: true, A: { pivot: [0, 2.6, -1.2], az: 0, el: 14, d: 15.4, sy: 900 }, B: { d: 14.6 }, snap: true },
      { t0: MUS, t1: S(11) - 0.05, set: 'court', nofr: true, card: 'mus', A: { pivot: [0.1, 2.35, -1.5], az: -5, el: 0, d: 8.2, sy: 850 }, B: { d: 7.4, az: 0 }, snap: true, punch: [{ t: Wd(10, /ONLY/) - 0.03, z: 1.06, d: 0.4 }] },
      { t0: S(11) - 0.05, t1: S(12) - 0.05, set: 'court', nofr: true, last: true, A: { pivot: [0.15, 1.2, 0.7], az: -12, el: 3, d: 12.6, sy: 1230 }, B: { d: 11.8, az: -7 }, snap: true, punch: [{ t: Wd(11, /AGAIN/) - 0.03, z: 1.07 }] },
      { t0: S(12) - 0.05, t1: T - 0.16, set: 'court', nofr: true, A: { pivot: [EN[0] + 0.45, 1.05, EN[1]], az: -5, el: -3, d: 9.2, sy: 1220 }, B: { d: 7.6 }, snap: true, punch: [{ t: Wd(12, /APPEAL/) - 0.02, z: 1.16, kick: 0.07 }] },
      { t0: T - 0.16, t1: T + 1, set: 'court', nofr: true, A: { ...two, d: 14.1 }, B: two, snap: true },
    ];
  },
  shake(t) { return H.gavelShake(t, [G1, G2]); },
  pose(t, s, c, sh) {
    const S = c.S, i = Math.max(0, c.lineAt(t)), hide = sh.judge || sh.card;
    s.en.root.visible = s.sco.root.visible = !hide; s.fr.root.visible = !sh.nofr; s.pho.visible = sh.card === 'pho'; s.mus.visible = sh.card === 'mus';
    for (const b of [s.pho, s.mus]) b.rotation.z = -0.03 + 0.015 * Math.sin(t * 2.2);
    { const q = t - PHO, w = q > 0 ? Math.exp(-q * 5) : 0; s.pho.rotation.z += 0.16 * w * Math.sin(q * 22) + 0.03 * Math.sin(t * 5.5); s.pho.position.y = 2.4 + 0.05 * Math.sin(t * 5.5); const h = 1 + 0.05 * bump(t, c.W(6, /1295/) - 0.03, 0.3); s.pho.scale.setScalar(h); }
    const up = i === 3 || i === 10 || sh.wink;
    const mE = ['angry', 'shock', 'smug', 'shock', 'shock', 'neutral', 'angry', 'smug', 'shock', 'nervous', 'sad', 'shock', 'angry'][i], mS = ['smug', 'angry', 'nervous', 'happy', 'happy', 'happy', 'nervous', 'nervous', 'smug', 'happy', 'happy', 'smug', 'smug'][i];
    K.poseBall(s.en, { x: EN[0], z: EN[1], yaw: up ? 0 : 0.35, mood: mE, talk: c.talk('en', t), t, look: up ? { x: 0.3, y: 0.9 } : i === 9 ? { x: -0.7, y: 0.2 } : { x: 0.8, y: 0 }, hop: 0.45 * bump(t, SLAM - 0.05, 0.3) + 0.45 * bump(t, c.W(4, /STARTED/) - 0.05, 0.3) + 0.4 * bump(t, S(6), 0.3) + 0.5 * bump(t, c.W(12, /APPEAL/) - 0.05, 0.32), sq: i === 9 ? -0.09 * smooth(S(9), S(9) + 0.4, t) : 0, blink: c.blink(t, [4.6, 12.2, 22.4]) });
    K.poseBall(s.sco, { x: SC[0], z: SC[1], yaw: up ? 0 : -0.3, mood: mS, talk: c.talk('sco', t), t, look: up ? { x: -0.4, y: 0.9 } : { x: -0.75, y: 0 }, hop: 0.35 * bump(t, c.W(1, /BACK/) - 0.05, 0.3), lean: i === 11 ? -0.1 : 0, blink: Math.max(c.blink(t, [2.4, 15.1, 24.0]), sh.last ? bump(t, c.W(11, /AGAIN/) + 0.25, 0.3) : 0) });
    K.poseBall(s.fr, { x: JD[0], y: JD[1], z: JD[2], mood: i === 7 ? 'nervous' : i === 3 || i === 10 ? 'smug' : 'happy', talk: c.talk('fr', t), t, look: i === 7 ? { x: 0.8, y: 0.2 } : sh.wink ? { x: 0.4, y: -0.4 } : { x: 0, y: -0.35 }, blink: sh.wink ? bump(t, S(5) + 0.45, 0.35) : c.blink(t, [9.4]), sq: -0.08 * (bump(t, G1, 0.2) + bump(t, G2, 0.2)) });
    const SL = i === 12 ? c.W(12, /APPEAL/) - 0.03 : SLAM; s.pap.visible = !hide && (i === 0 || i === 12); s.pap.position.set(EN[0] + 1.0, 2.55 - 1.35 * easeOut(clamp((t - SL) / 0.12)), EN[1] + 0.75); s.pap.rotation.set(0, 0.1, 0.08);
    const k = smooth(S(8) - 0.05, S(8) + 0.45, t); s.rock.visible = !hide; s.rock.scale.setScalar(0.72);
    s.rock.position.set(i >= 8 ? K.lerp(-0.9, 1.35, k) : i === 2 ? EN[0] + 0.15 : 0.0, 0, i >= 8 || i === 2 ? 2.2 : -1.0); s.rock.rotation.y = -0.1;
    s.ct.userData.gavel.rotation.x = H.gavelRot(t, [G1, G2]);
  },
  bubble(i, sh) { if (sh.judge) return { yb: 1480 }; if (i === 1) return { yb: 700 }; if (sh.card === 'pho') return { yb: 1690, cx: 540 }; if (sh.card) return { yb: 1440, cx: 540 }; if (sh.ruling) return { yb: 770, cx: 540 }; return null; },
  overlay(t, s, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (t < 1.6) K.hookText(['ENGLAND APPEALS', 'THE *CHRISTMAS HEIST*'], { y: 400, size: 98, a: 1 - smooth(1.45, 1.6, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (i === 1 && t > c.W(1, /BACK/)) K.stamp('APRIL 1951', t, c.W(1, /BACK/), { y: 270, size: 130, rot: -6, sub: 'LEFT IT AT AN ABBEY IN SCOTLAND' });
    if (sh.judge && i === 3) K.stamp('CASE CLOSED', t, S(3) + 0.1, { y: 420, size: 120, rot: -5, sub: 'SIX SECONDS IN' });
    if (sh.card === 'pho' && t > c.W(6, /1295/)) K.stamp('THE AULD ALLIANCE', t, c.W(6, /1295/), { y: 300, size: 100, rot: -5, sub: 'FRANCE + SCOTLAND · REAL TREATY' });
    if (sh.rock && t > c.W(8, /1996/)) K.stamp('1996', t, c.W(8, /1996/), { y: 400, size: 150, rot: -6, sub: 'OFFICIALLY BACK IN SCOTLAND' });
    if (sh.last && t > S(11) + 0.2) K.stamp('WHOSE ROCK?', t, S(11) + 0.35, { y: 360, size: 140, rot: -5, sub: 'ENGLAND OR SCOTLAND' });
    if (!hideSym(sh)) { if (i === 0 || i === 6 || i === 12) K.symbolsFor(s.en, 'angry', t); if (i === 4) K.symbolsFor(s.en, 'shock', t); }
  },
  flash(t) { for (const g of [G1, G2]) { const k = (t - g) * 30; if (k >= 0 && k < 2) return 0.3; } const q = (t - PHO) * 30; return q >= 0 && q < 4 ? 0.75 * (1 - q / 4) : 0; },
};
const hideSym = sh => sh.judge || sh.card;

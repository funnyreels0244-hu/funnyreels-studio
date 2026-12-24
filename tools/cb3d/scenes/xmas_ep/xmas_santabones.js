// xmas_santabones — "TURKEY vs ITALY: SANTA COUNTRY COURT". Courtroom, Judge Finland in a Santa hat, a CLOSED gold box
// (never opened, no bones ever shown). Lines: 0 TR give back Santa | 1 IT rescued 1087 (ship) | 2 TR bishop of Myra
// 3 IT basilica | 4 TR wrong remains (2017 claim) | 5 IT The WHAT? (deadpan) | 6 TR 2024 tomb (closed stone tomb)
// 7 FI ORDER! | 8 FI official hometown, he's mine | 9 IT Finland. Give back Santa. (echo loop to line 0)
// v2 (finisher): 17 shots; big sailing ship with "1087" on the sail; grey stone tomb rises beside Turkey (never over a face),
// Turkey pops on an explorer helmet; litigants react to the ruling; judge pulls his hat down on "He's mine".
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx } = K;
const TR = [-1.3, 0.8], IT = [1.2, 0.6], JD = [0, 3.5, -4.35], SHIP = [3.45, 0, 1.75], TOMB = [0.35, 0, 1.0];
let GAV = 99;

export default {
  build(c) {
    const ct = c.set('court', 'court', { xmas: true });
    const box = c.add(ct, P.reliquary(), 0, 0, 0, 0, 0.9);
    const ship = c.add(ct, P.shipBig('1087'), 0, 0, 0, 0, 1.0);
    const tomb = c.add(ct, P.tombStone(), 0, 0, 0, 0, 1.0);
    const fi = c.ball('fi', { R: 1.1 }); const hat = K.santaHat(fi);
    const tr = c.ball('tr'), it = c.ball('it');
    const helm = P.pithHelmet(); helm.position.set(0.05, 0.78, 0); helm.rotation.set(-0.12, 0, -0.14); tr.body.add(helm);
    return { ct, box, ship, tomb, fi, hat, tr, it, helm };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W; GAV = Wd(7, /ORDER/) + 0.05;
    const two = { pivot: [0, 1.25, 0.7], az: 4, el: 0, d: 14.2, sy: 1230 };
    const tIn = Wd(1, /^In$/), tTur = Wd(2, /TURKEY/), tWrong = Wd(4, /WRONG/), t24 = Wd(6, /2024/), tOr = Wd(7, /^Or$/), tFin = Wd(8, /^Finland/), tRes = Wd(1, /RESCUED/);
    return [
      // 0 hook: Turkey jabs, Italy hugs the gold box, judge above
      { t0: 0, t1: S(1) - 0.05, set: 'court', A: two, B: { az: -1, d: 13.4 } },
      // 1 OTS from behind Turkey onto Italy; the ship sails in on RESCUED
      { t0: S(1) - 0.05, t1: tIn - 0.05, set: 'court', nofi: true, A: { pivot: [IT[0] + 0.9, 1.4, IT[1]], az: -30, el: 4, d: 11.2, sx: 560, sy: 1180 }, B: { d: 10.4, az: -26 }, snap: true, punch: [{ t: tRes, z: 1.06, d: 0.3 }] },
      // 2 the ship close: "In 1087."
      { t0: tIn - 0.05, t1: S(2) - 0.05, set: 'court', nofi: true, ship: true, A: { pivot: [SHIP[0] - 0.3, 1.7, SHIP[2]], az: -12, el: 5, d: 10.8, sx: 560, sy: 1060 }, B: { d: 10.0 }, snap: true, punch: [{ t: Wd(1, /1087/), z: 1.1 }] },
      // 3 Turkey low angle, punch on TURKEY
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'court', nofi: true, A: { pivot: [TR[0], 1.1, TR[1]], az: 14, el: -4, d: 8.4, sy: 1230 }, B: { d: 7.8, az: 10 }, snap: true, punch: [{ t: tTur - 0.03, z: 1.16 }] },
      // 4 Italy happy with the box, high orbit
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'court', nofi: true, A: { pivot: [IT[0] + 0.5, 1.1, IT[1]], az: -24, el: 12, d: 9.0, sy: 1220 }, B: { az: -10, d: 8.4 }, snap: true },
      // 5 OTS from behind Italy onto Turkey
      { t0: S(4) - 0.05, t1: tWrong - 0.05, set: 'court', nofi: true, A: { pivot: [TR[0], 1.1, TR[1]], az: 32, el: 4, d: 10.0, sx: 470, sy: 1220 }, B: { d: 9.2, az: 28 }, snap: true },
      // 6 WRONG: two-shot punch, 2017 stamp, Italy clutches the box
      { t0: tWrong - 0.05, t1: S(5) - 0.05, set: 'court', A: { pivot: [0, 1.2, 0.7], az: -6, el: 2, d: 12.6, sy: 1240 }, B: { d: 12.0 }, snap: true, punch: [{ t: tWrong + 0.02, z: 1.1 }] },
      // 7 THE WHAT? — crash zoom on Italy deadpan
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'court', nofi: true, A: { pivot: [IT[0], 1.0, IT[1]], az: -2, el: 0, d: 6.4, sy: 1200 }, B: { d: 5.9 }, snap: true, punch: [{ t: Wd(5, /WHAT/), z: 1.12, kick: 0.04 }] },
      // 8 Turkey, helmet on, "And in 2024," — tomb rises beside him
      { t0: S(6) - 0.05, t1: t24 + 0.35, set: 'court', nofi: true, A: { pivot: [TR[0] + 0.3, 1.2, TR[1]], az: 16, el: 3, d: 8.6, sy: 1230 }, B: { d: 8.0 }, snap: true },
      // 9 tomb reveal: wide-ish, Turkey left, tomb right (clear of every face), Italy sweating at the edge
      { t0: t24 + 0.35, t1: S(7) - 0.05, set: 'court', cheat: true, nofi: true, A: { pivot: [0, 1.45, 0.9], az: 0, el: 8, d: 16.8, sy: 1170 }, B: { d: 14.8, az: -2, pivot: [-0.4, 1.35, 0.9] }, snap: true },
      // 10 ORDER! — judge low angle Dutch tilt, gavel
      { t0: S(7) - 0.05, t1: GAV + 0.75, set: 'court', judge: true, A: { pivot: [0, 4.4, -4.2], az: -8, el: -6, d: 8.6, sy: 1060, roll: -6 }, B: { d: 8.0, roll: -4 }, snap: true },
      // 11 Ruling over the litigants' heads (judge above, both below looking up)
      { t0: GAV + 0.75, t1: tOr - 0.05, set: 'court', A: { pivot: [0, 2.6, -1.2], az: 0, el: 14, d: 15.5, sy: 900 }, B: { d: 14.6 }, snap: true },
      // 12 "Or Turkish." — both litigants deflate, tight two-shot, punch
      { t0: tOr - 0.05, t1: S(8) - 0.05, set: 'court', nofi: true, A: { pivot: [0, 1.0, 0.7], az: 0, el: 6, d: 13.4, sy: 1220 }, B: { d: 12.8 }, snap: true, punch: [{ t: Wd(7, /Turkish/) - 0.03, z: 1.08 }] },
      // 13 judge medium "Official hometown?"
      { t0: S(8) - 0.05, t1: tFin - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.45, -4.2], az: 10, el: 2, d: 8.0, sy: 1060 }, B: { d: 7.5, az: 6 }, snap: true },
      // 14 judge close, punch: "Finland. He's mine." ROVANIEMI
      { t0: tFin - 0.05, t1: S(9) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.5, -4.2], az: -3, el: 0, d: 6.4, sy: 1080 }, B: { d: 6.0 }, snap: true, punch: [{ t: tFin, z: 1.12 }] },
      // 15 echo: same framing as frame 0 (loop)
      { t0: S(9) - 0.05, t1: T + 1, set: 'court', A: two, B: { az: -1, d: 13.4 }, snap: true },
    ];
  },
  shake(t) { const k = t - GAV; return k > 0 && k < 0.35 ? 0.14 * Math.pow(1 - k / 0.35, 2) : 0; },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    const mTR = ['angry', 'angry', 'angry', 'angry', 'smug', 'smug', 'smug', 'shock', 'angry', 'angry'][Math.max(0, i)];
    const mIT = ['smug', 'smug', 'smug', 'happy', 'shock', 'shock', 'nervous', 'shock', 'angry', 'angry'][Math.max(0, i)];
    const tOr = c.W(7, /^Or$/);
    const deflate = i === 7 && t > c.W(7, /Italian/) ? 1 : 0;
    const mFI = i === 7 ? (t > GAV + 0.6 ? 'smug' : 'angry') : i >= 8 ? 'happy' : 'neutral';
    const toJudge = (i >= 7 && t > GAV + 0.5);
    const jab = bump(t, 0.05, 0.35) + bump(t, c.W(0, /Give/), 0.35) + bump(t, S(2) + 0.1, 0.35) + bump(t, c.W(2, /TURKEY/) - 0.05, 0.35) + bump(t, S(4) + 0.2, 0.35) + bump(t, c.W(6, /tomb/), 0.35);
    const trP = sh.cheat ? [-1.85, 0.75] : TR, itP = sh.cheat ? [1.8, 0.6] : IT;
    st.tr.root.visible = st.it.root.visible = !sh.judge; st.fi.root.visible = !sh.nofi; st.box.visible = !sh.judge;
    const order = t > GAV ? bump(t, GAV, 0.3) : 0;
    const helmK = easeOut(clamp((t - c.W(6, /2024/) + 0.25) / 0.2));
    st.helm.visible = helmK > 0.01 && i <= 6; st.helm.position.y = 0.78 + 1.2 * (1 - helmK);
    K.poseBall(st.tr, { x: trP[0], z: trP[1], lean: toJudge ? 0.04 : 0.1 + 0.2 * jab, yaw: toJudge ? 0 : 0.35, mood: deflate ? (t > tOr ? 'shock' : 'sad') : mTR, talk: c.talk('tr', t), look: toJudge ? { x: 0.3, y: 0.9 } : { x: 0.8, y: 0 }, t, hop: 0.4 * order, sq: -0.07 * deflate * smooth(tOr - 0.2, tOr, t), blink: c.blink(t, [3.2, 9.8, 16.5]) });
    const dead = i === 5 || (i === 6 && t < S(6) + 0.2) || (t > c.EN(5) && t < S(6));
    const clutch = i === 4 && t > c.W(4, /WRONG/) ? 1 : 0;
    K.poseBall(st.it, { x: itP[0], z: itP[1], lean: toJudge ? -0.04 : (i <= 1 ? -0.22 : i === 3 ? 0.12 * Math.sin(t * 5) : 0), yaw: toJudge ? 0 : -0.3, mood: deflate ? (t > tOr ? 'happy' : 'shock') : mIT, talk: c.talk('it', t), look: dead ? { x: 0, y: 0 } : toJudge ? { x: -0.3, y: 0.9 } : { x: -0.7, y: 0 }, t, hop: 0.4 * order + (i === 3 ? 0.12 * Math.abs(Math.sin(t * 7)) : 0) + 0.25 * bump(t, c.W(4, /WRONG/), 0.3), sq: -0.06 * clutch, blink: dead ? 0 : c.blink(t, [5.1, 12.3, 19.8]) });
    st.it.noAct = dead;
    // Italy's "Or Turkish" smirk: italy grins when Turkey loses too (tiny bounce)
    const hatPull = smooth(c.W(8, /mine/) - 0.2, c.W(8, /mine/) + 0.1, t) - smooth(S(9) - 0.3, S(9), t);
    st.hat.position.y = 0.8 - 0.14 * hatPull; st.hat.rotation.z = -0.12 - 0.25 * hatPull;
    K.poseBall(st.fi, { x: JD[0], y: JD[1], z: JD[2], mood: mFI, talk: c.talk('fi', t), look: i >= 7 ? { x: 0, y: -0.2 } : { x: -0.2, y: -0.4 }, t, lean: i === 8 ? 0.08 * Math.sin(t * 3) : 0, sq: -0.08 * bump(t, GAV, 0.2) });
    // the closed box stays hugged by Italy
    st.box.position.set(itP[0] + 1.25, 0.35 + 0.03 * Math.sin(t * 5) + 0.05 * clutch * Math.sin(t * 40), itP[1] + 0.35); st.box.rotation.set(0, -0.5, 0.06); st.box.scale.setScalar(0.78);
    // ship sails in on RESCUED (from the right, on its own wave), sails out on line 2
    const tr0 = c.W(1, /RESCUED/) - 0.15; const sk = easeOut(clamp((t - tr0) / 0.55)); const sOut = smooth(S(2) - 0.1, S(2) + 0.2, t);
    st.ship.visible = t > tr0 && sOut < 1 && !sh.judge; st.ship.userData.update(t);
    st.ship.position.set(SHIP[0] + 5 * (1 - sk) + 6 * sOut, SHIP[1], SHIP[2]); st.ship.rotation.set(0, -0.35, 0); st.ship.scale.setScalar(1.0);
    // stone tomb rises out of the floor on 2024 with dust, stays until the ORDER cut
    const tt0 = c.W(6, /2024/) + 0.05; const tk = clamp((t - tt0) / 0.35); const tOff = t > S(7) - 0.05 ? 1 : 0;
    st.tomb.visible = t > tt0 && !tOff && !sh.judge; st.tomb.position.set(sh.cheat ? 0 : TOMB[0], -1.9 * (1 - easeOut(tk)) + 0.04 * settle(t, tt0 + 0.35, 24, 7), sh.cheat ? 0.9 : TOMB[2]); st.tomb.rotation.set(0, sh.cheat ? -0.1 : -0.28, 0.02 * Math.sin(t * 30) * (1 - tk)); st.tomb.scale.setScalar(sh.cheat ? 0.8 : 0.88);
    st.tomb.userData.flag.rotation.y = 0.15 * Math.sin(t * 5);
    // gavel knock on ORDER!
    const gv = st.ct.userData.gavel; const kk = (t - GAV + 0.17) / 0.4; let gr = 0;
    if (kk >= 0 && kk <= 1) gr = kk < 0.33 ? -0.8 * easeOut(kk / 0.33) : (kk < 0.42 ? K.lerp(-0.8, 0.5, (kk - 0.33) / 0.09) : (kk < 0.6 ? 0.5 : K.lerp(0.5, 0, (kk - 0.6) / 0.4)));
    gv.rotation.x = gr;
  },
  bubble(i, sh, t) {
    if (sh.judge) return { yb: 1500, cx: 540 };
    if (sh.ship) return { yb: 600, cx: 540 };
    if (sh.cheat) return { yb: 660 };
    if (i === 7 && !sh.judge) return { yb: 1010, cx: 540 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['TURKEY vs ITALY:', '*SANTA COUNTRY COURT*'], { y: 400, size: 104, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    c.place('MYRA TO BARI · 1087', t, c.W(1, /RESCUED/) + 0.2, c.W(1, /^In$/) - 0.06);
    c.place('MYRA = DEMRE, TURKEY TODAY', t, S(2) + 0.6, S(3) - 0.08);
    c.place('BARI, ITALY', t, S(3) + 0.4, S(4) - 0.08);
    if (t > c.W(4, /WRONG/) && t < S(5) - 0.05) K.stamp('2017 CLAIM', t, c.W(4, /WRONG/), { y: 650, size: 130, rot: -6 });
    c.place('DEMRE · 2024', t, c.W(6, /2024/) + 0.1, S(7) - 0.08);
    const tt0 = c.W(6, /2024/) + 0.4;
    if (t > tt0 && t < tt0 + 0.4 && sh.cheat) { const [x, y] = K.scr(V(0, 0.2, 1.4)); K.burst(x, y, (t - tt0) / 0.4, '', { s: 0.75, col: '#d9d2c4' }); }
    if (sh.t0 >= S(7) - 0.06 && sh.judge && t < S(8) - 0.1) { const gw = new K.THREE.Vector3(); st.ct.userData.gavel.getWorldPosition(gw); const [gx, gy] = K.scr(gw); K.burst(K.clamp(gx + 80, 220, 860), K.clamp(gy - 40, 620, 1380), (t - GAV) / 0.45, 'ORDER!', { s: 0.95 }); }
    if (t > S(8) + 0.9 && t < S(9) - 0.05) K.stamp('ROVANIEMI', t, c.W(8, /^Finland/), { y: 480, size: 124, rot: -5, sub: '"OFFICIAL HOMETOWN OF SANTA"' });
    if (!sh.judge) { if (i === 0 || i === 2) K.symbolsFor(st.tr, 'angry', t); if (i >= 8) { K.symbolsFor(st.tr, 'angry', t); K.symbolsFor(st.it, 'angry', t); } if (i === 4 || i === 6) K.symbolsFor(st.it, 'shock', t); }
  },
  flash(t) { const k = (t - GAV) * 30; return k >= 0 && k < 2 ? 0.3 : 0; },
};

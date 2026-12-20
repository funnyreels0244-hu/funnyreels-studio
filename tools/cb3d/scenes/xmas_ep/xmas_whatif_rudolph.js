// xmas_whatif_rudolph — "WHAT IF... NO RUDOLPH?" (What If · Ep 1). Garage with the Timeline Machine, then a foggy
// alternate Christmas Eve (sleigh lost, presents land in Canada), back to the garage for the cliff + NEXT card.
// No Rudolph song/melody and no 1964-special look: Rudolph only appears as a plain booklet cover.
// Lines: 0 US invented by a STORE?! | 1 CA Chicago store 1939 | 2 US what if (lever) | 3 CA no red nose, I get the gifts
// 4 US snow shovel | 5 US Reginald! | 6 CA tax lawyer | 7 US Santa gets a GPS | 8 GPS turn left at the tree
// 9 US who invented the tree? | 10 DE Don't. Touch. That lever. (clunk + NEXT card, loop)
// v2 (finisher): 20 shots; booklets rain on "two million"; big readable lever; shovel lands, then USA flings it away;
// gifts pile on Canada; Germany pops in between USA and the lever with a punch-in on each word.
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, H, THREE } = K;
const G = { us: [-1.0, 0.8], ca: [1.0, 0.4], usL: [0.95, -0.15], caL: [-1.25, 0.7], de: [1.55, 0.2] };
const A = { us: [-1.1, 0.9], ca: [1.1, 0.5] };
const LEVER = [2.44, 1.6, -1.26];
let PULL = 99, CLUNK = 99, WOB0 = 99, WOB1 = 99;
const FOG = new THREE.Fog(0xaab4cc, 14, 42);

export default {
  build(c) {
    const gr = c.set('garage', 'garage', {});
    const tm = c.add(gr, P.timeMachine(), 1.7, 0, -2.3, -0.35); tm.userData.lever.scale.setScalar(1.7);
    const book = c.add(gr, P.storybook('RUDOLPH', 'STORE BOOKLET · 1939', { nose: true }), 0, 0, 0);
    const rain = []; for (let i = 0; i < 18; i++) rain.push(c.add(gr, P.storybook('RUDOLPH', '1939', { nose: true, bg: ['#c8202c', '#2156b0', '#2f7d3a'][i % 3] }), 0, 0, 0, 0, 0.32));
    const alt = c.set('alt', 'snowField', {});
    const sl = c.add(alt, P.sleigh(true), 0, 0, 0, 0, 0.9);
    const gifts = []; const cols = [[0xd6262e, 0xf4bf2a], [0x2156b0, 0xf7f5f0], [0x2f7d3a, 0xd6262e], [0xf4bf2a, 0xd6262e], [0x8a3ab9, 0xf4bf2a], [0xd6262e, 0xf7f5f0], [0x2156b0, 0xf4bf2a], [0x2f7d3a, 0xf7f5f0]];
    for (let i = 0; i < 8; i++) gifts.push(c.add(alt, P.present(0.55 + (i % 3) * 0.12, cols[i][0], cols[i][1]), 0, 0, 0));
    const sh = c.add(alt, P.shovel(), 0, 0, 0);
    const reg = c.add(alt, P.signBoard(['REGINALD', 'THE RED-NOSED?'], 2.2, 1.0, { bg: '#fff6e0', fg: '#c8202c' }), 0, 0, 0);
    const gps = c.add(alt, P.gps(['TURN LEFT AT', 'THE CHRISTMAS', 'TREE']), 0, 0, 0, 0, 1.5);
    const us = c.ball('us'), ca = c.ball('ca', { R: 0.92 }), de = c.ball('de');
    return { gr, tm, book, rain, alt, sl, gifts, sh, reg, gps, us, ca, de };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    PULL = EN(2) - 0.15; WOB0 = EN(2) + 0.02; WOB1 = S(3) + 0.12; CLUNK = T - 0.12;
    const t39 = Wd(1, /1939/), tOver = Wd(1, /Over/), tLost = Wd(3, /lost/), tI = Wd(3, /^I$/), tReg = Wd(5, /Reginald/), tGps = Wd(7, /GPS/), tWho = Wd(9, /Who/);
    const dW = Wd(10, /Don't/), tW = Wd(10, /Touch/), lW = Wd(10, /That/);
    const two = { pivot: [0.0, 1.1, 0.5], az: -10, el: 4, d: 14.6, sy: 1240 };
    const one = (p, az, d = 9.0) => ({ pivot: [p[0], 1.0, p[1]], az, el: 3, d, sy: 1240 });
    const sn = 0.6;
    return [
      // 0 hook: USA holds up the booklet, shocked
      { t0: 0, t1: 1.0, set: 'garage', A: two, B: { az: -6, d: 13.8 } },
      // 1 booklet close, punch on STORE?!
      { t0: 1.0, t1: S(1) - 0.05, set: 'garage', A: { pivot: [G.us[0] - 0.55, 1.6, G.us[1] + 0.3], az: 14, el: 2, d: 7.6, sy: 1100 }, B: { d: 7.0 }, snap: true, punch: [{ t: Wd(0, /STORE/) - 0.03, z: 1.12 }] },
      // 2 OTS from behind USA onto Canada
      { t0: S(1) - 0.05, t1: t39 - 0.05, set: 'garage', A: { pivot: [G.ca[0], 1.0, G.ca[1]], az: -32, el: 4, d: 9.4, sx: 600, sy: 1230 }, B: { d: 8.8, az: -28 }, snap: true },
      // 3 1939: Canada close, stamp
      { t0: t39 - 0.05, t1: tOver - 0.05, set: 'garage', A: one(G.ca, 6, 7.4), B: { d: 7.0 }, snap: true, punch: [{ t: t39, z: 1.08, d: 0.3 }] },
      // 4 "over two million booklets": booklets rain on both, wide
      { t0: tOver - 0.05, t1: S(2) - 0.05, set: 'garage', A: { ...two, el: 8, d: 15.2 }, B: { d: 14.2, az: -6 }, snap: true },
      // 5 USA walks to the machine: lever clearly in frame
      { t0: S(2) - 0.05, t1: PULL - 0.3, set: 'garage', A: { pivot: [1.75, 1.6, -0.7], az: 22, el: 5, d: 10.4, sx: 520, sy: 1160 }, B: { d: 9.4, az: 18 }, snap: true },
      // 6 lever close: PULL
      { t0: PULL - 0.3, t1: S(3) - 0.05, set: 'garage', A: { pivot: [LEVER[0] - 0.2, LEVER[1], LEVER[2]], az: 36, el: 6, d: 6.6, sx: 600, sy: 1040 }, B: { d: 6.0 }, snap: true, punch: [{ t: PULL, z: 1.15 }] },
      // 7 alternate Christmas Eve, sleigh lost in the fog
      { t0: S(3) - 0.05, t1: tI - 0.05, set: 'alt', A: { pivot: [0.2, 1.8, 0.4], az: -8, el: 6, d: 15.0, sy: 1130 }, B: { az: 2, d: 13.8 }, snow: sn, fog: true, punch: [{ t: tLost - 0.03, z: 1.12 }] },
      // 8 "I get the gifts!" — Canada laughing, gifts pile up, punch
      { t0: tI - 0.05, t1: S(4) - 0.05, set: 'alt', A: { pivot: [A.ca[0] + 0.2, 1.0, A.ca[1] + 0.3], az: -14, el: 8, d: 9.6, sy: 1220 }, B: { d: 8.8 }, snap: true, snow: sn, fog: true, punch: [{ t: Wd(3, /gifts/) - 0.03, z: 1.1 }] },
      // 9 USA gets a SNOW SHOVEL (it drops in), punch
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'alt', A: { pivot: [A.us[0] + 0.45, 1.2, A.us[1]], az: 12, el: 2, d: 8.6, sy: 1200 }, B: { d: 8.0 }, snap: true, snow: sn, fog: true, punch: [{ t: Wd(4, /SNOW/) - 0.03, z: 1.12 }] },
      // 10 "Okay, backup reindeer." — USA flings the shovel away
      { t0: S(5) - 0.05, t1: tReg - 0.05, set: 'alt', A: { pivot: [A.us[0] + 0.6, 1.4, A.us[1]], az: 24, el: 6, d: 10.4, sy: 1180 }, B: { d: 9.6, az: 18 }, snap: true, snow: sn, fog: true },
      // 11 REGINALD! sign + stamp, wide
      { t0: tReg - 0.05, t1: S(6) - 0.05, set: 'alt', A: { pivot: [0, 1.5, 0.6], az: 6, el: 5, d: 14.0, sy: 1200 }, B: { d: 13.0 }, snap: true, snow: sn, fog: true, punch: [{ t: tReg + 0.05, z: 1.08, d: 0.3 }] },
      // 12 Canada "tax lawyer" — OTS from behind USA
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'alt', A: { pivot: [A.ca[0], 1.0, A.ca[1]], az: -30, el: 4, d: 9.4, sx: 600, sy: 1230 }, B: { d: 8.6, az: -24 }, snap: true, snow: sn, fog: true, punch: [{ t: Wd(6, /tax/) - 0.03, z: 1.12 }] },
      // 13 USA sad "Fine. Santa gets a..."
      { t0: S(7) - 0.05, t1: tGps - 0.1, set: 'alt', A: { pivot: [A.us[0], 1.0, A.us[1]], az: 6, el: 12, d: 8.0, sy: 1220 }, B: { d: 7.4 }, snap: true, snow: sn, fog: true },
      // 14 GPS pops in beside him
      { t0: tGps - 0.1, t1: S(8) - 0.05, set: 'alt', A: { pivot: [-0.3, 1.9, 1.2], az: 8, el: 4, d: 9.6, sy: 1100 }, B: { d: 8.8 }, snap: true, snow: sn, fog: true, punch: [{ t: tGps, z: 1.1, d: 0.3 }] },
      // 15 GPS screen close (Santa's GPS talks)
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'alt', gpsShot: true, A: { pivot: [0, 2.6, 1.6], az: -6, el: 2, d: 6.2, sy: 1060 }, B: { az: 4, d: 5.6 }, snap: true, snow: sn, fog: true },
      // 16 back in the garage: "Wait." USA close
      { t0: S(9) - 0.05, t1: tWho - 0.05, set: 'garage', A: { pivot: [G.usL[0], 1.0, G.usL[1]], az: -6, el: 2, d: 7.6, sy: 1230 }, B: { d: 7.0 }, snap: true },
      // 17 "Who invented the Christmas tree?" — USA reaches for the lever, two-shot with the machine
      { t0: tWho - 0.05, t1: S(10) - 0.1, set: 'garage', A: { pivot: [1.7, 1.5, -0.6], az: 24, el: 6, d: 10.8, sx: 500, sy: 1180 }, B: { d: 10.0, az: 20 }, snap: true },
      // 18 Germany pops in between USA and the lever: one punch-in per word
      { t0: S(10) - 0.1, t1: T + 1, set: 'garage', A: { pivot: [G.de[0] + 0.3, 1.4, G.de[1] - 0.4], az: 24, el: 4, d: 10.6, sx: 500, sy: 1200 }, B: { d: 10.0 }, snap: true, punch: [{ t: dW, z: 1.07, kick: 0.05 }, { t: tW, z: 1.07, kick: 0.05 }, { t: lW, z: 1.08, kick: 0.06 }] },
    ];
  },
  shake(t) { const k = t - CLUNK; return (k > 0 ? 0.12 : 0) + (t > PULL && t < PULL + 0.3 ? 0.08 : 0); },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    K.scene.fog = sh.fog ? FOG : null;
    if (sh.set === 'garage') {
      const late = t > S(9) - 0.1;
      const walk = smooth(S(2) - 0.05, S(2) + 0.5, t) * (t < S(3) ? 1 : 0) + (late ? 1 : 0);
      const usP = [K.lerp(G.us[0], G.usL[0], walk), K.lerp(G.us[1], G.usL[1], walk)], caP = [K.lerp(G.ca[0], G.caL[0], walk), K.lerp(G.ca[1], G.caL[1], walk)];
      st.us.root.visible = st.ca.root.visible = true;
      const usM = i <= 0 ? 'shock' : i === 1 ? 'shock' : i === 2 ? 'smug' : i === 9 ? (t > c.W(9, /Who/) ? 'smug' : 'shock') : i === 10 ? 'nervous' : 'nervous';
      const reach = i === 9 ? smooth(c.W(9, /Who/), c.W(9, /Who/) + 0.8, t) : (i === 10 ? 1 - smooth(S(10) - 0.1, S(10) + 0.15, t) : 0);
      const dIn = S(10) - 0.12; const recoil = t > dIn ? Math.exp(-(t - dIn) * 4) * Math.sin(Math.min(Math.PI, (t - dIn) * 8)) : 0;
      const pullLean = i === 2 && t > PULL - 0.25 ? 0.3 : 0;
      K.poseBall(st.us, { x: usP[0] - 0.4 * recoil + 0.25 * reach, z: usP[1], mood: usM, talk: c.talk('us', t), t, look: i === 0 ? { x: -0.8, y: 0.3 } : i >= 9 ? { x: 0.8, y: 0.1 } : { x: 0.7, y: 0 }, hop: 0.25 * bump(t, 0.0, 0.3) + 0.25 * bump(t, c.W(1, /1939/), 0.3) + 0.35 * bump(t, dIn, 0.35), lean: pullLean + 0.28 * reach - 0.35 * recoil, blink: c.blink(t, [3.1, 22.3]) });
      K.poseBall(st.ca, { x: caP[0], z: caP[1], mood: i === 9 ? 'shock' : i === 10 ? 'nervous' : 'smug', talk: c.talk('ca', t), t, look: i >= 9 ? { x: 0.8, y: 0 } : { x: -0.7, y: 0 }, blink: c.blink(t, [1.6, 5.9]) });
      st.book.visible = t < S(2);
      st.book.position.set(G.us[0] - 0.95, 1.95 + 0.06 * Math.sin(t * 4) + 0.1 * bump(t, c.W(0, /STORE/) - 0.05, 0.3), G.us[1] + 0.55); st.book.rotation.set(0, 0.4, -0.08 + 0.08 * Math.sin(t * 3));
      // two million booklets rain down
      const r0 = c.W(1, /Over/) - 0.1;
      st.rain.forEach((b, k) => { const t0 = r0 + (k % 9) * 0.12 + (k > 8 ? 0.06 : 0); const tt = t - t0; b.visible = tt > 0 && t < S(2) + 0.4;
        if (!b.visible) return; const x = -3.2 + (k * 1.37) % 6.4, z = -0.6 + (k * 0.71) % 2.6; const fall = 0.7; const y = tt < fall ? 0.2 + 7 * (1 - (tt / fall) ** 2) : 0.16 + 0.04 * settle(t, t0 + fall, 22, 7) + (k % 3) * 0.1;
        b.position.set(x, y, z); b.rotation.set(tt < fall ? tt * 7 + k : -Math.PI / 2 + 0.1 * (k % 3), k * 0.9, tt < fall ? tt * 5 : 0); });
      const lv = st.tm.userData.lever;
      if (t < S(3)) lv.rotation.x = -0.5 + 1.1 * smooth(PULL - 0.1, PULL + 0.08, t);
      else lv.rotation.x = t > CLUNK ? 0.6 : -0.5 + 0.12 * Math.sin(t * 12) * smooth(S(10) + 0.4, S(10) + 0.6, t);
      // Germany pops in on line 10, between USA and the lever
      st.de.root.visible = t > dIn;
      if (t > dIn) { const pk = easeOut(clamp((t - dIn) / 0.18)); const wd = [c.W(10, /Don't/), c.W(10, /Touch/), c.W(10, /That/)]; let jab = 0; for (const w of wd) jab = Math.max(jab, bump(t, w - 0.04, 0.22));
        K.poseBall(st.de, { x: G.de[0], z: G.de[1], hop: 0.5 * bump(t, dIn, 0.3), scale: Math.max(0.01, pk), mood: t > c.W(10, /That/) ? 'angry' : 'shock', talk: c.talk('de', t), t, look: { x: -0.85, y: 0 }, lean: -0.2 * jab, sq: -0.08 * jab }); }
      return;
    }
    // ---- alternate world (fog)
    const gpsOnly = !!sh.gpsShot;
    st.us.root.visible = st.ca.root.visible = !gpsOnly;
    const usM = i === 3 ? 'shock' : i === 4 ? 'angry' : i === 5 ? 'happy' : i === 6 || i === 7 ? 'sad' : 'neutral';
    const caM = i === 3 ? (t > c.W(3, /^I$/) ? 'laugh' : 'happy') : i === 6 ? 'smug' : i === 8 ? 'shock' : i === 4 ? 'laugh' : 'happy';
    const fling = smooth(S(5) + 0.15, S(5) + 0.45, t);
    K.poseBall(st.us, { x: A.us[0], z: A.us[1], mood: usM, talk: c.talk('us', t), t, look: { x: 0.7, y: i === 3 ? 0.6 : 0 }, lean: i === 5 ? -0.25 * bump(t, S(5) + 0.15, 0.4) : (i === 7 ? -0.06 : 0), sq: i === 7 ? -0.09 * smooth(S(7), S(7) + 0.4, t) : (i === 4 ? -0.1 * bump(t, c.W(4, /SNOW/), 0.3) : 0) });
    K.poseBall(st.ca, { x: A.ca[0], z: A.ca[1], mood: caM, talk: c.talk('ca', t), t, look: { x: -0.6, y: i === 3 ? 0.6 : 0 }, hop: i === 3 && t > c.W(3, /^I$/) ? 0.25 * Math.abs(Math.sin(t * 8)) : (i === 4 ? 0.12 * Math.abs(Math.sin(t * 12)) : 0) });
    // sleigh lost in the fog: zig-zag across the sky on line 3
    const sk = clamp((t - S(3) + 0.1) / 2.4);
    st.sl.visible = sk > 0 && sk < 1; st.sl.position.set(K.lerp(-9, 9, sk), 5.2 + 0.8 * Math.sin(sk * 9), -3.5 - 2 * Math.sin(sk * 5)); st.sl.rotation.set(0.15 * Math.sin(sk * 18), Math.sin(sk * 9) * 0.6, 0.12 * Math.sin(sk * 13));
    // presents rain onto Canada and pile up (from "I get the gifts")
    st.gifts.forEach((g, k) => { const t0 = c.W(3, /^I$/) - 0.15 + k * 0.13; const tt = t - t0; const land = 0.45;
      const x = A.ca[0] + [-0.95, 0.85, 1.45, -1.45, 0.25, 1.9, -0.4, 0.95][k], z = A.ca[1] + [0.95, 1.05, -0.3, 0.15, 1.55, 0.65, 1.8, 1.9][k];
      g.visible = tt > 0 && !gpsOnly; if (tt <= 0) return; const y = tt < land ? 6 * (1 - (tt / land) ** 2) : 0.04 * settle(t, t0 + land, 20, 6); g.position.set(x, y, z); g.rotation.set(0, k + (tt < land ? tt * 6 : land * 6), tt < land ? tt * 3 : 0); });
    // snow shovel drops next to USA on line 4, USA flings it away on "Okay"
    const s0 = S(4) - 0.05, st2 = t - s0; st.sh.visible = st2 > 0 && fling < 1 && !gpsOnly; st.sh.scale.setScalar(0.75);
    st.sh.position.set(A.us[0] + 1.15 + 4 * fling, (st2 < 0.3 ? 0.95 + 5 * (1 - st2 / 0.3) : 0.95 + 0.1 * settle(t, s0 + 0.3, 20, 6)) + 3 * fling, A.us[1] + 0.9 - 1.5 * fling); st.sh.rotation.set(0, -0.2, -0.35 - 9 * fling);
    // REGINALD sign on line 5-6
    const rk = easeOut(clamp((t - c.W(5, /Reginald/) + 0.05) / 0.25)) * (1 - smooth(S(7) - 0.15, S(7), t));
    st.reg.visible = rk > 0.01 && t < S(6) - 0.05; st.reg.scale.setScalar(Math.max(0.001, rk)); st.reg.position.set(0, 3.35, -0.4); st.reg.rotation.z = 0.04;
    // GPS on lines 7-8
    const gk = easeOut(clamp((t - c.W(7, /GPS/) + 0.05) / 0.25));
    st.gps.visible = gk > 0.01; st.gps.scale.setScalar(Math.max(0.001, gk) * 1.5); st.gps.position.set(0, 2.6 + 0.04 * Math.sin(t * 3), 1.6); st.gps.rotation.set(-0.04, 0, 0.03 * Math.sin(t * 2));
  },
  bubble(i, sh, t) {
    if (i === 8) return { name: "SANTA'S GPS", chipC: '#3a7a4a', yb: 700, cx: 540, tail: false, bg: '#eaffea' };
    if (i === 7 && sh.A.pivot && sh.A.pivot[1] > 1.8) return { yb: 640 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['WHAT IF...', '*NO RUDOLPH?*'], { y: 400, size: 116, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t > 0.5 && t < 1.5) K.chip('WHAT IF · EP 1', 860, 580, { bg: '#D6262E', fg: '#fff', size: 40, rot: 0.06, a: smooth(0.5, 0.65, t) * (1 - smooth(1.35, 1.5, t)) });
    if (t > c.W(1, /1939/) && t < S(2) - 0.05) K.stamp('MONTGOMERY WARD', t, c.W(1, /1939/), { y: 470, size: 104, rot: -4, sub: 'FREE STORE BOOKLET · 1939' });
    if (t > c.W(1, /Over/) && t < S(2) - 0.05) K.chip('2,000,000+ BOOKLETS', 540, 650, { bg: '#FFD23F', size: 50, rot: -0.04, s: 0.9 + 0.1 * easeOut(clamp((t - c.W(1, /Over/)) / 0.15)) });
    c.place('CHRISTMAS EVE · NO RUDOLPH', t, S(3) + 0.2, c.W(3, /^I$/) - 0.08);
    if (t > c.W(5, /Reginald/) && t < S(6) - 0.05) K.stamp('REAL BACKUP NAME', t, c.W(5, /Reginald/), { y: 470, size: 92, rot: -5 });
    if (t > PULL && t < PULL + 0.3 && sh.set === 'garage') { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.8, LEVER[2])); K.burst(x, y, (t - PULL) / 0.3, 'CLANK!', { s: 0.6 }); }
    // lever wobble transition into the alternate world
    if (t > WOB0 && t < WOB1) {
      const k = (t - WOB0) / (WOB1 - WOB0); const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H; tmp.getContext('2d').drawImage(K.out, 0, 0);
      ctx.save(); ctx.fillStyle = `rgba(255,255,255,${0.5 * Math.sin(Math.PI * k)})`; for (let s = 0; s < 18; s++) { const y0 = s * H / 18; ctx.drawImage(tmp, 0, y0, W, H / 18, 60 * Math.sin(k * 14 + s * 0.8) * Math.sin(Math.PI * k), y0, W, H / 18); } ctx.fillRect(0, 0, W, H); ctx.restore();
      K.hookText(['WHAT IF...'], { y: 900, size: 170, pop: 0.8 + 0.25 * Math.sin(Math.PI * k), hi: '#FFD23F' });
    }
    if (sh.fog) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(200,210,230,0.26)'); g.addColorStop(0.45, 'rgba(200,210,230,0.04)'); g.addColorStop(1, 'rgba(220,226,240,0.14)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
    if (i === 9 && sh.set === 'garage' && t < c.W(9, /Who/)) K.symbolsFor(st.us, 'shock', t);
    if (t > S(10) - 0.1) { K.symbolsFor(st.de, 'angry', t); K.symbolsFor(st.us, 'shock', t); }
    if (i === 4 && sh.set === 'alt') K.symbolsFor(st.us, 'angry', t);
    if (t > CLUNK) { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.6, LEVER[2])); K.burst(K.clamp(x, 220, 860), K.clamp(y, 900, 1350), (t - CLUNK) / 0.3, 'CLUNK!', { s: 0.8 }); }
    if (t > T - 1.25) K.hookText(['NEXT: WHAT IF...', '*NO CHRISTMAS TREE?*'], { y: 400, size: 92, box: true, a: smooth(T - 1.25, T - 1.1, t) });
  },
  flash(t) { return (t > PULL && t < PULL + 0.07) ? 0.4 : (t > CLUNK ? 0.35 : 0); },
};

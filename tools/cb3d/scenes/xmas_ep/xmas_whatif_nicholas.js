// xmas_whatif_nicholas — "WHAT IF... NO SAINT NICHOLAS?" (What If · Ep 3). Same garage + Timeline Machine as Ep 1-2; frame 0
// continues Ep 2's last shot (USA's hand on the lever) with Turkey popping in where Germany stood. Inserts: map card (Myra ->
// today's Turkey) and a storybook page (a bag of gold flying through a window, our own drawing; the saint is never drawn or
// joked about). Lever -> the same garage as a SANTA WANTED interview room: Iceland + 3 tiny Yule Lads (spoons), Japan (bucket)
// gets hired, then grabs the lever (same framing as frame 0 -> loop) + NEXT card (Ep 4: no chicken Christmas).
// Lines (v1): 0 TR hands OFF that lever | 1 US Santa's from the North Pole | 2 TR bishop in Myra, Turkey today
// 3 TR gold through a window | 4 US ...no Nicholas, no Santa, let's find out (PULL) | 5 IS hire us, 13 Santas, spoons
// 6 US ...13 health violations | 7 JP fried chicken to every house, pre-ordered | 8 US ...you're hired | 9 JP without MY chicken...
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, H, THREE } = K;
const G = { us: [0.2, -0.1], tr: [-1.1, 0.75] };
const A = { desk: [-1.5, -1.0], boss: [-1.5, -1.95], is: [-2.2, 0.9], jp: [-0.6, 1.0] };
const LEVER = [2.44, 1.6, -1.26];
let PULL = 99, WOB0 = 99, WOB1 = 99, GRAB = 99, CLUNK = 99, POP = 99;
const F0 = { pivot: [0.35, 1.5, 0.1], az: 6, el: 5, d: 14.8, sx: 540, sy: 1180 };

function mapCard() {   // plain map card: MYRA marked on a simple coastline, label TODAY'S TURKEY
  return K.board(1.9, 1.5, (x, Wd, Hd) => {
    x.fillStyle = '#9fd0e8'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#e8d9a8'; x.beginPath(); x.moveTo(0, 0); x.lineTo(Wd, 0); x.lineTo(Wd, Hd * 0.52);
    for (let k = 10; k >= 0; k--) x.lineTo(Wd * k / 10, Hd * (0.55 + 0.07 * Math.sin(k * 1.7)) ); x.closePath(); x.fill(); x.strokeStyle = '#5a4a2a'; x.lineWidth = 6; x.stroke();
    x.fillStyle = '#E30A17'; x.beginPath(); x.arc(Wd * 0.46, Hd * 0.5, Wd * 0.03, 0, 7); x.fill(); x.strokeStyle = '#1a1420'; x.lineWidth = 5; x.stroke();
    x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.font = `${Wd * 0.085}px Anton`; x.fillText('MYRA', Wd * 0.46, Hd * 0.42);
    x.font = `${Wd * 0.065}px Anton`; x.fillText('(TODAY: DEMRE)', Wd * 0.46, Hd * 0.65 + Wd * 0.02);
    x.fillStyle = '#E30A17'; x.font = `${Wd * 0.1}px Anton`; x.fillText("TODAY'S TURKEY", Wd / 2, Hd * 0.2);
    x.strokeStyle = '#3a2a14'; x.lineWidth = 10; x.strokeRect(5, 5, Wd - 10, Hd - 10);
  }, { depth: 0.04, back: 0xd8ccb0, pw: 700 });
}
function goldPage() {   // storybook page, our drawing: night window, a small bag of gold flying in (no people drawn)
  return K.board(1.6, 1.9, (x, Wd, Hd) => {
    x.fillStyle = '#f4ead2'; x.fillRect(0, 0, Wd, Hd); x.strokeStyle = '#3a2a14'; x.lineWidth = 8; x.strokeRect(10, 10, Wd - 20, Hd - 20);
    x.fillStyle = '#6a4a2a'; x.fillRect(Wd * 0.18, Hd * 0.2, Wd * 0.64, Hd * 0.6); x.fillStyle = '#1e2650'; x.fillRect(Wd * 0.23, Hd * 0.25, Wd * 0.54, Hd * 0.5);
    x.fillStyle = '#fff6d8'; x.beginPath(); x.arc(Wd * 0.65, Hd * 0.34, Wd * 0.05, 0, 7); x.fill();
    for (let k = 0; k < 14; k++) { x.fillStyle = '#fff'; x.fillRect(Wd * (0.25 + (k * 37 % 50) / 100), Hd * (0.27 + (k * 23 % 40) / 100), 3, 3); }
    x.fillStyle = '#6a4a2a'; x.fillRect(Wd * 0.49, Hd * 0.25, Wd * 0.02, Hd * 0.5); x.fillRect(Wd * 0.23, Hd * 0.49, Wd * 0.54, Hd * 0.02);
    x.fillStyle = '#c9a24a'; x.beginPath(); x.ellipse(Wd * 0.42, Hd * 0.52, Wd * 0.1, Hd * 0.07, -0.3, 0, 7); x.fill(); x.strokeStyle = '#5a3a14'; x.lineWidth = 5; x.stroke();
    x.fillStyle = '#ffd23f'; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(Wd * (0.36 + k * 0.05), Hd * 0.45, Wd * 0.02, 0, 7); x.fill(); }
    x.strokeStyle = '#ffd23f'; x.lineWidth = 4; for (let k = 0; k < 3; k++) { x.beginPath(); x.moveTo(Wd * (0.2 - k * 0.04), Hd * (0.62 + k * 0.03)); x.lineTo(Wd * (0.3 - k * 0.04), Hd * (0.57 + k * 0.03)); x.stroke(); }
    x.fillStyle = '#3a2a14'; x.textAlign = 'center'; x.font = `${Wd * 0.06}px Anton`; x.fillText('GOLD FOR A POOR FAMILY', Wd / 2, Hd * 0.9);
  }, { depth: 0.04, back: 0xd8ccb0, pw: 600 });
}
function spoon() { const g = new THREE.Group(); const h = K.M(new THREE.CylinderGeometry(0.03, 0.03, 0.6, 8), K.toon(0xc8ccd2), { outline: 0.008 }); h.position.y = 0.3; g.add(h); const b = K.M(new THREE.SphereGeometry(0.1, 12, 8), K.toon(0xc8ccd2), { outline: 0.008 }); b.scale.set(1, 1.4, 0.4); b.position.y = 0.66; g.add(b); return g; }

export default {
  build(c) {
    const gr = c.set('garage', 'garage', {});
    const tm = c.add(gr, P.timeMachine(), 1.7, 0, -2.3, -0.35); tm.userData.lever.scale.setScalar(1.7);
    const map = c.add(gr, mapCard(), 0, 0, 0), page = c.add(gr, goldPage(), 0, 0, 0);
    const alt = c.set('alt', 'garage', { kind: 'interview' });
    const tm2 = c.add(alt, P.timeMachine(), 1.7, 0, -2.3, -0.35); tm2.userData.lever.scale.setScalar(1.7);
    const desk = c.add(alt, P.desk(2.6), A.desk[0], 0, A.desk[1], 0.2);
    const sign = c.add(alt, P.signBoard(['SANTA WANTED', 'NO SAINT · NO SANTA'], 2.6, 1.2, { bg: '#fff6e0', fg: '#d6262e' }), -1.6, 2.9, -4.3, 0.15);
    const bk = c.add(alt, P.bucket(), 0, 0, 0, 0, 0.9);
    const us = c.ball('us'), tr = c.ball('tr'), is = c.ball('is'), jp = c.ball('jp'); K.santaHat(jp);
    const lads = [0, 1, 2].map(k => { const b = c.ball('is', { key: 'l' + k, R: 0.45 }); const p = spoon(); b.body.add(p); p.position.set(0.42, -0.2, 0.15); b.noAct = true; return b; });
    return { gr, tm, map, page, alt, tm2, desk, sign, bk, us, tr, is, jp, lads };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    PULL = EN(4) + 0.02; WOB0 = EN(4) + 0.14; WOB1 = S(5) - 0.02; GRAB = Wd(9, /imagine/) - 0.1; CLUNK = T - 0.12; POP = S(0) - 0.0;
    const tMy = Wd(2, /Myra/), tTk = Wd(2, /Turkey/), tGold = Wd(3, /gold/), tSp = Wd(5, /spoon/), tHire = Wd(8, /hired/);
    return [
      // 0 frame 0 = Ep 2's last shot: USA at the lever, Turkey pops in where Germany stood
      { t0: 0, t1: S(1) - 0.05, set: 'garage', A: F0, B: { d: 11.0 }, punch: [{ t: Wd(0, /OFF/) - 0.03, z: 1.08, kick: 0.06 }] },
      // 1 USA close, smug
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'garage', A: { pivot: [G.us[0], 1.0, G.us[1]], az: 16, el: 2, d: 7.2, sy: 1230 }, B: { d: 6.7 }, snap: true },
      // 2 Turkey close -> map card on "Myra"
      { t0: S(2) - 0.05, t1: tMy - 0.08, set: 'garage', A: { pivot: [G.tr[0], 1.0, G.tr[1]], az: -10, el: 2, d: 7.2, sy: 1230 }, B: { d: 6.7 }, snap: true },
      { t0: tMy - 0.08, t1: S(3) - 0.05, set: 'garage', card: 'map', A: { pivot: [0, 2.0, 1.6], az: 0, el: 0, d: 7.0, sy: 860 }, B: { d: 6.5 }, snap: true, punch: [{ t: tTk - 0.03, z: 1.08, d: 0.4 }] },
      // 3 the legend page
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'garage', card: 'page', A: { pivot: [0, 2.0, 1.6], az: 0, el: 0, d: 7.2, sy: 840 }, B: { d: 6.6 }, snap: true, punch: [{ t: tGold - 0.03, z: 1.06, d: 0.4 }] },
      // 4 USA at the lever: "...so no Nicholas, no Santa. Let's find out." + PULL
      { t0: S(4) - 0.05, t1: WOB0, set: 'garage', A: { pivot: [LEVER[0] - 1.1, 1.4, LEVER[2] + 0.6], az: 34, el: 5, d: 9.4, sx: 600, sy: 1120 }, B: { d: 8.8 }, snap: true, punch: [{ t: PULL, z: 1.12 }] },
      // 5 alternate world: SANTA WANTED interview; Iceland + 3 lads licking spoons
      { t0: WOB0, t1: S(6) - 0.05, set: 'alt', noBubble: [4], A: { pivot: [-1.5, 1.4, 0.0], az: 14, el: 6, d: 12.4, sy: 1180 }, B: { d: 11.6, az: 10 }, punch: [{ t: tSp - 0.03, z: 1.06, d: 0.4 }] },
      // 6 USA behind the desk, deadpan: REJECTED
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'alt', boss: true, A: { pivot: [A.boss[0], 2.0, A.boss[1]], az: 8, el: 6, d: 7.4, sy: 1150 }, B: { d: 6.6 }, snap: true },
      // 7 Japan slides a bucket onto the desk
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'alt', A: { pivot: [A.jp[0] - 0.4, 1.3, A.jp[1] - 0.5], az: 24, el: 6, d: 9.4, sy: 1200 }, B: { d: 8.8 }, snap: true },
      // 8 USA: "...you're hired, man." (eating)
      { t0: S(8) - 0.05, t1: GRAB, set: 'alt', boss: true, A: { pivot: [A.boss[0], 2.0, A.boss[1]], az: -6, el: 6, d: 7.0, sy: 1150 }, B: { d: 6.2 }, snap: true, punch: [{ t: tHire - 0.03, z: 1.08 }] },
      // 9 Japan at the lever, same framing as frame 0 (loop) + NEXT card
      { t0: GRAB, t1: T + 1, set: 'alt', last: true, A: F0, B: { d: 11.2 }, snap: true },
    ];
  },
  shake(t) { return (t > CLUNK ? 0.12 : 0) + (t > PULL && t < PULL + 0.3 ? 0.08 : 0); },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    const lv = (sh.set === 'garage' ? st.tm : st.tm2).userData.lever;
    if (sh.set === 'garage') {
      const card = sh.card; st.map.visible = card === 'map'; st.page.visible = card === 'page';
      for (const p of [st.map, st.page]) { p.position.set(0, 2.0 + 0.03 * Math.sin(t * 3), 1.6); p.rotation.set(0, 0, 0.03 * Math.sin(t * 2)); }
      st.us.root.visible = !card; st.tr.root.visible = !card && i <= 3 && i !== 1;
      const atLever = i === 0 || (i === 4 && t > S(4) - 0.05);
      const reach = i === 0 ? 1 : (i === 4 ? smooth(S(4), S(4) + 0.4, t) : 0);
      const mUS = ['nervous', 'smug', 'smug', 'smug', 'smug'][Math.max(0, Math.min(4, i))];
      K.poseBall(st.us, { x: G.us[0] + 0.25 * reach, z: G.us[1], mood: mUS, talk: c.talk('us', t), t, look: atLever ? { x: 0.8, y: 0.1 } : { x: 0.8, y: 0 }, lean: 0.25 * reach, blink: c.blink(t, [3.0, 9.8]) });
      if (st.tr.root.visible) { const pk = easeOut(clamp((t - POP) / 0.18)); let jab = 0; for (const w of [c.W(0, /OFF/), c.W(0, /mine/)]) jab = Math.max(jab, bump(t, w - 0.04, 0.22));
        K.poseBall(st.tr, { x: G.tr[0], z: G.tr[1], scale: Math.max(0.01, pk), hop: 0.5 * bump(t, POP, 0.3), mood: i === 0 ? 'angry' : i === 1 ? 'angry' : 'smug', talk: c.talk('tr', t), t, look: { x: 0.8, y: 0 }, lean: 0.2 * jab, sq: -0.08 * jab, blink: c.blink(t, [6.1]) }); }
      lv.rotation.x = -0.5 + 1.1 * smooth(PULL - 0.1, PULL + 0.08, t) * (t < S(5) ? 1 : 0) + (i === 0 ? 0.08 * Math.sin(t * 14) : 0);
      return;
    }
    // alternate world: interview room
    st.us.root.visible = !sh.last; st.is.root.visible = i <= 6 && !sh.last; st.lads.forEach(b => { b.root.visible = i <= 6 && !sh.last; });
    st.jp.root.visible = (i >= 6 && !sh.boss) || !!sh.last; if (sh.boss) { st.is.root.visible = false; st.lads.forEach(b => { b.root.visible = false; }); }
    if (st.us.root.visible) K.poseBall(st.us, { x: A.boss[0], y: 0.85, z: A.boss[1], mood: i === 6 ? 'neutral' : i === 8 ? 'happy' : 'smug', talk: c.talk('us', t), t, look: { x: 0.3, y: 0 }, sq: i === 8 ? 0.03 * Math.sin(t * 14) : 0, blink: c.blink(t, [S(6) + 0.6]) });
    if (st.is.root.visible) { K.poseBall(st.is, { x: A.is[0], z: A.is[1], mood: 'happy', talk: c.talk('is', t), t, look: { x: 0.2, y: 0.2 }, hop: 0.25 * bump(t, S(5), 0.3) });
      st.lads.forEach((b, k) => K.poseBall(b, { x: A.is[0] + 0.9 + k * 0.6, z: A.is[1] + 0.5 - (k % 2) * 0.4, mood: k % 2 ? 'laugh' : 'happy', t, hop: 0.12 * Math.abs(Math.sin(t * 7 + k)), look: { x: -0.2, y: 0.3 } })); }
    const jpX = sh.last ? G.us[0] + 0.25 * smooth(GRAB, GRAB + 0.4, t) : A.jp[0], jpZ = sh.last ? G.us[1] : A.jp[1];
    if (st.jp.root.visible) K.poseBall(st.jp, { x: jpX, z: jpZ, mood: sh.last ? 'smug' : i === 8 ? 'happy' : 'smug', talk: c.talk('jp', t), t, look: sh.last ? { x: 0.8, y: 0.1 } : { x: -0.6, y: 0.1 }, hop: 0.3 * bump(t, S(7), 0.3), lean: sh.last ? 0.25 * smooth(GRAB, GRAB + 0.4, t) : 0 });
    // the bucket slides across the desk on line 7, stays for line 8
    const sl = smooth(S(7) + 0.4, S(7) + 1.0, t); st.bk.visible = i >= 7 && !sh.last; st.bk.position.set(A.desk[0] + 1.6 - 0.75 * sl, 1.37, A.desk[1] + 0.1); st.bk.rotation.y = t;
    lv.rotation.x = -0.5 + (sh.last ? 0.1 * Math.sin(t * 12) * smooth(GRAB + 0.2, GRAB + 0.4, t) : 0) + (t > CLUNK ? 1.1 : 0);
  },
  bubble(i, sh) {
    if (sh.card) return { yb: 1500, cx: 540 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['A WORLD WITH', '*NO SAINT NICHOLAS*'], { y: 400, size: 104, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t < 1.5) K.chip('WHAT IF · EP 3', 860, 580, { bg: '#D6262E', fg: '#fff', size: 40, rot: 0.06, a: 1 - smooth(1.35, 1.5, t) });
    if (sh.card === 'map' && t > c.W(2, /Turkey/)) K.stamp('BISHOP OF MYRA', t, c.W(2, /Turkey/), { y: 330, size: 100, rot: -4, sub: '4TH CENTURY' });
    if (sh.card === 'page' && t > S(3) + 0.3) K.stamp('THE LEGEND', t, S(3) + 0.3, { y: 330, size: 100, rot: -4, sub: 'SECRET GIFTS IN THE NIGHT' });
    if (t > PULL && t < PULL + 0.3 && sh.set === 'garage') { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.8, LEVER[2])); K.burst(K.clamp(x, 220, 860), K.clamp(y, 700, 1300), (t - PULL) / 0.3, 'CLANK!', { s: 0.6 }); }
    if (t > WOB0 && t < WOB1 + 0.25) {
      const k = clamp((t - WOB0) / (WOB1 + 0.25 - WOB0)); const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H; tmp.getContext('2d').drawImage(K.out, 0, 0);
      ctx.save(); ctx.fillStyle = `rgba(255,255,255,${0.5 * Math.sin(Math.PI * k)})`; for (let s = 0; s < 18; s++) { const y0 = s * H / 18; ctx.drawImage(tmp, 0, y0, W, H / 18, 60 * Math.sin(k * 14 + s * 0.8) * Math.sin(Math.PI * k), y0, W, H / 18); } ctx.fillRect(0, 0, W, H); ctx.restore();
      K.hookText(['WHAT IF...'], { y: 900, size: 170, pop: 0.8 + 0.25 * Math.sin(Math.PI * k), hi: '#FFD23F' });
    }
    if (i === 6 && t > c.W(6, /violations/)) K.stamp('REJECTED', t, c.W(6, /violations/), { y: 1720, size: 110, rot: -6, col: '#ff5a4a' });
    if (i === 8 && t > c.W(8, /hired/)) K.stamp('HIRED', t, c.W(8, /hired/), { y: 1720, size: 120, rot: -6, col: '#4ade80' });
    if (sh.set === 'alt' && i === 5) c.place('NO SAINT NICHOLAS · NO SANTA', t, WOB1 + 0.25, S(6) - 0.08, 330);
    if (t > CLUNK) { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.6, LEVER[2])); K.burst(K.clamp(x, 220, 860), K.clamp(y, 900, 1350), (t - CLUNK) / 0.3, 'CLUNK!', { s: 0.8 }); }
    if (t > T - 1.25) K.hookText(['NEXT: WHAT IF...', '*NO CHICKEN CHRISTMAS?*'], { y: 400, size: 88, box: true, a: smooth(T - 1.25, T - 1.1, t) });
  },
  flash(t) { return (t > PULL && t < PULL + 0.07) ? 0.4 : (t > CLUNK ? 0.35 : 0); },
};

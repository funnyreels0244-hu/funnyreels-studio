// xmas_whatif_kfc — "WHAT IF... NO CHICKEN CHRISTMAS?" (What If · Ep 4). Same garage + Timeline Machine as Ep 1-3; frame 0
// continues Ep 3's last shot (Japan at the lever, same F0 framing). One real-history card (our drawing: queue + calendar 'BOOKED
// WEEKS AHEAD'). Lever -> the same garage as a kitchen: a mountain of turkeys, a TINY oven, an empty shelf. Generic striped bucket
// only (no logo, no Colonel). Ends at the alt-world lever (F0 framing) with the Ep 5 card (What if Austria never had Silent Night?).
// Lines (v1): 0 JP one pull, the 1974 chicken ad NEVER happens | 1 US do it, more turkey | 2 JP real life: book chicken weeks ahead
// 3 US ...let's find out (PULL) | 4 US turkey world! Japan's buying American turkeys | 5 JP ...all of them (twist)
// 6 US then I get NO turkey | 7 JP don't even fit in my oven | 8 US pull it back! | 9 JP ...pre-order only, man | 10 US next one: Silent Night?
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, H, THREE } = K;
const G = { jp: [0.45, -0.1], us: [-1.1, 0.75] };
const A = { us: [1.4, 0.9], jp: [-1.6, -0.6], oven: [0.6, -1.4], shelf: [3.4, -4.6] };
const LEVER = [2.44, 1.6, -1.26];
let PULL = 99, WOB0 = 99, WOB1 = 99, GRAB = 99, CLUNK = 99, DASH = 99;
const F0 = { pivot: [0.35, 1.5, 0.1], az: 6, el: 5, d: 14.8, sx: 540, sy: 1180 };

function realCard() {   // our drawing: a calendar page + a queue of small balls, BOOKED WEEKS AHEAD
  return K.board(1.8, 1.6, (x, Wd, Hd) => {
    x.fillStyle = '#fff6e0'; x.fillRect(0, 0, Wd, Hd); x.strokeStyle = '#3a2a14'; x.lineWidth = 10; x.strokeRect(6, 6, Wd - 12, Hd - 12);
    x.fillStyle = '#d0262e'; x.fillRect(Wd * 0.08, Hd * 0.08, Wd * 0.42, Hd * 0.12); x.fillStyle = '#fff'; x.font = `${Wd * 0.06}px Anton`; x.textAlign = 'center'; x.fillText('DECEMBER', Wd * 0.29, Hd * 0.16);
    x.fillStyle = '#1a1420'; x.font = `${Wd * 0.035}px Anton`; for (let r = 0; r < 5; r++) for (let k = 0; k < 7; k++) { const d = r * 7 + k + 1; if (d > 31) continue; const cx = Wd * (0.11 + k * 0.055), cy = Hd * (0.27 + r * 0.075); x.fillText(String(d), cx, cy); if (d === 24) { x.strokeStyle = '#d0262e'; x.lineWidth = 5; x.beginPath(); x.arc(cx, cy - 8, 20, 0, 7); x.stroke(); } }
    for (let k = 0; k < 7; k++) { const cx = Wd * (0.58 + (k % 4) * 0.1), cy = Hd * (0.25 + Math.floor(k / 4) * 0.2), rr = Wd * 0.04; x.fillStyle = '#C8102E'; x.beginPath(); x.arc(cx, cy, rr, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(cx, cy, rr * 0.55, 0, 7); x.fill(); x.fillStyle = '#d6262e'; x.beginPath(); x.moveTo(cx - rr, cy - rr * 0.6); x.lineTo(cx + rr * 0.2, cy - rr * 2.2); x.lineTo(cx + rr, cy - rr * 0.6); x.closePath(); x.fill(); }
    for (let i = 0; i < 6; i++) { x.fillStyle = i % 2 ? '#f7f5f0' : '#d0262e'; x.fillRect(Wd * (0.6 + i * 0.05), Hd * 0.62, Wd * 0.05, Hd * 0.14); }
    x.fillStyle = '#1a1420'; x.font = `${Wd * 0.085}px Anton`; x.fillText('BOOKED WEEKS AHEAD', Wd / 2, Hd * 0.9);
  }, { depth: 0.04, back: 0xd8ccb0, pw: 800 });
}
function preSign() { return P.signBoard(['PRE-ORDER', 'ONLY'], 1.6, 0.9, { bg: '#fff6e0', fg: '#d0262e', border: '#d0262e' }); }

export default {
  build(c) {
    const gr = c.set('garage', 'garage', {});
    const tm = c.add(gr, P.timeMachine(), 1.7, 0, -2.3, -0.35); tm.userData.lever.scale.setScalar(1.7);
    const card = c.add(gr, realCard(), 0, 0, 0);
    const tk0 = c.add(gr, P.turkey(), 0, 0, 0, 0, 0.8);
    const alt = c.set('alt', 'garage', { kind: 'kitchen' });
    const tm2 = c.add(alt, P.timeMachine(), 1.7, 0, -2.3, -0.35); tm2.userData.lever.scale.setScalar(1.7);
    const tbl = c.add(alt, P.desk(2.2), A.oven[0], 0, A.oven[1], 0, 0.75);
    const ov = c.add(alt, P.tinyOven(), A.oven[0], 0.98, A.oven[1] + 0.05, 0, 0.9);
    const big = c.add(alt, P.turkey(), 0, 0, 0, 0, 1.25);
    const pile = []; for (let r = 0; r < 4; r++) for (let k = 0; k < 4 - r; k++) pile.push(c.add(alt, P.turkey(), A.jp[0] - 1.1 + k * 1.05 + r * 0.52, r * 0.62, A.jp[1] - 0.4 - 0.1 * r, 0.3 * k, 0.95));
    const shelf = c.add(alt, P.signBoard(['TURKEY', '0 LEFT'], 2.0, 1.0, { bg: '#fff6e0', fg: '#d0262e' }), A.shelf[0], 2.6, A.shelf[1], -0.3);
    const sign = c.add(alt, preSign(), 0, 0, 0);
    const bk = c.add(alt, P.bucket(), 0, 0, 0, 0, 0.8);
    const us = c.ball('us'), jp = c.ball('jp'); K.santaHat(jp);
    return { gr, tm, card, tk0, alt, tm2, ov, big, pile, shelf, sign, bk, us, jp };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    PULL = EN(3) + 0.02; WOB0 = EN(3) + 0.14; WOB1 = S(4) - 0.02; DASH = S(11); GRAB = S(11) - 0.1; CLUNK = T - 0.12;
    const t74 = Wd(0, /1974/), tWk = Wd(2, /WEEKS/), tAll = Wd(5, /all/), tNo = Wd(6, /NO/), tOv = Wd(8, /oven/), tPre = Wd(10, /pre-order/), tEm = Wd(7, /EMPTY/), tOne = Wd(9, /ONE/);
    return [
      // 0 frame 0 = Ep 3's last shot: Japan at the lever; USA bursts in with a turkey
      { t0: 0, t1: S(1) - 0.05, set: 'garage', A: F0, B: { d: 11.6 }, punch: [{ t: Wd(0, /LIE/) - 0.03, z: 1.08, kick: 0.06 }] },
      // 1 Japan bursts in: close on Japan, USA at the lever behind
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'garage', A: { pivot: [G.us[0] + 0.3, 1.1, G.us[1]], az: -14, el: 3, d: 8.2, sy: 1230 }, B: { d: 7.4 }, snap: true, punch: [{ t: Wd(1, /OFF/) - 0.03, z: 1.1, kick: 0.05 }] },
      // 2 real-history card
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'garage', card: true, A: { pivot: [0, 2.0, 1.6], az: 2, el: 0, d: 6.8, sy: 860 }, B: { d: 6.1, az: -2 }, snap: true, punch: [{ t: tWk - 0.03, z: 1.06, d: 0.4 }] },
      // 3 USA grabs the lever: '...then let's find out' + PULL
      { t0: S(3) - 0.05, t1: WOB0, set: 'garage', pull: true, A: { pivot: [LEVER[0] - 1.1, 1.4, LEVER[2] + 0.6], az: 34, el: 5, d: 9.4, sx: 600, sy: 1120 }, B: { d: 8.6 }, snap: true, punch: [{ t: PULL, z: 1.12 }] },
      // 4 alternate world kitchen: USA cheers, turkey mountain behind
      { t0: WOB0, t1: S(5) - 0.05, set: 'alt', A: { pivot: [0.2, 1.6, 0.0], az: 10, el: 6, d: 13.4, sy: 1180 }, B: { d: 12.4, az: 6 } },
      // 5 TWIST: Japan on top of ALL the turkeys
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'alt', pileShot: true, A: { pivot: [A.jp[0], 2.9, A.jp[1]], az: -10, el: 2, d: 10.2, sy: 1260 }, B: { d: 9.2 }, snap: true, punch: [{ t: tAll - 0.03, z: 1.1 }] },
      // 6 USA panics, the '0 LEFT' board behind
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'alt', A: { pivot: [A.us[0] + 0.5, 1.6, A.us[1] - 0.8], az: 16, el: 4, d: 8.6, sy: 1200 }, B: { d: 7.6, roll: 3 }, snap: true, punch: [{ t: tNo - 0.03, z: 1.12, kick: 0.06 }] },
      // 7 Japan on the pile, chuckling
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'alt', pileShot: true, A: { pivot: [A.jp[0] + 0.6, 2.7, A.jp[1]], az: 12, el: 6, d: 9.4, sy: 1240 }, B: { d: 8.6, az: 16 }, snap: true, punch: [{ t: tEm - 0.03, z: 1.08 }] },
      // 8 tiny oven gag
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'alt', oven: true, A: { pivot: [A.oven[0] + 0.9, 1.6, A.oven[1] + 0.3], az: -4, el: 9, d: 9.6, sy: 1200 }, B: { d: 8.8, az: 2 }, snap: true, punch: [{ t: tOv - 0.03, z: 1.08 }] },
      // 9 USA close, begging for ONE turkey
      { t0: S(9) - 0.05, t1: S(10) - 0.05, set: 'alt', beg: true, A: { pivot: [A.us[0], 1.15, A.us[1]], az: -14, el: 2, d: 7.0, sy: 1230 }, B: { d: 6.4 }, snap: true, punch: [{ t: tOne - 0.03, z: 1.1, kick: 0.05 }] },
      // 10 Japan holds up the PRE-ORDER ONLY sign
      { t0: S(10) - 0.05, t1: GRAB, set: 'alt', presign: true, A: { pivot: [-0.8, 1.5, 0.6], az: -4, el: 4, d: 11.6, sy: 1200 }, B: { d: 11.0 }, snap: true, punch: [{ t: tPre - 0.03, z: 1.05 }] },
      // 11 USA grabs the alt lever, same framing as frame 0 (loop) + NEXT card
      { t0: GRAB, t1: T + 1, set: 'alt', last: true, A: F0, B: { d: 11.4 }, snap: true },
    ];
  },
  shake(t) { return (t > CLUNK ? 0.12 : 0) + (t > PULL && t < PULL + 0.3 ? 0.08 : 0); },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    const lv = (sh.set === 'garage' ? st.tm : st.tm2).userData.lever;
    if (sh.set === 'garage') {
      st.card.visible = !!sh.card; st.card.position.set(0, 2.0 + 0.03 * Math.sin(t * 3), 1.6); st.card.rotation.set(0, 0, 0.02 * Math.sin(t * 2));
      st.us.root.visible = st.jp.root.visible = st.tk0.visible = !sh.card;
      if (sh.card) return;
      // USA is at the lever from frame 0 (deleting chicken Christmas); Japan bursts in on line 1 and blocks
      const enter = easeOut(clamp((t - 0.45) / 0.4)), reach = i === 0 ? 0.25 : (i === 3 ? 0.25 + 0.1 * smooth(S(3), PULL, t) : 0.12);
      K.poseBall(st.us, { x: G.jp[0], z: G.jp[1], mood: i === 0 ? 'angry' : i === 1 ? 'shock' : 'smug', talk: c.talk('us', t), t, look: i === 0 ? { x: 0.8, y: 0.1 } : { x: -0.8, y: 0 }, lean: reach, blink: c.blink(t, [3.4, 9.6]) });
      st.jp.root.visible = t > 0.4;
      K.poseBall(st.jp, { x: K.lerp(-3.4, G.us[0], enter), z: G.us[1], mood: i === 1 ? 'angry' : i === 2 ? 'smug' : 'shock', talk: c.talk('jp', t), t, look: { x: 0.8, y: 0 }, hop: 0.35 * bump(t, 0.85, 0.3) + 0.25 * bump(t, S(1), 0.3), lean: i === 1 ? 0.15 : 0, blink: c.blink(t, [5.2]) });
      st.tk0.visible = true; st.tk0.position.set(G.jp[0] - 1.15, 0.5 + 0.2 * bump(t, c.W(0, /Christmas/) - 0.08, 0.4), G.jp[1] + 0.55); st.tk0.rotation.y = -0.4;
      lv.rotation.x = -0.5 + 1.1 * smooth(PULL - 0.1, PULL + 0.08, t) * (t < S(4) ? 1 : 0) + (i === 0 ? 0.08 * Math.sin(t * 14) : 0);
      return;
    }
    // alternate world kitchen
    st.jp.root.visible = true; st.us.root.visible = !sh.pileShot && !sh.oven;
    const onPile = i <= 7;
    const jx = onPile ? A.jp[0] + 0.5 : (i === 8 ? A.oven[0] + 1.95 : 0.1), jy = onPile ? 2.45 : 0, jz = onPile ? A.jp[1] - 0.6 : (i === 8 ? A.oven[1] + 0.7 : 0.6);
    if (sh.last) { st.jp.root.visible = true; }
    K.poseBall(st.jp, { x: sh.last ? -0.9 : jx, y: sh.last ? 0 : jy, z: sh.last ? 0.75 : jz, mood: i === 5 ? 'smug' : i === 7 ? 'laugh' : i === 8 ? 'nervous' : i === 10 ? 'smug' : 'happy', talk: c.talk('jp', t), t, look: i === 8 ? { x: -0.9, y: 0.1 } : { x: 0.6, y: 0 }, lean: i === 8 ? -0.12 : 0, hop: 0.25 * bump(t, S(5), 0.3), blink: c.blink(t, [S(5) + 1.1]) });
    const EN = c.EN; const dash = sh.dash ? smooth(S(8), EN(8) - 0.2, t) : 0;
    const ux = sh.last ? K.lerp(A.us[0], G.jp[0] + 0.25, smooth(GRAB, GRAB + 0.5, t)) : (sh.dash ? K.lerp(A.us[0] - 0.6, LEVER[0] - 0.9, dash) : A.us[0]);
    const uz = sh.last ? K.lerp(A.us[1], G.jp[1], smooth(GRAB, GRAB + 0.5, t)) : (sh.dash ? K.lerp(A.us[1], LEVER[2] + 1.0, dash) : A.us[1]);
    if (st.us.root.visible) K.poseBall(st.us, { x: ux, z: uz, mood: i === 4 ? 'happy' : i === 6 ? 'shock' : i === 9 ? 'angry' : i === 10 ? 'sad' : i === 11 ? 'nervous' : 'shock', talk: c.talk('us', t), t, look: sh.last ? { x: 0.8, y: 0.1 } : (sh.dash ? { x: 0.9, y: 0 } : { x: -0.8, y: 0.1 }), hop: (sh.dash ? 0.15 * Math.abs(Math.sin(t * 12)) : 0) + 0.3 * bump(t, S(4), 0.3), lean: sh.last ? 0.25 * smooth(GRAB + 0.4, GRAB + 0.7, t) : 0, blink: c.blink(t, [S(4) + 1.5]) });
    // giant turkey vs tiny oven on line 7 (keeps bumping the door)
    const push = Math.max(0, Math.sin(t * 8));
    st.big.visible = i === 8; st.big.position.set(A.oven[0] + 0.05 * push, 1.62 + 0.05 * push, A.oven[1] + 0.05); st.big.rotation.set(0, -0.3, 0.05 * push);
    st.ov.userData.door && (st.ov.userData.door.rotation.y = -0.4 * push);
    st.pile.forEach(p => { p.visible = !sh.oven; });
    st.sign.visible = !!sh.presign; st.sign.position.set(-1.42, 1.0 + 0.25 * easeOut(clamp((t - S(9)) / 0.3)), 1.0); st.sign.rotation.set(0, -0.15, 0.04 * Math.sin(t * 3));
    st.bk.visible = !!sh.presign; st.bk.position.set(0.95, 0, 1.4);
    lv.rotation.x = -0.5 + (sh.last ? 0.1 * Math.sin(t * 12) * smooth(GRAB + 0.2, GRAB + 0.4, t) : 0) + (t > CLUNK ? 1.1 : 0);
  },
  bubble(i, sh) {
    if (sh.card) return { yb: 1560, cx: 540 };
    if (sh.pileShot) return { yb: 1760, cx: 540 };
    if (i === 4) return { cx: 770, maxW: 470, maxLines: 3 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['A WORLD WITH', '*NO CHICKEN CHRISTMAS*'], { y: 400, size: 96, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t < 1.5) K.chip('WHAT IF · EP 4', 860, 580, { bg: '#D6262E', fg: '#fff', size: 40, rot: 0.06, a: 1 - smooth(1.35, 1.5, t) });
    if (sh.card && t > S(2) + 0.2) K.chip('REAL HISTORY', 540, 330, { bg: '#FFD23F', fg: '#1A1420', size: 50, rot: -0.03 });
    if (sh.card && t > c.W(2, /^ad$/)) K.stamp('1974', t, c.W(2, /^ad$/), { y: 1640, size: 120, rot: -6, sub: 'THE CHRISTMAS CHICKEN AD' });
    if (t > PULL && t < PULL + 0.3 && sh.set === 'garage') { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.8, LEVER[2])); K.burst(K.clamp(x, 220, 860), K.clamp(y, 700, 1300), (t - PULL) / 0.3, 'CLANK!', { s: 0.6 }); }
    if (t > WOB0 && t < WOB1 + 0.25) {
      const k = clamp((t - WOB0) / (WOB1 + 0.25 - WOB0)); const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H; tmp.getContext('2d').drawImage(K.out, 0, 0);
      ctx.save(); ctx.fillStyle = `rgba(255,255,255,${0.5 * Math.sin(Math.PI * k)})`; for (let s = 0; s < 18; s++) { const y0 = s * H / 18; ctx.drawImage(tmp, 0, y0, W, H / 18, 60 * Math.sin(k * 14 + s * 0.8) * Math.sin(Math.PI * k), y0, W, H / 18); } ctx.fillRect(0, 0, W, H); ctx.restore();
      K.hookText(['WHAT IF...'], { y: 900, size: 170, pop: 0.8 + 0.25 * Math.sin(Math.PI * k), hi: '#FFD23F' });
    }
    if (sh.set === 'alt' && i === 4) c.place('NO 1974 AD · NO CHICKEN CHRISTMAS', t, WOB1 + 0.25, S(5) - 0.08, 1720);
    if (sh.pileShot && i === 5 && t > c.W(5, /all/)) K.stamp('SOLD TO JAPAN', t, c.W(5, /all/), { y: 330, size: 100, rot: -5, sub: 'EVERY. SINGLE. ONE.' });
    if (i === 6 && t > c.W(6, /NO/)) K.stamp('NO TURKEY', t, c.W(6, /NO/), { y: 330, size: 120, rot: -6, col: '#ff5a4a' });
    if (sh.oven && t > c.W(8, /oven/)) { const [x, y] = K.scr(V(A.oven[0], 2.0, A.oven[1])); K.burst(K.clamp(x, 240, 840), K.clamp(y, 500, 1200), clamp((t - c.W(8, /oven/)) / 0.5), "WON'T FIT", { s: 0.7, fs: 54 }); }
    if (t > CLUNK) { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.6, LEVER[2])); K.burst(K.clamp(x, 220, 860), K.clamp(y, 900, 1350), (t - CLUNK) / 0.3, 'CLUNK!', { s: 0.8 }); }
    if (t > T - 1.25) K.hookText(['NEXT: WHAT IF...', '*NO SILENT NIGHT?*'], { y: 400, size: 88, box: true, a: smooth(T - 1.25, T - 1.1, t) });
  },
  flash(t) { return (t > PULL && t < PULL + 0.07) ? 0.4 : (t > CLUNK ? 0.35 : 0); },
};

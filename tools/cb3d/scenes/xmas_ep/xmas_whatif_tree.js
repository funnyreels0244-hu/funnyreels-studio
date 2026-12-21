// xmas_whatif_tree — "WHAT IF... NO GERMAN TREE?" (What If · Ep 2). Same garage + Timeline Machine as Ep 1, frame 0
// continues Ep 1's last line. 1848 London paper (our own drawing), 1850 US magazine copy with the moustache scrubbed out,
// lever -> alternate 1848 London where everyone decorates a ROCK, Turkey's jinx by a fireplace, USA grabs the lever,
// CLUNK, NEXT card (Ep 3: no Saint Nicholas). Saint Nicholas himself is never joked about.
// Lines: 0 DE Don't. Touch. That lever. | 1 US Relax, what's special about your tree? | 2 DE 1848 Albert's tree, London paper
// 3 DE YOUR magazine copied it, erased his mustache | 4 US ...weird mustache, bro (lever) | 5 UK decorate a ROCK
// 6 US ...presents UNDER the rock, man | 7 TR nobody can take MY saint, my friend | 8 US ...Turkey. You shouldn't have said that.
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, H, THREE } = K;
const G = { us: [0.2, -0.1], de: [2.1, 0.35], tree: [-2.4, -1.6] };
const A = { uk: [-1.15, 0.9], us: [1.25, 0.7], rock: [0.1, -1.0] };
const LEVER = [2.44, 1.6, -1.26];
let PULL = 99, WOB0 = 99, WOB1 = 99, CLUNK = 99, GRAB = 99, DIN = 99;

function paper(title, year, scrubbed) {   // our own drawing: royal couple of balls by a tree
  return K.board(1.5, 1.9, (x, Wd, Hd) => {
    x.fillStyle = '#f1e7cf'; x.fillRect(0, 0, Wd, Hd); x.strokeStyle = '#3a2a14'; x.lineWidth = 8; x.strokeRect(10, 10, Wd - 20, Hd - 20);
    x.fillStyle = '#2a1a0a'; x.textAlign = 'center'; x.font = `${Wd * 0.085}px Anton`; x.fillText(title, Wd / 2, Hd * 0.09); x.font = `${Wd * 0.06}px Anton`; x.fillText(year, Wd / 2, Hd * 0.15);
    x.fillRect(Wd * 0.08, Hd * 0.17, Wd * 0.84, 4);
    x.fillStyle = '#2f6a3a'; x.beginPath(); x.moveTo(Wd * 0.5, Hd * 0.22); x.lineTo(Wd * 0.72, Hd * 0.7); x.lineTo(Wd * 0.28, Hd * 0.7); x.closePath(); x.fill(); x.strokeStyle = '#1a1420'; x.lineWidth = 5; x.stroke();
    for (let k = 0; k < 9; k++) { x.fillStyle = ['#d6262e', '#f4bf2a', '#2156b0'][k % 3]; x.beginPath(); x.arc(Wd * (0.36 + (k % 3) * 0.14), Hd * (0.38 + Math.floor(k / 3) * 0.1), 9, 0, 7); x.fill(); }
    // two royal balls in front of the tree (plain colours, no real faces)
    const ball = (cx, col) => { x.fillStyle = col; x.beginPath(); x.arc(cx, Hd * 0.78, Wd * 0.12, 0, 7); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.beginPath(); x.arc(cx - 12, Hd * 0.76, 8, 0, 7); x.arc(cx + 12, Hd * 0.76, 8, 0, 7); x.fill(); x.fillStyle = '#111'; x.beginPath(); x.arc(cx - 12, Hd * 0.76, 4, 0, 7); x.arc(cx + 12, Hd * 0.76, 4, 0, 7); x.fill(); };
    ball(Wd * 0.33, '#c84a5a'); ball(Wd * 0.67, '#3a5aa0');
    // tiara + moustache
    x.fillStyle = '#f4bf2a'; x.beginPath(); x.moveTo(Wd * 0.27, Hd * 0.69); x.lineTo(Wd * 0.3, Hd * 0.65); x.lineTo(Wd * 0.33, Hd * 0.68); x.lineTo(Wd * 0.36, Hd * 0.65); x.lineTo(Wd * 0.39, Hd * 0.69); x.closePath(); x.fill();
    x.fillStyle = '#3a2410'; x.beginPath(); x.ellipse(Wd * 0.64, Hd * 0.815, 16, 7, 0.3, 0, 7); x.ellipse(Wd * 0.70, Hd * 0.815, 16, 7, -0.3, 0, 7); x.fill();
    if (scrubbed) { x.fillStyle = '#f1e7cf'; x.beginPath(); x.ellipse(Wd * 0.67, Hd * 0.815, 30, 14, 0, 0, 7); x.fill(); x.fillStyle = '#3a5aa0'; x.beginPath(); x.ellipse(Wd * 0.67, Hd * 0.815, 24, 10, 0, 0, 7); x.fill();
      x.fillStyle = '#f1e7cf'; x.fillRect(Wd * 0.25, Hd * 0.63, Wd * 0.16, Hd * 0.065); x.strokeStyle = '#d6262e'; x.lineWidth = 6; x.beginPath(); x.ellipse(Wd * 0.67, Hd * 0.815, 44, 26, 0, 0, 7); x.stroke(); }
  }, { depth: 0.04, back: 0xd8ccb0, pw: 600 });
}

export default {
  build(c) {
    const gr = c.set('garage', 'garage', {});
    const tm = c.add(gr, P.timeMachine(), 1.7, 0, -2.3, -0.35); tm.userData.lever.scale.setScalar(1.7);
    const tree = c.add(gr, P.xmasTree(3.0), G.tree[0], 0, G.tree[1]);
    const p48 = c.add(gr, paper('ILLUSTRATED LONDON NEWS', '1848', false), 0, 0, 0);
    const p50 = c.add(gr, paper("GODEY'S LADY'S BOOK", '1850 · USA', true), 0, 0, 0);
    const alt = c.set('alt', 'street', { variant: 'night' });
    const rock = c.add(alt, P.rockWithTinsel(), A.rock[0], 0, A.rock[1], 0, 1.15);
    const rocks = [[-4.2, -4.6], [4.4, -4.4], [-6.0, -2.2]].map(([x, z], k) => c.add(alt, P.rockWithTinsel(), x, 0, z, k, 0.7));
    const gifts = [[0xd6262e, 0xf4bf2a], [0x2156b0, 0xf7f5f0], [0x2f7d3a, 0xd6262e]].map(([a, b], k) => c.add(alt, P.present(0.6, a, b), 0, 0, 0));
    const fp = c.set('fire', 'garage', { kind: 'hq' });
    const fire = c.add(fp, P.fireplace(), 0.9, 0, -3.6);
    const cup = c.add(fp, P.teacup(), 0, 0, 0, 0, 1.3);
    const us = c.ball('us'), de = c.ball('de'), uk = c.ball('uk', { R: 1.0 }), tr = c.ball('tr');
    K.topHat(uk);
    return { gr, tm, tree, p48, p50, alt, rock, rocks, gifts, fp, fire, cup, us, de, uk, tr };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    PULL = EN(4) + 0.02; WOB0 = EN(4) + 0.14; WOB1 = S(5) + 0.08; GRAB = Wd(8, /You/) - 0.1; CLUNK = T - 0.12; DIN = EN(8) + 0.03;
    const dW = Wd(0, /Don't/), tW = Wd(0, /Touch/), lW = Wd(0, /That/), t48 = Wd(2, /1848/), tLon = Wd(2, /London/), tEr = Wd(3, /erased/), tRock = Wd(5, /ROCK/), tUnd = Wd(6, /UNDER/), tMy = Wd(7, /MY/);
    return [
      // 0 frame 0 = Ep 1's last shot: Germany between USA and the lever, one punch per word
      { t0: 0, t1: S(1) - 0.05, set: 'garage', A: { pivot: [1.2, 1.4, 0.1], az: 10, el: 4, d: 11.6, sx: 540, sy: 1200 }, B: { d: 11.0 }, punch: [{ t: dW, z: 1.07, kick: 0.05 }, { t: tW, z: 1.07, kick: 0.05 }, { t: lW, z: 1.08, kick: 0.06 }] },
      // 1 USA shrugs, points at Germany's tree: two-shot with the tree
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'garage', A: { pivot: [-0.6, 1.4, 0.0], az: -18, el: 5, d: 12.6, sy: 1180 }, B: { d: 11.8, az: -14 }, snap: true },
      // 2 Germany close: "1848"
      { t0: S(2) - 0.05, t1: tLon - 0.1, set: 'garage', A: { pivot: [G.de[0], 1.0, G.de[1]], az: 10, el: 2, d: 7.4, sy: 1230 }, B: { d: 6.9 }, snap: true, punch: [{ t: t48 - 0.03, z: 1.08, d: 0.35 }] },
      // 3 the 1848 paper close
      { t0: tLon - 0.1, t1: S(3) - 0.05, set: 'garage', paper: 48, A: { pivot: [0, 2.0, 1.6], az: 0, el: 0, d: 7.2, sy: 840 }, B: { d: 6.8 }, snap: true },
      // 4 "Then YOUR magazine" Germany jabs at USA: OTS
      { t0: S(3) - 0.05, t1: tEr - 0.1, set: 'garage', A: { pivot: [G.us[0], 1.0, G.us[1]], az: 30, el: 4, d: 9.4, sx: 470, sy: 1230 }, B: { d: 8.8, az: 26 }, snap: true },
      // 5 the 1850 copy, moustache scrubbed
      { t0: tEr - 0.1, t1: S(4) - 0.05, set: 'garage', paper: 50, A: { pivot: [0, 2.0, 1.6], az: 0, el: 0, d: 7.2, sy: 840 }, B: { d: 6.7 }, snap: true, punch: [{ t: Wd(3, /mustache/) - 0.03, z: 1.1 }] },
      // 6 USA walks to the lever: "...it was a weird mustache, bro." + PULL
      { t0: S(4) - 0.05, t1: WOB0, set: 'garage', A: { pivot: [LEVER[0] - 1.1, 1.4, LEVER[2] + 0.6], az: 34, el: 5, d: 9.4, sx: 600, sy: 1120 }, B: { d: 8.8 }, snap: true, punch: [{ t: PULL, z: 1.12 }] },
      // 7 alternate 1848 London: UK ball, the ROCK
      { t0: WOB0, t1: tRock - 0.05, set: 'alt', A: { pivot: [-0.4, 1.5, 0.3], az: 8, el: 6, d: 14.2, sy: 1150 }, B: { az: 2, d: 13.2 }, snow: 0.7 },
      { t0: tRock - 0.05, t1: tUnd - 0.1, set: 'alt', rockshot: true, A: { pivot: [A.rock[0], 0.9, A.rock[1]], az: -4, el: 30, d: 15.0, sy: 980 }, B: { d: 14.0 }, snap: true, snow: 0.7, punch: [{ t: tRock - 0.02, z: 1.08 }, { t: c.EN(5) + 0.03, z: 1.1, kick: 0.05 }] },
      // 8 USA, presents squashed under the rock
      { t0: tUnd - 0.1, t1: S(7) - 0.05, set: 'alt', A: { pivot: [0.4, 1.2, -0.2], az: -22, el: 8, d: 10.4, sy: 1200 }, B: { d: 9.6 }, snap: true, snow: 0.7, punch: [{ t: tUnd - 0.03, z: 1.1 }] },
      // 9 Turkey by the fireplace, tea, smug jinx
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'fire', A: { pivot: [-0.3, 1.2, 0.6], az: -6, el: 4, d: 9.4, sy: 1210 }, B: { d: 8.6 }, snap: true, punch: [{ t: tMy - 0.03, z: 1.08, d: 0.35 }] },
      // 10 garage: USA turns slowly to the lever
      { t0: S(8) - 0.05, t1: GRAB, set: 'garage', A: { pivot: [G.us[0], 1.0, G.us[1]], az: 0, el: 2, d: 7.2, sy: 1230 }, B: { d: 6.6 }, snap: true },
      // 11 USA at the lever, Germany pops in (same framing as frame 0 for the loop)
      { t0: GRAB, t1: T + 1, set: 'garage', A: { pivot: [1.2, 1.4, 0.1], az: 10, el: 4, d: 11.6, sx: 540, sy: 1200 }, B: { d: 11.2 }, snap: true },
    ];
  },
  shake(t) { return (t > CLUNK ? 0.12 : 0) + (t > PULL && t < PULL + 0.3 ? 0.08 : 0); },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (sh.set === 'garage') {
      const atLever = (i === 4 && t > S(4) - 0.05) || t > GRAB - 0.05;
      const usP = G.us;
      st.us.root.visible = true; st.de.root.visible = !sh.paper; if (sh.paper) st.us.root.visible = false;
      const dIn = t > DIN ? DIN : -1;
      const deShow = i <= 3 || (dIn > 0);
      st.de.root.visible = deShow && !sh.paper;
      const usM = i === 0 ? 'nervous' : i === 1 ? 'smug' : i === 3 ? 'shock' : i === 4 ? 'smug' : i === 8 ? (t > GRAB ? 'smug' : 'neutral') : 'neutral';
      const reach = atLever ? smooth(S(4), S(4) + 0.4, t) * (i === 4 ? 1 : 0) + (t > GRAB ? smooth(GRAB, GRAB + 0.3, t) : 0) : 0;
      K.poseBall(st.us, { x: usP[0] + 0.25 * reach, z: usP[1], mood: usM, talk: c.talk('us', t), t, look: atLever ? { x: 0.8, y: 0.1 } : i === 1 ? { x: -0.8, y: 0 } : { x: 0.8, y: 0 }, lean: 0.25 * reach + (i === 0 ? -0.2 * Math.max(bump(t, c.W(0, /Don't/), 0.25), bump(t, c.W(0, /Touch/), 0.25), bump(t, c.W(0, /That/), 0.25)) : 0), blink: c.blink(t, [3.4, 20.1]) });
      if (st.de.root.visible) {
        const late = dIn > 0; const pk = late ? easeOut(clamp((t - dIn) / 0.18)) : 1;
        const dp = G.de;
        let jab = 0; for (const w of [c.W(0, /Don't/), c.W(0, /Touch/), c.W(0, /That/)]) jab = Math.max(jab, bump(t, w - 0.04, 0.22));
        K.poseBall(st.de, { x: dp[0], z: dp[1], scale: Math.max(0.01, pk), hop: late ? 0.5 * bump(t, dIn, 0.3) : 0, mood: i === 0 ? (t > c.W(0, /That/) ? 'angry' : 'shock') : i === 1 ? 'angry' : i === 2 ? 'smug' : late ? 'shock' : 'angry', talk: c.talk('de', t), t, look: { x: -0.8, y: 0 }, lean: -0.2 * jab, sq: -0.08 * jab, blink: c.blink(t, [5.2]) });
      }
      // papers held up between them (close shots only)
      st.p48.visible = sh.paper === 48; st.p50.visible = sh.paper === 50;
      for (const p of [st.p48, st.p50]) { p.position.set(0, 2.0 + 0.03 * Math.sin(t * 3), 1.6); p.rotation.set(0, 0, 0.03 * Math.sin(t * 2)); }
      const lv = st.tm.userData.lever;
      lv.rotation.x = t < S(5) ? -0.5 + 1.1 * smooth(PULL - 0.1, PULL + 0.08, t) : (t > CLUNK ? 0.6 : -0.5 + 0.1 * Math.sin(t * 12) * smooth(GRAB + 0.2, GRAB + 0.4, t));
      return;
    }
    if (sh.set === 'alt') {
      st.uk.root.visible = true; st.us.root.visible = i >= 6 || t > c.W(5, /ROCK/);
      K.poseBall(st.uk, { x: A.uk[0], z: A.uk[1], mood: i === 5 ? 'happy' : 'smug', talk: c.talk('uk', t), t, look: { x: 0.7, y: 0 }, hop: 0.2 * bump(t, c.W(5, /ROCK/), 0.3) });
      if (st.us.root.visible) K.poseBall(st.us, { x: A.us[0], z: A.us[1], mood: i === 6 ? 'angry' : 'shock', talk: c.talk('us', t), t, look: { x: -0.5, y: 0 }, sq: i === 6 ? -0.08 * bump(t, c.W(6, /UNDER/), 0.35) : 0 });
      const r0 = c.EN(5) - 0.22, rt = t - r0; st.rock.visible = rt > 0; st.rock.scale.setScalar(1.15); st.rock.position.y = rt < 0.25 ? 6 * (1 - (rt / 0.25) ** 2) : 0.05 * settle(t, r0 + 0.25, 20, 6);
      // presents squashed under the rock on line 6 (they stick out from under it)
      st.gifts.forEach((g, k) => { g.visible = t > c.W(5, /Everybody/) - 0.1; g.position.set(A.rock[0] - 0.9 + k * 0.9, 0, A.rock[1] + 1.05); g.scale.set(1, 1 - 0.6 * smooth(r0 + 0.2, r0 + 0.28, t), 1); g.rotation.y = k * 0.4; });
      return;
    }
    // fireplace (Turkey)
    st.tr.root.visible = true; st.fire.userData.update && st.fire.userData.update(t); K.warm.intensity = 14 + 3 * Math.sin(t * 13); K.warm.position.set(0.9, 1.2, -2.6);
    K.poseBall(st.tr, { x: -0.9, z: 0.9, mood: 'smug', talk: c.talk('tr', t), t, look: { x: 0.2, y: 0 }, lean: 0.04 * Math.sin(t * 2), blink: c.blink(t, [S(7) + 0.9]) });
    st.cup.position.set(-2.05, 1.5 + 0.04 * Math.sin(t * 2), 1.2);
  },
  bubble(i, sh) {
    if (sh.paper) return { yb: 1500, cx: 540 };
    if (sh.rockshot) return { yb: 470, cx: 540 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['A WORLD WITH', '*NO GERMAN TREE*'], { y: 400, size: 112, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t < 1.5) K.chip('WHAT IF · EP 2', 860, 580, { bg: '#D6262E', fg: '#fff', size: 40, rot: 0.06, a: 1 - smooth(1.35, 1.5, t) });
    if (!sh.paper && t > c.W(2, /1848/) && t < S(3) - 0.05) K.stamp('ILLUSTRATED LONDON NEWS', t, c.W(2, /1848/), { y: 420, size: 92, rot: -4, sub: '1848 · PRINCE ALBERT, BORN IN GERMANY' });
    if (!sh.paper && t > c.W(3, /magazine/) && t < S(4) - 0.05) K.stamp("GODEY'S LADY'S BOOK", t, c.W(3, /magazine/), { y: 420, size: 96, rot: -4, sub: '1850 · US MAGAZINE COPY' });
    if (t > PULL && t < PULL + 0.3 && sh.set === 'garage') { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.8, LEVER[2])); K.burst(x, y, (t - PULL) / 0.3, 'CLANK!', { s: 0.6 }); }
    if (t > WOB0 && t < WOB1) {
      const k = (t - WOB0) / (WOB1 - WOB0); const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H; tmp.getContext('2d').drawImage(K.out, 0, 0);
      ctx.save(); ctx.fillStyle = `rgba(255,255,255,${0.5 * Math.sin(Math.PI * k)})`; for (let s = 0; s < 18; s++) { const y0 = s * H / 18; ctx.drawImage(tmp, 0, y0, W, H / 18, 60 * Math.sin(k * 14 + s * 0.8) * Math.sin(Math.PI * k), y0, W, H / 18); } ctx.fillRect(0, 0, W, H); ctx.restore();
      K.hookText(['WHAT IF...'], { y: 900, size: 170, pop: 0.8 + 0.25 * Math.sin(Math.PI * k), hi: '#FFD23F' });
    }
    c.place('LONDON · 1848 · NO TREE', t, WOB1, c.W(5, /ROCK/) - 0.08);
    { const rl = c.EN(5) + 0.03; if (t > rl && sh.rockshot) K.stamp('THE CHRISTMAS ROCK', t, rl, { y: 620, size: 100, rot: -5 }); }
    if (i === 6 && sh.set === 'alt') K.symbolsFor(st.us, 'angry', t);
    if (sh.set === 'fire') c.place('MEANWHILE, TURKEY', t, S(7), S(8) - 0.08);
    if (t > DIN) { K.symbolsFor(st.de, 'shock', t); }
    if (t > CLUNK) { const [x, y] = K.scr(V(LEVER[0], LEVER[1] + 0.6, LEVER[2])); K.burst(K.clamp(x, 220, 860), K.clamp(y, 900, 1350), (t - CLUNK) / 0.3, 'CLUNK!', { s: 0.8 }); }
    if (t > T - 1.25) K.hookText(['NEXT: WHAT IF...', '*NO SAINT NICHOLAS?*'], { y: 400, size: 92, box: true, a: smooth(T - 1.25, T - 1.1, t) });
  },
  flash(t) { return (t > PULL && t < PULL + 0.07) ? 0.4 : (t > CLUNK ? 0.35 : 0); },
};

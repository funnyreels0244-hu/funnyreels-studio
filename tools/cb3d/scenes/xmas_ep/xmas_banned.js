// xmas_banned — "THE YEAR ENGLAND CANCELLED CHRISTMAS" (Tue A). Street. England (the government: scroll, no religious
// symbols) vs its colony Massachusetts (small ball, plain colonial hat). The joke is a government banning a party.
// Lines: 0 ENG Christmas is now ILLEGAL | 1 MA Canterbury rioting, Plum Pudding Riots | 2 ENG ...delicious, honestly
// 3 MA Amateur, ban it WICKED hard | 4 MA Boston. 1659. | 5 MA Christmas? Five shilling FINE | 6 ENG how many paid?
// 7 MA ...no record of anyone, bro | 8 ENG 1681, king says drop your ban | 9 MA Fine. NOT a holiday
// 10 MA ...1856. legal holiday (loop seam -> "Christmas is now ILLEGAL.")
// Riot is cartoony: puddings arc through the air and land on the cobbles; nobody is hit.
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, THREE } = K;
const EN = [-1.15, 0.85], MA = [1.2, 0.55], ENb = [-1.2, 0.8], MAb = [1.15, 0.6];

function pudding() {
  const g = new THREE.Group();
  const b = K.M(new THREE.SphereGeometry(0.42, 24, 16), K.toon(0x5a3018), { outline: 0.02 }); b.scale.y = 0.85; b.position.y = 0.36; g.add(b);
  const cus = K.M(new THREE.SphereGeometry(0.43, 24, 10, 0, Math.PI * 2, 0, Math.PI * 0.32), K.toon(0xf7efd6), { outline: 0.015 }); cus.position.y = 0.37; cus.scale.y = 0.85; g.add(cus);
  for (const s of [-1, 1]) { const l = K.M(new THREE.SphereGeometry(0.12, 10, 6), K.toon(0x2f7d3a), { outline: 0.01 }); l.scale.set(1.4, 0.35, 0.6); l.position.set(s * 0.1, 0.74, 0); l.rotation.z = s * 0.5; g.add(l); }
  const be = K.M(new THREE.SphereGeometry(0.06, 10, 8), K.toon(0xd6262e), { outline: 0.008 }); be.position.set(0, 0.77, 0.04); g.add(be);
  return g;
}
function coin() {
  const g = new THREE.Group();
  const face = K.canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#e8b84a'; x.beginPath(); x.arc(128, 128, 126, 0, 7); x.fill(); x.strokeStyle = '#9a6a18'; x.lineWidth = 12; x.beginPath(); x.arc(128, 128, 108, 0, 7); x.stroke(); x.fillStyle = '#7a4a10'; x.font = '120px Anton'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('5s', 128, 136); });
  const mats = K.toon(0xffffff, { map: face });
  const c = K.M(new THREE.CylinderGeometry(0.75, 0.75, 0.12, 40), mats, { outline: 0.02 }); c.rotation.x = Math.PI / 2; g.add(c);
  return g;
}
function calendar() {
  return P.signBoard(['DEC 25 · 1856', 'LEGAL HOLIDAY', '(FINALLY)'], 1.6, 1.8, { bg: '#fbf7ee', fg: '#c8202c' });
}

let SW = 99, SKIP = 99;
export default {
  build(c) {
    const st1 = c.set('eng', 'street', { variant: 'day' });
    const notice = c.add(st1, P.signBoard(['NO CHRISTMAS', 'BY ORDER OF PARLIAMENT'], 2.6, 1.3, { post: 2.5, posts2: true, bg: '#fff6e0', fg: '#1a1420' }), 1.7, 0, -2.9, -0.12);
    const shop = c.add(st1, P.signBoard(['OPEN ON', 'CHRISTMAS'], 1.8, 0.9, { post: 2.6, bg: '#2f7d3a', fg: '#fff6e0' }), 3.4, 0, -3.4, -0.25);
    const town = [0, 1, 2].map(k => { const b = c.ball('en', { key: 'tw' + k, R: 0.55 }); K.santaHat(b); b.noAct = false; return b; });
    const puds = []; for (let k = 0; k < 6; k++) puds.push(c.add(st1, pudding(), 0, 0, 0));
    const st2 = c.set('bos', 'street', { variant: 'snow' });
    const law = c.add(st2, P.scroll(['MASSACHUSETTS BAY', 'LAW · 1659', 'CHRISTMAS:', '5 SHILLING FINE'], 1.5, 1.9, {}), MAb[0] - 1.9, 1.35, MAb[1] - 0.9, 0.2);
    const cn = c.add(st2, coin(), 0, 0, 0);
    const cal = c.add(st2, calendar(), 0, 0, 0);
    const tree = c.add(st2, P.xmasTree(2.6), -3.6, 0, -3.4);
    const eng = c.ball('en', { key: 'eng' }); const sc = P.scroll(['NO', 'CHRISTMAS'], 0.6, 0.75, {}); eng.body.add(sc); sc.position.set(-1.05, -0.1, 0.35); sc.rotation.set(0, 0.3, 0.15);
    const crown = K.crownHat(eng); crown.visible = false;
    const ma = c.ball('ma', { key: 'ma', R: 0.85 }); K.pilgrimHat(ma);
    return { st1, st2, notice, shop, town, puds, law, cn, cal, tree, eng, sc, crown, ma };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W;
    SW = c.EN(3) + 0.02; SKIP = S(10) - 0.05;
    const two = { pivot: [0, 1.15, 0.6], az: -6, el: 4, d: 14.4, sy: 1230 };
    const one = (p, az, d = 8.6, el = 3) => ({ pivot: [p[0], 1.0, p[1]], az, el, d, sy: 1230 });
    const tPlum = Wd(1, /Plum/), tWick = Wd(3, /WICKED/), tFine = Wd(5, /FINE/), tKing = Wd(8, /king/), tNot = Wd(9, /NOT/), tHol = Wd(10, /holiday/);
    return [
      // 0 hook: England slaps the notice up, town shocked
      { t0: 0, t1: S(1) - 0.05, set: 'eng', A: two, B: { az: -2, d: 13.4 }, punch: [{ t: Wd(0, /ILLEGAL/) - 0.03, z: 1.1 }] },
      // 1 Massachusetts OTS from behind England; puddings start flying
      { t0: S(1) - 0.05, t1: tPlum - 0.1, set: 'eng', A: { pivot: [MA[0], 1.0, MA[1]], az: -30, el: 4, d: 9.6, sx: 600, sy: 1230 }, B: { d: 9.0, az: -26 }, snap: true },
      // 2 wide riot: puddings arc across, stamp
      { t0: tPlum - 0.1, t1: S(2) - 0.05, set: 'eng', riot: true, A: { pivot: [0.6, 1.6, -0.2], az: 8, el: 8, d: 16.4, sy: 1150 }, B: { d: 15.0, az: 2 }, snap: true },
      // 3 England close, sniffing the pudding that landed by him: punch
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'eng', A: { pivot: [EN[0] + 0.45, 0.95, EN[1] + 0.2], az: 14, el: 6, d: 7.2, sy: 1240 }, B: { d: 6.7 }, snap: true, punch: [{ t: Wd(2, /delicious/) - 0.03, z: 1.1 }] },
      // 4 Massachusetts low angle, smug: "Watch me ban it WICKED hard"
      { t0: S(3) - 0.05, t1: SW, set: 'eng', A: { pivot: [MA[0], 1.05, MA[1]], az: -8, el: -5, d: 7.8, sy: 1230 }, B: { d: 7.2 }, snap: true, punch: [{ t: tWick - 0.03, z: 1.14 }] },
      // 5 Boston 1659: wide establishing with the law scroll
      { t0: SW, t1: S(5) - 0.05, set: 'bos', A: { pivot: [MAb[0] - 0.9, 1.35, MAb[1] - 0.2], az: 6, el: 5, d: 10.6, sy: 1180 }, B: { d: 9.4, az: 0 }, snow: 0.5 },
      // 6 coin drops: "Five shilling FINE"
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'bos', A: { pivot: [MAb[0] - 0.6, 1.4, MAb[1] + 0.4], az: -14, el: 4, d: 8.8, sy: 1150 }, B: { d: 8.0 }, snap: true, snow: 0.5, punch: [{ t: tFine - 0.03, z: 1.12 }] },
      // 7 England (now in Boston) asks: OTS from behind Massachusetts
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'bos', A: { pivot: [ENb[0], 1.0, ENb[1]], az: 30, el: 4, d: 9.4, sx: 480, sy: 1230 }, B: { d: 8.8, az: 26 }, snap: true, snow: 0.5 },
      // 8 Massachusetts deflates: crash zoom, NO RECORD stamp
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'bos', A: one(MAb, -4, 6.8, 2), B: { d: 6.3 }, snap: true, snow: 0.5, punch: [{ t: Wd(7, /anyone/) - 0.03, z: 1.1 }] },
      // 9 England with a crown: 1681
      { t0: S(8) - 0.05, t1: tKing - 0.05, set: 'bos', A: one(ENb, 12, 8.0, -3), B: { d: 7.4 }, snap: true, snow: 0.5 },
      { t0: tKing - 0.05, t1: S(9) - 0.05, set: 'bos', A: { pivot: [0, 1.1, 0.7], az: 4, el: 4, d: 13.6, sy: 1230 }, B: { d: 12.8 }, snap: true, snow: 0.5 },
      // 10 Massachusetts sulks, arms crossed: "NOT a holiday"
      { t0: S(9) - 0.05, t1: SKIP, set: 'bos', A: one(MAb, -14, 7.6, 6), B: { d: 7.0 }, snap: true, snow: 0.5, punch: [{ t: tNot - 0.03, z: 1.1 }] },
      // 11 175 years later: lights on, calendar, Massachusetts grudging
      { t0: SKIP, t1: T + 1, set: 'bos', lit: true, A: { pivot: [MAb[0] - 0.7, 1.2, MAb[1] + 0.3], az: -8, el: 4, d: 11.2, sy: 1210 }, B: { d: 10.4 }, snap: true, snow: 0.7, punch: [{ t: tHol - 0.03, z: 1.06, kick: 0.04 }] },
    ];
  },
  shake(t) { return t > SW - 0.05 && t < SW + 0.2 ? 0.1 : 0; },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (sh.set === 'eng') {
      st.eng.root.visible = st.ma.root.visible = true;
      const slap = bump(t, 0.0, 0.3) + bump(t, c.W(0, /ILLEGAL/) - 0.05, 0.3);
      const sniff = i === 2 ? 1 : 0;
      K.poseBall(st.eng, { x: EN[0], z: EN[1], mood: i <= 0 ? 'angry' : i === 1 ? 'shock' : i === 2 ? 'happy' : 'shock', talk: c.talk('eng', t), t, look: i === 2 ? { x: 0.3, y: -0.5 } : { x: 0.75, y: 0 }, lean: 0.15 * slap + (sniff ? 0.18 + 0.04 * Math.sin(t * 9) : 0), hop: 0.3 * slap, blink: c.blink(t, [2.1, 7.4]) });
      K.poseBall(st.ma, { x: MA[0], z: MA[1], mood: i <= 0 ? 'shock' : i === 1 ? 'shock' : i === 2 ? 'angry' : 'smug', talk: c.talk('ma', t), t, look: { x: -0.75, y: 0 }, hop: 0.2 * bump(t, c.W(3, /WICKED/), 0.3), blink: c.blink(t, [1.4, 5.2]) });
      st.town.forEach((b, k) => { b.root.visible = true; const sc = t > c.W(0, /ILLEGAL/) - 0.05;
        K.poseBall(b, { x: 2.4 + k * 0.95, z: -1.0 - k * 0.7, mood: sc ? (i >= 1 ? 'angry' : 'shock') : 'happy', t, look: { x: -0.8, y: 0 }, hop: 0.3 * bump(t, c.W(0, /ILLEGAL/) + k * 0.05, 0.3) + (i === 1 ? 0.15 * Math.abs(Math.sin(t * 9 + k)) : 0) }); });
      // puddings: arc across the street on "Plum Pudding Riots", land on the cobbles; one lands by England
      const p0 = c.W(1, /Plum/) - 0.35;
      st.puds.forEach((p, k) => { const t0 = k === 0 ? c.EN(1) + 0.05 - 0.6 : p0 + k * 0.16; const tt = t - t0; p.visible = tt > 0;
        if (!p.visible) return; const fl = 0.6; const x0 = 3.6 - (k % 3) * 0.4, x1 = k === 0 ? EN[0] + 0.85 : -3.2 + k * 1.1, z1 = k === 0 ? EN[1] + 0.65 : -1.2 + (k % 2) * 1.6;
        const u = clamp(tt / fl); p.position.set(K.lerp(x0, x1, u), u < 1 ? 1.2 + 3.2 * Math.sin(Math.PI * u) : 0.02 * settle(t, t0 + fl, 22, 8), K.lerp(-1.6, z1, u)); p.rotation.set(u * 5, k, u * 3); p.scale.setScalar(k === 0 ? 0.9 : 0.75); });
      // shop sign: shutter "slides down" (sign drops) on line 1
      const dn = smooth(S(1) + 0.2, S(1) + 0.5, t); st.shop.position.y = -1.2 * dn; st.shop.visible = dn < 0.99;
      st.notice.rotation.z = 0.04 * settle(t, c.W(0, /ILLEGAL/), 20, 6);
      st.sc.visible = true; st.crown.visible = false;
      return;
    }
    // ---- Boston
    const lit = !!sh.lit;
    st.eng.root.visible = i >= 6 && !lit; st.ma.root.visible = true;
    st.town.forEach(b => b.root.visible = false);
    st.crown.visible = t > S(8) - 0.12; st.sc.visible = !st.crown.visible;
    const deflate = i === 7 ? smooth(S(7), S(7) + 0.4, t) : 0;
    const sulk = i >= 9 ? 1 : 0;
    const maM = i <= 5 ? 'smug' : i === 6 ? 'smug' : i === 7 ? 'sad' : i === 8 ? 'shock' : i === 9 ? 'angry' : 'sad';
    K.poseBall(st.ma, { x: MAb[0], z: MAb[1], mood: maM, talk: c.talk('ma', t), t, look: i >= 9 ? { x: -0.25, y: 0 } : { x: -0.7, y: 0 }, sq: -0.1 * deflate - 0.05 * sulk, yaw: sulk ? -0.35 : 0, hop: 0.25 * bump(t, c.W(5, /FINE/), 0.3), blink: c.blink(t, [11.2, 18.4]) });
    st.ma.noAct = false;
    if (st.eng.root.visible) K.poseBall(st.eng, { x: ENb[0], z: ENb[1], mood: i === 7 ? 'smug' : i === 8 ? 'smug' : 'happy', talk: c.talk('eng', t), t, look: { x: 0.7, y: 0 }, hop: 0.3 * bump(t, c.W(8, /1681/) - 0.05, 0.3), blink: c.blink(t, [14.1]) });
    // coin: drops and spins on FINE, rolls away on "no record"
    const c0 = c.EN(5) - 0.28, ct = t - c0; const roll = i >= 7 ? smooth(S(7) + 0.3, S(7) + 1.4, t) : 0;
    st.cn.visible = ct > 0 && roll < 1 && !lit;
    st.cn.position.set(MAb[0] - 1.25 - 3.5 * roll, ct < 0.3 ? 0.8 + 4 * (1 - ct / 0.3) : 0.8 + 0.06 * settle(t, c0 + 0.3, 18, 5), MAb[1] + 0.6); st.cn.rotation.set(0, ct * 6 * (1 - roll * 0.5), -roll * 8);
    st.law.visible = !lit;
    // calendar page on the last line
    const ck = easeOut(clamp((t - c.W(10, /1856/) + 0.05) / 0.25));
    st.cal.visible = lit && ck > 0.01; st.cal.scale.setScalar(0.72 * Math.max(0.001, ck)); st.cal.position.set(MAb[0] - 1.7, 0.05, MAb[1] + 0.6); st.cal.rotation.set(0, 0.3, -0.05 + 0.03 * Math.sin(t * 2));
    st.tree.visible = lit;
  },
  bubble(i, sh) {
    if (sh.riot) return { yb: 1330, cx: 540 };
    if (sh.lit) return { yb: 840 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['ENGLAND, 1647.', '*REAL LAW.*'], { y: 400, size: 112, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    c.place('CANTERBURY · 1647', t, S(1) + 0.15, c.W(1, /Plum/) - 0.12);
    if (t > c.W(1, /Plum/) && t < S(2) - 0.05) K.stamp('"THE PLUM PUDDING RIOTS"', t, c.W(1, /Plum/), { y: 470, size: 96, rot: -5 });
    if (t > SW - 0.12 && t < SW + 0.2) { const k = (t - SW + 0.12) / 0.32; ctx.save(); ctx.fillStyle = `rgba(255,255,255,${0.7 * Math.sin(Math.PI * k)})`; ctx.fillRect(0, 0, K.W, K.H); ctx.restore(); }
    c.place('BOSTON · 1659', t, SW + 0.05, S(5) - 0.08);
    if (t > c.W(5, /FINE/) && t < S(6) - 0.05) K.stamp('5 SHILLING FINE', t, c.W(5, /FINE/), { y: 470, size: 120, rot: -6, sub: 'MASSACHUSETTS BAY LAW · 1659' });
    if (t > c.W(7, /record/) && t < S(8) - 0.05) K.stamp('NO RECORD OF ANY FINE', t, c.W(7, /record/), { y: 470, size: 92, rot: -5, sub: 'HISTORIAN STEPHEN NISSENBAUM' });
    if (t > c.W(8, /king/) - 0.03 && t < S(9) - 0.05) K.stamp('1681 · BAN REPEALED', t, c.W(8, /king/) - 0.03, { y: 380, size: 104, rot: -5, sub: "LONDON'S ORDERS" });
    if (t > S(9) - 0.05 && t < SKIP) K.symbolsFor(st.ma, 'angry', t);
    if (t > SKIP - 0.02 && t < c.W(10, /Christmas/)) { const k = clamp((t - SKIP) / 0.15); K.hookText(['175 YEARS', '*LATER...*'], { y: 380, size: 130, box: true, a: k }); }
    if (t > c.W(10, /Christmas/)) c.place('MASSACHUSETTS · 1856', t, c.W(10, /Christmas/), T + 1);
    if (i === 0 && t > c.W(0, /ILLEGAL/)) K.symbolsFor(st.eng, 'angry', t);
    if (i === 7 && t > S(7) + 0.4) K.symbolsFor(st.ma, 'nervous', t);
  },
  flash(t) { return 0; },
};

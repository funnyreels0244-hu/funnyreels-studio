// xmas_yulelads — Wed B "Iceland's 13 Santas on trial, judge Denmark". Courtroom (xmas + jury box). Judge Denmark in a wig and
// an old knitted sweater collar; Iceland defends; 13 small Iceland balls (the Yule Lads) in front, each with a gimmick prop.
// Grýla is only a huge shadow at the door (never shown); the Yule Cat rises in the jury box at the end and never eats anyone.
// Lines (v1): 0 DK under arrest, all THIRTEEN | 1 IS Yule Lads, one per night from Dec 12 | 2 DK charges: Spoon/Door/Sausage
// 3 IS ...just hungry, bro | 4 DK ROTTEN POTATO in their shoe | 5 IS ...very nice potato | 6 DK 1746 BANNED
// 7 IS their mom Grýla hunts naughty kids | 8 DK ...ruling: lads go free, nobody tell their mom | 9 IS their cat, NEW clothes
// 10 DK ...is this sweater new enough? (judge panics -> loops into frame 0's gavel slam)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, THREE } = K;
const IS = [1.75, 0.9], JD = [0, 3.5, -4.35], CAT = [-3.4, 1.6, -2.6], EV = [0.9, 0, -1.2];
const ROWS = [[5, 0.15], [4, 1.05], [4, 1.95]];
const LADS = []; { let i = 0; ROWS.forEach(([n, z], r) => { for (let k = 0; k < n; k++, i++) LADS.push([-1.6 + (k - (n - 1) / 2) * 0.95 + (r % 2) * 0.12, z]); }); }
let G0 = 99, G1 = 99, G2 = 99, RISE = 99, SHADOW = 99;

function spoon() { const g = new THREE.Group(); const h = K.M(new THREE.CylinderGeometry(0.03, 0.03, 0.6, 8), K.toon(0xc8ccd2), { outline: 0.008 }); h.position.y = 0.3; g.add(h); const b = K.M(new THREE.SphereGeometry(0.1, 12, 8), K.toon(0xc8ccd2), { outline: 0.008 }); b.scale.set(1, 1.4, 0.4); b.position.y = 0.66; g.add(b); return g; }
function sausage() { const s = K.M(new THREE.CapsuleGeometry(0.08, 0.4, 6, 10), K.toon(0xa0442a), { outline: 0.01 }); s.rotation.z = 1.2; const g = new THREE.Group(); g.add(s); return g; }
function candle() { const g = new THREE.Group(); const c = K.M(new THREE.CylinderGeometry(0.06, 0.06, 0.4, 10), K.toon(0xf3efe4), { outline: 0.008 }); c.position.y = 0.2; g.add(c); const f = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), K.glow(0xffd77a)); f.scale.y = 1.6; f.position.y = 0.46; g.add(f); return g; }
function door() { const g = new THREE.Group(); const d = K.M(K.rbox(0.42, 0.7, 0.05, 0.02), K.toon(0x8a5a2b), { outline: 0.01 }); d.position.y = 0.35; g.add(d); const kn = K.M(new THREE.SphereGeometry(0.04, 8, 6), K.toon(0xe8c240)); kn.position.set(0.13, 0.33, 0.04); g.add(kn); return g; }
const PROPS = [candle, null, sausage, candle, null, spoon, null, candle, door, spoon, door, sausage, candle];
const MUG = [9, 10, 11];   // front-row lads: Spoon-Licker, Door-Slammer, Sausage-Swiper
function potato() { const g = new THREE.Group(); const p = K.M(new THREE.DodecahedronGeometry(0.32, 1), K.toon(0x7a6a3a), { outline: 0.015 }); p.scale.set(1.3, 0.85, 0.9); p.position.y = 0.3; g.add(p); for (let k = 0; k < 4; k++) { const s = K.M(new THREE.SphereGeometry(0.05, 6, 4), K.toon(0x4a5a2a)); s.position.set(-0.25 + k * 0.17, 0.42 + (k % 2) * 0.1, 0.2); g.add(s); } return g; }
function shoe() { const g = new THREE.Group(); const m = K.toon(0x5a3a22); const sole = K.M(K.rbox(0.9, 0.12, 0.38, 0.05), K.toon(0x2a1a10), { outline: 0.012 }); sole.position.y = 0.06; g.add(sole); const up = K.M(K.rbox(0.62, 0.36, 0.36, 0.12), m, { outline: 0.015 }); up.position.set(-0.12, 0.3, 0); g.add(up); const toe = K.M(new THREE.SphereGeometry(0.2, 14, 10), m, { outline: 0.015 }); toe.scale.set(1.2, 0.8, 0.9); toe.position.set(0.26, 0.2, 0); g.add(toe); return g; }
function evidenceBag(label) { return K.board(1.2, 1.4, (x, Wd, Hd) => { x.fillStyle = 'rgba(235,240,245,0.96)'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#d0262e'; x.fillRect(0, 0, Wd, Hd * 0.16); x.fillStyle = '#fff'; x.font = `${Wd * 0.1}px Anton`; x.textAlign = 'center'; x.fillText('EVIDENCE', Wd / 2, Hd * 0.11); const u = Wd / 100, oy = Hd * 0.30; x.lineJoin = 'round'; x.lineWidth = 2.6 * u; x.strokeStyle = '#1a1420';
  x.fillStyle = '#8a7a44'; x.beginPath(); x.ellipse(40 * u, oy + 20 * u, 21 * u, 15 * u, -0.25, 0, 7); x.fill(); x.stroke();
  x.fillStyle = '#4a5a2a'; for (const [ex, ey] of [[30, 15], [42, 10], [51, 18], [37, 22]]) { x.beginPath(); x.arc(ex * u, oy + ey * u, 2.4 * u, 0, 7); x.fill(); }
  x.strokeStyle = '#4f7a34'; x.lineWidth = 2 * u; for (const [ex, dx] of [[28, -5], [40, 0], [53, 5]]) { x.beginPath(); x.arc((ex + dx) * u, oy - 4 * u, 4 * u, 0.6, 3.6); x.stroke(); }
  x.lineWidth = 2.6 * u; x.strokeStyle = '#1a1420'; x.fillStyle = '#6b3f1e'; x.beginPath(); x.moveTo(17 * u, oy + 24 * u); x.lineTo(62 * u, oy + 24 * u); x.quadraticCurveTo(66 * u, oy + 38 * u, 82 * u, oy + 41 * u); x.quadraticCurveTo(92 * u, oy + 45 * u, 89 * u, oy + 56 * u); x.lineTo(17 * u, oy + 56 * u); x.closePath(); x.fill(); x.stroke();
  x.fillStyle = '#2e1a0c'; x.fillRect(15 * u, oy + 55 * u, 76 * u, 5 * u); x.strokeStyle = '#f2e3c4'; x.lineWidth = 2.2 * u; for (let k = 0; k < 3; k++) { x.beginPath(); x.moveTo((58 + k * 6) * u, oy + (30 + k * 4) * u); x.lineTo((50 + k * 6) * u, oy + (37 + k * 4) * u); x.stroke(); }
  x.fillStyle = '#1a1420'; x.font = `${Wd * 0.085}px Anton`; x.fillText(label, Wd / 2, Hd * 0.94); }, { depth: 0.03, back: 0xd8dde2, pw: 400 }); }
function shadowWall() { const tex = K.canvasTex(512, 640, (x, Wd, Hd) => { x.clearRect(0, 0, Wd, Hd); x.fillStyle = 'rgba(20,14,30,0.82)'; x.beginPath(); x.ellipse(Wd / 2, Hd * 0.62, Wd * 0.42, Hd * 0.36, 0, 0, 7); x.fill(); for (const s of [-1, 1]) { x.beginPath(); x.moveTo(Wd / 2 + s * Wd * 0.22, Hd * 0.32); x.lineTo(Wd / 2 + s * Wd * 0.34, Hd * 0.08); x.lineTo(Wd / 2 + s * Wd * 0.1, Hd * 0.28); x.closePath(); x.fill(); } x.fillStyle = 'rgba(255,220,80,0.95)'; for (const s of [-1, 1]) { x.beginPath(); x.ellipse(Wd / 2 + s * Wd * 0.12, Hd * 0.5, Wd * 0.05, Hd * 0.025, 0, 0, 7); x.fill(); } }); const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.PlaneGeometry(4.0, 5.0), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false })); m.position.y = 2.5; g.add(m); return g; }

export default {
  build(c) {
    const ct = c.set('court', 'court', { xmas: true, jury: true });
    const dk = c.ball('dk', { R: 1.1 }); K.judgeWig(dk); K.scarf(dk, 0x6a6a5a, 0x9a8a6a);
    const is = c.ball('is');
    const lads = LADS.map((_, i) => { const b = c.ball('is', { key: 'l' + i, R: 0.45 }); const pf = PROPS[i]; if (pf) { const p = pf(); b.body.add(p); p.position.set(0.42, -0.2, 0.15); p.scale.setScalar(0.9); } b.noAct = i > 2; return b; });
    const cat = c.ball('cat', { R: 1.5 }); K.catEars(cat);
    const bag = c.add(ct, evidenceBag('ROTTEN POTATO'), EV[0], 0, EV[2]); const pot = c.add(ct, potato(), 0, 0, 0); const sh = c.add(ct, shoe(), 0, 0, 0);
    const shadow = c.add(ct, shadowWall(), 3.6, 0, -6.9);
    const cal = c.add(ct, P.signBoard(['DEC 12 → DEC 24', 'ONE PER NIGHT'], 2.6, 1.2, { bg: '#fff6e0', fg: '#02529C' }), -3.2, 0, -6.8);
    return { ct, dk, is, lads, cat, bag, pot, sh, shadow, cal };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    G0 = S(0) + 0.02; G1 = S(2) - 0.15; G2 = S(8) - 0.2; RISE = Wd(9, /cat/) - 0.1; SHADOW = S(7) + 0.1;
    const tSp = Wd(2, /Spoon/), tDo = Wd(2, /Door/), tSa = Wd(2, /Sausage/), t46 = Wd(6, /BANNED/), tNew = Wd(9, /NEW/);
    const wide = { pivot: [-0.5, 2.2, 0.0], az: 6, el: 10, d: 16.8, sy: 1300 };
    const lad = (k) => ({ pivot: [LADS[MUG[k]][0], 0.5, LADS[MUG[k]][1]], az: 0, el: 6, d: 5.2, sy: 1180 });
    return [
      // 0 frame 0: gavel slam, wide over the 13 lads to the judge
      { t0: 0, t1: S(1) - 0.05, set: 'court', open: true, A: wide, B: { d: 16.4, az: 3 }, punch: [{ t: G0, z: 1.06, kick: 0.06 }, { t: Wd(0, /THIRTEEN/) - 0.03, z: 1.08, d: 0.4 }] },
      // 1 Iceland close, the calendar card behind
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'court', A: { pivot: [IS[0], 1.1, IS[1]], az: -16, el: 3, d: 7.6, sy: 1230 }, B: { d: 7.0 }, snap: true },
      // 2 the charges: three mugshots, one per name
      { t0: S(2) - 0.05, t1: tDo - 0.05, set: 'court', mug: 0, A: lad(0), B: { d: 3.3 }, snap: true },
      { t0: tDo - 0.05, t1: tSa - 0.05, set: 'court', mug: 1, A: lad(1), B: { d: 3.3 }, snap: true },
      { t0: tSa - 0.05, t1: S(3) - 0.05, set: 'court', mug: 2, A: lad(2), B: { d: 3.3 }, snap: true },
      // 3 Iceland deadpan
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'court', A: { pivot: [IS[0], 1.0, IS[1]], az: 2, el: 4, d: 6.4, sy: 1230 }, B: { d: 6.0 }, snap: true, punch: [{ t: Wd(3, /hungry/) - 0.03, z: 1.08 }] },
      // 4 the evidence: potato in a shoe + bag
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'court', ev: true, A: { pivot: [EV[0] - 0.05, 0.8, EV[2] + 0.3], az: 4, el: 14, d: 7.2, sy: 1180 }, B: { d: 5.5 }, snap: true, punch: [{ t: Wd(4, /ROTTEN/) - 0.03, z: 1.1 }] },
      // 5 Iceland polishes the potato
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'court', polish: true, A: { pivot: [IS[0] - 0.4, 1.1, IS[1]], az: -8, el: 4, d: 7.0, sy: 1230 }, B: { d: 6.5 }, snap: true },
      // 6 judge low angle: 1746 BANNED
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.3, -4.2], az: 6, el: -6, d: 8.6, sy: 1080, roll: 5 }, B: { d: 8.0, roll: 3 }, snap: true, punch: [{ t: t46 - 0.03, z: 1.1, kick: 0.05 }] },
      // 7 the shadow at the door, Iceland in the foreground
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'court', mom: true, A: { pivot: [2.6, 2.4, -3.0], az: -12, el: 2, d: 12.0, sy: 1050 }, B: { d: 11.0 }, snap: true },
      // 8 judge close, very quiet ruling
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.25, -4.2], az: -4, el: 2, d: 7.0, sy: 1080 }, B: { d: 6.5 }, snap: true },
      // 9 the cat rises in the jury box (wide, left)
      { t0: S(9) - 0.05, t1: S(10) - 0.05, set: 'court', catshot: true, A: { pivot: [-1.8, 2.2, -2.4], az: 14, el: 4, d: 14.0, sy: 1120 }, B: { d: 12.8 }, snap: true, punch: [{ t: tNew - 0.03, z: 1.08, d: 0.4 }] },
      // 10 judge sweating at the cat
      { t0: S(10) - 0.05, t1: T + 1, set: 'court', judge: true, last: true, A: { pivot: [-0.3, 4.2, -4.0], az: -10, el: 2, d: 8.2, sy: 1060 }, B: { d: 7.0 }, snap: true },
    ];
  },
  shake(t) { let s = 0; for (const g of [G0, G1]) { const k = t - g; if (k > 0 && k < 0.35) s = Math.max(s, 0.14 * Math.pow(1 - k / 0.35, 2)); } return s; },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    const catUp = easeOut(clamp((t - RISE) / 0.6));
    const mDK = ['angry', 'angry', 'angry', 'angry', 'angry', 'smug', 'angry', 'shock', 'nervous', 'nervous', 'nervous'][Math.max(0, i)];
    K.poseBall(st.dk, { x: JD[0], y: JD[1], z: JD[2], mood: mDK, talk: c.talk('dk', t), t, look: i >= 9 ? { x: -0.9, y: -0.1 } : { x: 0, y: -0.35 }, sq: -0.08 * (bump(t, G0, 0.2) + bump(t, G1, 0.2)), blink: c.blink(t, [6.2, 14.8]) });
    st.dk.root.visible = true;
    st.is.root.visible = !sh.judge && !sh.ev && !sh.mom; st.lads.forEach(b => { b.root.visible = !sh.judge && !sh.ev && !sh.mom; });
    const mIS = ['shock', 'happy', 'nervous', 'smug', 'nervous', 'happy', 'shock', 'nervous', 'happy', 'happy', 'smug'][Math.max(0, i)];
    K.poseBall(st.is, { x: IS[0], z: IS[1], mood: mIS, talk: c.talk('is', t), t, look: i === 7 ? { x: 0.6, y: 0.1 } : { x: -0.5, y: 0.5 }, hop: 0.3 * bump(t, S(1), 0.3), blink: c.blink(t, [4.1, 11.3, 19.9]) });
    // lads: hop in sequence on line 1 (one per night), shocked when the cat rises
    st.lads.forEach((b, k) => { const [x, z] = LADS[k]; const inT = S(1) + 0.15 * k;
      const hop = i === 1 ? 0.35 * bump(t, inT, 0.25) : 0.06 * Math.abs(Math.sin(t * 6 + k * 1.3));
      const mm = t > RISE + 0.2 ? 'shock' : ['smug', 'happy', 'laugh', 'smug', 'happy'][k % 5];
      const mugk = sh.mug !== undefined && MUG[sh.mug] === k ? 1 : 0;
      K.poseBall(b, { x, z, mood: mugk ? 'smug' : mm, t, hop: hop + 0.25 * bump(t, RISE + 0.3 + 0.03 * k, 0.25), look: t > RISE ? { x: -0.8, y: 0.3 } : mugk ? { x: 0, y: 0 } : { x: 0.4, y: 0.5 }, lean: 0.1 * Math.sin(t * 5 + k) * (1 - mugk) }); });
    // Spoon-Licker licks on line 3
    // evidence: potato in a shoe next to the bag on line 4; Iceland holds the potato on line 5
    st.bag.visible = i >= 4 && i <= 5; st.bag.position.set(EV[0] + 0.55, 1.3, EV[2] - 0.2); st.bag.rotation.y = -0.15;
    st.sh.visible = i >= 4 && i <= 5; st.sh.position.set(EV[0] - 0.55, 0, EV[2] + 0.3); st.sh.rotation.y = 0.4;
    const hold = sh.polish ? 1 : 0;
    st.pot.visible = st.sh.visible; st.pot.position.set(hold ? IS[0] - 1.0 : EV[0] - 0.5, hold ? 1.15 + 0.05 * Math.sin(t * 8) : 0.25, hold ? IS[1] + 0.3 : EV[2] + 0.2); st.pot.rotation.y = hold ? t * 2 : 0;
    // Grýla's shadow grows on the back wall on line 7
    const sk = smooth(SHADOW, SHADOW + 0.6, t) * (1 - smooth(S(8) + 0.1, S(8) + 0.5, t)); st.shadow.visible = sk > 0.01; st.shadow.scale.setScalar(0.4 + 0.8 * sk); st.shadow.position.set(3.6, 0.3, -6.9);
    st.cal.visible = i === 1; st.cal.position.y = 4.2;
    // the cat rises in the jury box, stares at the judge's sweater
    st.cat.root.visible = t > RISE - 0.05 && (sh.catshot || sh.last || sh.t0 >= S(9) - 0.06);
    if (st.cat.root.visible) K.poseBall(st.cat, { x: CAT[0], y: CAT[1] - 1.4 * (1 - catUp), z: CAT[2], mood: 'smug', t, look: { x: 0.9, y: 0.4 }, yaw: 0.35, lean: 0.03 * Math.sin(t * 2) });
    // gavel knocks
    const gv = st.ct.userData.gavel; let gr = 0;
    for (const [g, a] of [[G0, 0.8], [G1, 0.8], [G2, 0.25]]) { const kk = (t - g + 0.17) / 0.4; if (kk >= 0 && kk <= 1) gr = kk < 0.33 ? -a * easeOut(kk / 0.33) : (kk < 0.42 ? K.lerp(-a, 0.5 * a, (kk - 0.33) / 0.09) : (kk < 0.6 ? 0.5 * a : K.lerp(0.5 * a, 0, (kk - 0.6) / 0.4))); }
    gv.rotation.x = gr;
  },
  bubble(i, sh) {
    if (sh.open) return { yb: 1130, cx: 540 };
    if (sh.mug !== undefined) return { yb: 520, cx: 540, tail: false };
    if (sh.judge) return { yb: 1500 };
    if (sh.ev) return { yb: 560, cx: 540 };
    if (sh.mom) return { yb: 560, cx: 540 };
    if (sh.catshot) return { yb: 540, cx: 540, tail: false, maxLines: 3 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (t < 1.5) K.hookText(["ICELAND'S 13 SANTAS", '*UNDER ARREST*'], { y: 330, size: 96, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t > c.W(0, /THIRTEEN/) && i === 0) K.chip('×13', 900, 700, { bg: '#02529C', fg: '#fff', size: 70, rot: -0.08 });
    if (sh.mug !== undefined) { const nm = ['SPOON-LICKER', 'DOOR-SLAMMER', 'SAUSAGE-SWIPER'][sh.mug]; K.stamp(nm, t, sh.t0 + 0.05, { y: 1610, size: 92, rot: -4, sub: 'CHARGE ' + (sh.mug + 1) + ' OF 13' }); }
    if (sh.judge && t > c.W(6, /BANNED/) && i === 6) K.stamp('BANNED · 1746', t, c.W(6, /BANNED/), { y: 420, size: 120, rot: -6, sub: 'SCARING KIDS WITH THE LADS' });
    if (sh.mom && t > SHADOW + 0.3) c.place('GRÝLA · THEIR MOM', t, SHADOW + 0.3, S(8) - 0.08, 1500);
    if (sh.catshot && t > RISE + 0.3) c.place('THE YULE CAT', t, RISE + 0.3, S(10) - 0.08, 1360);
    if (i === 7 && !sh.judge) K.symbolsFor(st.is, 'nervous', t);
    if (sh.last) K.symbolsFor(st.dk, 'nervous', t);
    if (false) { const gw = new THREE.Vector3(); st.ct.userData.gavel.getWorldPosition(gw); const [gx, gy] = K.scr(gw); K.burst(K.clamp(gx + 60, 220, 860), K.clamp(gy - 60, 600, 1200), (t - G0) / 0.4, 'ORDER!', { s: 0.8 }); }
  },
  flash(t) { for (const g of [G0, G1]) { const k = (t - g) * 30; if (k >= 0 && k < 2) return 0.3; } return 0; },
};

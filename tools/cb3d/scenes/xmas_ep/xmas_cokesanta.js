// xmas_cokesanta — hook "SANTA'S RED SUIT GOES TO COURT" (Tue B; Dec 20 hook rule: claim/clash, never a question). Courtroom, Judge UK (wig). USA vs Germany.
// Trademark rule: "Coca-Cola" is only SAID; no logo, no script, no bottle or can shape on screen. Our own drawings only.
// Lines: 0 US Coca-Cola made Santa red. 1931. | 1 DE OBJECTION! German-born cartoonist, red Santa, 1800s
// 2 US One guy. Doesn't count. | 3 DE Nein. Exhibit B. A candy ad. 1868. | 4 US ...candy is basically soda, bro.
// 5 UK ORDER. Coca-Cola's own website | 6 UK "did not create the legend of Santa Claus" | 7 US snitched on THEMSELVES?!
// 8 UK Ruling: red Santa is older than the ads. | 9 US ...then who made him GREEN? (green-robed Santa walks in; loop)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, THREE } = K;
const US = [-1.3, 0.8], DE = [1.25, 0.6], JD = [0, 3.5, -4.35], EB = [0.15, 0, -1.6];
let GAV1 = 99, GAV2 = 99, GREEN = 99;

function painting() {   // plain framed painting of a red Santa ball: NO brand, NO bottle
  return K.board(1.1, 1.35, (x, W, H) => { x.fillStyle = '#6a3a1c'; x.fillRect(0, 0, W, H); x.fillStyle = '#f4ead2'; x.fillRect(W * 0.08, W * 0.08, W * 0.84, H - W * 0.16);
    x.fillStyle = '#D6262E'; x.beginPath(); x.arc(W / 2, H * 0.47, W * 0.28, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(W / 2, H * 0.58, W * 0.22, W * 0.13, 0, 0, 7); x.fill();
    x.fillStyle = '#f2c9b0'; x.fillRect(W * 0.36, H * 0.42, W * 0.28, W * 0.1); x.fillStyle = '#1a1420'; x.font = `${W * 0.11}px Anton`; x.textAlign = 'center'; x.fillText('1931 · SODA AD', W / 2, H * 0.86); }, { depth: 0.06, back: 0x4a2a14, pw: 512 });
}
function website() {   // plain browser window, our own font, no logo
  return K.board(2.4, 1.5, (x, W, H) => { x.fillStyle = '#e8eaee'; x.fillRect(0, 0, W, H); x.fillStyle = '#c8ccd4'; x.fillRect(0, 0, W, H * 0.13);
    for (let k = 0; k < 3; k++) { x.fillStyle = ['#ff5f57', '#febc2e', '#28c840'][k]; x.beginPath(); x.arc(W * (0.04 + k * 0.04), H * 0.065, H * 0.03, 0, 7); x.fill(); }
    x.fillStyle = '#fff'; x.fillRect(W * 0.18, H * 0.025, W * 0.76, H * 0.08); x.fillStyle = '#555'; x.font = `${H * 0.055}px Nunito`; x.textAlign = 'left'; x.fillText('company website  ›  FAQ', W * 0.2, H * 0.085);
    x.fillStyle = '#1a1420'; x.font = `${H * 0.1}px Anton`; x.textAlign = 'center'; x.fillText('FAQ', W / 2, H * 0.3);
    x.font = `${H * 0.078}px Nunito`; x.fillText('"...did not create the', W / 2, H * 0.52); x.fillText('legend of Santa Claus."', W / 2, H * 0.66); x.fillStyle = '#9aa'; x.fillRect(W * 0.2, H * 0.78, W * 0.6, H * 0.03); x.fillRect(W * 0.28, H * 0.86, W * 0.44, H * 0.03); }, { depth: 0.05, back: 0x2a2a30, pw: 768 });
}

function exhibits() {   // easel with three of OUR OWN Santa-ball drawings (no real artwork, no brand)
  const g = new THREE.Group();
  const b = K.board(3.6, 2.2, (x, W, H) => { x.fillStyle = '#c9a06a'; x.fillRect(0, 0, W, H);
    [['1868', 'CANDY AD'], ['1881', 'NAST'], ['1931', 'SODA AD']].forEach(([yr, lb], i) => { const cx = W * (i + 0.5) / 3, cy = H * 0.45, pw = W * 0.28, ph = H * 0.7;
      x.save(); x.translate(cx, cy); x.rotate((i - 1) * 0.05); x.fillStyle = i === 2 ? '#e9e4da' : '#fbf6ea'; x.fillRect(-pw / 2, -ph / 2, pw, ph); x.strokeStyle = '#1a1420'; x.lineWidth = 5; x.strokeRect(-pw / 2, -ph / 2, pw, ph);
      const r = pw * 0.27, by = -ph * 0.02; x.fillStyle = '#D6262E'; x.beginPath(); x.arc(0, by, r, 0, 7); x.fill(); x.stroke();
      x.fillStyle = '#fff'; x.beginPath(); x.arc(0, by + r * 0.45, r * 0.75, 0, Math.PI); x.fill();
      x.fillStyle = '#D6262E'; x.beginPath(); x.moveTo(-r * 0.85, by - r * 0.55); x.lineTo(r * 0.95, by - r * 1.55); x.lineTo(r * 0.85, by - r * 0.55); x.closePath(); x.fill(); x.stroke();
      x.fillStyle = '#fff'; x.fillRect(-r * 0.95, by - r * 0.7, r * 1.9, r * 0.28); x.beginPath(); x.arc(r * 0.98, by - r * 1.58, r * 0.2, 0, 7); x.fill();
      x.fillStyle = '#fff'; x.beginPath(); x.arc(-r * 0.32, by - r * 0.05, r * 0.2, 0, 7); x.arc(r * 0.32, by - r * 0.05, r * 0.2, 0, 7); x.fill(); x.fillStyle = '#111'; x.beginPath(); x.arc(-r * 0.28, by - r * 0.02, r * 0.09, 0, 7); x.arc(r * 0.36, by - r * 0.02, r * 0.09, 0, 7); x.fill();
      x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.font = `${W * 0.07}px Anton`; x.fillText(yr, 0, ph * 0.33); x.font = `${W * 0.04}px Anton`; x.fillText(lb, 0, ph * 0.44); x.restore();
      x.fillStyle = '#d6262e'; x.beginPath(); x.arc(cx, cy - ph / 2 + 6, 10, 0, 7); x.fill(); });
    x.fillStyle = '#1a1420'; x.font = `${W * 0.06}px Anton`; x.textAlign = 'center'; x.fillText('EXHIBITS: RED SANTA', W / 2, H * 0.96); }, { depth: 0.1, back: 0x5a3a1c, pw: 900 });
  b.position.y = 2.4; g.add(b);
  const easel = K.toon(0x5a3a1c); for (const s of [-1.2, 1.2]) { const l = K.M(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 8), easel, { outline: 0.012 }); l.position.set(s, 1.2, -0.15); l.rotation.z = -s * 0.06; g.add(l); }
  return g;
}

export default {
  build(c) {
    const ct = c.set('court', 'court', { xmas: true });
    const eb = c.add(ct, exhibits(), EB[0], EB[1], EB[2], 0, 0.9);
    const pt = c.add(ct, painting(), 0, 0, 0);
    const web = c.add(ct, website(), 0, 0, 0);
    const uk = c.ball('uk', { R: 1.1 }); K.judgeWig(uk);
    const us = c.ball('us'), de = c.ball('de');
    const sg = c.ball('santag', { key: 'sg', R: 1.15 }); K.santaHat(sg, { color: 0x2e8b3e });
    return { ct, eb, pt, web, uk, us, de, sg };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W;
    GAV1 = S(5) - 0.18; GAV2 = S(8) - 0.18; GREEN = S(9) - 0.3;
    const two = { pivot: [0, 1.25, 0.7], az: 4, el: 0, d: 14.2, sy: 1230 };
    const tObj = Wd(1, /OBJECTION/), tCart = Wd(1, /cartoonist/), t68 = Wd(3, /1868/), tExB = Wd(3, /Exhibit/), tThem = Wd(7, /THEMSELVES/), tGreen = Wd(9, /GREEN/);
    return [
      // 0 hook: USA holds up the plain 1931 painting, Germany fuming, judge above
      { t0: 0, t1: S(1) - 0.05, set: 'court', nouk: true, A: two, B: { az: -1, d: 13.4 }, punch: [{ t: Wd(0, /red/) - 0.03, z: 1.08, d: 0.4 }] },
      // 1 OBJECTION! Germany low angle crash
      { t0: S(1) - 0.05, t1: tCart - 0.05, set: 'court', nouk: true, A: { pivot: [DE[0], 1.1, DE[1]], az: -14, el: -5, d: 7.6, sy: 1230 }, B: { d: 7.0 }, snap: true, punch: [{ t: tObj - 0.02, z: 1.16 }] },
      // 2 the evidence board: Nast exhibit, stamp
      { t0: tCart - 0.05, t1: S(2) - 0.05, set: 'court', nouk: true, board: true, A: { pivot: [EB[0], 2.3, EB[2]], az: 8, el: 5, d: 8.8, sy: 880 }, B: { d: 8.0 }, snap: true },
      // 3 USA OTS from behind Germany: "One guy."
      { t0: S(2) - 0.05, t1: S(3) - 0.05, set: 'court', nouk: true, A: { pivot: [US[0], 1.0, US[1]], az: 30, el: 4, d: 9.6, sx: 470, sy: 1230 }, B: { d: 9.0, az: 26 }, snap: true },
      // 4 Germany "Nein. Exhibit B" -> board close on 1868
      { t0: S(3) - 0.05, t1: tExB + 0.25, set: 'court', nouk: true, A: { pivot: [DE[0] - 0.3, 1.2, DE[1]], az: -22, el: 4, d: 9.0, sy: 1230 }, B: { d: 8.4 }, snap: true },
      { t0: tExB + 0.25, t1: S(4) - 0.05, set: 'court', nouk: true, board: true, A: { pivot: [EB[0] - 1.0, 2.35, EB[2]], az: 14, el: 6, d: 6.6, sy: 860 }, B: { d: 6.0 }, snap: true, punch: [{ t: t68 - 0.03, z: 1.08, d: 0.4 }] },
      // 5 USA close, deflated: "...candy is basically soda, bro."
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'court', nouk: true, A: { pivot: [US[0], 1.0, US[1]], az: 8, el: 10, d: 6.8, sy: 1230 }, B: { d: 6.3 }, snap: true, punch: [{ t: Wd(4, /soda/) - 0.03, z: 1.1 }] },
      // 6 ORDER: judge low angle Dutch tilt, gavel, website pops up
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'court', judge: true, A: { pivot: [0, 4.4, -4.2], az: -8, el: -6, d: 8.8, sy: 1060, roll: -6 }, B: { d: 8.2, roll: -4 }, snap: true },
      // 7 the quote: website close over the judge's bench
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'court', judge: true, web: true, A: { pivot: [2.75, 4.45, -3.3], az: 2, el: 0, d: 7.0, sy: 780 }, B: { d: 6.5 }, snap: true },
      // 8 USA crash zoom: "THEMSELVES?!"
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'court', nouk: true, A: { pivot: [US[0], 1.0, US[1]], az: -2, el: 0, d: 6.4, sy: 1210 }, B: { d: 5.9 }, snap: true, punch: [{ t: tThem - 0.03, z: 1.14, kick: 0.05 }] },
      // 9 ruling over the litigants' heads
      { t0: S(8) - 0.05, t1: GREEN, set: 'court', ruling: true, A: { pivot: [0, 2.6, -1.2], az: 0, el: 14, d: 15.5, sy: 900 }, B: { d: 14.6 }, snap: true },
      // 10 green Santa walks in: wide, everyone freezes
      { t0: GREEN, t1: T + 1, set: 'court', green: true, A: { pivot: [0.6, 1.25, 0.7], az: -6, el: 2, d: 15.4, sy: 1230 }, B: { d: 14.2 }, snap: true, punch: [{ t: tGreen - 0.03, z: 1.08, kick: 0.05 }] },
    ];
  },
  shake(t) { let s = 0; for (const g of [GAV1, GAV2]) { const k = t - g; if (k > 0 && k < 0.35) s = Math.max(s, 0.14 * Math.pow(1 - k / 0.35, 2)); } return s; },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    st.us.root.visible = st.de.root.visible = !sh.judge && !sh.board; st.uk.root.visible = !sh.nouk;
    const toJudge = i >= 5 && i <= 8;
    const mUS = ['smug', 'shock', 'smug', 'shock', 'sad', 'smug', 'shock', 'shock', 'sad', 'shock'][Math.max(0, i)];
    const mDE = ['angry', 'angry', 'angry', 'smug', 'smug', 'shock', 'happy', 'happy', 'happy', 'shock'][Math.max(0, i)];
    const gk = easeOut(clamp((t - GREEN) / 0.7));
    const frozen = t > GREEN + 0.35;
    K.poseBall(st.us, { x: US[0], z: US[1], yaw: toJudge ? 0 : 0.35, mood: frozen ? 'shock' : mUS, talk: c.talk('us', t), t, look: frozen ? { x: 0.9, y: 0 } : toJudge ? { x: 0.3, y: 0.9 } : { x: 0.8, y: 0 }, hop: 0.35 * bump(t, c.W(7, /THEMSELVES/) - 0.05, 0.3) + 0.4 * bump(t, GREEN + 0.3, 0.3), sq: i === 4 ? -0.1 * smooth(S(4), S(4) + 0.4, t) : 0, lean: i === 0 ? -0.1 : 0, blink: c.blink(t, [2.6, 9.1, 15.8]) });
    K.poseBall(st.de, { x: DE[0], z: DE[1], yaw: toJudge ? 0 : -0.3, mood: frozen ? 'shock' : mDE, talk: c.talk('de', t), t, look: frozen ? { x: 0.9, y: 0 } : toJudge ? { x: -0.3, y: 0.9 } : { x: -0.7, y: 0 }, hop: 0.5 * bump(t, c.W(1, /OBJECTION/) - 0.08, 0.35) + 0.4 * bump(t, GREEN + 0.35, 0.3), lean: i === 3 ? 0.15 : 0, blink: c.blink(t, [4.4, 12.2]) });
    K.poseBall(st.uk, { x: JD[0], y: JD[1], z: JD[2], mood: frozen ? 'shock' : i === 7 ? 'smug' : i === 8 ? 'happy' : 'neutral', talk: c.talk('uk', t), t, look: frozen ? { x: 0.6, y: -0.2 } : { x: 0, y: -0.35 }, sq: -0.08 * (bump(t, GAV1, 0.2) + bump(t, GAV2, 0.2)) });
    // the 1931 painting: USA holds it up on line 0, drops it on line 1
    const drop = smooth(S(1), S(1) + 0.35, t); st.pt.visible = false;
    st.pt.position.set(US[0] + 0.55, 2.55 - 2.2 * drop + 0.05 * Math.sin(t * 4), US[1] + 0.35); st.pt.rotation.set(0, 0.2, -0.08 + 0.6 * drop);
    // website board over the bench on lines 5-6
    const wk = easeOut(clamp((t - S(5) - 0.35) / 0.25)) * (1 - smooth(S(7) - 0.1, S(7), t));
    st.web.visible = wk > 0.01; st.web.scale.setScalar(Math.max(0.001, wk)); st.web.position.set(2.85, 4.5, -3.2); st.web.rotation.set(0, -0.2, 0.02);
    // green Santa slides in from the right on the last line
    st.sg.root.visible = t > GREEN - 0.05;
    if (st.sg.root.visible) K.poseBall(st.sg, { x: 6.2 - 3.6 * gk, z: 0.2, mood: 'happy', t, look: { x: -0.7, y: 0 }, hop: 0.25 * Math.abs(Math.sin(t * 7)) * (1 - 0.7 * gk) });
    // gavel knocks
    const gv = st.ct.userData.gavel; let gr = 0;
    for (const g of [GAV1, GAV2]) { const kk = (t - g + 0.17) / 0.4; if (kk >= 0 && kk <= 1) gr = kk < 0.33 ? -0.8 * easeOut(kk / 0.33) : (kk < 0.42 ? K.lerp(-0.8, 0.5, (kk - 0.33) / 0.09) : (kk < 0.6 ? 0.5 : K.lerp(0.5, 0, (kk - 0.6) / 0.4))); }
    gv.rotation.x = gr;
  },
  bubble(i, sh) {
    if (sh.judge && !sh.web) return { yb: 1480 };
    if (sh.web) return { yb: 1380, cx: 540 };
    if (sh.board) return { yb: 1380, cx: 540 };
    if (sh.ruling) return { yb: 770, cx: 540 };
    if (sh.green) return { yb: 1010 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (t < 1.5) K.hookText(["SANTA'S RED SUIT", '*GOES TO COURT*'], { y: 400, size: 100, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t > c.W(0, /1931/) && t < S(1) - 0.05) K.stamp('1931', t, c.W(0, /1931/), { y: 520, size: 130, rot: -6, sub: 'THE FAMOUS SODA-AD SANTA' });
    if (t > c.W(1, /cartoonist/) && t < S(2) - 0.05) K.stamp('THOMAS NAST', t, c.W(1, /cartoonist/), { y: 420, size: 110, rot: -5, sub: 'BORN IN GERMANY · "MERRY OLD SANTA" 1881' });
    if (t > c.W(3, /1868/) && t < S(4) - 0.05) K.stamp('CANDY AD · 1868', t, c.W(3, /1868/), { y: 420, size: 110, rot: -5, sub: 'RED SUIT, 63 YEARS EARLIER' });
    if (sh.t0 >= S(5) - 0.06 && sh.judge && t < S(6) - 0.1) { const gw = new THREE.Vector3(); st.ct.userData.gavel.getWorldPosition(gw); const [gx, gy] = K.scr(gw); K.burst(K.clamp(gx + 80, 220, 860), K.clamp(gy - 40, 620, 1380), (t - GAV1) / 0.45, 'ORDER!', { s: 0.95 }); }
    if (t > S(6) + 0.1 && t < S(7) - 0.05) K.stamp("THEIR OWN FAQ", t, S(6) + 0.1, { y: 420, size: 120, rot: -5 });
    if (t > c.W(8, /Ruling/) && t < GREEN) K.stamp('RED SANTA > SODA ADS', t, c.W(8, /older/), { y: 890, size: 100, rot: -5 });
    if (!sh.judge) { if (i === 1 || i === 2) K.symbolsFor(st.de, 'angry', t); if (i === 7) K.symbolsFor(st.us, 'shock', t); if (t > GREEN + 0.35) { K.symbolsFor(st.us, 'shock', t); K.symbolsFor(st.de, 'shock', t); } }
  },
  flash(t) { for (const g of [GAV1, GAV2]) { const k = (t - g) * 30; if (k >= 0 && k < 2) return 0.3; } return 0; },
};

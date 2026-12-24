// xmas_carolbells — Thu B "Carol of the Bells is a Ukrainian bird song". COUNTRY COURT (series courtroom). Judge POLAND (casting
// only), UKRAINE vs USA. Props: music stand 'SHCHEDRYK', bells in an evidence bag, a tiny cartoon swallow (perched on the bench at
// frame 0 and in the last shot = loop). Inserts (our drawings): sheet-music card 1916, a concert-stage card NEW YORK 1922.
// No war, politics or current events. Audio: only our synth chirp of the 1916 motif (public domain); the 1936 lyrics are never used.
// Lines (v1): 0 UA NO bells, it's about a bird | 1 US objection, bells in the name | 2 PL order, Ukraine prove it
// 3 UA Shchedryk, Leontovych, 1916, swallow, rich new year | 4 UA my choir, New York 1922 | 5 UA 1936 an American wrote English words. about BELLS
// 6 US ...wait. the bells were me (twist) | 7 PL ruling: song Ukrainian, bells American | 8 US MY version made it into the movies
// 9 PL ...is that bird singing it better than both of you? (-> frame 0 answers: it's about a bird)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, H, THREE } = K;
const UA = [-1.45, 0.85], US = [1.5, 0.8], JD = [0, 3.5, -4.35], MS = [-3.0, 0, 0.1], BAG = [0.05, 0, 1.0], PERCH = [1.75, 3.95, -3.55];
let G0 = 99, G1 = 99, G2 = 99, SW1 = 99, SING = 99, SLAP = 99;
const F0 = { pivot: [0, 2.0, -0.9], az: 4, el: 6, d: 15.8, sx: 540, sy: 1210 };

function sheetCard() {
  return K.board(1.8, 1.5, (x, Wd, Hd) => {
    x.fillStyle = '#fbf6ea'; x.fillRect(0, 0, Wd, Hd); x.strokeStyle = '#3a2a14'; x.lineWidth = 10; x.strokeRect(6, 6, Wd - 12, Hd - 12);
    x.fillStyle = '#1a1420'; x.textAlign = 'center'; x.font = `${Wd * 0.1}px Anton`; x.fillText('SHCHEDRYK', Wd / 2, Hd * 0.15);
    x.font = `${Wd * 0.05}px Anton`; x.fillText('M. LEONTOVYCH · 1916', Wd / 2, Hd * 0.25);
    x.strokeStyle = '#1a1420'; x.lineWidth = 3; for (let s = 0; s < 3; s++) for (let l = 0; l < 5; l++) { x.beginPath(); x.moveTo(40, Hd * (0.36 + s * 0.2) + l * 12); x.lineTo(Wd - 40, Hd * (0.36 + s * 0.2) + l * 12); x.stroke(); }
    const pat = [0, 1, 0, 2]; for (let s = 0; s < 3; s++) for (let n = 0; n < 12; n++) { const y = Hd * (0.36 + s * 0.2) + 24 - pat[n % 4] * 6 + 6; x.beginPath(); x.ellipse(70 + n * (Wd - 140) / 12, y, 12, 9, -0.3, 0, 7); x.fill(); x.fillRect(80 + n * (Wd - 140) / 12, y - 46, 4, 46); }
  }, { depth: 0.04, back: 0xd8ccb0, pw: 800 });
}
function stageCard() {   // our drawing: a concert stage with a choir of small blue/yellow balls, NEW YORK 1922 banner
  return K.board(1.8, 1.6, (x, Wd, Hd) => {
    const gr = x.createLinearGradient(0, 0, 0, Hd); gr.addColorStop(0, '#5a1a22'); gr.addColorStop(1, '#2a0a10'); x.fillStyle = gr; x.fillRect(0, 0, Wd, Hd);
    x.fillStyle = '#8a2a32'; for (let k = 0; k < 8; k++) { x.beginPath(); x.ellipse(k * Wd / 7, Hd * 0.05, Wd * 0.08, Hd * 0.6, 0, 0, Math.PI); x.fill(); }
    x.fillStyle = '#c8a060'; x.fillRect(0, Hd * 0.72, Wd, Hd * 0.28);
    for (let r = 0; r < 3; r++) for (let k = 0; k < 8 - r; k++) { const cx = Wd * (0.14 + k * 0.105 + r * 0.05), cy = Hd * (0.42 + r * 0.11), rr = Wd * 0.045;
      x.save(); x.beginPath(); x.arc(cx, cy, rr, 0, 7); x.clip(); x.fillStyle = '#0057B7'; x.fillRect(cx - rr, cy - rr, 2 * rr, rr); x.fillStyle = '#FFD700'; x.fillRect(cx - rr, cy, 2 * rr, rr); x.restore();
      x.fillStyle = '#fff'; for (const s of [-1, 1]) { x.beginPath(); x.arc(cx + s * rr * 0.35, cy - rr * 0.1, rr * 0.22, 0, 7); x.fill(); } x.fillStyle = '#1a1420'; x.beginPath(); x.ellipse(cx, cy + rr * 0.4, rr * 0.2, rr * 0.25, 0, 0, 7); x.fill(); }
    x.fillStyle = '#f3e6c4'; x.fillRect(Wd * 0.1, Hd * 0.78, Wd * 0.8, Hd * 0.16); x.fillStyle = '#3a2a14'; x.textAlign = 'center'; x.font = `${Wd * 0.08}px Anton`; x.fillText('NEW YORK · OCTOBER 1922', Wd / 2, Hd * 0.89);
  }, { depth: 0.04, back: 0x3a1a1a, pw: 800 });
}
function evidenceBag(label) { return K.board(1.3, 1.5, (x, Wd, Hd) => { x.fillStyle = 'rgba(235,240,245,0.9)'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#d0262e'; x.fillRect(0, 0, Wd, Hd * 0.15); x.fillStyle = '#fff'; x.font = `${Wd * 0.1}px Anton`; x.textAlign = 'center'; x.fillText('EVIDENCE', Wd / 2, Hd * 0.11); x.fillStyle = '#1a1420'; x.font = `${Wd * 0.09}px Anton`; x.fillText(label, Wd / 2, Hd * 0.94); }, { depth: 0.03, back: 0xd8dde2, pw: 400 }); }
function filmReel() { const g = new THREE.Group(); const m = K.toon(0x3a3a44); for (const z of [-0.08, 0.08]) { const d = K.M(new THREE.CylinderGeometry(0.42, 0.42, 0.04, 28), m, { outline: 0.012 }); d.rotation.x = Math.PI / 2; d.position.z = z; g.add(d); }
  const hub = K.M(new THREE.CylinderGeometry(0.1, 0.1, 0.2, 14), K.toon(0xc8ccd2)); hub.rotation.x = Math.PI / 2; g.add(hub); const tape = K.M(new THREE.CylinderGeometry(0.3, 0.3, 0.13, 24), K.toon(0x5a3a22)); tape.rotation.x = Math.PI / 2; g.add(tape); return g; }
function notes(t, x, y, n = 4, spread = 120) { for (let i = 0; i < n; i++) { const k = ((t * 0.9 + i / n) % 1); K.drawNote(x + Math.sin(i * 2.1 + t * 2) * spread * 0.6 + (i - n / 2) * 30, y - k * 220, 1.0 - 0.3 * k, Math.sin(i + t * 3) * 0.3, i % 2 ? '#1A1420' : '#0057B7'); } }

export default {
  build(c) {
    const ct = c.set('court', 'court', { xmas: true });
    const pl = c.ball('pl', { R: 1.1 }); K.judgeWig(pl);
    const ua = c.ball('ua'), us = c.ball('us');
    const ms = c.add(ct, P.musicStand('SHCHEDRYK · 1916'), MS[0], 0, MS[1], 0.35, 0.9);
    const bl = c.add(ct, P.bells(), 0, 0, 0, 0, 1.0), bag = c.add(ct, evidenceBag('BELLS (?)'), 0, 0, 0);
    const sheet = c.add(ct, sheetCard(), 0, 0, 0), stage = c.add(ct, stageCard(), 0, 0, 0);
    const sw = c.ball('swallow', { R: 0.34 }); K.birdBits(sw);
    const reel = c.add(ct, filmReel(), 0, 0, 0);
    return { ct, pl, ua, us, ms, bl, bag, sheet, stage, sw, reel };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    SLAP = Wd(0, /zero/) - 0.08; G1 = S(2) - 0.12; G2 = S(7) - 0.12; SW1 = Wd(3, /swallow/) - 0.35; SING = Wd(9, /bird/);
    const t16 = Wd(3, /little/), t22 = Wd(4, /1922/), t36 = Wd(5, /1936/), tBe = Wd(5, /BELLS/), tMe = Wd(6, /me/), tMv = Wd(8, /movies/);
    return [
      // 0 frame 0: wide, judge on the bench (swallow perched), Ukraine slaps the sheet, bells in the bag
      { t0: 0, t1: S(1) - 0.05, set: 'court', perch: true, A: F0, B: { d: 14.8, az: 1 }, punch: [{ t: SLAP + 0.08, z: 1.07, kick: 0.06 }] },
      // 1 USA close, points at the bag
      { t0: S(1) - 0.05, t1: S(2) - 0.2, set: 'court', A: { pivot: [US[0] - 0.5, 1.2, US[1]], az: 18, el: 4, d: 7.6, sy: 1230 }, B: { d: 7.0 }, snap: true, punch: [{ t: Wd(1, /Objection/) - 0.03, z: 1.1, kick: 0.05 }] },
      // 2 judge low angle, gavel
      { t0: S(2) - 0.2, t1: S(3) - 0.05, set: 'court', judge: true, A: { pivot: [JD[0], JD[1] + 0.3, JD[2]], az: 6, el: -8, d: 7.4, sy: 1100 }, B: { d: 6.6 }, snap: true, punch: [{ t: G1 + 0.12, z: 1.08, kick: 0.07 }] },
      // 3 Ukraine close -> the sheet card on '1916', the swallow flies across it
      { t0: S(3) - 0.05, t1: t16 - 0.08, set: 'court', A: { pivot: [UA[0], 1.1, UA[1]], az: -14, el: 3, d: 7.2, sy: 1230 }, B: { d: 6.6 }, snap: true },
      { t0: t16 - 0.08, t1: S(4) - 0.05, set: 'court', card: 'sheet', A: { pivot: [0, 2.0, 1.8], az: 2, el: 0, d: 6.6, sy: 860 }, B: { d: 6.0, az: -2 }, snap: true, punch: [{ t: t16, z: 1.05, d: 0.4 }] },
      // 4 the concert stage card
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'court', card: 'stage', A: { pivot: [0, 2.0, 1.8], az: -3, el: 0, d: 6.8, sy: 860 }, B: { d: 6.1, az: 2 }, snap: true, punch: [{ t: t22 - 0.03, z: 1.06, d: 0.4 }] },
      // 5 two-shot from behind Ukraine: Ukraine points at USA on 'American'
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'court', nojudge: true, A: { pivot: [0.6, 1.2, 0.6], az: -26, el: 5, d: 11.0, sy: 1210 }, B: { d: 10.0, az: -20 }, snap: true, punch: [{ t: tBe - 0.03, z: 1.1 }] },
      // 6 TWIST: USA realises, slow push in
      { t0: S(6) - 0.05, t1: S(7) - 0.2, set: 'court', A: { pivot: [US[0], 1.05, US[1]], az: 2, el: 3, d: 7.0, sy: 1230 }, B: { d: 5.6 }, snap: true, punch: [{ t: tMe - 0.03, z: 1.08 }] },
      // 7 ruling: judge, gavel
      { t0: S(7) - 0.2, t1: S(8) - 0.05, set: 'court', judge: true, A: { pivot: [JD[0], JD[1] + 0.4, JD[2]], az: -8, el: -4, d: 8.0, sy: 1100 }, B: { d: 7.2 }, snap: true, punch: [{ t: G2 + 0.12, z: 1.08, kick: 0.07 }] },
      // 8 USA holds up a film reel (generic)
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'court', reel: true, A: { pivot: [US[0] - 0.2, 1.4, US[1]], az: 16, el: 5, d: 7.4, sy: 1220 }, B: { d: 6.8 }, snap: true, punch: [{ t: tMv - 0.03, z: 1.06, d: 0.4 }] },
      // 9 back to the frame-0 framing: the swallow lands on the bench and sings the motif -> loop
      { t0: S(9) - 0.05, t1: SING + 0.25, set: 'court', perch: true, last: true, A: { ...F0, d: 15.2 }, B: { ...F0, d: 14.4 }, snap: true },
      // 9b push in on the swallow singing the 1916 motif
      { t0: SING + 0.25, t1: T - 0.55, set: 'court', perch: true, last: true, birdcu: true, A: { pivot: [PERCH[0], PERCH[1] + 0.3, PERCH[2]], az: -10, el: 2, d: 3.6, sy: 1050 }, B: { d: 2.8 }, snap: true, punch: [{ t: SING + 0.27, z: 1.08 }] },
      // 9c snap back to the frame-0 framing, Ukraine + USA staring at the bird -> loop
      { t0: T - 0.55, t1: T + 1, set: 'court', perch: true, last: true, react: true, A: { ...F0, d: 15.0 }, B: { ...F0 }, snap: true },
    ];
  },
  shake(t) { let s = 0; for (const g of [G1, G2]) { const k = t - g; if (k > 0 && k < 0.35) s = Math.max(s, 0.12 * Math.pow(1 - k / 0.35, 2)); } return s; },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    const card = sh.card; st.sheet.visible = card === 'sheet'; st.stage.visible = card === 'stage';
    for (const p of [st.sheet, st.stage]) { p.position.set(0, 2.0 + 0.03 * Math.sin(t * 3), 1.8); p.rotation.set(0, 0, 0.02 * Math.sin(t * 2)); }
    // gavel knocks
    const gv = st.ct.userData.gavel; let gr = 0;
    for (const [g, a] of [[G1, 0.8], [G2, 0.8]]) { const kk = (t - g + 0.17) / 0.4; if (kk >= 0 && kk <= 1) gr = kk < 0.33 ? -a * easeOut(kk / 0.33) : (kk < 0.42 ? K.lerp(-a, 0.5 * a, (kk - 0.33) / 0.09) : (kk < 0.6 ? 0.5 * a : K.lerp(0.5 * a, 0, (kk - 0.6) / 0.4))); }
    gv.rotation.x = gr;
    // swallow: perched in frame 0, flies over the sheet card in line 3, lands again in the last shot and sings
    st.sw.root.visible = false;
    if (sh.perch) { st.sw.root.visible = true; const land = sh.last ? easeOut(clamp((t - S(9) + 0.05) / 0.5)) : 1;
      K.poseBall(st.sw, { x: PERCH[0] + 2.5 * (1 - land), y: PERCH[1] + 1.2 * (1 - land), z: PERCH[2] + 0.2, mood: sh.last ? 'happy' : 'smug', t, yaw: -0.3, hop: sh.last ? 0.08 * Math.abs(Math.sin(t * 12)) * (t > SING ? 1 : 0) : 0, talk: sh.last && t > SING ? 0.5 * Math.abs(Math.sin(t * 9)) : 0 });
      for (const w of st.sw.wings || []) w.rotation.z = (w.position.x > 0 ? -1 : 1) * (land < 1 ? 0.9 * Math.sin(t * 40) : 0.15 * Math.sin(t * 8)); }
    if (card === 'sheet') { const k = clamp((t - SW1) / 1.6); st.sw.root.visible = k > 0 && k < 1;
      if (st.sw.root.visible) { K.poseBall(st.sw, { x: -1.6 + 3.2 * k, y: 2.4 + 0.3 * Math.sin(k * 7), z: 2.3, mood: 'happy', t, yaw: 0.9 }); for (const w of st.sw.wings || []) w.rotation.z = (w.position.x > 0 ? -1 : 1) * 0.9 * Math.sin(t * 40); } }
    if (card) { st.ua.root.visible = st.us.root.visible = st.pl.root.visible = false; st.bl.visible = st.bag.visible = false; st.reel.visible = false; return; }
    st.pl.root.visible = !sh.nojudge; st.ua.root.visible = st.us.root.visible = true;
    const mPL = ['neutral', 'neutral', 'angry', 'neutral', 'happy', 'shock', 'smug', 'smug', 'neutral', 'shock'][Math.max(0, i)];
    K.poseBall(st.pl, { x: JD[0], y: JD[1], z: JD[2], mood: mPL, talk: c.talk('pl', t), t, look: sh.last ? { x: 0.7, y: 0.1 } : { x: 0, y: -0.35 }, sq: -0.08 * (bump(t, G1, 0.2) + bump(t, G2, 0.2)), blink: c.blink(t, [4.4, 15.1]) });
    const mUA = ['angry', 'smug', 'happy', 'happy', 'happy', 'smug', 'smug', 'happy', 'smug', 'shock'][Math.max(0, i)];
    const mUS = ['shock', 'angry', 'neutral', 'neutral', 'neutral', 'nervous', 'shock', 'sad', 'smug', 'shock'][Math.max(0, i)];
    const pt = i === 5 ? smooth(c.W(5, /American/) - 0.2, c.W(5, /American/), t) : 0;
    K.poseBall(st.ua, { x: UA[0], z: UA[1], mood: mUA, talk: c.talk('ua', t), t, look: sh.last ? { x: 0.5, y: 0.6 } : { x: 0.7, y: 0 }, hop: 0.3 * bump(t, SLAP, 0.3), lean: 0.22 * pt, blink: c.blink(t, [3.2, 12.4, 24.8]) });
    K.poseBall(st.us, { x: US[0], z: US[1], mood: mUS, talk: c.talk('us', t), t, look: sh.last ? { x: -0.4, y: 0.6 } : { x: -0.7, y: 0 }, hop: 0.25 * bump(t, c.W(1, /Objection/) - 0.05, 0.3), sq: i === 6 ? -0.04 : 0, blink: c.blink(t, [7.3, 18.6]) });
    // the bells in the evidence bag (front centre); USA lifts the reel on line 8
    st.bag.visible = st.bl.visible = !sh.judge; st.bag.position.set(BAG[0], 0.75, BAG[2] - 0.05); st.bl.position.set(BAG[0], 0.6 + 0.04 * Math.sin(t * 4), BAG[2] + 0.06); st.bl.rotation.z = 0.15 * Math.sin(t * 5);
    st.reel.visible = i >= 8 && !!sh.reel; st.reel.position.set(US[0] - 1.0, 1.7 + 0.25 * easeOut(clamp((t - S(8)) / 0.3)), US[1] + 0.4); st.reel.rotation.z = t * 2;
  },
  bubble(i, sh) {
    if (sh.card) return { yb: 1560, cx: 540 };
    if (sh.judge) return { yb: 1500, cx: 540 };
    if (sh.birdcu) return { yb: 1640, cx: 540 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(["IT'S NOT ABOUT", '*BELLS*'], { y: 300, size: 104, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t < 1.5) K.chip('COUNTRY COURT', 860, 455, { bg: '#0057B7', fg: '#FFD700', size: 40, rot: 0.06, a: 1 - smooth(1.35, 1.5, t) });
    if (i === 0 && t > SLAP + 0.1 && !sh.card) { const [x, y] = K.scr(V(BAG[0], 1.2, BAG[2])); ctx.save(); ctx.strokeStyle = '#E0262E'; ctx.lineWidth = 14; ctx.lineCap = 'round'; const k = clamp((t - SLAP - 0.1) / 0.15); ctx.beginPath(); ctx.moveTo(x - 70, y - 70); ctx.lineTo(x - 70 + 140 * k, y - 70 + 140 * k); ctx.stroke(); ctx.restore(); }
    if (sh.card === 'sheet') K.stamp('1916', t, c.W(3, /little/), { y: 330, size: 130, rot: -6, sub: 'A UKRAINIAN NEW YEAR SONG' });
    if (sh.card === 'stage' && t > c.W(4, /1922/)) K.stamp('1922', t, c.W(4, /1922/), { y: 330, size: 130, rot: -5, sub: 'FIRST STOP OF THE TOUR' });
    if (i === 5 && t > c.W(5, /1936/)) K.stamp('1936', t, c.W(5, /1936/), { y: 330, size: 120, rot: -6, sub: 'NEW ENGLISH WORDS: BELLS' });
    if (i === 6 && t > c.W(6, /me/)) K.symbolsFor(st.us, 'shock', t);
    if (i === 7 && t > c.W(7, /Ukrainian/)) K.stamp('SONG: UKRAINE', t, c.W(7, /Ukrainian/), { y: 1700, size: 96, rot: -5, sub: 'BELLS: USA' });
    if (sh.last && t > SING - 0.1) { const hi = K.headInfo(st.sw); notes(t, hi.x, hi.y - 30, sh.birdcu ? 6 : 4, sh.birdcu ? 220 : 110); }
    if (sh.birdcu) K.chip('THE ORIGINAL SINGER', 540, 420, { bg: '#0057B7', fg: '#FFD700', size: 50, rot: -0.04 });
    if (sh.react) { K.symbolsFor(st.ua, 'shock', t); K.symbolsFor(st.us, 'shock', t); }
  },
  flash(t) { for (const g of [G1, G2]) { const k = (t - g) * 30; if (k >= 0 && k < 2) return 0.25; } return 0; },
};

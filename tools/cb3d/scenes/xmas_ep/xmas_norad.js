// xmas_norad — Thu A "The wrong number that made the military track Santa (1955)". One set: a 1950s air-defense command room
// (garage 'command' re-dress, our own drawings: glass plotting map, rotary desk phone, radar scope, sign 'AIR DEFENSE COMMAND';
// NO real NORAD / Sears / Air Force logo). USA = the colonel (officer cap), CANADA at the radar, the KID is only a drawn inset
// on the phone shot. Frame 0 and the last shot share the same two-shot framing; the phone starts ringing again at the end (loop).
// Lines (v1): 0 US secret line rings = never good news (RING) | 1 KID ...hi Santa, I've been good | 2 CA true story, 1955 Sears ad
// 3 CA the story goes, calls rang air defense command | 4 US ...ho ho ho, yes this is Santa (twist) | 5 CA team drew the sleigh on the map
// 6 US told the press: track and guard Santa | 7 CA since 1958 NORAD, America AND Canada | 8 US Santa's over Canada right now
// 9 CA ...I know, he's on MY radar | 10 US ...wait, who ate the cookies? (phone rings again -> loop)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, H, THREE } = K;
const US = [-0.95, -0.1], CA = [1.3, -0.1], BY = 0.75, DESK = [0.15, 1.0], PH = [0.15, 1.37, 1.05], RD = [3.0, 0, -2.4], MAP = [-0.2, 0, -5.0];
const CK = [1.25, 1.37, 1.15];
let RING0 = 99, RING1 = 99, HAT = 99, PICK = 99;
const F0 = { pivot: [0.15, 1.7, 0.4], az: -3, el: 7, d: 11.6, sx: 540, sy: 1220 };

function glassMap() {   // our own plotting map; the sleigh gets drawn in on line 5 (k = 0..1)
  const g = K.board(3.8, 2.25, () => {}, { depth: 0.1, back: 0x1a2a30, pw: 1000 });
  g.userData.draw = (k, blink) => K.redraw(g, (x, Wd, Hd) => {
    x.fillStyle = '#0e2a3a'; x.fillRect(0, 0, Wd, Hd); x.strokeStyle = 'rgba(120,220,255,0.22)'; x.lineWidth = 3;
    for (let i = 0; i < 12; i++) { x.beginPath(); x.moveTo(i * Wd / 12, 0); x.lineTo(i * Wd / 12, Hd); x.stroke(); }
    for (let j = 0; j < 7; j++) { x.beginPath(); x.moveTo(0, j * Hd / 7); x.lineTo(Wd, j * Hd / 7); x.stroke(); }
    x.fillStyle = 'rgba(120,220,160,0.5)'; x.beginPath(); x.moveTo(Wd * 0.12, Hd * 0.28); x.bezierCurveTo(Wd * 0.35, Hd * 0.12, Wd * 0.62, Hd * 0.18, Wd * 0.8, Hd * 0.3);
    x.bezierCurveTo(Wd * 0.86, Hd * 0.55, Wd * 0.7, Hd * 0.9, Wd * 0.5, Hd * 0.95); x.bezierCurveTo(Wd * 0.3, Hd * 0.85, Wd * 0.15, Hd * 0.6, Wd * 0.12, Hd * 0.28); x.fill();
    x.fillStyle = 'rgba(230,245,255,0.7)'; x.beginPath(); x.ellipse(Wd * 0.47, Hd * 0.06, Wd * 0.12, Hd * 0.05, 0, 0, 7); x.fill();
    x.fillStyle = '#9fe0ff'; x.font = `${Wd * 0.03}px Anton`; x.textAlign = 'center'; x.fillText('NORTH POLE', Wd * 0.47, Hd * 0.07);
    if (k > 0) {   // dashed route from the pole + a drawn sleigh at its head
      const n = 40, m = Math.max(1, Math.round(n * k)); x.setLineDash([16, 12]); x.strokeStyle = '#ff5a5a'; x.lineWidth = 8; x.beginPath();
      let px = 0, py = 0; for (let i = 0; i <= m; i++) { const u = i / n; px = Wd * (0.47 - 0.02 * u + 0.05 * Math.sin(u * 5)); py = Hd * (0.1 + 0.55 * u); i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); x.setLineDash([]);
      x.save(); x.translate(px, py); x.scale(2.0, 2.0); x.strokeStyle = '#ffd23f'; x.lineWidth = 7; x.lineCap = 'round'; x.lineJoin = 'round';
      x.fillStyle = '#d6262e'; x.beginPath(); x.moveTo(-44, -28); x.lineTo(-40, 6); x.lineTo(34, 6); x.lineTo(46, -20); x.lineTo(24, -12); x.lineTo(-14, -12); x.lineTo(-22, -28); x.closePath(); x.fill(); x.stroke();
      x.fillStyle = '#b5773a'; x.beginPath(); x.ellipse(-26, -36, 17, 15, 0, 0, 7); x.fill(); x.stroke();
      x.beginPath(); x.moveTo(-60, 0); x.quadraticCurveTo(-70, 30, -30, 30); x.lineTo(40, 30); x.quadraticCurveTo(60, 30, 66, 14); x.stroke();
      for (let r = 0; r < 3; r++) { x.beginPath(); x.moveTo(80 + r * 46, -10); x.lineTo(100 + r * 46, -34); x.moveTo(92 + r * 46, -22); x.lineTo(112 + r * 46, -40); x.stroke(); }
      x.restore();
    }
    if (blink) { x.fillStyle = '#ff5a5a'; x.beginPath(); x.arc(Wd * 0.4, Hd * 0.45, 14, 0, 7); x.fill(); }
  });
  g.userData.draw(0, false); return g;
}
function adCard() {   // our own drawing of a 1955-style newspaper ad: CALL SANTA! (no store name or logo)
  return K.board(1.7, 2.0, (x, Wd, Hd) => {
    x.fillStyle = '#efe6cf'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#3a3226'; x.font = `${Wd * 0.05}px Anton`; x.textAlign = 'left';
    for (let r = 0; r < 26; r++) x.fillRect(Wd * 0.05, Hd * (0.05 + r * 0.035), Wd * 0.25, 4);
    x.strokeStyle = '#1a1420'; x.lineWidth = 8; x.strokeRect(Wd * 0.35, Hd * 0.05, Wd * 0.6, Hd * 0.9);
    x.fillStyle = '#c8202c'; x.textAlign = 'center'; x.font = `${Wd * 0.11}px Anton`; x.fillText('HEY KIDS!', Wd * 0.65, Hd * 0.16);
    x.fillStyle = '#1a1420'; x.font = `${Wd * 0.1}px Anton`; x.fillText('CALL SANTA', Wd * 0.65, Hd * 0.3);
    x.fillStyle = '#d6262e'; x.beginPath(); x.arc(Wd * 0.65, Hd * 0.5, Wd * 0.12, 0, 7); x.fill(); x.fillStyle = '#f7f5f0'; x.beginPath(); x.arc(Wd * 0.65, Hd * 0.56, Wd * 0.09, 0, Math.PI); x.fill();
    x.fillStyle = '#1a1420'; x.font = `${Wd * 0.065}px Anton`; x.fillText('ON MY OWN PHONE', Wd * 0.65, Hd * 0.72);
    x.font = `${Wd * 0.08}px Anton`; x.fillText('CALL ME DIRECT!', Wd * 0.65, Hd * 0.85);
  }, { depth: 0.04, back: 0xd8ccb0, pw: 700 });
}
function pressCard() {   // our own newspaper page
  return K.board(1.8, 2.0, (x, Wd, Hd) => {
    x.fillStyle = '#efe9da'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#1a1420'; x.textAlign = 'center';
    x.font = `${Wd * 0.085}px Anton`; x.fillText('THE DAILY NEWS · DEC 1955', Wd / 2, Hd * 0.1); x.fillRect(Wd * 0.05, Hd * 0.13, Wd * 0.9, 6);
    x.font = `${Wd * 0.12}px Anton`; x.fillText('AIR DEFENSE WILL', Wd / 2, Hd * 0.3); x.fillText('"TRACK AND GUARD"', Wd / 2, Hd * 0.44); x.fillText('SANTA', Wd / 2, Hd * 0.58);
    for (let r = 0; r < 8; r++) for (let col = 0; col < 3; col++) x.fillRect(Wd * (0.06 + col * 0.31), Hd * (0.66 + r * 0.035), Wd * 0.26, 4);
  }, { depth: 0.04, back: 0xd8ccb0, pw: 700 });
}
function emptyPlate() { const g = new THREE.Group(); const plate = K.M(new THREE.CylinderGeometry(0.5, 0.42, 0.06, 28), K.toon(0xf3efe4), { outline: 0.015 }); plate.position.y = 0.03; g.add(plate);
  const cm = K.toon(0xc88a4a); for (let i = 0; i < 7; i++) { const c = K.M(new THREE.SphereGeometry(0.035, 6, 4), cm); c.position.set(Math.cos(i * 2.3) * 0.25, 0.07, Math.sin(i * 2.3) * 0.22); g.add(c); }
  const glassM = K.M(new THREE.CylinderGeometry(0.12, 0.1, 0.4, 16), K.toon(0xf7f7ff), { outline: 0.01 }); glassM.position.set(0.55, 0.2, 0); g.add(glassM); return g; }
function kidInset(t, t0, x0 = 800, y0 = 560) {   // drawn inset: a tiny ball on a phone, cord squiggle
  const a = easeOut(clamp((t - t0) / 0.18)); if (a <= 0) return; const r = 130 * a;
  ctx.save(); ctx.translate(x0, y0); ctx.fillStyle = '#fff9d6'; ctx.strokeStyle = '#1a1420'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(0, 0, r + 22, 0, 7); ctx.fill(); ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.clip(); ctx.drawImage(K.flagCanvas('us'), -r, -r, 2 * r, 2 * r); ctx.restore();
  ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.stroke();
  const bl = (t % 2.7) < 0.12; ctx.fillStyle = '#fff'; for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(s * r * 0.3, -r * 0.05, r * 0.17, bl ? r * 0.03 : r * 0.24, 0, 0, 7); ctx.fill(); ctx.stroke(); if (!bl) { ctx.fillStyle = '#1a1420'; ctx.beginPath(); ctx.arc(s * r * 0.3 + r * 0.04, -r * 0.02, r * 0.09, 0, 7); ctx.fill(); ctx.fillStyle = '#fff'; } }
  ctx.fillStyle = '#1a1420'; ctx.beginPath(); ctx.ellipse(0, r * 0.38, r * 0.16, r * (0.08 + 0.08 * Math.abs(Math.sin(t * 14))), 0, 0, 7); ctx.fill();
  ctx.strokeStyle = '#d02a2a'; ctx.lineWidth = 7; ctx.beginPath(); for (let k = 0; k < 40; k++) { const u = k / 39; ctx.lineTo(-r - 30 - u * 120 + 14 * Math.sin(u * 30), r * 0.4 + u * 140); } ctx.stroke();
  ctx.restore();
}

export default {
  build(c) {
    const st = c.set('room', 'garage', { kind: 'command', xmas: false });
    const map = c.add(st, glassMap(), MAP[0], 2.9, MAP[1]);
    for (const s of [-1.65, 1.65]) { const p = K.M(new THREE.CylinderGeometry(0.06, 0.06, 1.6, 10), K.toon(0x2a2a30), { outline: 0.015 }); p.position.set(MAP[0] + s, 0.8, MAP[1] - 0.06); st.add(p); }
    const sign = c.add(st, P.signBoard(['AIR DEFENSE COMMAND'], 3.6, 0.6, { bg: '#1a2a30', fg: '#9fe0ff', border: '#9fe0ff' }), MAP[0], 4.55, MAP[1] + 0.05);
    const lamp = c.add(st, new THREE.Mesh(new THREE.SphereGeometry(0.22, 16, 12), K.glow(0xff3030)), MAP[0] + 2.6, 4.55, MAP[1] + 0.1);
    const dsk = c.add(st, P.desk(3.6), DESK[0], 0, DESK[1]);
    const ph = c.add(st, P.rotaryPhone(), PH[0], PH[1], PH[2], 0.15);
    const ck = c.add(st, P.cookies(), CK[0], CK[1], CK[2], 0, 0.9), ck0 = c.add(st, emptyPlate(), CK[0], CK[1], CK[2], 0, 0.9);
    const rd = c.add(st, P.radar(), RD[0], RD[1], RD[2], 0.0, 1.0);
    const ad = c.add(st, adCard(), 0, 0, 0), press = c.add(st, pressCard(), 0, 0, 0);
    const us = c.ball('us'); const cap = K.officerCap(us); const hat = K.santaHat(us, { s: 0.95 });
    const ca = c.ball('ca'); K.scarf(ca, 0xd52b1e, 0xf7f5f0);
    const sh = new THREE.Group(); { const h = K.M(new THREE.ConeGeometry(0.28, 0.6, 18), K.toon(0xd6262e), { outline: 0.012 }); h.position.y = 0.3; h.rotation.z = 0.5; sh.add(h); const p = K.M(new THREE.SphereGeometry(0.08, 10, 8), K.toon(0xf7f5f0)); p.position.set(0.25, 0.5, 0); sh.add(p); }
    const lefthat = c.add(st, sh, CK[0] - 0.7, CK[1], CK[2] - 0.1);
    // Santa's arm: red sleeve, white cuff, mitten. It sneaks in from the right and takes the cookies while Canada talks
    const arm = new THREE.Group(); { const red = K.toon(0xd6262e), wh = K.toon(0xf7f5f0);
      const sl = K.M(new THREE.CapsuleGeometry(0.24, 2.6, 8, 18), red, { outline: 0.025 }); sl.rotation.z = Math.PI / 2; sl.position.x = 1.75; arm.add(sl);
      const cu = K.M(new THREE.TorusGeometry(0.26, 0.11, 12, 24), wh, { outline: 0.02 }); cu.rotation.y = Math.PI / 2; cu.position.x = 0.36; arm.add(cu);
      const mt = K.M(new THREE.SphereGeometry(0.27, 20, 14), wh, { outline: 0.025 }); mt.scale.set(1.15, 0.85, 1); arm.add(mt); const th = K.M(new THREE.SphereGeometry(0.11, 12, 10), wh, { outline: 0.02 }); th.position.set(-0.05, 0.22, 0.12); arm.add(th); }
    c.add(st, arm, 9, 0, 0);
    return { st, map, sign, lamp, ph, ck, ck0, rd, ad, press, us, cap, hat, ca, lefthat, arm };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    RING0 = Wd(0, /line/) + 0.15; PICK = S(1) - 0.35; HAT = Wd(4, /ho/) - 0.1; RING1 = T - 0.55;
    const t55 = Wd(2, /1955/), tSears = Wd(2, /Sears/), tAir = Wd(3, /air/), tSl = Wd(5, /sleigh/), tPr = Wd(6, /press/), t58 = Wd(7, /1958/), tNor = Wd(7, /NORAD/), tMY = Wd(9, /MY/), tCk = Wd(10, /cookies/);
    return [
      // 0 frame 0: two-shot, phone on the desk between them; rings on 'news'
      { t0: 0, t1: S(1) - 0.5, set: 'room', A: F0, B: { d: 13.2, az: -1 }, punch: [{ t: RING0, z: 1.08, kick: 0.06 }] },
      // 1 phone close-up, USA lifts the handset; kid inset (drawn) top right
      { t0: S(1) - 0.5, t1: S(2) - 0.05, set: 'room', kid: true, A: { pivot: [PH[0], 1.9, PH[2]], az: 10, el: 16, d: 5.4, sy: 1250 }, B: { d: 4.7, az: 6 }, snap: true },
      // 2 Canada close: 'true story' -> the ad card on 'Sears'
      { t0: S(2) - 0.05, t1: tSears - 0.1, set: 'room', A: { pivot: [CA[0], 1.05 + BY, CA[1]], az: -14, el: 4, d: 7.6, sy: 1230 }, B: { d: 7.0 }, snap: true, punch: [{ t: t55 - 0.03, z: 1.06, d: 0.4 }] },
      { t0: tSears - 0.1, t1: S(3) - 0.05, set: 'room', card: 'ad', A: { pivot: [0, 2.0, 1.8], az: 3, el: 0, d: 6.6, sy: 860 }, B: { d: 6.0, az: -2 }, snap: true },
      // 3 the room wide, slow push to the sign; red lamp flashing
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'room', alarm: true, A: { pivot: [MAP[0], 3.4, -2.6], az: 10, el: 9, d: 13.8, sy: 1000 }, B: { pivot: [MAP[0], 3.7, -3.2], az: 3, d: 10.8 }, snap: true, punch: [{ t: tAir - 0.03, z: 1.06, d: 0.4 }] },
      // 4 TWIST: USA close, the Santa hat drops onto the cap on 'ho'
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'room', hatshot: true, A: { pivot: [US[0], 1.15 + BY, US[1]], az: 12, el: 3, d: 9.8, sy: 1440 }, B: { d: 9.0 }, snap: true, punch: [{ t: HAT + 0.1, z: 1.12, kick: 0.06 }] },
      // 5 the glass map: the sleigh gets drawn in
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'room', map: true, A: { pivot: [MAP[0], 2.9, MAP[1] + 0.1], az: -6, el: 2, d: 7.6, sy: 980 }, B: { d: 6.6, az: 4 }, snap: true, punch: [{ t: tSl - 0.03, z: 1.05, d: 0.5 }] },
      // 6 the newspaper card
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'room', card: 'press', A: { pivot: [0, 2.0, 1.8], az: -3, el: 0, d: 6.8, sy: 860 }, B: { d: 6.1, az: 2 }, snap: true, punch: [{ t: tPr - 0.03, z: 1.05, d: 0.4 }] },
      // 7 today: Canada + USA two-shot from the radar side, '1958: NORAD' stamp
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'room', today: true, A: { pivot: [0.15, 1.75, 0.4], az: 14, el: 6, d: 12.6, sy: 1180 }, B: { d: 11.6, az: 9 }, snap: true, punch: [{ t: tNor - 0.03, z: 1.06, d: 0.4 }] },
      // 8 radar close: the blip over Canada
      { t0: S(8) - 0.05, t1: S(9) - 0.05, set: 'room', radar: true, A: { pivot: [RD[0], 1.0, RD[2] + 0.5], az: 10, el: 4, d: 4.0, sy: 960 }, B: { d: 3.4, az: 6 }, snap: true },
      // 9 Canada deadpan close
      { t0: S(9) - 0.05, t1: S(10) - 0.05, set: 'room', A: { pivot: [CA[0], 1.0 + BY, CA[1]], az: -4, el: 5, d: 7.8, sy: 1180 }, B: { d: 7.4 }, snap: true, punch: [{ t: tMY - 0.03, z: 1.06 }] },
      // 10 back to the frame-0 framing: the cookie plate is empty, Santa's hat left behind; the phone rings again -> loop
      { t0: S(10) - 0.05, t1: tCk + 0.15, set: 'room', last: true, A: { ...F0, d: 13.0 }, B: { ...F0, d: 12.2 }, snap: true },
      // 10b insert: the empty plate + Santa's hat left behind (he was in the room)
      { t0: tCk + 0.15, t1: T - 0.75, set: 'room', last: true, plate: true, A: { pivot: [CK[0] - 0.35, CK[1] + 0.2, CK[2]], az: -8, el: 24, d: 4.6, sy: 1100 }, B: { d: 3.9, az: -2 }, snap: true, punch: [{ t: tCk + 0.17, z: 1.08 }] },
      // 10c back to the frame-0 framing; the phone rings again -> loop
      { t0: T - 0.75, t1: T + 1, set: 'room', last: true, A: { ...F0, d: 12.0 }, B: { ...F0 }, snap: true },
    ];
  },
  shake(t) { return (t > RING0 && t < RING0 + 0.5 ? 0.03 : 0) + (t > RING1 ? 0.03 : 0); },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t), today = i >= 7;
    const card = sh.card; st.ad.visible = card === 'ad'; st.press.visible = card === 'press';
    for (const p of [st.ad, st.press]) { p.position.set(0, 2.0 + 0.03 * Math.sin(t * 3), 1.8); p.rotation.set(0, 0, 0.02 * Math.sin(t * 2)); }
    // phone rings (shake) at the start of the story and again at the very end
    const ringing = (t > RING0 && t < PICK) || t > RING1; st.ph.rotation.z = ringing ? 0.06 * Math.sin(t * 90) : 0;
    const lift = i >= 1 && i <= 4 ? easeOut(clamp((t - PICK) / 0.25)) * (1 - smooth(S(5) - 0.3, S(5), t)) : 0;
    const hs = st.ph.userData.handset; hs.position.set(0.1 * lift, 0.55 + 0.6 * lift, -0.05 - 1.05 * lift); hs.rotation.set(0, 0, 1.4 * lift);
    // map: sleigh drawn in during line 5, then stays (blinks a dot from line 7)
    const mk = i >= 5 ? smooth(c.W(5, /drew/), c.EN(5) - 0.2, t) : 0; st.map.userData.draw(mk, today && (t % 0.6) < 0.3);
    st.sign.visible = !(t < 1.5 || t > c.T - 0.75 || (sh.today && t > c.W(7, /1958/) - 0.05));   // never behind the hook title or the 1958 stamp
    st.lamp.visible = !!sh.alarm ? (t % 0.4) < 0.22 : true; st.lamp.material.color.set(sh.alarm ? 0xff3030 : 0x5a1a1a);
    st.rd.userData.update(t, i >= 8 && i <= 9 ? [0.05, -0.35] : (i >= 10 ? [0.0, 0.0] : null));
    const G0 = c.EN(9) - 0.95, GR = c.EN(9) - 0.5, inn = easeOut(clamp((t - G0) / 0.4)), outk = smooth(GR, GR + 0.35, t), grab = t > GR && t < S(10) - 0.05;
    const empty = i >= 10 || t > GR + 0.02; st.ck.visible = !empty || grab; st.ck0.visible = empty; st.lefthat.visible = i >= 10;
    st.arm.visible = t > G0 && t < S(10) - 0.05; st.arm.position.set(CK[0] + 0.2 + 2.6 * (1 - inn) + 3.0 * outk, CK[1] + 0.32 + 0.25 * outk, CK[2] + 0.1);
    st.ck.position.set(CK[0] + (grab ? 3.0 * outk : 0), CK[1] + (grab ? 0.25 * outk : 0), CK[2]);
    if (card || sh.map || sh.radar || sh.plate) { st.us.root.visible = false; st.ca.root.visible = false; return; }
    const mUS = ['smug', 'shock', 'neutral', 'nervous', 'happy', 'happy', 'happy', 'smug', 'happy', 'neutral', 'shock'][Math.max(0, i)];
    const mCA = ['neutral', 'smug', 'smug', 'smug', 'laugh', 'happy', 'smug', 'happy', 'smug', 'smug', 'shock'][Math.max(0, i)];
    st.us.root.visible = st.ca.root.visible = true;
    const turn = i >= 10 ? smooth(S(10), S(10) + 0.4, t) : 0;
    K.poseBall(st.us, { x: US[0], y: BY, z: US[1], mood: mUS, talk: c.talk('us', t), t, look: i === 1 ? { x: 0.5, y: 0.1 } : (turn ? { x: 0.6 - 1.2 * turn, y: 0.2 } : { x: 0.7, y: 0 }), hop: 0.35 * bump(t, RING0, 0.3) + 0.3 * bump(t, HAT + 0.15, 0.3), lean: i === 1 ? 0.15 : 0, blink: c.blink(t, [2.2, 11.5, 19.6]) });
    K.poseBall(st.ca, { x: CA[0], y: BY, z: CA[1], mood: mCA, talk: c.talk('ca', t), t, look: i === 9 ? { x: 0, y: 0 } : { x: -0.8, y: 0 }, lean: i === 9 ? -0.08 : 0, blink: c.blink(t, [6.0, 16.2, 25.4]) });
    // Santa hat drops onto the officer cap on 'ho' (stays on)
    const hk = clamp((t - HAT) / 0.25), hatOn = t > HAT - 0.05 && i < 7; st.hat.visible = hatOn; st.cap.visible = !(t > HAT + 0.12 && i < 7); st.hat.position.y = 0.8 + 1.4 * (1 - easeOut(hk)) + 0.04 * settle(t, HAT + 0.25, 18, 6);
  },
  bubble(i, sh) {
    if (sh.card || sh.map) return { yb: 1560, cx: 540 };
    if (sh.kid) return i === 1 ? { yb: 1560, cx: 540, name: 'KID ON THE PHONE', chipC: '#D6262E', bg: '#fff9d6' } : { yb: 1560, cx: 540 };
    if (sh.radar || sh.plate) return { yb: 1560, cx: 540 };
    if (sh.hatshot) return { yb: 900, cx: 540 };
    if (sh.alarm) return { yb: 1500, cx: 540 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['A KID CALLED THE', '*MILITARY*'], { y: 390, size: 104, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t < 1.5) K.chip('1955', 880, 560, { bg: '#1a2a30', fg: '#9fe0ff', size: 44, rot: 0.06, a: 1 - smooth(1.35, 1.5, t) });
    const ringBurst = (t0) => { if (t > t0 && t < t0 + 0.45 && !sh.card) { const [x, y] = sh.kid ? [300, 820] : K.scr(V(PH[0], PH[1] + 0.9, PH[2])); K.burst(K.clamp(x, 240, 840), sh.kid ? 820 : K.clamp(y, 1440, 1620), (t - t0) / 0.45, 'RING!', { s: 0.7 }); } };
    ringBurst(RING0); ringBurst(RING1);
    if (sh.kid) kidInset(t, sh.t0 + 0.15);
    if (sh.card === 'ad' && t > S(2)) K.stamp('1955', t, c.W(2, /Sears/), { y: 330, size: 120, rot: -6, sub: 'A STORE AD IN THE PAPER' });
    if (sh.alarm) K.chip('AS THE STORY GOES', 540, 330, { bg: '#FFD23F', fg: '#1A1420', size: 46, rot: -0.03 });
    if (i === 4 && t > HAT + 0.15) { K.burst(800, 1640, clamp((t - HAT - 0.15) / 0.5), 'HO HO HO!', { s: 0.75, fs: 64 }); }
    if (sh.card === 'press' && t > c.W(6, /press/)) K.stamp('OFFICIAL', t, c.W(6, /press/), { y: 330, size: 110, rot: -6, sub: 'DECEMBER 1955' });
    if (sh.today && t > c.W(7, /1958/)) { K.stamp('1958: NORAD', t, c.W(7, /1958/), { y: 330, size: 110, rot: -5, sub: 'USA + CANADA' }); }
    if (sh.radar && t > S(8) + 0.2) K.chip('TODAY', 540, 330, { bg: '#062a12', fg: '#7dff9e', size: 50, rot: -0.03 });
    if (sh.last && !sh.plate && t > c.W(10, /cookies/)) { K.symbolsFor(st.us, 'shock', t); K.symbolsFor(st.ca, 'shock', t); }
    if (sh.plate) K.chip('HE WAS HERE', 540, 420, { bg: '#D6262E', fg: '#fff', size: 52, rot: -0.04 });
  },
  flash(t) { return 0; },
};

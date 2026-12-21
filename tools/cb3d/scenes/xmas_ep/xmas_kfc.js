// xmas_kfc — Wed A "How Japan got KFC for Christmas". Tokyo street at night, a generic red/white chicken shop (NO logo,
// NO Colonel likeness, the brand name is only SAID), endless queue of small Santa-hat balls. Japan vs USA (with a turkey).
// Lines (v1): 0 JP Christmas dinner = bucket of fried chicken | 1 US That's MY chicken, turkey | 2 JP your shop, 1974
// 3 JP boss told TV Americans eat chicken | 4 US ...we don't, though | 5 JP ...admitted it was a lie, bro
// 6 US whole holiday on a LIE | 7 JP lines for HOURS | 8 US walk in and grab one | 9 JP ...no pre-order, no chicken
// 10 US ...who wants turkey? (same framing as frame 0 -> loop)
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, THREE } = K;
const JP = [-0.9, 0.9], US = [1.15, 0.75], SHOP = [3.6, -4.4], DOOR = [3.0, -3.55];
const Q = Array.from({ length: 12 }, (_, k) => [2.2 - k * 1.05, -2.6 - 0.12 * k]);   // queue from the shop door to the left
const QC = ['fr', 'de', 'it', 'uk', 'ca', 'tr', 'fr', 'de', 'it', 'uk', 'ca', 'tr'];
let SLAM = 99, BOOM = 99;

function retroTV(kind) {   // our own drawing: an old TV; 74 = the 1974 ad (bucket + tree), tv = the interview claim
  return K.board(2.0, 1.7, (x, Wd, Hd) => {
    x.fillStyle = '#6a4a2a'; x.fillRect(0, 0, Wd, Hd); x.fillStyle = '#3a2614'; x.fillRect(Wd * 0.04, Hd * 0.04, Wd * 0.92, Hd * 0.92);
    const sx = Wd * 0.08, sy = Hd * 0.08, sw = Wd * 0.68, sh = Hd * 0.84; const gr = x.createRadialGradient(sx + sw / 2, sy + sh / 2, 10, sx + sw / 2, sy + sh / 2, sw * 0.7);
    gr.addColorStop(0, kind === '74' ? '#f4e2b8' : '#dfe8f0'); gr.addColorStop(1, kind === '74' ? '#b8905a' : '#8a9aaa'); x.fillStyle = gr; x.beginPath(); x.roundRect(sx, sy, sw, sh, 40); x.fill();
    for (let k = 0; k < 2; k++) { x.fillStyle = '#c8a060'; x.beginPath(); x.arc(Wd * 0.86, Hd * (0.3 + k * 0.22), Wd * 0.04, 0, 7); x.fill(); }
    x.save(); x.beginPath(); x.roundRect(sx, sy, sw, sh, 40); x.clip(); x.textAlign = 'center';
    if (kind === '74') {
      x.fillStyle = '#2f6a3a'; x.beginPath(); x.moveTo(sx + sw * 0.28, sy + sh * 0.18); x.lineTo(sx + sw * 0.45, sy + sh * 0.7); x.lineTo(sx + sw * 0.11, sy + sh * 0.7); x.closePath(); x.fill();
      for (let i = 0; i < 6; i++) { x.fillStyle = i % 2 ? '#f7f5f0' : '#d0262e'; x.fillRect(sx + sw * (0.55 + i * 0.05), sy + sh * 0.38, sw * 0.05, sh * 0.32); }
      x.fillStyle = '#c8843a'; for (let i = 0; i < 4; i++) { x.beginPath(); x.arc(sx + sw * (0.6 + i * 0.06), sy + sh * 0.36, sw * 0.04, 0, 7); x.fill(); }
      x.fillStyle = '#7a1418'; x.font = `${sw * 0.11}px Anton`; x.fillText('CHRISTMAS = CHICKEN', sx + sw / 2, sy + sh * 0.86);
      x.font = `${sw * 0.08}px Anton`; x.fillText('1974', sx + sw * 0.5, sy + sh * 0.14);
    } else {
      x.fillStyle = '#5a4a3a'; x.fillRect(sx, sy + sh * 0.62, sw, sh * 0.38);
      x.fillStyle = '#C8102E'; x.beginPath(); x.arc(sx + sw * 0.5, sy + sh * 0.46, sw * 0.17, 0, 7); x.fillStyle = '#f7f5f0'; x.fill(); x.fillStyle = '#C8102E'; x.beginPath(); x.arc(sx + sw * 0.5, sy + sh * 0.46, sw * 0.07, 0, 7); x.fill();
      x.strokeStyle = '#1a1420'; x.lineWidth = 6; x.beginPath(); x.arc(sx + sw * 0.5, sy + sh * 0.46, sw * 0.17, 0, 7); x.stroke();
      x.fillStyle = '#222'; x.fillRect(sx + sw * 0.66, sy + sh * 0.44, sw * 0.03, sh * 0.2); x.beginPath(); x.arc(sx + sw * 0.675, sy + sh * 0.43, sw * 0.035, 0, 7); x.fill();
      x.fillStyle = '#fff'; x.fillRect(sx, sy + sh * 0.76, sw, sh * 0.16); x.fillStyle = '#1a1420'; x.font = `${sw * 0.058}px Anton`; x.fillText('"IN THE WEST, CHRISTMAS = FRIED CHICKEN"', sx + sw / 2, sy + sh * 0.865);
    }
    x.restore();
  }, { depth: 0.35, back: 0x4a3018, pw: 900 });
}

export default {
  build(c) {
    const st = c.set('street', 'street', { variant: 'tokyo' });
    const shop = c.add(st, P.signBoard(['FRIED CHICKEN', '★ CHRISTMAS ★'], 3.0, 1.3, { bg: '#d0262e', fg: '#fff', border: '#fff', post: 2.7, posts2: true }), SHOP[0], 0, SHOP[1], -0.3);
    const door = c.add(st, K.board(1.4, 2.4, (x, Wd, Hd) => { x.fillStyle = '#ffe9b8'; x.fillRect(0, 0, Wd, Hd); x.strokeStyle = '#7a1418'; x.lineWidth = 24; x.strokeRect(0, 0, Wd, Hd); x.fillStyle = 'rgba(208,38,46,0.85)'; for (let i = 0; i < 6; i++) x.fillRect(i * Wd / 6, 0, Wd / 12, Hd * 0.12); }, { depth: 0.12, back: 0x7a1418, pw: 300 }), DOOR[0], 0, DOOR[1], -0.3);
    door.position.y = 1.2;
    const sold = c.add(st, P.signBoard(['SOLD OUT'], 1.5, 0.6, { bg: '#fff6e0', fg: '#d0262e', border: '#d0262e' }), DOOR[0] + 0.1, 0, DOOR[1] + 0.2, -0.3);
    const tv74 = c.add(st, retroTV('74'), 0, 0, 0), tvT = c.add(st, retroTV('tv'), 0, 0, 0);
    const jp = c.ball('jp'), us = c.ball('us'); K.santaHat(jp);
    const bk = c.add(st, P.bucket(), 0, 0, 0, 0, 1.0);
    const tk = c.add(st, P.turkey(), 0, 0, 0, 0, 0.85);
    const q = Q.map((_, k) => { const b = c.ball(QC[k], { key: 'q' + k, R: 0.6 }); K.santaHat(b); b.noAct = true; return b; });
    return { st, shop, door, sold, tv74, tvT, jp, us, bk, tk, q };
  },
  shots(L, E, T, c) {
    const S = c.S, EN = c.EN, Wd = c.W;
    SLAM = Wd(9, /pre-order/) - 0.05; BOOM = Wd(6, /LIE/);
    const two = { pivot: [0.1, 1.2, 0.8], az: -4, el: 3, d: 14.2, sy: 1250 };
    const t74 = Wd(2, /1974/), tKen = Wd(2, /Christmas/), tLie = Wd(5, /lie/), tHrs = Wd(7, /HOURS/);
    return [
      // 0 frame 0: Japan raises the bucket, USA with the turkey (same framing as the last shot)
      { t0: 0, t1: S(1) - 0.05, set: 'street', A: two, B: { d: 12.8, az: -3 }, snow: 0.5, punch: [{ t: Wd(0, /fried/) - 0.03, z: 1.08, d: 0.45 }] },
      // 1 USA close, shoves the turkey: low angle
      { t0: S(1) - 0.05, t1: S(2) - 0.05, set: 'street', A: { pivot: [US[0], 1.1, US[1]], az: 14, el: -4, d: 7.4, sy: 1230 }, B: { d: 6.8 }, snap: true, snow: 0.5, punch: [{ t: Wd(1, /MY/) - 0.03, z: 1.12, kick: 0.05 }] },
      // 2 Japan close: "your chicken shop started it, 1974"
      { t0: S(2) - 0.05, t1: tKen - 0.08, set: 'street', A: { pivot: [JP[0], 1.1, JP[1]], az: -12, el: 2, d: 7.2, sy: 1230 }, B: { d: 6.7 }, snap: true, snow: 0.5, punch: [{ t: t74 - 0.03, z: 1.08, d: 0.35 }] },
      // 3 the 1974 ad on an old TV
      { t0: tKen - 0.08, t1: S(3) - 0.05, set: 'street', tv: 74, A: { pivot: [0, 2.2, 1.8], az: 0, el: 0, d: 6.6, sy: 860 }, B: { d: 6.1 }, snap: true },
      // 4 the interview claim on TV
      { t0: S(3) - 0.05, t1: S(4) - 0.05, set: 'street', tv: 1, A: { pivot: [0, 2.2, 1.8], az: 4, el: 0, d: 6.8, sy: 860 }, B: { d: 6.2, az: 0 }, snap: true },
      // 5 USA blank stare (beat)
      { t0: S(4) - 0.05, t1: S(5) - 0.05, set: 'street', A: { pivot: [US[0], 1.0, US[1]], az: 0, el: 2, d: 6.2, sy: 1220 }, B: { d: 5.9 }, snap: true, snow: 0.5 },
      // 6 Japan OTS from behind USA: "...he admitted it was a lie, bro."
      { t0: S(5) - 0.05, t1: S(6) - 0.05, set: 'street', nob: true, A: { pivot: [JP[0], 1.1, JP[1]], az: 30, el: 4, d: 9.4, sx: 470, sy: 1230 }, B: { d: 8.8, az: 26 }, snap: true, snow: 0.5, punch: [{ t: tLie - 0.03, z: 1.12 }] },
      // 7 USA explodes: crash zoom, Dutch tilt
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'street', A: { pivot: [US[0], 1.1, US[1]], az: 8, el: -6, d: 6.6, sy: 1210, roll: 5 }, B: { d: 6.0, roll: 3 }, snap: true, snow: 0.5, punch: [{ t: BOOM - 0.03, z: 1.16, kick: 0.06 }] },
      // 8 the endless queue: camera tracks along it toward the shop
      { t0: S(7) - 0.05, t1: S(8) - 0.05, set: 'street', queue: true, A: { pivot: [-6.0, 1.0, -2.8], az: -38, el: 8, d: 9.0, sy: 1150 }, B: { pivot: [1.8, 1.4, -3.0], az: -20, d: 10.0 }, snap: true, snow: 0.6, ease: k => k, punch: [{ t: tHrs - 0.03, z: 1.06, d: 0.4 }] },
      // 9 USA marches to the door (wide, shop in frame)
      { t0: S(8) - 0.05, t1: SLAM - 0.1, set: 'street', nob: true, A: { pivot: [2.2, 1.6, -1.6], az: -16, el: 6, d: 12.4, sy: 1160 }, B: { d: 11.6 }, snap: true, snow: 0.6 },
      // 10 door slam, SOLD OUT, Japan smug in the foreground
      { t0: SLAM - 0.1, t1: S(10) - 0.05, set: 'street', door: true, nob: true, A: { pivot: [1.0, 1.5, -1.2], az: -12, el: 5, d: 11.6, sy: 1180 }, B: { d: 11.0 }, snap: true, snow: 0.6, punch: [{ t: SLAM + 0.05, z: 1.1, kick: 0.06 }] },
      // 11 back to the frame-0 framing: USA holds the turkey up to the queue -> loop
      { t0: S(10) - 0.05, t1: T + 1, set: 'street', last: true, A: two, B: { d: 13.2, az: -5 }, snap: true, snow: 0.5 },
    ];
  },
  shake(t) { const k = t - SLAM; return (k > 0 && k < 0.3 ? 0.12 * (1 - k / 0.3) : 0) + (t > BOOM && t < BOOM + 0.25 ? 0.06 : 0); },
  pose(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    const onTV = !!sh.tv; st.tv74.visible = sh.tv === 74; st.tvT.visible = sh.tv === 1;
    for (const tv of [st.tv74, st.tvT]) { tv.position.set(0, 2.2 + 0.02 * Math.sin(t * 3), 1.8); tv.rotation.set(0, 0, 0.015 * Math.sin(t * 2)); }
    st.jp.root.visible = !onTV; st.us.root.visible = !onTV;
    // USA walks to the shop on line 8, comes back for the last line
    const walk = i === 8 || (i === 9) ? smooth(S(8), S(8) + 1.4, t) : 0;
    const usX = K.lerp(US[0], DOOR[0] - 0.9, walk), usZ = K.lerp(US[1], DOOR[1] + 1.4, walk);
    const mUS = ['happy', 'angry', 'smug', 'smug', 'neutral', 'shock', 'angry', 'sad', 'smug', 'shock', 'sad'][Math.max(0, i)];
    const mJP = ['angry', 'smug', 'smug', 'happy', 'nervous', 'smug', 'happy', 'happy', 'smug', 'smug', 'happy'][Math.max(0, i)];
    K.poseBall(st.us, { x: usX, z: usZ, mood: mUS, talk: c.talk('us', t), t, look: walk > 0.5 ? { x: 0.6, y: 0.1 } : { x: -0.8, y: 0 }, hop: 0.12 * Math.abs(Math.sin(t * 9)) * (walk > 0 && walk < 1 ? 1 : 0) + 0.4 * bump(t, BOOM - 0.05, 0.3), sq: i === 4 ? -0.05 : 0, blink: c.blink(t, [2.2, 12.6, 20.4]) });
    K.poseBall(st.jp, { x: JP[0], z: JP[1], mood: mJP, talk: c.talk('jp', t), t, look: { x: 0.8, y: 0 }, hop: 0.2 * bump(t, c.W(0, /fried/) - 0.05, 0.3), lean: i === 5 ? -0.1 : 0, blink: c.blink(t, [5.1, 15.2]) });
    // the bucket (Japan) and the turkey (USA)
    st.bk.visible = !onTV; st.bk.position.set(JP[0] + 0.75, 0.0 + 0.35 * bump(t, c.W(0, /fried/) - 0.08, 0.5) + 0.03 * Math.sin(t * 4), JP[1] + 2.15); st.bk.rotation.y = 0.4; if (sh.nob) st.bk.visible = false;
    const lift = sh.last ? easeOut(clamp((t - S(10)) / 0.35)) : 0;
    st.tk.visible = !onTV; st.tk.position.set(st.us.root.position.x + 1.15 - 1.15 * lift, 0.95 + 1.15 * lift + 0.25 * bump(t, c.W(1, /turkey/) - 0.08, 0.4) + 0.03 * Math.sin(t * 3.5), st.us.root.position.z - 0.2 + 0.2 * lift); st.tk.rotation.y = -0.5;
    // queue: small balls shuffling, everyone in Santa hats
    st.q.forEach((b, k) => { const [x, z] = Q[k]; b.root.visible = !onTV; K.poseBall(b, { x, z, mood: k % 3 ? 'happy' : 'neutral', t, hop: 0.06 * Math.abs(Math.sin(t * 4 + k)), look: { x: 0.8, y: 0 }, lean: 0.04 * Math.sin(t * 2 + k) }); });
    // door slams on "pre-order", SOLD OUT sign drops in
    const ds = settle(t, SLAM, 22, 7); st.door.rotation.y = -0.3 + (t > SLAM - 0.4 && t < SLAM ? -0.9 * smooth(SLAM - 0.4, SLAM - 0.15, t) : 0) + 0.06 * ds;
    const so = t > SLAM ? easeOut(clamp((t - SLAM) / 0.25)) : 0; st.sold.visible = so > 0.01; st.sold.position.y = 2.0 + 1.5 * (1 - so);
  },
  bubble(i, sh) {
    if (sh.tv) return { yb: 1500, cx: 540 };
    if (sh.queue) return { yb: 760, cx: 540 };
    if (sh.door) return { yb: 760, cx: 540 };
    if (sh.last) return { yb: 600, cx: 400 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, i = c.lineAt(t);
    if (t < 1.5) K.hookText(['JAPAN EATS', '*CHICKEN* FOR CHRISTMAS'], { y: 400, size: 100, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    if (t > c.W(2, /1974/) && t < S(3) - 0.05) K.stamp('1974', t, c.W(2, /1974/), { y: 380, size: 140, rot: -6, sub: 'THE CHRISTMAS CHICKEN AD' });
    if (sh.tv === 1 && t > S(3) + 0.2) K.stamp('ON TV', t, S(3) + 0.2, { y: 430, size: 130, rot: -5, sub: 'THE CHICKEN BOSS HIMSELF' });
    if (t > c.W(5, /lie/) && t < S(6) - 0.05) K.stamp('"IT WAS A LIE"', t, c.W(5, /lie/), { y: 380, size: 110, rot: -6, sub: 'HIS OWN WORDS · 2018 INTERVIEW' });
    if (sh.queue && t > c.W(7, /HOURS/)) K.stamp('WAIT: HOURS', t, c.W(7, /HOURS/), { y: 380, size: 110, rot: -5 });
    if (i === 6) K.symbolsFor(st.us, 'angry', t);
    if (i === 4) K.symbolsFor(st.us, 'nervous', t);
    if (t > SLAM && t < SLAM + 0.3 && sh.door) { const [x, y] = K.scr(V(DOOR[0], 2.4, DOOR[1])); K.burst(K.clamp(x, 240, 840), K.clamp(y, 700, 1300), (t - SLAM) / 0.3, 'SLAM!', { s: 0.7 }); }
  },
  flash(t) { return (t > SLAM && t < SLAM + 0.06) ? 0.3 : 0; },
};

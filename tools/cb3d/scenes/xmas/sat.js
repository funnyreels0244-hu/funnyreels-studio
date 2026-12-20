// Saturday Dec 26 — A: Sweden's straw goat (snowy town square), B: Krampus on trial in Vienna (court -> parade street),
// C: What if England never had A Christmas Carol? (finale: garage paywall -> street party).
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, THREE } = K;
const L = {
  a1: 'Not THIS year!', a2: '...no.',
  b1: 'Your Honor, Krampus is an evil man.', b2: 'Bye, losers.',
  c1: 'Without this book, Christmas would have a paywall.', c2: 'God bless us, every one!',
};
function flashes(t, n = 6, seed = 3) { const r = K.rng(seed); for (let i = 0; i < n; i++) { const x = 140 + r() * 800, y = 650 + r() * 700, ph = r(); const k = ((t * 2.2 + ph) % 1); if (k < 0.18) { const a = 1 - k / 0.18; K.ctx.save(); K.ctx.globalAlpha = a; K.ctx.fillStyle = '#fff'; K.ctx.beginPath(); for (let j = 0; j < 8; j++) { const rr = j % 2 ? 14 : 60; const an = j * Math.PI / 4; K.ctx.lineTo(x + Math.cos(an) * rr, y + Math.sin(an) * rr); } K.ctx.closePath(); K.ctx.fill(); K.ctx.restore(); } } }

export default {
  sat_a_open: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const goat = c.add(P.strawGoat(1.0), 0.9, 0, -3.2, Math.PI + 0.5);
      const se = c.ball('se');
      return { goat, se };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0.0, 2.0, -1.0], az: 10, el: -2, d: 18.0, sy: 1060 }, { az: 2, d: 16.6 }, t, 2.5) }),
    pose(t, st, c) {
      const TS = K.voStart(L.a1, 1.3) - 0.15;
      K.poseBall(st.se, { x: 1.45, z: 1.3, mood: t < TS ? 'happy' : 'nervous', talk: c.talk(t, 1.3, L.a1), t, look: t < TS ? { x: -0.6, y: 0.5 } : { x: 0.4, y: 0 }, hop: 0.25 * bump(t, 0.3, 0.3) });
      st.goat.rotation.z = 0.01 * Math.sin(t * 3);
    },
    overlay(t, st, c) {
      K.hookText(['SWEDEN BUILDS A GIANT GOAT.', '*SOMETHING ALWAYS DESTROYS IT.*'], { y: 390, size: 84 });
      const TS = K.voStart(L.a1, 1.3);
      K.bubble(L.a1, st.se, t, 1.3, { yb: 1060, cx: 760 });
      if (t > TS - 0.15) K.symbolsFor(st.se, 'nervous', t);
    },
    snow: 0.7,
  },
  sat_a_end: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const goat = c.add(P.strawGoat(1.05), 0.9, 0, -2.4, -0.4);
      const f1 = c.add(P.fence(6.5, 9), 0.9, 0, -0.2), cam1 = c.add(P.securityCam(), -2.6, 0, -1.5, 0.5), cam2 = c.add(P.securityCam(), 3.9, 0, -2.0, -0.6);
      const sign = c.add(P.signBoard(['NO FIRE', 'NO BIRDS', 'NO STORMS'], 1.6, 1.3, { post: 1.0, bg: '#fff6e0', fg: '#1a1420' }), -2.8, 0, 0.3, 0.3);
      const se = c.ball('se', { R: 0.9 });
      const jd = c.ball('jackdaw', { R: 0.3 }); K.birdBits(jd, 0x2a2a30);
      return { goat, se, jd };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0.6, 2.6, -1.4], az: -6, el: 0, d: 15.5, sy: 1020 }, { d: 13.0, pivot: [1.6, 4.2, -2.4], sy: 900 }, clamp((t - 0.5) / 1.2) * 2.0, 2.0) }),
    pose(t, st, c) {
      const head = st.goat.localToWorld(st.goat.userData.headTop.clone());
      const k = easeOut(clamp((t - 0.35) / 0.5));
      K.poseBall(st.jd, { x: head.x + 3 * (1 - k), y: head.y - 0.1 + 2 * (1 - k), z: head.z + 0.3, mood: 'neutral', t, yaw: -0.4 });
      for (const w of st.jd.wings || []) w.rotation.z = (w.position.x > 0 ? -1 : 1) * (k < 1 ? 0.9 * Math.sin(t * 40) : 0.1);
      K.poseBall(st.se, { x: -1.3, z: 1.3, mood: t < 0.85 ? 'smug' : 'shock', talk: t > 1.1 ? c.talk(t, 1.1, L.a2) : 0, t, look: { x: 0.7, y: 0.7 } });
    },
    overlay(t, st, c) {
      K.hookText(['"NOTHING CAN', '*STOP IT NOW.*"'], { y: 390, size: 100 });
      if (t > 1.1) K.bubble(L.a2, st.se, t, 1.1, { yb: 1150, cx: 300, size: 50 });
      if (t > 0.85) { const hi = K.headInfo(st.jd); K.chip('tweet', hi.x + 110, hi.y - 80, { bg: '#fff', size: 34, a: smooth(0.85, 0.95, t) }); }
    },
    snow: 0.7,
  },

  sat_b_open: {
    set: ['court', { xmas: true }],
    build(c) {
      const de = c.ball('de', { R: 1.1 }); K.judgeWig(de);
      const at = c.ball('at'), kr = c.ball('krampus', { R: 1.05 }); K.horns(kr); K.tongue(kr);
      const lf = c.add(P.scroll(['"KRAMPUS IS', 'AN EVIL MAN"', 'VIENNA · 1953'], 1.25, 1.35, { bg: '#fbf6ea', fg: '#2a1a0a' }), 0, 0, 0);
      return { de, at, kr, lf };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.0, 0.6], az: 5, el: 1, d: 15.5, sy: 1250 }, { az: -3, d: 14.0 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.de, { x: 0, y: 3.5, z: -4.35, mood: 'neutral', t, look: { x: 0.2, y: -0.4 } });
      K.poseBall(st.at, { x: -1.4, z: 0.7, mood: 'angry', talk: c.talk(t, 0.15, L.b1, 4), t, look: { x: 0.8, y: 0 }, lean: 0.12 });
      K.poseBall(st.kr, { x: 1.45, z: 0.6, mood: 'happy', t, look: { x: 0.1, y: 0.1 }, hop: 0.22 * Math.abs(Math.sin(t * 5)), lean: -0.12 * Math.sin(t * 4) });
      st.lf.position.set(-2.35, 2.25 + 0.05 * Math.sin(t * 3), 1.4); st.lf.rotation.set(0, 0.35, -0.05);
    },
    overlay(t, st, c) {
      K.hookText(['REAL *1953* LEAFLET', ''], { y: 390, size: 108 });
      K.bubble(L.b1, st.at, t, 0.15, { yb: 1010, cx: 470, wps: 4 });
      K.symbolsFor(st.at, 'angry', t);
    },
  },
  sat_b_end: {
    set: ['street', { variant: 'vienna' }],
    build(c) {
      const kr = c.ball('krampus', { R: 1.05 }); K.horns(kr); K.tongue(kr);
      const fans = ['at', 'de', 'it', 'us', 'jp', 'fr', 'pl'].map(cd => c.ball(cd, { R: 0.6 }));
      return { kr, fans };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.4], az: 6, el: 3, d: 14.5, sy: 1220 }, { d: 13.2, az: -2 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.kr, { x: 0, z: 1.0, mood: 'smug', talk: c.talk(t, 0.7, L.b2), t, yaw: 0, look: { x: 0, y: 0 }, lean: 0.06 * Math.sin(t * 3) });
      st.fans.forEach((b, i) => { const a = -1 + i / 6 * 2; K.poseBall(b, { x: a * 3.2, z: -1.4 - Math.abs(a) * 0.6 - (i % 2) * 0.8, hop: 0.4 * Math.abs(Math.sin(t * 8 + i)), mood: 'laugh', t, look: { x: -a * 0.6, y: 0 } }); });
    },
    overlay(t, st, c) {
      flashes(t, 8, 5);
      K.hookText(['BANNED FROM KINDERGARTENS.', '*NOW HE HAS FANS.*'], { y: 390, size: 88 });
      K.bubble(L.b2, st.kr, t, 0.7, { yb: 1000, cx: 600 });
    },
    snow: 0.5,
  },

  sat_c_open: {
    set: ['garage', {}],
    build(c) {
      const tree = c.add(P.xmasTree(3.6), 1.6, 0, -2.8);
      const pw = c.add(P.signBoard(['PAYWALL', '£9.99 / MONTH'], 2.4, 1.3, { post: 0.9, posts2: true, bg: '#1a1420', fg: '#ffd23f', border: '#ffd23f', back: 0x1a1420 }), 1.5, 0, -0.8, -0.2);
      const uk = c.ball('uk'); K.topHat(uk);
      const bk = c.add(P.oldBook(), 0, 0, 0);
      const jar = c.add(P.coinJar(), 3.0, 0, -0.4, 0, 1.1);
      return { uk, bk, tree };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0.1, 1.4, 0.2], az: -8, el: 4, d: 15.5, sy: 1180 }, { az: 2, d: 14.2 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.uk, { x: -1.05, z: 0.9, mood: 'sad', talk: c.talk(t, 0.15, L.c1, 4.4), t, look: { x: 0.6, y: 0.1 } });
      st.bk.position.set(-2.4, 2.35 + 0.05 * Math.sin(t * 3), 1.3); st.bk.rotation.set(0, 0.35, -0.06);
    },
    overlay(t, st, c) {
      K.hookText(['WHAT IF...', '*FINALE*'], { y: 390, size: 112 });
      K.chip('EP 6', 900, 560, { bg: '#D6262E', fg: '#fff', size: 44, rot: 0.06 });
      K.bubble(L.c1, st.uk, t, 0.15, { yb: 950, cx: 460, wps: 4.4 });
    },
  },
  sat_c_end: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const tree = c.add(P.xmasTree(3.8), -2.6, 0, -3.2), goat = c.add(P.strawGoat(0.45), 2.2, 0, -3.6, -0.4), rock = c.add(P.rockWithTinsel(), 3.4, 0, -1.8, 0, 0.6), bk = c.add(P.bucket(), -2.8, 0, -0.6, 0, 0.8);
      const uk = c.ball('uk'); K.topHat(uk);
      const cup = c.add(P.teacup(), 0, 0, 0, 0, 1.3);
      const guests = ['us', 'jp', 'se', 'sco', 'de', 'tr'].map(cd => { const b = c.ball(cd, { R: 0.7 }); K.santaHat(b); return b; });
      return { uk, cup, guests };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.2, 0.2], az: -4, el: 4, d: 15, sy: 1180 }, { d: 13.8 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.uk, { x: 0, z: 1.1, mood: 'happy', talk: c.talk(t, 0.15, L.c2, 3.8), t, hop: 0.15 * bump(t, 0.1, 0.3) });
      st.cup.position.set(1.15, 2.1 + 0.25 * easeOut(clamp(t / 0.4)), 1.4);
      st.guests.forEach((b, i) => { const a = -1 + i / 5 * 2; K.poseBall(b, { x: a * 2.6, z: -0.9 - (i % 2) * 0.9, hop: 0.3 * Math.abs(Math.sin(t * 7 + i)), mood: 'laugh', t, look: { x: -a * 0.5, y: 0 } }); });
    },
    overlay(t, st, c) {
      K.bubble(L.c2, st.uk, t, 0.15, { yb: 960, cx: 540, wps: 3.8 });
      if (t > 1.2) K.stamp('WHAT IF... SEASON 2', t, 1.2, { y: 420, size: 110, rot: -4 }); else K.hookText(['THE BIG FINALE', '*PARTY*'], { y: 390, size: 104 });
    },
    flash: t => t > 1.2 && t < 1.27 ? 0.5 : 0,
    snow: 0.6,
  },
};

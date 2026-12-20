// Friday Dec 25 — A: Scotland's Christmas stone heist 1950 (London street at night -> abbey altar),
// B: Mexico vs USA, who owns the Christmas flower (court, Spain judges), C: What if Austria never had Silent Night? (snowy street).
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, THREE } = K;
const L = {
  a1: "Merry Christmas, England. Where's your rock?", a2: 'Got it back!', a3: 'Same time next Christmas?',
  b1: 'The Christmas flower is named after a guy Mexico kicked out.', b2: 'Cuet... cuetla... cuetlax...',
  c1: 'Without Austria, Christmas Eve would be LOUD.', c2: 'Lovely. Very Dickens.',
};
function sepiaFreeze(k) { if (k <= 0) return; const c = K.ctx; const tmp = document.createElement('canvas'); tmp.width = K.W; tmp.height = K.H; tmp.getContext('2d').drawImage(K.out, 0, 0); c.save(); c.globalAlpha = k; c.filter = 'sepia(0.85) contrast(1.15) brightness(0.95)'; c.drawImage(tmp, 0, 0); c.restore(); }

export default {
  fri_a_open: {
    set: ['street', { variant: 'night' }],
    build(c) {
      const car = c.add(P.tinyCar(0x2f5a8a), 2.3, 0, -1.6, -0.6, 0.9);
      const st0 = c.add(P.stoneOfScone(), 0.55, 0, 1.0, -0.2, 1.0);
      const sco = c.ball('sco');
      return { car, st0, sco };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.0, 0.6], az: -10, el: 4, d: 14.5, sy: 1230 }, { az: 0, d: 13.0 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.sco, { x: -1.25, z: 0.9, mood: 'smug', talk: c.talk(t, 0.15, L.a1, 4.2), t, look: { x: 0.5, y: 0 }, lean: -0.05 + 0.05 * Math.sin(t * 3) });
      st.st0.position.y = 0.12 * Math.abs(Math.sin(t * 2.2)) * 0;
    },
    overlay(t, st, c) {
      K.hookText(['CHRISTMAS DAY', '*1950*'], { y: 390, size: 116 });
      K.bubble(L.a1, st.sco, t, 0.15, { yb: 950, cx: 470, wps: 4.2 });
    },
    snow: 0.45,
  },
  fri_a_end: {
    set: ['church', {}],
    build(c) {
      const st0 = c.add(P.stoneOfScone(), 0, 1.66, -3.2, 0, 1.0);
      const flag = c.add(K.board(2.2, 1.2, (x, w, h) => { x.drawImage(K.flagCanvas('sco'), 0, 0, w, h); }, { outline: 0 }), 0, 0, 0);
      const en = c.ball('en');
      return { st0, flag, en };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.8, -1.0], az: 8, el: 6, d: 14.5, sy: 1150 }, { d: 13.0, az: 2 }, Math.min(t, 1.15), 2.0) }),
    pose(t, st, c) {
      const tt = Math.min(t, 1.15);
      const lift = easeOut(clamp((tt - 0.35) / 0.35));
      st.flag.position.set(-1.6 * lift, 2.45 + 0.6 * lift, -2.9); st.flag.rotation.set(-1.2 + 1.0 * lift, 0, 0.8 * lift);
      st.st0.position.set(-0.6 * lift, 1.66 + 0.6 * lift, -3.2 + 1.2 * lift);
      K.poseBall(st.en, { x: 0.9, z: -0.6, hop: 0.5 * bump(tt, 0.7, 0.4), mood: tt > 0.6 ? 'happy' : 'neutral', talk: c.talk(tt, 0.6, L.a2), t: tt, look: { x: -0.6, y: 0.3 } });
    },
    overlay(t, st, c) {
      const fz = smooth(1.15, 1.25, t);
      if (t < 1.2) K.bubble(L.a2, st.en, Math.min(t, 1.15), 0.6, { yb: 900, cx: 640 });
      sepiaFreeze(fz);
      K.hookText(['ARBROATH, 1951', ''], { y: 390, size: 96 });
      if (t > 1.2) { K.stamp('1996: HAD TO GIVE IT BACK', t, 1.2, { y: 760, size: 84, rot: -4, col: '#FFD23F' }); K.bubble(L.a3, null, t, 1.4, { wps: 6.5, name: 'SCOTLAND (OFF SCREEN)', chipC: '#0065BD', yb: 1150, cx: 540, tail: false, size: 50 }); }
    },
  },

  fri_b_open: {
    set: ['court', { xmas: true }],
    build(c) {
      const es = c.ball('es', { R: 1.1 }); K.judgeWig(es);
      const mx = c.ball('mx'), us = c.ball('us');
      const fl = c.add(P.poinsettia(1.15), 0, 0, 2.0);
      return { es, mx, us, fl };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.0, 0.6], az: -6, el: 1, d: 15.5, sy: 1250 }, { az: 3, d: 14.0 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.es, { x: 0, y: 3.5, z: -4.35, mood: 'neutral', t, look: { x: 0, y: -0.4 } });
      K.poseBall(st.mx, { x: -1.4, z: 0.6, mood: 'smug', talk: c.talk(t, 0.12, L.b1, 4.8), t, look: { x: 0.7, y: 0 } });
      K.poseBall(st.us, { x: 1.45, z: 0.5, mood: t < 1.5 ? 'neutral' : 'shock', t, look: { x: -0.7, y: 0 }, hop: 0.2 * bump(t, 1.5, 0.25) });
      st.fl.rotation.y = 0.2 * Math.sin(t * 2);
    },
    overlay(t, st, c) {
      K.hookText(['MEXICO *vs* USA:', 'WHO OWNS THE *FLOWER?*'], { y: 390, size: 96 });
      K.bubble(L.b1, st.mx, t, 0.12, { yb: 950, cx: 470, wps: 4.8 });
    },
  },
  fri_b_end: {
    set: ['street', { variant: 'day', lights: true }],
    build(c) {
      const us = c.ball('us'), mx = c.ball('mx');
      const fl = c.add(P.poinsettia(0.9), 0, 0, 0);
      const note = c.add(K.board(1.0, 0.85, (x, w, h) => { x.fillStyle = '#ffe66a'; x.fillRect(0, 0, w, h); x.fillStyle = '#1a1420'; x.font = `${w * 0.14}px Anton`; x.textAlign = 'center'; x.fillText('just say', w / 2, h * 0.42); x.fillText('"flower"', w / 2, h * 0.72); }, { outline: 0.015 }), 0, 0, 0);
      return { us, mx, fl, note };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.6], az: 5, el: 4, d: 14.5, sy: 1220 }, { d: 13.4 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.us, { x: -1.2, z: 0.7, mood: t < 1.1 ? 'nervous' : 'happy', talk: c.talk(t, 0.1, L.b2, 3.2), t, look: { x: 0.2, y: 0 } });
      K.poseBall(st.mx, { x: 1.15, z: 0.6, mood: 'happy', t, look: { x: -0.7, y: 0 } });
      st.fl.position.set(-2.3, 1.0, 1.0);
      const k = easeOut(clamp((t - 0.9) / 0.4)); st.note.position.set(1.0 - 1.2 * k, 2.0 + 0.2 * Math.sin(t * 3), 1.3); st.note.rotation.z = 0.1 - 0.15 * k; st.note.scale.setScalar(0.3 + 0.7 * k);
    },
    overlay(t, st, c) {
      K.bubble(L.b2, st.us, t, 0.1, { yb: 950, cx: 400, wps: 3.2 });
      K.hookText(['NOW SAY IT IN', '*NAHUATL.*'], { y: 390, size: 104 });
    },
  },

  fri_c_open: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const at = c.ball('at');
      const dr = c.add(P.drum(), -2.2, 0, -0.6, 0.3, 1.0);
      const de = c.ball('de', { R: 0.75 }), sco = c.ball('sco', { R: 0.75 }), is = c.ball('is', { R: 0.75 });
      return { at, dr, de, sco, is };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.4], az: 4, el: 4, d: 15, sy: 1220 }, { az: -3, d: 13.6 }, t, 2.5), shake: 0.08 + 0.05 * Math.abs(Math.sin(t * 9)) }),
    pose(t, st, c) {
      K.poseBall(st.at, { x: 0, z: 1.0, mood: 'nervous', talk: c.talk(t, 0.15, L.c1, 4.2), t, look: { x: 0, y: 0 } });
      const jump = (i) => 0.35 * Math.abs(Math.sin(t * 9 + i));
      K.poseBall(st.de, { x: -1.5, z: -1.2, hop: jump(0), mood: 'laugh', t });
      K.poseBall(st.sco, { x: 1.5, z: -1.0, hop: jump(1), mood: 'laugh', t });
      K.poseBall(st.is, { x: 0.6, z: -2.2, hop: jump(2), mood: 'angry', talk: 0.8, t });
    },
    overlay(t, st, c) {
      K.hookText(['WHAT IF...', '*NO SILENT NIGHT?*'], { y: 390, size: 108 });
      K.chip('EP 5', 900, 560, { bg: '#D6262E', fg: '#fff', size: 44, rot: 0.06 });
      K.burst(210, 760, ((t + 0.0) % 0.8) / 0.8, 'BOOM!', { s: 0.6, fs: 60 });
      K.burst(870, 800, ((t + 0.4) % 0.8) / 0.8, 'YODEL!', { s: 0.6, fs: 56, col: '#7ad3ff' });
      K.bubble(L.c1, st.at, t, 0.15, { yb: 1000, cx: 540, wps: 4.2 });
    },
    snow: 0.6,
  },
  fri_c_end: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const ms = c.ball('mouse', { R: 0.45 }); K.mouseEars(ms);
      const gt = c.add(P.guitar(0.45), 0, 0, 0);
      const uk = c.ball('uk'), at = c.ball('at');
      return { ms, gt, uk, at };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 0.9, 0.8], az: 0, el: 6, d: 13.5, sy: 1220 }, { d: 12.5 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.ms, { x: 0, z: 1.6, mood: 'sleepy', t });
      st.gt.position.set(0.35, 0.25, 2.0); st.gt.rotation.set(0, 0, -0.6);
      K.poseBall(st.uk, { x: -1.6, z: 0.2, mood: 'happy', talk: c.talk(t, 0.3, L.c2, 3), t, look: { x: 0.6, y: -0.3 } });
      K.poseBall(st.at, { x: 1.6, z: 0.2, mood: 'happy', t, look: { x: -0.6, y: -0.3 } });
    },
    overlay(t, st, c) {
      const hi = K.headInfo(st.ms); K.drawNote(hi.x + 60, hi.y - 120 - (t * 40) % 60, 0.9, 0.2, '#1A1420');
      K.bubble(L.c2, st.uk, t, 0.3, { yb: 980, cx: 360, wps: 3, size: 54 });
      K.hookText(['NEXT (FINALE): WHAT IF ENGLAND', 'NEVER HAD *A CHRISTMAS CAROL?*'], { y: 390, size: 72, box: true });
    },
    snow: 0.5,
  },
};

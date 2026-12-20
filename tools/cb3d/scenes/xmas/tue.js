// Tuesday Dec 22 — A: the year England cancelled Christmas (street), B: did a soda company make Santa red? (court, UK judges),
// C: What if Germany never had the Christmas tree? (garage + Timeline Machine).
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, THREE } = K;
const L = {
  a1: 'Christmas is now ILLEGAL.', a2: "...but I'm still not happy about it.",
  b1: 'A soda company did NOT make Santa red.', b2: 'GREEN?!',
  c1: 'No Germany, no Christmas tree.', c2: 'At least nobody can take my saint.',
};
export default {
  tue_a_open: {
    set: ['street', { variant: 'day' }],
    build(c) {
      const en = c.ball('en'); K.pilgrimHat(en);
      const sign = c.add(P.signBoard(['BY ORDER:', 'NO CHRISTMAS'], 2.6, 1.3, { post: 2.3, posts2: true, bg: '#fff6e0', fg: '#1a1420' }), 0.5, 0, -2.4, -0.1);
      const cit = ['en', 'en', 'en'].map(cd => { const b = c.ball(cd, { R: 0.6 }); K.santaHat(b); return b; });
      const pie = c.add(P.minceP(), 0, 0, 0, 0, 1.4);
      return { en, cit, pie };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.5], az: -8, el: 4, d: 15, sy: 1220 }, { az: 2, d: 13.5 }, t, 2.5), shake: t > 0.9 && t < 1.2 ? 0.1 : 0 }),
    pose(t, st, c) {
      K.poseBall(st.en, { x: -1.0, z: 0.9, mood: 'angry', talk: c.talk(t, 0.15, L.a1), t, look: { x: 0.3, y: 0 } });
      st.cit.forEach((b, i) => K.poseBall(b, { x: 0.9 + i * 0.75, z: 0.5 - i * 0.9, mood: t < 0.9 ? 'happy' : 'shock', hop: 0.3 * bump(t, 0.9 + i * 0.05, 0.25), t, look: { x: -0.7, y: 0 } }));
      const k = easeOut(clamp((t - 1.0) / 0.4)); st.pie.position.set(0.9 - 2.3 * k, 1.6 + 1.0 * Math.sin(Math.PI * k), 1.2); st.pie.rotation.z = k * 6;
    },
    overlay(t, st, c) {
      K.hookText(['ENGLAND, 1647.', '*REAL LAW.*'], { y: 390, size: 112 });
      K.bubble(L.a1, st.en, t, 0.15, { yb: 960, cx: 380 });
      K.symbolsFor(st.en, 'angry', t);
    },
  },
  tue_a_end: {
    set: ['street', { variant: 'day', lights: true }],
    build(c) {
      const ma = c.ball('us'); K.pilgrimHat(ma);
      const uk = c.ball('uk'); const cup = c.add(P.teacup(), 0, 0, 0, 0, 1.3), pie = c.add(P.minceP(), 0, 0, 0, 0, 1.3);
      const tree = c.add(P.xmasTree(3.0), 0.2, 0, -2.6);
      return { ma, uk, cup, pie };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.5], az: 5, el: 4, d: 14.5, sy: 1220 }, { d: 13.4 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.ma, { x: -1.3, z: 0.8, mood: 'sad', talk: c.talk(t, 0.2, L.a2, 4.2), t, look: { x: -0.2, y: 0 } });
      K.poseBall(st.uk, { x: 1.15, z: 0.6, mood: 'smug', t, look: { x: -0.6, y: 0 }, talk: 0.3 * Math.abs(Math.sin(t * 9)) * (t > 1.2 ? 1 : 0) });
      st.cup.position.set(1.95, 1.75 + 0.05 * Math.sin(t * 2), 1.0); st.pie.position.set(0.55, 1.3 + 0.08 * Math.abs(Math.sin(t * 6)), 1.3);
    },
    overlay(t, st, c) {
      K.hookText(['1856: CHRISTMAS IS', '*LEGAL AGAIN*'], { y: 390, size: 100 });
      K.bubble(L.a2, st.ma, t, 0.2, { yb: 980, cx: 420, wps: 4.2, name: 'MASSACHUSETTS', chipC: '#3C3B6E' });
    },
  },

  tue_b_open: {
    set: ['court', { xmas: true }],
    build(c) {
      const uk = c.ball('uk', { R: 1.1 }); K.judgeWig(uk);
      const de = c.ball('de'), us = c.ball('us');
      const eb = c.add(P.evidenceBoard([{ coat: '#2E8B3E', label: 'OLD: GREEN' }, { coat: '#D6262E', label: '1800s: RED' }, { coat: '#8a5a2b', label: 'TAN' }]), 0.25, 0, -1.5, 0, 0.8);
      const sb = c.add(P.sodaBottle(), 0, 0, 0, 0, 1.0);
      return { uk, de, us, sb };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.6], az: 6, el: 2, d: 16, sy: 1220 }, { az: -3, d: 14.6 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.uk, { x: 0, y: 3.5, z: -4.35, mood: 'neutral', t, look: { x: 0, y: -0.4 } });
      K.poseBall(st.de, { x: -1.1, z: 0.9, mood: 'smug', talk: c.talk(t, 0.15, L.b1, 4), t, look: { x: 0.6, y: 0 } });
      K.poseBall(st.us, { x: 1.5, z: 0.6, mood: 'nervous', t, look: { x: -0.7, y: 0 } });
      st.sb.position.set(2.5, 1.0 + 0.05 * Math.sin(t * 5), 1.2); st.sb.rotation.z = -0.2;
    },
    overlay(t, st, c) {
      K.hookText(['MYTH BUSTED', '*IN COURT*'], { y: 390, size: 112 });
      K.bubble(L.b1, st.de, t, 0.15, { yb: 960, cx: 470, wps: 4 });
      K.symbolsFor(st.us, 'nervous', t);
    },
  },
  tue_b_end: {
    set: ['court', { xmas: true }],
    build(c) {
      const uk = c.ball('uk', { R: 1.1 }); K.judgeWig(uk);
      const de = c.ball('de', { R: 0.9 }), us = c.ball('us', { R: 0.9 });
      const sg = c.ball('santag', { R: 1.15 }); K.santaHat(sg, { color: 0x2e8b3e });
      return { uk, de, us, sg };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0.3, 1.1, 0.6], az: -5, el: 2, d: 16, sy: 1230 }, { d: 14.8 }, t, 2.0), shake: t > 0.75 && t < 1.05 ? 0.12 : 0 }),
    pose(t, st, c) {
      const scared = t > 0.7;
      K.poseBall(st.uk, { x: 0, y: 3.5, z: -4.35, mood: scared ? 'shock' : 'happy', t, look: { x: 0.6, y: -0.3 } });
      K.poseBall(st.de, { x: -1.6, z: 0.7, mood: scared ? 'shock' : 'happy', hop: 0.45 * bump(t, 0.72, 0.3), talk: c.talk(t, 0.8, L.b2, 2), t, look: { x: 0.8, y: 0 } });
      K.poseBall(st.us, { x: -0.1, z: 1.0, mood: scared ? 'shock' : 'happy', hop: 0.45 * bump(t, 0.78, 0.3), t, look: { x: 0.8, y: 0 } });
      const k = easeOut(clamp((t - 0.2) / 0.5));
      K.poseBall(st.sg, { x: 5.5 - 3.4 * k, z: 0.0, mood: 'happy', hop: 0.3 * Math.abs(Math.sin(t * 6)) * (1 - k * 0.6), t, look: { x: -0.6, y: 0 } });
    },
    overlay(t, st, c) {
      K.hookText(['THEN SANTA', '*WALKED IN*'], { y: 390, size: 112 });
      if (t > 0.8) K.bubble(L.b2, st.de, t, 0.8, { yb: 980, cx: 300, size: 64 });
      if (t > 0.7) { K.symbolsFor(st.de, 'shock', t); K.symbolsFor(st.us, 'shock', t); }
    },
  },

  tue_c_open: {
    set: ['garage', {}],
    build(c) {
      const tm = c.add(P.timeMachine(), -2.7, 0, -3.0, 0.35);
      const tree = c.add(P.xmasTree(3.4), 1.3, 0, -1.2);
      const de = c.ball('de');
      return { tm, tree, de };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.4, 0.2], az: 6, el: 4, d: 15, sy: 1180 }, { az: -2, d: 13.6 }, t, 2.5) }),
    pose(t, st, c) {
      const k = smooth(1.3, 1.7, t); st.tree.scale.setScalar(Math.max(0.001, 1 - k) * (1 + 0.15 * bump(t, 1.2, 0.2))); st.tree.rotation.y = k * 4;
      st.tm.userData.lever.rotation.x = -0.5 + 1.1 * smooth(1.0, 1.2, t);
      K.poseBall(st.de, { x: -1.1, z: 0.9, mood: t < 1.5 ? 'happy' : 'shock', talk: c.talk(t, 0.15, L.c1, 4), hop: 0.3 * bump(t, 1.55, 0.3), t, look: { x: 0.7, y: 0.2 } });
    },
    overlay(t, st, c) {
      K.hookText(['WHAT IF...', '*NO GERMAN TREE?*'], { y: 390, size: 108 });
      K.chip('EP 2', 900, 560, { bg: '#D6262E', fg: '#fff', size: 44, rot: 0.06 });
      K.bubble(L.c1, st.de, t, 0.15, { yb: 960, cx: 420, wps: 4 });
      if (t > 1.45 && t < 2.1) { const [x, y] = K.scr(V(1.3, 1.6, -1.2)); K.burst(x, y, (t - 1.45) / 0.6, 'POOF!', { s: 0.8 }); }
    },
    flash: t => t > 1.2 && t < 1.27 ? 0.35 : 0,
  },
  tue_c_end: {
    set: ['garage', { kind: 'hq' }],
    build(c) {
      const fp = c.add(P.fireplace(), 0.4, 0, -4.2);
      const tr = c.ball('tr');
      const sco = c.ball('sco', { R: 0.75 }); const rock = c.add(P.rockWithTinsel(), 0, 0, 0, 0, 0.55);
      return { fp, tr, sco, rock };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.4, -0.2], az: -4, el: 5, d: 14.5, sy: 1170 }, { d: 13.4 }, t, 2.0) }),
    pose(t, st, c) {
      st.fp.userData.update(t); K.warm.intensity = 14 + 3 * Math.sin(t * 13); K.warm.position.set(0.4, 1.2, -3.2);
      K.poseBall(st.tr, { x: -0.9, z: 0.9, mood: 'smug', talk: c.talk(t, 0.15, L.c2, 4.2), t, look: { x: -0.2, y: 0 } });
      const sx = 3.4 - 1.4 * t; K.poseBall(st.sco, { x: sx, z: -1.6, mood: 'smug', hop: 0.12 * Math.abs(Math.sin(t * 10)), t, look: { x: -0.6, y: 0 } });
      st.rock.position.set(sx + 0.9, 0.9 + 0.12 * Math.abs(Math.sin(t * 10)), -1.6);
    },
    overlay(t, st, c) {
      K.bubble(L.c2, st.tr, t, 0.15, { yb: 980, cx: 380, wps: 4.2 });
      K.hookText(['NEXT: WHAT IF TURKEY', 'NEVER HAD *SAINT NICHOLAS?*'], { y: 390, size: 76, box: true });
    },
  },
};

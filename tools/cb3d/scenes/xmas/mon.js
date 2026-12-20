// Monday Dec 21 — matched to the committed scripts (eps/xmas_tree, xmas_santabones, xmas_whatif_rudolph).
// A: snowy old-town square at night, big tree (Latvia hugging it, Estonia pulling; tiny France with a SÉLESTAT 1521 sign)
// B: courtroom, Judge Finland in a Santa hat, closed gold box (never opened)
// C: garage + Timeline Machine, ends with Germany "Don't. Touch. That lever." + NEXT card.
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle } = K;
const LINE = {
  a0: 'ME! Estonia, get off my tree!', a7: 'Probably Germany. So this tree belongs to...',
  b0: 'Italy. Give back Santa.', b9: 'Finland. Give back Santa.',
  c0: 'Rudolph was invented by a STORE?!', c10: "Don't. Touch. That lever.",
};
export function franceGag(c) {   // tiny France with the Sélestat sign (silent background gag)
  const fr = c.ball('fr', { R: 0.45 });
  const sign = c.add(P.signBoard(['SÉLESTAT', '1521'], 0.95, 0.62, { post: 0.55, bg: '#fffaf0', fg: '#1F55AE' }), 0, 0, 0);
  return { fr, sign };
}
export function poseFrance(st, t, x, z) { K.poseBall(st.fr, { x, z, mood: 'smug', t, look: { x: 0.3, y: 0.1 }, hop: 0.06 * Math.abs(Math.sin(t * 3)) }); st.sign.position.set(x + 0.55, 0.2, z + 0.1); st.sign.rotation.set(0, -0.2, -0.08); }

export default {
  mon_a_open: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const tree = c.add(P.xmasTree(4.6), 0.3, 0, -0.6);
      const lv = c.ball('lv'), ee = c.ball('ee');
      return { tree, lv, ee, ...franceGag(c) };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [-0.8, 1.4, 0.4], az: -8, el: 3, d: 16.0, sy: 1180 }, { az: 3, d: 14.8 }, t, 2.5) }),
    pose(t, st, c) {
      const tug = Math.sin(t * 8);
      st.tree.rotation.z = -0.05 - 0.04 * tug;
      K.poseBall(st.lv, { x: -0.55, z: 0.45, lean: 0.25, yaw: 0.3, mood: 'angry', talk: c.talk(t, 0.05, LINE.a0, 4), look: { x: -0.9, y: 0 }, t, sq: 0.03 * tug });
      K.poseBall(st.ee, { x: -2.0 - 0.12 * tug, z: 0.95, lean: -0.28 - 0.06 * tug, yaw: 0.4, mood: 'angry', look: { x: 0.8, y: 0 }, t });
      poseFrance(st, t, 1.8, -3.6);
    },
    overlay(t, st, c) {
      K.hookText(['WHO HAD THE', '*FIRST TREE?*'], { y: 390, size: 112 });
      K.bubble(LINE.a0, st.lv, t, 0.05, { yb: 960, cx: 520, wps: 4 });
      K.symbolsFor(st.lv, 'angry', t); K.symbolsFor(st.ee, 'angry', t);
    },
    snow: 0.75,
  },
  mon_a_end: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const tree = c.add(P.xmasTree(4.6), 0.3, 0, -0.6);
      const lv = c.ball('lv', { R: 0.9 }), ee = c.ball('ee', { R: 0.9 }), de = c.ball('de');
      return { tree, lv, ee, de, ...franceGag(c) };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0.3, 1.4, 0.4], az: 6, el: 3, d: 15.8, sy: 1180 }, { d: 14.2, az: 1 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.de, { x: 1.25, z: 1.0, mood: 'smug', talk: c.talk(t, 0.05, LINE.a7, 4.6), t, look: { x: -0.4, y: 0.3 }, lean: -0.08 - 0.12 * smooth(1.2, 1.8, t) });
      K.poseBall(st.lv, { x: -1.5, z: 0.6, mood: 'angry', t, look: { x: 0.8, y: 0 } });
      K.poseBall(st.ee, { x: -0.35, z: 1.3, mood: 'angry', t, look: { x: 0.8, y: 0 } });
      poseFrance(st, t, 2.3, -3.8);
    },
    overlay(t, st, c) {
      K.hookText(['THEN *GERMANY*', 'SHOWED UP'], { y: 390, size: 108 });
      K.bubble(LINE.a7, st.de, t, 0.05, { yb: 960, cx: 640, wps: 4.6 });
      K.symbolsFor(st.lv, 'angry', t); K.symbolsFor(st.ee, 'angry', t);
    },
    snow: 0.75,
  },

  mon_b_open: {
    set: ['court', { xmas: true }],
    build(c) {
      const fi = c.ball('fi', { R: 1.1 }); K.santaHat(fi);
      const tr = c.ball('tr'), it = c.ball('it');
      const box = c.add(P.reliquary(), 0, 0, 0, 0, 0.9);
      return { fi, tr, it, box };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.0, 0.7], az: 5, el: -3, d: 15.5, sy: 1260 }, { az: -3, d: 14.2 }, t, 2.5) }),
    pose(t, st, c) {
      const jab = bump(t, 0.05, 0.35) + bump(t, 0.9, 0.35);
      K.poseBall(st.fi, { x: 0, y: 3.5, z: -4.35, mood: 'neutral', look: { x: -0.3, y: -0.3 }, t, blink: c.blink(t, [1.4]) });
      K.poseBall(st.tr, { x: -1.3, z: 0.8, lean: 0.12 + 0.18 * jab, yaw: 0.4, mood: 'angry', talk: c.talk(t, 0.05, LINE.b0), look: { x: 0.8 }, t });
      K.poseBall(st.it, { x: 1.2, z: 0.6, lean: -0.22, yaw: -0.3, mood: 'smug', look: { x: -0.7, y: 0 }, t });
      st.box.position.set(1.85, 0.75 + 0.03 * Math.sin(t * 5), 1.55); st.box.rotation.set(0, -0.4, 0.08);
    },
    overlay(t, st, c) {
      K.hookText(['TURKEY vs ITALY:', '*SANTA COUNTRY COURT*'], { y: 390, size: 100 });
      K.bubble(LINE.b0, st.tr, t, 0.05, { yb: 1030, cx: 330 });
      K.symbolsFor(st.tr, 'angry', t);
    },
  },
  mon_b_end: {
    set: ['court', { xmas: true }],
    build(c) {
      const fi = c.ball('fi', { R: 1.1 }); K.santaHat(fi);
      const tr = c.ball('tr'), it = c.ball('it');
      return { fi, tr, it };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.0, 0.7], az: -4, el: -3, d: 15.0, sy: 1260 }, { d: 13.8, az: 2 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.fi, { x: 0, y: 3.5, z: -4.35, mood: 'happy', t, look: { x: 0, y: -0.5 }, sq: 0.02 * Math.sin(t * 6) });
      K.poseBall(st.tr, { x: -1.3, z: 0.8, mood: 'angry', t, look: { x: 0.3, y: 0.9 }, lean: 0.1 });
      K.poseBall(st.it, { x: 1.2, z: 0.8, mood: 'angry', talk: c.talk(t, 0.3, LINE.b9), t, look: { x: -0.3, y: 0.9 }, lean: -0.1 });
    },
    overlay(t, st, c) {
      K.hookText(['THE JUDGE', '*KEPT SANTA*'], { y: 390, size: 108 });
      K.chip('ROVANIEMI · "OFFICIAL HOMETOWN OF SANTA"', 540, 560, { bg: '#fff', size: 32 });
      K.bubble(LINE.b9, st.it, t, 0.3, { yb: 1030, cx: 700 });
      K.symbolsFor(st.tr, 'angry', t); K.symbolsFor(st.it, 'angry', t);
    },
  },

  mon_c_open: {
    set: ['garage', {}],
    build(c) {
      const tm = c.add(P.timeMachine(), 1.9, 0, -2.6, -0.35);
      const us = c.ball('us'), ca = c.ball('ca', { R: 0.9 });
      const book = c.add(P.storybook('RUDOLPH', 'STORE BOOKLET · 1939', { nose: true }), 0, 0, 0);
      return { tm, us, ca, book };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0.0, 1.0, 0.5], az: -10, el: 4, d: 15.5, sy: 1250 }, { az: 2, d: 14.2 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.us, { x: -1.0, z: 0.8, mood: 'shock', talk: c.talk(t, 0.05, LINE.c0, 3.6), look: { x: -0.8, y: 0.3 }, t, hop: 0.2 * bump(t, 0.0, 0.3) });
      K.poseBall(st.ca, { x: 1.0, z: 0.4, mood: 'smug', look: { x: -0.7, y: 0 }, t });
      st.book.position.set(-2.25, 2.0 + 0.06 * Math.sin(t * 4), 1.3); st.book.rotation.set(0, 0.4, -0.08);
    },
    overlay(t, st, c) {
      K.hookText(['WHAT IF...', '*NO RUDOLPH?*'], { y: 390, size: 108 });
      if (t > 0.5) K.chip('WHAT IF · EP 1', 860, 560, { bg: '#D6262E', fg: '#fff', size: 40, rot: 0.06, a: smooth(0.5, 0.65, t) });
      K.bubble(LINE.c0, st.us, t, 0.05, { yb: 1000, cx: 470, wps: 3.6 });
      K.symbolsFor(st.us, 'shock', t);
    },
  },
  mon_c_end: {
    set: ['garage', {}],
    build(c) {
      const tm = c.add(P.timeMachine(), 0.2, 0, -1.6, 0);
      const us = c.ball('us'), de = c.ball('de');
      return { tm, us, de };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.4, 0.2], az: 4, el: 5, d: 14.5, sy: 1170 }, { d: 13.2 }, t, 2.0), shake: t > 1.85 ? 0.12 : 0 }),
    pose(t, st, c) {
      K.poseBall(st.us, { x: -1.3, z: 0.8, mood: 'nervous', t, look: { x: 0.8, y: 0 }, lean: 0.15 });
      const pop = easeOut(clamp((t + 0.05) / 0.25));
      K.poseBall(st.de, { x: 1.5, z: 0.7, hop: 0.5 * bump(t, -0.05, 0.35), scale: Math.max(0.01, pop), mood: 'shock', talk: c.talk(t, 0.25, LINE.c10, 2.8), t, look: { x: -0.8, y: 0 } });
      st.tm.userData.lever.rotation.x = t > 1.85 ? 0.6 : -0.5 + 0.15 * Math.sin(t * 10) * (t > 1.2 ? 1 : 0);
    },
    overlay(t, st, c) {
      K.bubble(LINE.c10, st.de, t, 0.25, { yb: 1000, cx: 680, wps: 2.8 });
      K.hookText(['NEXT: WHAT IF...', '*NO CHRISTMAS TREE?*'], { y: 390, size: 92, box: true });
      if (t > 1.85) K.burst(820, 760, (t - 1.85) / 0.3, 'CLUNK!', { s: 0.8 });
      K.symbolsFor(st.de, 'shock', t);
    },
    flash: t => t > 1.9 ? 0.35 : 0,
  },
};

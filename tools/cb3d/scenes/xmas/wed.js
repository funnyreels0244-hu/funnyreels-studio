// Wednesday Dec 23 — A: Japan's chicken Christmas (street, tokyo), B: Iceland's 13 Santas on trial (court, Denmark judges),
// C: What if Turkey never had Saint Nicholas? (garage interview + Timeline Machine).
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, THREE } = K;

function spoon() { const g = new THREE.Group(); const h = K.M(new THREE.CylinderGeometry(0.03, 0.03, 0.6, 8), K.toon(0xc8ccd2), { outline: 0.008 }); h.position.y = 0.3; g.add(h); const b = K.M(new THREE.SphereGeometry(0.1, 12, 8), K.toon(0xc8ccd2), { outline: 0.008 }); b.scale.set(1, 1.4, 0.4); b.position.y = 0.66; g.add(b); return g; }
function sausage() { const s = K.M(new THREE.CapsuleGeometry(0.08, 0.4, 6, 10), K.toon(0xa0442a), { outline: 0.01 }); s.rotation.z = 1.2; const g = new THREE.Group(); g.add(s); return g; }
function candle() { const g = new THREE.Group(); const c = K.M(new THREE.CylinderGeometry(0.06, 0.06, 0.4, 10), K.toon(0xf3efe4), { outline: 0.008 }); c.position.y = 0.2; g.add(c); const f = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), K.glow(0xffd77a)); f.scale.y = 1.6; f.position.y = 0.46; g.add(f); return g; }
const LADS_PROPS = [spoon, sausage, null, candle, spoon, null, sausage, null, spoon, candle, null, sausage, null];
const LINE_B = "Iceland doesn't have Santa. It has 13 of them.";
const LINE_A = 'In Japan, Santa is a chicken.';
const LINE_A2 = "You're late. I ordered in October.";
const LINE_B2 = '...is this sweater new?';
const LINE_C = 'No Saint Nicholas, no Santa. So who gets the job?';
const LINE_C2 = 'This is weird... but kinda good.';

export default {
  // ---------------- WED-A: Japan chicken Christmas
  wed_a_open: {
    set: ['street', { variant: 'tokyo' }],
    build(c) {
      const shop = c.add(P.signBoard(['FRIED CHICKEN', '★ CHRISTMAS ★'], 3.4, 1.4, { bg: '#d0262e', fg: '#fff', border: '#fff', post: 2.6, posts2: true }), 2.0, 0, -4.2, -0.25);
      const jp = c.ball('jp'); K.santaHat(jp);
      const bk = c.add(P.bucket(), 0, 0, 0, 0, 1.0);
      const q = []; const codes = ['us', 'fr', 'de', 'it', 'uk', 'ca'];
      for (let i = 0; i < 6; i++) { const b = c.ball(codes[i], { R: 0.6 }); K.santaHat(b); q.push(b); }
      return { jp, bk, q };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.6], az: -12, el: 3, d: 15, sy: 1230 }, { az: -2, d: 13.4 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.jp, { x: -0.9, z: 0.8, mood: 'happy', talk: c.talk(t, 0.15, LINE_A), t, hop: 0.12 * Math.abs(Math.sin(t * 6)) });
      st.bk.position.set(0.5, 1.15 + 0.06 * Math.sin(t * 6), 1.3); st.bk.rotation.y = 0.3;
      st.q.forEach((b, i) => K.poseBall(b, { x: 1.6 + i * 0.55, z: -1.0 - i * 0.9, mood: i % 2 ? 'happy' : 'neutral', hop: 0.1 * Math.abs(Math.sin(t * 5 + i)), look: { x: 0.6, y: 0 }, t }));
    },
    overlay(t, st, c) {
      K.hookText(["JAPAN'S CHRISTMAS", 'DINNER = *?*'], { y: 390, size: 108 });
      K.bubble(LINE_A, st.jp, t, 0.15, { yb: 960, cx: 400 });
    },
    snow: 0.5,
  },
  wed_a_end: {
    set: ['garage', { kind: 'kitchen' }],
    build(c) {
      const fr = c.add(P.fridge(0, () => P.bucket()), 1.7, 0, -2.4, -0.35);
      const jp = c.ball('jp'), us = c.ball('us');
      const tk = c.add(P.turkey(), 0, 0, 0, 0, 0.9);
      return { fr, jp, us, tk };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [-0.2, 1.3, 0.3], az: -6, el: 4, d: 15.5, sy: 1200 }, { d: 14.4 }, t, 2.0) }),
    pose(t, st, c) {
      st.fr.userData.door.rotation.y = -1.9 * easeOut(clamp((t - 0.1) / 0.4));
      K.poseBall(st.jp, { x: 0.15, z: 0.7, mood: 'smug', talk: c.talk(t, 0.45, LINE_A2, 4), t });
      K.poseBall(st.us, { x: -1.7, z: 1.0, mood: t < 0.5 ? 'happy' : 'shock', t, look: { x: 0.8, y: 0.2 }, hop: 0.2 * bump(t, 0.5, 0.25) });
      st.tk.position.set(-1.7, 2.15 + 0.03 * Math.sin(t * 4), 1.2);
    },
    overlay(t, st, c) {
      K.bubble(LINE_A2, st.jp, t, 0.45, { yb: 980, cx: 560, wps: 4 });
      K.hookText(['THE GUEST BROUGHT', 'A *TURKEY.*'], { y: 390, size: 100 });
    },
  },

  // ---------------- WED-B: Iceland's 13 Santas on trial
  wed_b_open: {
    set: ['court', { xmas: true }],
    build(c) {
      const dk = c.ball('dk', { R: 1.1 }); K.scarf(dk); K.judgeWig(dk);
      const lads = [];
      for (let i = 0; i < 13; i++) { const b = c.ball('is', { R: 0.5 }); const pf = LADS_PROPS[i]; if (pf) { const p = pf(); b.body.add(p); p.position.set(0.42, -0.2, 0.15); p.scale.setScalar(0.9); b.prop = p; } lads.push(b); }
      return { dk, lads };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 0.6, 0.6], az: 4, el: 16, d: 12.5, sy: 1150 }, { az: -4, d: 11.2 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.dk, { x: 0, y: 3.5, z: -4.35, mood: 'neutral', talk: c.talk(t, 0.15, LINE_B, 4.2), look: { x: 0, y: -0.5 }, t }); st.dk.root.visible = false;   // judge off screen (only his voice) so nothing is cut at the frame top
      const rows = [[5, 1.9], [4, 0.8], [4, -0.3]];
      let i = 0; rows.forEach(([n, z], r) => { for (let k = 0; k < n; k++, i++) { const b = st.lads[i]; const x = (k - (n - 1) / 2) * 1.08 + (r % 2) * 0.1; K.poseBall(b, { x, z, hop: 0.16 * Math.abs(Math.sin(t * 7 + i * 1.3)), mood: ['smug', 'happy', 'nervous', 'smug', 'laugh'][i % 5], look: { x: (i % 3 - 1) * 0.5, y: 0.2 }, t, lean: 0.15 * Math.sin(t * 5 + i) }); } });
    },
    overlay(t, st, c) {
      K.hookText(["AND THEY'RE ALL", '*ON TRIAL*'], { y: 390, size: 110 });
      K.bubble(LINE_B, st.dk, t, 0.15, { yb: 760, cx: 540, wps: 4.2, size: 54, tail: false });
      K.chip('×13', 900, 900, { bg: '#02529C', fg: '#fff', size: 60, rot: -0.08 });
    },
  },
  wed_b_end: {
    set: ['court', { xmas: true, jury: true }],
    build(c) {
      const dk = c.ball('dk', { R: 1.1 }); K.scarf(dk); K.judgeWig(dk);
      const cat = c.ball('cat', { R: 1.6 }); K.catEars(cat);
      const lads = []; for (let i = 0; i < 5; i++) lads.push(c.ball('is', { R: 0.42 }));
      return { dk, cat, lads };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [-1.4, 2.0, -1.2], az: 8, el: 3, d: 17.5, sy: 1060 }, { d: 16.4, az: 10 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.dk, { x: 0, y: 3.5, z: -4.35, mood: t < 0.9 ? 'neutral' : 'nervous', talk: c.talk(t, 0.9, LINE_B2, 3.4), look: { x: -0.8, y: 0 }, t });
      const rise = easeOut(clamp((t - 0.1) / 0.5));
      K.poseBall(st.cat, { x: -3.3, y: 1.6 - 1.2 * (1 - rise), z: -2.6, mood: 'smug', look: { x: 0.9, y: 0.3 }, t, yaw: 0.25 });
      st.lads.forEach((b, i) => K.poseBall(b, { x: -1.2 + i * 0.85, z: 1.2 - (i % 2) * 0.5, mood: 'shock', look: { x: -0.8, y: 0.3 }, t, hop: 0.2 * bump(t, 0.3 + i * 0.05, 0.25) }));
    },
    overlay(t, st, c) {
      K.hookText(['"AND THE CAT?"', ''], { y: 390, size: 100 });
      K.bubble(LINE_B2, st.dk, t, 0.9, { yb: 700, cx: 720 });
      for (const b of st.lads) K.symbolsFor(b, 'shock', t);
    },
  },

  // ---------------- WED-C: What if Turkey never had Saint Nicholas? (Ep 3)
  wed_c_open: {
    set: ['garage', { kind: 'interview' }],
    build(c) {
      const dsk = c.add(P.desk(3.0), 0, 0, -1.2);
      const sign = c.add(P.signBoard(['NOW HIRING:', 'SANTA'], 2.2, 1.1, { bg: '#fff6e0', fg: '#d6262e' }), -1.6, 2.6, -4.0, 0.2);
      const tm = c.add(P.timeMachine(), 2.9, 0, -4.4, -0.4);
      const tr = c.ball('tr');
      return { dsk, sign, tm, tr };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.6, 0.0], az: 8, el: 5, d: 15, sy: 1180 }, { az: -2, d: 13.5 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.tr, { x: 0.3, y: 0.95, z: -2.3, mood: 'nervous', talk: c.talk(t, 0.15, LINE_C, 4.4), t, look: { x: 0, y: 0 } });
    },
    overlay(t, st, c) {
      K.hookText(['WHAT IF...', '*NO SAINT NICHOLAS?*'], { y: 390, size: 104 });
      K.chip('EP 3', 900, 560, { bg: '#D6262E', fg: '#fff', size: 44, rot: 0.06 });
      K.bubble(LINE_C, st.tr, t, 0.15, { yb: 960, cx: 540, wps: 4.4 });
    },
  },
  wed_c_end: {
    set: ['street', { variant: 'snow' }],
    build(c) {
      const jp = c.ball('jp'); K.santaHat(jp); const us = c.ball('us');
      const b1 = c.add(P.bucket(), 0, 0, 0, 0, 1.0), b2 = c.add(P.bucket(), 0, 0, 0, 0, 0.7);
      return { jp, us, b1, b2 };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.1, 0.6], az: -4, el: 4, d: 14.5, sy: 1220 }, { d: 13.4 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.jp, { x: 1.1, z: 0.6, mood: 'smug', t, hop: 0.12 * Math.abs(Math.sin(t * 5)) });
      K.poseBall(st.us, { x: -1.1, z: 0.8, mood: 'happy', talk: c.talk(t, 0.2, LINE_C2, 4), t, sq: 0.03 * Math.sin(t * 14) });
      st.b1.position.set(2.1, 1.2, 1.2); st.b2.position.set(-2.05, 0.9, 1.4);
    },
    overlay(t, st, c) {
      K.bubble(LINE_C2, st.us, t, 0.2, { yb: 980, cx: 380, wps: 4 });
      K.hookText(['NEXT: WHAT IF JAPAN NEVER', 'HAD *CHICKEN CHRISTMAS?*'], { y: 390, size: 76, box: true });
    },
    snow: 0.7,
  },
};

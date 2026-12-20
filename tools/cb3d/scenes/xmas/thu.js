// Thursday Dec 24 — A: the wrong number that made the military track Santa (1950s command room),
// B: Carol of the Bells is a Ukrainian bird song (court, Poland judges), C: What if Japan never had chicken Christmas? (kitchen).
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, THREE } = K;
const L = {
  a1: 'This is the US military.', a2: '...Is this Santa?', a3: "He's on MY radar.",
  b1: 'Carol of the Bells has no bells.', b2: 'Shchedryk, shchedryk!',
  c1: '1974: Japan almost ate turkey.', c2: "You're welcome.",
};
function notes(t, x, y, n = 5, spread = 160) { for (let i = 0; i < n; i++) { const k = ((t * 0.9 + i / n) % 1); K.drawNote(x + Math.sin(i * 2.1 + t * 2) * spread * 0.6 + (i - n / 2) * 30, y - k * 260, 1.1 - 0.3 * k, Math.sin(i + t * 3) * 0.3, i % 2 ? '#1A1420' : '#D6262E'); } }

export default {
  thu_a_open: {
    set: ['garage', { kind: 'command', xmas: false }],
    build(c) {
      const map = c.add(P.mapBoard({ label: '1955 · AIR DEFENSE' }), 0, 0, -5.2);
      const dsk = c.add(P.desk(2.6), 0.7, 0, -0.4);
      const ph = c.add(P.rotaryPhone(), 0.9, 1.37, -0.5, -0.3);
      const us = c.ball('us'); K.officerCap(us);
      return { map, ph, us };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [-0.2, 1.3, 0.4], az: 8, el: 4, d: 14.5, sy: 1180 }, { az: -2, d: 12.8 }, t, 2.5), shake: t < 0.35 ? 0.05 : 0 }),
    pose(t, st, c) {
      const ring = t < 0.4 ? Math.sin(t * 90) * 0.06 : 0; st.ph.rotation.z = ring;
      const lift = easeOut(clamp((t - 0.35) / 0.25)); const hs = st.ph.userData.handset;
      hs.position.set(-0.9 * lift, 0.55 + 1.1 * lift, -0.05 + 0.4 * lift); hs.rotation.set(0, 0, 1.2 * lift);
      const T2 = K.voStart(L.a2, 1.45);
      K.poseBall(st.us, { x: -1.15, z: 0.75, mood: t < T2 ? 'smug' : 'shock', talk: c.talk(t, 0.5, L.a1), t, look: { x: 0.3, y: 0 }, hop: 0.25 * bump(t, T2, 0.25) });
    },
    overlay(t, st, c) {
      K.hookText(['1955.', '*WRONG NUMBER.*'], { y: 390, size: 112 });
      if (t < 0.45) { const [x, y] = K.scr(st.ph.position.clone().add(V(0, 0.5, 0))); K.burst(x + 40, y - 60, t / 0.45, 'RING!', { s: 0.8 }); }
      const T2 = K.voStart(L.a2, 1.45);
      if (t < T2) K.bubble(L.a1, st.us, t, 0.5, { yb: 960, cx: 400 });
      else K.bubble(L.a2, null, t, T2, { name: 'KID ON THE PHONE', chipC: '#D6262E', yb: 960, cx: 620, tail: false, bg: '#fff9d6' });
    },
  },
  thu_a_end: {
    set: ['garage', { kind: 'command', xmas: false }],
    build(c) {
      const rd = c.add(P.radar(), -2.5, 0, -1.8, 0.5, 0.9);
      const us = c.ball('us'); K.officerCap(us); const ca = c.ball('ca');
      const sa = c.ball('santa', { R: 0.95 }); K.santaHat(sa);
      const ck = c.add(P.cookies(), 0, 0, 0, 0, 1.2); c.add(P.desk(2.4), 0.2, 0, -2.9);
      return { rd, us, ca, sa, ck };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.4, -0.6], az: -5, el: 5, d: 15.5, sy: 1160 }, { d: 14.0, az: 3 }, t, 2.0) }),
    pose(t, st, c) {
      st.rd.userData.update(t + 3, [-0.02, 0.62]);
      K.poseBall(st.us, { x: -1.35, z: 0.7, mood: t < 0.9 ? 'angry' : 'shock', t, look: { x: 0.8, y: 0 }, lean: 0.15 });
      K.poseBall(st.ca, { x: 1.35, z: 0.7, mood: t < 0.9 ? 'angry' : 'shock', talk: c.talk(t, 0.1, L.a3), t, look: { x: -0.8, y: 0 }, lean: -0.15 });
      K.poseBall(st.sa, { x: -0.55, y: 1.37, z: -2.75, mood: 'happy', t, sq: 0.06 * Math.sin(t * 16), talk: 0.4 * Math.abs(Math.sin(t * 12)) });
      st.ck.position.set(0.85, 1.37, -2.55);
    },
    overlay(t, st, c) {
      K.bubble(L.a3, st.ca, t, 0.1, { yb: 990, cx: 840, maxW: 360 });
      K.hookText(['THE RADAR SAYS...', "*HE'S RIGHT BEHIND YOU*"], { y: 390, size: 96 });
      if (t > 0.9) { K.symbolsFor(st.us, 'shock', t); K.symbolsFor(st.ca, 'shock', t); }
    },
  },

  thu_b_open: {
    set: ['court', { xmas: true }],
    build(c) {
      const pl = c.ball('pl', { R: 1.1 }); K.judgeWig(pl);
      const ua = c.ball('ua'), us = c.ball('us');
      const ms = c.add(P.musicStand('SHCHEDRYK · 1916'), -2.4, 0, -0.4, 0.3, 0.9);
      const bl = c.add(P.bells(), 0, 0, 0, 0, 1.2);
      return { pl, ua, us, ms, bl };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.0, 0.6], az: 6, el: 1, d: 15.5, sy: 1250 }, { az: -3, d: 14.0 }, t, 2.5) }),
    pose(t, st, c) {
      K.poseBall(st.pl, { x: 0, y: 3.5, z: -4.35, mood: 'neutral', t, look: { x: -0.3, y: -0.4 } });
      K.poseBall(st.ua, { x: -1.3, z: 0.8, mood: 'smug', talk: c.talk(t, 0.15, L.b1), t, look: { x: 0.7, y: 0 } });
      K.poseBall(st.us, { x: 1.35, z: 0.7, mood: t < 1.3 ? 'neutral' : 'shock', t, look: { x: -0.7, y: 0 }, hop: 0.2 * bump(t, 1.3, 0.25) });
      st.bl.position.set(0.05, 1.9 + 0.05 * Math.sin(t * 4), 1.6); st.bl.rotation.z = 0.2 * Math.sin(t * 6);
    },
    overlay(t, st, c) {
      K.hookText(["IT'S ABOUT", '*A BIRD*'], { y: 390, size: 116 });
      K.bubble(L.b1, st.ua, t, 0.15, { yb: 950, cx: 380 });
      if (t > 1.3) { const [x, y] = K.scr(st.bl.position.clone().add(V(0, 0.4, 0))); K.ctx.save(); K.ctx.strokeStyle = '#E0262E'; K.ctx.lineWidth = 16; K.ctx.lineCap = 'round'; const k = clamp((t - 1.3) / 0.15); K.ctx.beginPath(); K.ctx.moveTo(x - 90, y - 90); K.ctx.lineTo(x - 90 + 180 * k, y - 90 + 180 * k); K.ctx.stroke(); K.ctx.restore(); }
    },
  },
  thu_b_end: {
    set: ['court', { xmas: true }],
    build(c) {
      const pl = c.ball('pl', { R: 1.1 }); K.judgeWig(pl);
      const ua = c.ball('ua', { R: 0.9 }), us = c.ball('us', { R: 0.9 });
      const sw = c.ball('swallow', { R: 0.36 }); K.birdBits(sw);
      return { pl, ua, us, sw };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [-0.6, 3.6, -3.4], az: 4, el: 3, d: 10.5, sy: 1080 }, { d: 9.6 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.pl, { x: 0.4, y: 3.5, z: -4.35, mood: 'shock', t, look: { x: -0.9, y: 0 } });
      const k = easeOut(clamp(t / 0.55));
      const gw = c.set.userData.gavel.getWorldPosition(new THREE.Vector3());
      K.poseBall(st.sw, { x: gw.x - 3 * (1 - k), y: gw.y + 0.15 + 1.6 * (1 - k), z: gw.z + 0.4, mood: 'happy', talk: c.talk(t, 0.6, L.b2, 3), t, yaw: 0.2 });
      for (const w of st.sw.wings || []) w.rotation.z = (w.position.x > 0 ? -1 : 1) * (k < 1 ? 0.9 * Math.sin(t * 40) : 0.2 * Math.sin(t * 10));
      st.ua.root.visible = st.us.root.visible = false;   // judge + bird only in this shot
    },
    overlay(t, st, c) {
      K.hookText(['THEN THE *ORIGINAL*', '*SINGER* SHOWED UP'], { y: 390, size: 96 });
      const hi = K.headInfo(st.sw); if (t > 0.6) notes(t, hi.x + 40, hi.y - 40, 5, 140);
      K.bubble(L.b2, st.sw, t, 0.6, { yb: hi.y - 260, cx: hi.x + 120, wps: 3 });
    },
  },

  thu_c_open: {
    set: ['garage', { kind: 'kitchen' }],
    build(c) {
      const ov = c.add(P.tinyOven(), 1.0, 0.95, -0.3, -0.3, 1.0);
      const tbl = c.add(P.desk(2.4), 1.0, 0, -0.1, -0.3, 0.73);
      const tk = c.add(P.turkey(), 0, 0, 0, 0, 1.5);
      const jp = c.ball('jp');
      return { ov, tk, jp };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.3, 0.4], az: -8, el: 5, d: 14.5, sy: 1180 }, { az: 2, d: 13.0 }, t, 2.5) }),
    pose(t, st, c) {
      const push = Math.sin(t * 8);
      st.tk.position.set(0.45 + 0.1 * push, 0.98, 0.25); st.tk.rotation.set(0, -0.3, 0.05 * push);
      K.poseBall(st.jp, { x: -1.4 + 0.08 * push, z: 0.9, mood: 'nervous', talk: c.talk(t, 0.2, L.c1), lean: 0.2 + 0.06 * push, t, look: { x: 0.8, y: 0 } });
    },
    overlay(t, st, c) {
      K.hookText(['WHAT IF...', '*NO CHICKEN CHRISTMAS?*'], { y: 390, size: 100 });
      K.chip('EP 4', 900, 560, { bg: '#D6262E', fg: '#fff', size: 44, rot: 0.06 });
      K.bubble(L.c1, st.jp, t, 0.2, { yb: 950, cx: 420 });
      if (t > 1.2) { const [x, y] = K.scr(st.tk.position.clone().add(V(0.6, 0.6, 0))); K.burst(x, y - 40, (t - 1.2) / 0.6, "WON'T FIT", { s: 0.7, fs: 54 }); }
    },
  },
  thu_c_end: {
    set: ['garage', { kind: 'kitchen' }],
    build(c) {
      const tbl = c.add(P.desk(2.0), 0, 0, -1.6, 0, 0.73);
      const rd = c.add(P.radio(), 0, 0.98, -1.6, 0, 1.1);
      const jp = c.ball('jp'), at = c.ball('at');
      return { rd, jp, at };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.2, 0.2], az: 3, el: 4, d: 14.5, sy: 1200 }, { d: 13.4 }, t, 2.0) }),
    pose(t, st, c) {
      K.poseBall(st.jp, { x: -1.35, z: 0.7, mood: 'happy', t, look: { x: 0.5, y: 0.2 } });
      const pop = easeOut(clamp((t - 0.35) / 0.3));
      K.poseBall(st.at, { x: 1.15, z: 0.6, y: 0, hop: 0.6 * bump(t, 0.35, 0.35), scale: Math.max(0.01, pop), mood: 'smug', talk: c.talk(t, 0.6, L.c2), t, look: { x: -0.6, y: 0 } });
    },
    overlay(t, st, c) {
      const [x, y] = K.scr(st.rd.position.clone().add(V(0, 0.9, 0))); notes(t, x, y, 4, 120);
      if (t > 0.6) K.bubble(L.c2, st.at, t, 0.6, { yb: 980, cx: 700 });
      K.hookText(['NEXT: WHAT IF AUSTRIA', 'NEVER HAD *SILENT NIGHT?*'], { y: 390, size: 76, box: true });
    },
  },
};

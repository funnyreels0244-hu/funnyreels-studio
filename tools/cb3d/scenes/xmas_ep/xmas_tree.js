// xmas_tree — "WHO HAD THE FIRST TREE?" Snowy old-town square at night, one big tree. Latvia vs Estonia, Germany crashes in.
// Lines: 0 LV ME! | 1 EE Tallinn 1441 | 2 LV Riga 1510 plaque | 3 EE ...set it on FIRE (story insert: the tree AFTER, sooty + smoke, no flames)
//        4 LV festive fire, bro | 5 DE even YOUR historian | 6 EE Then WHO?! | 7 DE Probably Germany. So this tree belongs to... (hard cut -> loop to "ME!")
// v2 (finisher): 14 shots (OTS, low/high angles, punch-ins), plaque slams in, Germany crash knocks both back, Germany ends hugging the tree.
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, settle, ctx, W, THREE } = K;
let LANDT = 99;
const TREE = [0.3, -0.6], LV0 = [-0.5, 0.4], EE0 = [-1.85, 0.8], LV1 = [-0.95, 0.85], EE1 = [-2.3, 0.55], DE0 = [1.2, 1.25], DE1 = [1.85, 0.05], FR0 = [2.45, -2.3];

function sooty(h) {   // the Riga tree "after the party": black/grey cones, droopy star, no flames
  const g = P.xmasTree(h, { bare: true, pot: false });
  const c1 = K.toon(0x2b2a2e), c2 = K.toon(0x3d3a3c), tr = K.toon(0x3a2a20);
  let k = 0; g.traverse(o => { if (o.isMesh && o.material && o.material.type !== 'ShaderMaterial' && !o.userData.ol) { if (o.geometry.type === 'ConeGeometry') o.material = (k++ % 2) ? c1 : c2; else if (o.geometry.type === 'CylinderGeometry') o.material = tr; } });
  const st = new THREE.Shape(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 0.42 : 1; const a = Math.PI / 2 + i * Math.PI / 5; i ? st.lineTo(Math.cos(a) * r, Math.sin(a) * r) : st.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const star = K.M(new THREE.ExtrudeGeometry(st, { depth: 0.3, bevelEnabled: false }), K.toon(0x9a8a50), { outline: 0.06 }); star.scale.setScalar(h * 0.08); star.position.set(h * 0.1, h * 0.9, 0); star.rotation.z = -0.9; g.add(star);
  const puffs = []; const pm = K.toon(0x9a9aa6), pm2 = K.toon(0xc4c4cc);
  for (let i = 0; i < 9; i++) { const p = K.M(new THREE.SphereGeometry(0.5, 16, 12), i % 2 ? pm : pm2, { outline: 0.03 }); g.add(p); puffs.push(p); }
  g.userData.update = t => puffs.forEach((p, i) => { const ph = ((t * 0.55 + i / puffs.length) % 1); p.position.set(Math.sin(i * 2.1 + t) * 0.35 + ph * 0.8, h * 0.95 + ph * 3.2, Math.cos(i * 1.7) * 0.3); p.scale.setScalar((0.35 + ph * 1.1) * (1 - smooth(0.8, 1, ph))); });
  return g;
}

export default {
  build(c) {
    const sq = c.set('square', 'street', { variant: 'snow' });
    const tree = c.add(sq, P.xmasTree(4.6), TREE[0], 0, TREE[1]);
    const sign = c.add(sq, P.signBoard(['SÉLESTAT', '1521'], 1.25, 0.8, { post: 0.6, bg: '#fffaf0', fg: '#1F55AE' }), FR0[0] + 0.75, 0.2, FR0[1] + 0.15, -0.35);
    const plaque = c.add(sq, P.plaque(['RIGA', '1510', 'FIRST TREE (CLAIM)'], 1.7, 1.1), 0, 0, 0);
    const fb = c.set('story', 'snowField', {});
    const burnt = c.add(fb, sooty(3.6), 0, 0, 0);
    const bplq = c.add(fb, P.plaque(['RIGA', '1510'], 1.1, 0.7), 0.95, 0.5, 1.4, -0.2);
    const lv = c.ball('lv'), ee = c.ball('ee'), de = c.ball('de'), fr = c.ball('fr', { R: 0.5 });
    return { tree, sign, plaque, burnt, bplq, lv, ee, de, fr };
  },
  shots(L, E, T, c) {
    const S = c.S, Wd = c.W;
    const tFire = Wd(3, /FIRE/); LANDT = S(5) - 0.25 + 0.28;
    const tYoure = Wd(1, /We/), t69 = Wd(1, /FIRST/), tPlq = Wd(2, /PLAQUE/), tYour = Wd(5, /YOUR/), tWho = Wd(6, /WHO/), tSo = Wd(7, /^So$/);
    const sn = 0.75;
    return [
      // 0: hook — the tug of war over the tree, frame 0 already moving
      { t0: 0, t1: 1.2, set: 'square', A: { pivot: [-1.05, 1.35, 0.4], az: 10, el: 5, d: 13.6, sy: 1150 }, B: { az: 4, d: 12.8 }, snow: sn },
      // 1: reverse — over Estonia's shoulder onto Latvia hugging the trunk
      { t0: 1.2, t1: S(1) - 0.05, set: 'square', A: { pivot: [LV0[0] + 0.1, 1.2, LV0[1]], az: -38, el: 6, d: 9.2, sx: 580, sy: 1200 }, B: { d: 8.4, az: -34 }, snap: true, snow: sn, punch: [{ t: Wd(0, /tree/), z: 1.12 }] },
      // 2: OTS from behind Latvia onto Estonia
      { t0: S(1) - 0.05, t1: tYoure - 0.05, set: 'square', A: { pivot: [EE1[0], 1.1, EE1[1]], az: 36, el: 5, d: 9.6, sx: 430, sy: 1210 }, B: { d: 8.8, az: 26 }, snap: true, snow: sn, punch: [{ t: Wd(1, /YOUR/) - 0.03, z: 1.12 }] },
      // 3: close on Estonia, punch on 69
      { t0: tYoure - 0.05, t1: S(2) - 0.05, set: 'square', A: { pivot: [EE1[0], 1.05, EE1[1]], az: 8, el: -2, d: 7.4, sy: 1230 }, B: { d: 7.0 }, snap: true, snow: sn, punch: [{ t: t69 - 0.03, z: 1.14 }] },
      // 4: Latvia low angle, angry
      { t0: S(2) - 0.05, t1: tPlq - 0.08, set: 'square', A: { pivot: [LV1[0], 1.1, LV1[1]], az: -12, el: -3, d: 8.0, sy: 1230 }, B: { d: 7.4, az: -8 }, snap: true, snow: sn },
      // 5: PLAQUE slams in beside him
      { t0: tPlq - 0.08, t1: S(3) - 0.05, set: 'square', A: { pivot: [LV1[0] + 1.1, 1.15, LV1[1] + 0.4], az: -6, el: 4, d: 11.4, sy: 1200 }, B: { d: 10.8 }, snap: true, snow: sn, punch: [{ t: tPlq + 0.12, z: 1.08, d: 0.3 }] },
      // 6: Estonia smug, slow orbit
      { t0: S(3) - 0.05, t1: tFire - 0.02, set: 'square', A: { pivot: [EE1[0] + 0.1, 1.05, EE1[1]], az: 22, el: 2, d: 8.2, sy: 1230 }, B: { az: 12, d: 7.6 }, snap: true, snow: sn },
      // 7: story insert — the tree after the party (no flames)
      { t0: tFire - 0.02, t1: S(4) - 0.05, set: 'story', A: { pivot: [0.2, 1.9, 0], az: -10, el: 6, d: 10.5, sy: 1180 }, B: { az: 6, d: 9.6 }, snap: true, filter: 'sepia(0.35) saturate(1.1) contrast(1.06)', snow: 0.35, punch: [{ t: tFire + 0.05, z: 1.1, d: 0.25 }] },
      // 8: Latvia sad, high angle looking down on him
      { t0: S(4) - 0.05, t1: S(5) - 0.3, set: 'square', A: { pivot: [LV1[0], 1.0, LV1[1]], az: -8, el: 16, d: 7.6, sy: 1200 }, B: { d: 7.0, az: -4 }, snap: true, snow: sn },
      // 9: Germany crashes in — wide enough to see all three
      { t0: S(5) - 0.3, t1: tYour - 0.05, set: 'square', A: { pivot: [-0.35, 1.25, 0.75], az: -12, el: 6, d: 16.6, sy: 1170 }, B: { d: 16.0, az: -10 }, snow: sn },
      // 10: OTS from behind Latvia+Estonia onto Germany, stamp
      { t0: tYour - 0.05, t1: S(6) - 0.05, set: 'square', A: { pivot: [DE0[0], 1.1, DE0[1]], az: -34, el: 5, d: 9.6, sx: 650, sy: 1220 }, B: { d: 8.8, az: -28 }, snap: true, snow: sn },
      // 11: THEN WHO?! — tight two-shot, punch
      { t0: S(6) - 0.05, t1: S(7) - 0.05, set: 'square', A: { pivot: [(LV1[0] + EE1[0]) / 2, 1.05, (LV1[1] + EE1[1]) / 2], az: 12, el: 2, d: 11.6, sy: 1230 }, B: { d: 11.0 }, snap: true, snow: sn, punch: [{ t: tWho - 0.03, z: 1.15 }] },
      // 12: Germany hero low angle "Probably Germany."
      { t0: S(7) - 0.05, t1: tSo - 0.05, set: 'square', A: { pivot: [DE0[0], 1.2, DE0[1]], az: -10, el: -6, d: 7.8, sy: 1230 }, B: { d: 7.2, az: -4 }, snap: true, snow: sn },
      // 13: wide — Germany slides over and hugs the tree like Latvia did (loop rhyme); France + sign readable
      { t0: tSo - 0.05, t1: T + 1, set: 'square', A: { pivot: [0.15, 1.45, 0.2], az: -16, el: 6, d: 16.2, sy: 1160 }, B: { d: 15.2, az: -13 }, snap: true, snow: sn, punch: [{ t: Wd(7, /belongs/) - 0.03, z: 1.1, kick: 0.05 }] },
    ];
  },
  pose(t, st, c, sh) {
    const S = c.S;
    if (sh.set === 'story') { st.burnt.userData.update(t); K.warm.intensity = 0; return; }
    const tug = Math.sin(t * 9) * (t < S(1) ? 1.6 : 0);
    const let1 = smooth(S(1) - 0.2, S(1) + 0.3, t);
    const lvX = K.lerp(LV0[0], LV1[0], let1), lvZ = K.lerp(LV0[1], LV1[1], let1);
    const eeX = K.lerp(EE0[0] - 0.14 * tug, EE1[0], let1), eeZ = K.lerp(EE0[1], EE1[1], let1);
    const deIn = c.S(5) - 0.25, land = deIn + 0.28;
    const deOn = t >= deIn;
    const shockAt = (t0, dur = 0.35) => bump(t, t0, dur);
    const i = c.lineAt(t);
    const lvMood = t < S(1) ? 'angry' : i === 1 ? 'shock' : i === 2 ? 'angry' : i === 3 ? (t > c.W(3, /FIRE/) ? 'nervous' : 'neutral') : i === 4 ? 'sad' : i === 5 || i === 6 ? 'shock' : 'angry';
    const eeMood = t < S(1) ? 'angry' : i === 1 ? 'smug' : i === 2 ? 'smug' : i === 3 ? 'smug' : i === 4 ? 'laugh' : i === 5 || i === 6 ? 'shock' : 'angry';
    st.tree.rotation.z = t < S(1) ? -0.05 - 0.05 * tug : 0.02 * settle(t, S(1), 14, 4);
    st.lv.root.visible = st.ee.root.visible = st.fr.root.visible = true;
    const lookDe = deOn ? { x: 0.9, y: 0 } : null;
    // knock-back when Germany lands
    const kb = t > land ? Math.exp(-(t - land) * 5) * Math.sin(Math.min(Math.PI, (t - land) * 9)) : 0;
    const lvLean = t < S(1) ? 0.3 + 0.04 * tug : i === 2 ? 0.1 + 0.12 * bump(t, c.W(2, /PLAQUE/) - 0.1, 0.4) : i === 4 ? -0.08 : i === 7 ? 0.14 : 0;
    K.poseBall(st.lv, { x: lvX - 0.25 * kb, z: lvZ, lean: lvLean - 0.35 * kb, yaw: t < S(1) ? 0.35 : 0, mood: lvMood, talk: c.talk('lv', t), look: lookDe || (t < S(1) ? { x: -0.9, y: 0.1 } : { x: -0.8, y: 0 }), t, hop: 0.3 * shockAt(S(1) + 0.9) + 0.45 * shockAt(land, 0.4), sq: i === 4 ? -0.1 : 0.04 * tug, blink: c.blink(t, [3.6, 9.4, 15.2]) });
    const eeLean = t < S(1) ? -0.3 - 0.07 * tug : i === 1 ? 0.12 * bump(t, c.W(1, /FIRST/) - 0.1, 0.5) : i === 3 ? 0.1 : i === 7 ? 0.14 : 0;
    K.poseBall(st.ee, { x: eeX - 0.15 * kb, z: eeZ, lean: eeLean - 0.3 * kb, yaw: t < S(1) ? 0.4 : 0, mood: eeMood, talk: c.talk('ee', t), look: lookDe || { x: 0.8, y: 0 }, t, hop: 0.4 * shockAt(land + 0.05, 0.4) + (i === 4 ? 0.14 * Math.abs(Math.sin(t * 14)) : 0), blink: c.blink(t, [2.4, 7.9, 12.7]) });
    K.poseBall(st.fr, { x: FR0[0], z: FR0[1], mood: 'smug', t, look: { x: -0.5, y: 0.1 }, hop: 0.08 * Math.abs(Math.sin(t * 3)) });
    st.de.root.visible = deOn;
    if (deOn) {
      const k = clamp((t - deIn) / 0.28); const y = 7 * (1 - k * k);
      const sq = t > land ? -0.32 * settle(t, land, 20, 7) : 0.18;
      const reach = smooth(c.W(7, /^So$/) - 0.05, c.W(7, /^So$/) + 0.9, t);
      K.poseBall(st.de, { x: K.lerp(DE0[0], DE1[0], reach), z: K.lerp(DE0[1], DE1[1], reach), y, sq, mood: i === 7 && reach > 0.5 ? 'happy' : 'smug', talk: c.talk('de', t), look: i === 7 ? (reach > 0.3 ? { x: -0.5, y: 0.5 } : { x: 0.1, y: 0.05 }) : { x: -0.8, y: 0 }, lean: -0.28 * reach, yaw: -0.3 * reach, t });
    }
    // plaque slams down from above next to Latvia on "PLAQUE!", dust + wobble
    const tp = c.W(2, /PLAQUE/) - 0.08; const pf = clamp((t - tp) / 0.16); const pOff = smooth(S(3) - 0.15, S(3), t);
    st.plaque.visible = t > tp && pOff < 1; st.plaque.scale.setScalar(Math.max(0.001, 1 - pOff));
    st.plaque.position.set(lvX + 1.55, 0.85 + 5 * (1 - pf * pf) + 0.05 * settle(t, tp + 0.16, 22, 6), lvZ + 0.75); st.plaque.rotation.set(0, -0.25, 0.08 * settle(t, tp + 0.16, 18, 5));
  },
  shake(t, sh) { const k = t - LANDT; return k > 0 && k < 0.45 ? 0.26 * Math.pow(1 - k / 0.45, 2) : 0; },
  bubble(i, sh, t) {
    if (i === 5 && sh.A.d > 12) return { yb: 820 };
    if (sh.set === 'story') return { yb: 640, cx: 540 };
    return null;
  },
  overlay(t, st, c, sh) {
    const S = c.S, T = c.T;
    if (t < 1.5) K.hookText(['WHO HAD THE', '*FIRST TREE?*'], { y: 400, size: 116, a: 1 - smooth(1.35, 1.5, t), pop: 1 + 0.08 * Math.max(0, 1 - t / 0.2) });
    c.place('TALLINN, ESTONIA', t, S(1) + 0.15, S(2) - 0.1);
    c.place('RIGA, LATVIA', t, S(2) + 0.25, S(3) - 0.1);
    if (t > S(3) && t < c.W(3, /FIRE/) - 0.03) K.stamp('1441 vs 1510', t, S(3), { y: 420, size: 120, rot: -5, sub: 'TALLINN vs RIGA · BOTH ARE CLAIMS' });   // years only after the opening (H6)
    if (sh.set === 'story') c.place('RIGA · THE STORY GOES', t, sh.t0 + 0.02, sh.t1, 380);
    const tp = c.W(2, /PLAQUE/) + 0.08;
    if (t > tp && t < tp + 0.35 && sh.set === 'square') { const [x, y] = K.scr(V(st.plaque.position.x, 0.2, st.plaque.position.z)); K.burst(x, y, (t - tp) / 0.35, '', { s: 0.55 }); }
    const land = S(5) - 0.25 + 0.28;
    if (t > land && t < land + 0.42) { const [x, y] = K.scr(V(DE0[0], 0.3, DE0[1])); K.burst(x, y, (t - land) / 0.42, 'THUD!', { s: 0.85 }); }
    if (t > c.W(5, /YOUR/) && t < S(6) - 0.05) K.stamp('LATVIAN HISTORIAN', t, c.W(5, /YOUR/) + 0.15, { y: 470, size: 96, rot: -4, sub: 'NATIONAL LIBRARY OF LATVIA' });
    for (const k of ['lv', 'ee', 'de']) { const ch = st[k]; if (!ch.root.visible || sh.set !== 'square') continue; const i = c.lineAt(t); const m = (k === 'lv' && (i === 0 || i === 2 || i === 7)) || (k === 'ee' && (i === 0 || i === 7)) ? 'angry' : ((i === 5 || i === 6) && k !== 'de') || (k === 'lv' && i === 4) ? 'shock' : ''; if (m) K.symbolsFor(ch, m, t); }
  },
};

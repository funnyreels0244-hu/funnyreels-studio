// xmas_ep.js — scene driver for FULL Christmas-week episodes (voiced). plan.json comes from plan.py:
// lines (start/end/words/wt/env), ev, total, title, cast, d3 = { module: '<episode module in scenes/xmas_ep/>' }.
// The episode module exports default { build(c) -> st, shots(L, E, T) -> [{t0, t1, set, A, B, snap, ease}], pose(t, st, c, sh),
// overlay(t, st, c, sh), bubble?(i, sh) -> {cx, yb, ...} }. Sets from lib/sets.js, props from lib/xmas_props.js.
import * as K from './lib/cb_core.js';
import * as S from './lib/sets.js';
import * as P from './lib/xmas_props.js';
const { THREE, V, ctx, W, H, clamp, smooth, easeOut } = K;
const qs = new URLSearchParams(location.search);
const PLAN = await (await fetch(qs.get('plan'))).json();
const L = PLAN.lines, T = PLAN.total, E = PLAN.ev || {};
const EP = (await import(`./xmas_ep/${PLAN.d3.module}.js`)).default;

const castG = new THREE.Group(); K.scene.add(castG);
const SETS = {};
const c = { K, S, P, THREE, V, L, T, E, balls: {}, SETS, D3: PLAN.d3 || {}, PLAN };
c.set = (key, name, opts = {}) => { const g = S[name](opts); g.userData.key = key; K.scene.add(g); SETS[key] = g; return g; };
c.ball = (code, o = {}) => { const ch = K.makeBall(code, { ...o, parent: castG }); ch.blob = K.blob(castG); if (EP.mouth) ch.mh.scale.setScalar(EP.mouth); c.balls[o.key || code] = ch; return ch; };
c.add = (parent, obj, x = 0, y = 0, z = 0, ry = 0, s = 1) => { obj.position.set(x, y, z); obj.rotation.y = ry; obj.scale.multiplyScalar(s); parent.add(obj); return obj; };
c.F = (o) => ({ fov: 34, az: 0, el: 4, d: 14.5, sx: 540, sy: 1220, ap: 0.0008, ...o, pivot: Array.isArray(o.pivot) ? V(...o.pivot) : o.pivot });
c.lineAt = t => { let k = -1; for (const l of L) if (!l.drop && t >= l.start - 0.05) k = l.i; return k; }; const nextKept = i => { let j = i + 1; while (j < L.length && L[j].drop) j++; return j; };
c.talk = (code, t) => { for (const l of L) { if (l.who !== code || t < l.start || t > l.end) continue; const f = Math.floor((t - l.start) * 30); return clamp((l.env[f] || 0) * 1.1); } return 0; };
c.blink = (t, list) => { let b = 0; for (const t0 of list) b = Math.max(b, K.bump(t, t0, 0.16)); return b; };
// mouth shapes from the letters of the word being said (cheap visemes): w = width, h = height multipliers
const VIS = { a: [1.12, 1.15], h: [1.1, 0.9], e: [1.32, 0.55], i: [1.3, 0.5], y: [1.25, 0.55], o: [0.68, 1.05], u: [0.6, 0.85], w: [0.6, 0.75], q: [0.65, 0.8],
  m: [0.95, 0.12], b: [0.95, 0.12], p: [0.95, 0.12], f: [1.05, 0.28], v: [1.05, 0.28], r: [0.85, 0.6], l: [1.0, 0.7], s: [1.2, 0.35], z: [1.2, 0.35], t: [1.1, 0.45], d: [1.1, 0.5], n: [1.05, 0.45] };
c.vis = (code, t) => { for (const l of L) { if (l.who !== code || t < l.start || t > l.end) continue;
  let k = 0; for (let j = 0; j < l.wt.length; j++) if (t >= l.start + l.wt[j]) k = j;
  const w0 = l.start + l.wt[k], w1 = k + 1 < l.wt.length ? l.start + l.wt[k + 1] : l.end; const lt = (l.words[k] || '').toLowerCase().replace(/[^a-z0-9]/g, '') || 'a';
  const ch = lt[Math.min(lt.length - 1, Math.floor(clamp((t - w0) / Math.max(0.05, (w1 - w0) * 0.85)) * lt.length))];
  const v = VIS[ch] || (/[0-9]/.test(ch) ? VIS.e : [1.0, 0.6]); return { w: v[0], h: v[1] }; } return null; };
// emphasis: caps words, numbers and words ending in ! get a hop + stretch when they are said
c.emph = (code, t) => { let e = 0; for (const l of L) { if (l.who !== code || t < l.start - 0.1 || t > l.end + 0.3) continue;
  l.words.forEach((w, j) => { if (K.isKey(w) || /!$/.test(w)) e = Math.max(e, K.bump(t, l.start + l.wt[j] - 0.05, 0.28)); }); } return e; };
c.soft = (ch, obj, o = {}) => { (ch.softs = ch.softs || []).push({ obj, y: obj.position.y, rz: obj.rotation.z, g: 0.3, kick: 0.9, lag: 0.05, ...o }); return obj; };
c.S = i => L[i].start; c.EN = i => L[i].end;
c.W = (i, re) => { const l = L[i]; if (l.drop) return 1e6; const k = l.words.findIndex(w => re.test(w)); return l.start + l.wt[Math.max(0, k)]; };

if (EP.look) K.setLook(EP.look);
const st = EP.build(c);
let SHOTS = EP.shots(L, E, T, c);
// a shorter cut leaves lines out: their camera shots collapse to slivers of a few frames (a flash). Throw those away and hold the shot before.
if (L.some(l => l.drop)) { const gaps = []; for (let i = 0; i < L.length; i++) if (L[i].drop && !(i && L[i - 1].drop)) { const j = nextKept(i); gaps.push([L[i].start - 0.36, j < L.length ? L[j].start - 0.36 : T]); }
  const out = []; for (const h of SHOTS) { const heard = L.some(l => !l.drop && l.start >= h.t0 - 0.12 && l.start < h.t1 - 0.3), sliver = (h.t1 - h.t0 < 0.45 && gaps.some(([a, b]) => h.t0 >= a - 0.01 && h.t0 <= b + 0.35)) || (!heard && gaps.some(([a, b]) => h.t0 >= a - 1.2 && h.t1 <= b + 0.42)); if (sliver && out.length) { out[out.length - 1].t1 = Math.max(out[out.length - 1].t1, h.t1); continue; } if (out.length) out[out.length - 1].t1 = Math.min(out[out.length - 1].t1, h.t0) || h.t0; out.push(h); } SHOTS = out; }
function shotAt(t) { for (const s of SHOTS) if (t >= s.t0 && t < s.t1) return s; return SHOTS[SHOTS.length - 1]; }
function light(Lg) { K.hemi.intensity = Lg.hemi; K.hemi.color.set(Lg.hemiC); K.hemi.groundColor.set(Lg.groundC); K.sun.intensity = Lg.sun; K.sun.color.set(Lg.sunC); K.sun.position.set(5, 11, 8); K.sun.target.position.set(0, 0, -1); if (K.lookV >= 2) { K.hemi.intensity *= 0.86; K.sun.intensity *= 1.16; } }

// one bubble at a time: the current line, words revealed with the voice; held until the next line starts (max end+0.6 s)
function drawLineBubble(t, sh) {
  const i = c.lineAt(t); if (i < 0) return;
  const l = L[i]; if (t > l.end + 0.6) return; if (nextKept(i) < L.length && t >= L[nextKept(i)].start - 0.05) return;
  if (sh.noBubble && sh.noBubble.includes(i)) return;
  if (EP.motion === 3 && sh.t0 > l.end - 0.08) return;   // the last line's bubble never hangs over into the next picture
  const ch = c.balls[l.who]; const on = ch && ch.root.visible;
  if (!on && t > l.end + 0.05) return;
  const o = { wt: l.wt.map(w => l.start + w), size: 58, ...(EP.bubble ? EP.bubble(i, sh, t) || {} : {}) };
  if (o.skip) return;
  if (!on) { o.tail = false; o.name = o.name || (PLAN.cast[l.who] || {}).name || l.who.toUpperCase(); }
  else o.name = o.name || (PLAN.cast[l.who] || {}).name;
  K.bubble(l.text, on ? ch : null, t, l.start, o);
}
function drawLabel() { ctx.save(); ctx.font = '800 28px Nunito'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = '#000'; ctx.shadowBlur = 4; ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fillText('@badideatruestory · ai voices', W / 2, 1876); ctx.restore(); }
c.place = (txt, t, t0, t1, y = 360) => { if (t < t0 || t > t1) return; const a = smooth(t0, t0 + 0.12, t) * (1 - smooth(t1 - 0.12, t1, t)); ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, y); ctx.rotate(-0.03); ctx.font = '62px Anton'; const tw = ctx.measureText(txt).width; ctx.fillStyle = '#f3e6c4'; ctx.strokeStyle = '#3a2a14'; ctx.lineWidth = 8; ctx.beginPath(); ctx.roundRect(-tw / 2 - 34, -52, tw + 68, 104, 12); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#3a2a14'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 4); ctx.restore(); };

// ------------------------------------------------------------ motion v3 (EP.motion = 3), Dec 24
// slow in and slow out, a crouch before every jump, a squash and a dust puff on every landing, hats that keep moving after the head stops,
// a blink between two moods, eyes that travel instead of teleporting. Jumps come from PLAN.moves (moves.py), so the drum lands on the same frame.
const M3 = EP.motion === 3, MV = PLAN.moves || [], DT = 1 / 60;
c.envS = (code, t) => { let s = 0, w = 0; for (let k = -3; k <= 3; k++) { const q = 4 - Math.abs(k); s += q * c.talk(code, t + k / 30); w += q; } return s / w; };
function act3(code, ch, t) {
  let hop = 0, sq = 0, rock = 0, wide = 0; const me = ch.root.position.x;
  for (const m of MV) { const u = t - m.t, a = clamp(0.45 + m.h * 1.2, 0, 1.15);
    if (m.who === code) { const C = 0.18, v = u - m.d;
      if (u > -C && u <= 0) sq -= 0.2 * a * smooth(0, 1, (u + C) / C);
      else if (u > 0 && v < 0) { const k = u / m.d; hop += m.h * 4 * k * (1 - k); sq += K.lerp(-0.2 * a, 0.17 * a * Math.abs(1 - 2 * k), clamp(u / 0.05)); wide = Math.max(wide, Math.sin(Math.PI * k)); }
      else if (v >= 0 && v < 0.9) sq -= 0.25 * a * Math.exp(-v * 8) * Math.cos(v * 21); }
    else if (m.h >= 0.3) { const v = u - m.d; if (v >= 0 && v < 0.7) { sq -= 0.055 * a * Math.exp(-v * 8) * Math.cos(v * 24); hop += 0.05 * a * Math.max(0, Math.sin(Math.PI * clamp(v / 0.16))); } } }
  for (const l of L) { if (t < l.start - 0.3 || t > l.end + 0.7) continue; const still = l.text.startsWith('...');
    if (l.who === code) { const u = t - l.start, v = t - l.end, dir = Math.sign((ch._look || {}).x || 0);
      if (!still && u > -0.16 && u < 0.05) sq -= 0.05 * Math.sin(Math.PI * (u + 0.16) / 0.21);        // breath in
      rock -= dir * (still ? 0.03 : 0.065) * smooth(0, 0.2, u) * (1 - smooth(0, 0.35, v));             // lean into what you say, ease back out
      if (v > 0) sq -= 0.035 * Math.exp(-v * 7) * Math.cos(v * 17); }
    else if (/!$/.test(l.text) && c.balls[l.who] && c.balls[l.who].root.visible) { const u = t - l.start; rock += 0.07 * Math.sign(c.balls[l.who].root.position.x - me) * smooth(0.02, 0.16, u) * (1 - smooth(0.35, 0.95, u)); } }
  return { hop, sq, rock, wide };
}
function perform(t, sh) {
  for (const code in c.balls) { c.balls[code].root.visible = false; c.balls[code]._vis = c.vis(code, t); }
  EP.pose(t, st, c, sh);
  for (const code in c.balls) { const ch = c.balls[code]; if (!ch.root.visible || ch.noAct) continue;
    const ph = code.charCodeAt(0) * 0.7 + (code.charCodeAt(1) || 0) * 0.3, env = c.envS(code, t), A = act3(code, ch, t);
    ch.root.position.y += ch.R * (0.03 * env + A.hop);
    const s2 = Math.max(0.6, 1 + 0.018 * Math.sin(t * 2.5 + ph) + 0.05 * env + A.sq);
    ch.sq.scale.y *= s2; ch.sq.scale.x /= Math.sqrt(s2); ch.sq.scale.z /= Math.sqrt(s2);
    ch.sq.rotation.z = (ch.rockBase || 0) + A.rock + 0.045 * env * Math.sin(t * 5.2 + ph) + 0.014 * Math.sin(t * 1.3 + ph);
    if (A.wide > 0) for (const e of ch.eyes) e.eye.scale.y *= 1 + 0.12 * A.wide; }
}
// replay the last 0.7 s of this shot (cheap: no drawing) and let everything loose follow the body like a spring
function follow(t, sh) {
  const n = Math.min(42, Math.max(0, Math.floor((t - sh.t0) / DT))), rec = {};
  for (let k = n; k >= 0; k--) { const tt = t - k * DT; perform(tt, sh); for (const code in c.balls) { const ch = c.balls[code]; if (!ch.root.visible) continue; const p = ch.root.position, u = ch.eyes[0].em.uniforms.pup.value; (rec[code] = rec[code] || []).push([p.x, p.y, u.x, u.y, ch._mood]); } }
  for (const code in rec) { const ch = c.balls[code], r = rec[code], N = r.length; if (!ch.root.visible) continue;
    const w = r.slice(-8); let px = 0, py = 0; w.forEach(q => { px += q[2]; py += q[3]; }); for (const e of ch.eyes) e.em.uniforms.pup.value.set(px / w.length, py / w.length);
    for (let k = N - 1; k > 0 && N - k < 12; k--) if (r[k][4] !== r[k - 1][4]) { const b = clamp(1 - (N - 1 - k) * DT / 0.17); for (const e of ch.eyes) { const q = e.em.uniforms.lidT; q.value = K.lerp(q.value, 1, Math.sin(Math.PI * 0.5 * b)); } break; }
    for (const o of ch.softs || []) { let l = 0, lv = 0, a = 0, av = 0;
      for (let k = 2; k < N; k++) { const vy = (r[k][1] - r[k - 1][1]) / DT, vy0 = (r[k - 1][1] - r[k - 2][1]) / DT, vx = (r[k][0] - r[k - 1][0]) / DT, vx0 = (r[k - 1][0] - r[k - 2][0]) / DT, dy = vy - vy0, dx = vx - vx0;
        lv += -o.g * dy - (34 * l + 3.2 * lv) * DT; l += lv * DT; if (l < 0) { l = 0; lv = Math.abs(lv) * 0.3; }
        av += o.lag * 9 * dx + (dy > 1.2 ? o.kick * 0.35 * dy * (code.length % 2 ? 1 : -1) : 0) - (90 * a + 6.5 * av) * DT; a += av * DT; }
      o.obj.position.y = o.y + Math.min(l, 0.6) * ch.R; o.obj.rotation.z = o.rz + clamp(a, -0.38, 0.38); } }
}
const DUST = M3 ? Array.from({ length: 14 }, () => { const m = K.M(new THREE.SphereGeometry(1, 14, 10), K.toon(0xffffff), { cast: false, recv: false, outline: 0.1, olc: 0xb9a58c }); m.visible = false; K.scene.add(m); return m; }) : [];
function dust(t, sh) {
  DUST.forEach(m => { m.visible = false; }); let q = 0, bump = 0; if (sh.dust === false) return 0;
  for (const m of MV) { const u = t - m.t - m.d, ch = c.balls[m.who]; if (u < 0 || u > 0.42 || !ch || !ch.root.visible || m.t + m.d < sh.t0) continue; bump = Math.max(bump, 0.16 * m.h * Math.max(0, 1 - u / 0.2)); if (m.h < 0.2) continue;
    for (let j = 0; j < 7 && q < DUST.length; j++) { const d = DUST[q++], a = -0.35 + j / 6 * (Math.PI + 0.7), k = easeOut(clamp(u / 0.42)), rr = ch.R * (0.8 + 0.7 * k), s = ch.R * (0.2 + 0.09 * (j % 3)) * (1 - k * k) * Math.min(1.3, 0.62 + m.h); d.visible = s > 0.01; d.position.set(ch.root.position.x + Math.cos(a) * rr, 0.1 + 0.16 * k * (1 + j % 2), ch.root.position.z + Math.max(0.15, Math.sin(a) * rr * 0.75)); d.scale.set(s * 1.15, s * 0.8, s); d.material.color.set(sh.dust || 0xefe6d6); } }
  return bump;
}
// brightest spot = whoever is talking; it glides from one speaker to the next
let spotOf = (t, sh) => { const at = i => { const l = L[i], ch = l && c.balls[l.who]; if (ch && ch.root.visible) { const h = K.headInfo(ch); return [h.x, h.y, h.r]; } return null; };
  const i = c.lineAt(t), dflt = sh.focus ? (() => { const [x, y] = K.scr(V(...sh.focus)); return [x, y, 230]; })() : null; const A = (i >= 0 && !(sh.focusOnly) && at(i)) || dflt; if (!A) return null;
  const B = (i > 0 && L[i].start - 0.05 > sh.t0 && at(i - 1)) || A, k = smooth(0, 0.24, t - (i >= 0 ? L[i].start - 0.05 : 0)); return A.map((v, j) => K.lerp(B[j], v, k)); };

// framing of a shot at time t, zoom punches included
function frameOf(sh, t) { const k = clamp((t - sh.t0) / (sh.t1 - sh.t0)), e = (sh.ease || K.ease)(k), F = K.lerpFraming(c.F(sh.A), c.F({ ...sh.A, ...(sh.B || {}) }), e);
  for (const p of (sh.punch || [])) { const z = p.z ?? 1.18, d = p.d ?? 99; if (t < p.t) continue; const kin = clamp((t - p.t) / (2 / 30)), kout = smooth(p.t + d, p.t + d + 0.25, t); F.fov = F.fov / (1 + (z - 1) * kin * (1 - kout)); } return F; }
// big words in the middle, one to three at a time, in the talker's colour (EP.caps)
const CAPC = { n: '#FFFFFF', vi: '#FFD23F', cap: '#FF8A8A', ye: '#FF8A7A', et: '#7BE07B', in: '#FFB45C', cn: '#FFE04A', tr: '#FF8F8F', mc: '#FF7A90', id: '#FFFFFF', pl: '#FFC2CC', es: '#FFE02E', br: '#4BE36B', fr: '#6CC0FF', de: '#FFB13B', us: '#FF5468', nl: '#FF8A1E', uk: '#9FC2FF', it: '#5FE08A', ch: '#FFFFFF', be: '#FFE14A', pe: '#FFFFFF', li: '#8FB8FF', au: '#8FD0FF', gun: '#C6E27A', pm: '#FFFFFF', nz: '#FF8F8F', em: '#FFC24A', adm: '#FFE08A', tour: '#FFFFFF', ca: '#FFFFFF', ch2: '#FFB0A0', ie: '#7BE07B', en: '#FF8A7A' };
const CH = L.map(l => { const o = []; let cur = null; l.words.forEach((w, k) => { const n = cur ? (cur.s + ' ' + w).length : 0; if (!cur || cur.n >= 3 || n > 13 || /[.!?,]$/.test(cur.s)) { cur = { s: w, k, n: 1 }; o.push(cur); } else { cur.s += ' ' + w; cur.n++; } }); return o.map(q => ({ s: q.s.replace(/^\.\.\./, '').toUpperCase(), t: l.start + l.wt[q.k], key: q.s.split(' ').some(w => K.isKey(w)) })); });
function drawCaps(t) { const i = c.lineAt(t); if (i < 0) return; const l = L[i]; if (t > l.end - 0.05 && shotAt(t).set !== shotAt(l.end - 0.1).set) return; if (t > l.end + 0.32 || (nextKept(i) < L.length && t >= L[nextKept(i)].start - 0.05)) return; const q = CH[i]; let k = 0; for (let j = 0; j < q.length; j++) if (t >= q[j].t - 0.04) k = j; const w = q[k]; if (t < l.start - 0.04) return;
  const u = clamp((t - w.t + 0.04) / 0.13), z = 1 + 0.34 * (1 - easeOut(u)) + 0.02 * Math.sin(t * 30) * (w.key ? 1 : 0), bb = EP.caps === 'top' && EP.bubble ? EP.bubble(i, shotAt(t), t) || {} : {}, y = bb.yb ? bb.yb - 105 : (EP.capsY ?? 1330); ctx.save(); ctx.translate(W / 2, y); ctx.rotate((i % 2 ? 1 : -1) * 0.022); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; const sz = K.fitFont(w.s, 960, w.key ? 168 : 132); ctx.font = `${sz}px Anton`; const zz = Math.min(z, Math.max(1, 1030 / (ctx.measureText(w.s).width + sz * 0.2))); ctx.scale(zz, zz);
  ctx.lineWidth = sz * 0.2; ctx.strokeStyle = '#150f1c'; ctx.strokeText(w.s, 0, sz * 0.045); ctx.strokeText(w.s, 0, 0); ctx.fillStyle = CAPC[l.who] || CAPC[((PLAN.d3 && PLAN.d3.story && PLAN.d3.story.cast || {})[l.who] || (PLAN.cast || {})[l.who] || {}).flag] || '#fff'; ctx.fillText(w.s, 0, 0); ctx.restore(); }
window.renderAt = function (t, fmt = 'jpeg') {
  const sh = shotAt(t);
  for (const k in SETS) SETS[k].visible = k === sh.set;
  light({ ...SETS[sh.set].userData.light, ...(sh.light || {}) }); K.warm.intensity = 0;
  const k = clamp((t - sh.t0) / (sh.t1 - sh.t0)); const e = (sh.ease || K.ease)(k);
  const F = K.lerpFraming(c.F(sh.A), c.F({ ...sh.A, ...(sh.B || {}) }), e);
  if (sh.snap) { const a = clamp((t - sh.t0 - 2 / 30) / (6 / 30)); F.fov = F.fov / (1.03 - 0.03 * easeOut(a)); }
  // punch-ins on punchlines: snap in over 2 frames, hold, ease back (or hold to the cut)
  for (const p of (sh.punch || [])) { const z = p.z ?? 1.18, d = p.d ?? 99; if (t < p.t) continue;
    const kin = clamp((t - p.t) / (2 / 30)), kout = smooth(p.t + d, p.t + d + 0.25, t); F.fov = F.fov / (1 + (z - 1) * kin * (1 - kout)); }
  const si = SHOTS.indexOf(sh), pv = SHOTS[si - 1], nx = SHOTS[si + 1];
  if (sh.glide && pv && pv.set === sh.set) { const g = easeOut(clamp((t - sh.t0) / 0.24)); if (g < 1) Object.assign(F, K.lerpFraming(frameOf(pv, pv.t1 - 1e-3), F, g)); }
  let whip = 0; if (sh.whip) { const u = clamp((t - sh.t0) / 0.2); whip = 1 - easeOut(u); F.sx = (F.sx ?? 540) + 1500 * whip; } if (nx && nx.whip) { const u = clamp((t - (sh.t1 - 0.1)) / 0.1); if (u > 0) { whip = -u * u; F.sx = (F.sx ?? 540) - 1300 * u * u; } }
  c.now = F;
  let pk = 0; for (const p of (sh.punch || [])) pk = Math.max(pk, (p.kick ?? 0.08) * Math.max(0, 1 - (t - p.t) / 0.25) * (t >= p.t ? 1 : 0));
  K.applyCam(F, (EP.shake ? EP.shake(t, sh) : 0) + pk, t);
  if (M3) { follow(t, sh); if (EP.after) EP.after(t, st, c, sh); const b = dust(t, sh); if (b > 0) K.applyCam({ ...F, sy: (F.sy ?? 960) + 90 * b * Math.cos(t * 70) }, 0, t); }
  else { for (const code in c.balls) { c.balls[code].root.visible = false; c.balls[code]._vis = c.vis(code, t); } EP.pose(t, st, c, sh); }
  // generic acting on top of the episode's poses: breathing, talk bob + rock, emphasis hops with stretch
  if (!M3) for (const code in c.balls) { const ch = c.balls[code]; if (!ch.root.visible || ch.noAct) continue;
    const ph = code.charCodeAt(0) * 0.7 + (code.charCodeAt(1) || 0) * 0.3; const env = c.talk(code, t), em = c.emph(code, t);
    ch.root.position.y += ch.R * (0.045 * env + 0.2 * em);
    const s2 = 1 + 0.016 * Math.sin(t * 2.5 + ph) + 0.035 * env + 0.09 * em;
    ch.sq.scale.y *= s2; ch.sq.scale.x /= Math.sqrt(s2); ch.sq.scale.z /= Math.sqrt(s2);
    ch.sq.rotation.z = (ch.rockBase || 0) + 0.06 * env * Math.sin(t * 6.3 + ph) + 0.012 * Math.sin(t * 1.3 + ph); }
  for (const code in c.balls) { const ch = c.balls[code]; K.blobUnder(ch.blob, ch, ch.floorY || 0); }
  K.drawGL(sh.filter || 'saturate(1.08) contrast(1.04)');
  if (M3 && sh.dark !== 0) { const q = spotOf(t, sh); if (q) K.spotlight(q[0], q[1], q[2], sh.dark ?? 0.42, sh.warm ?? 0.3); }
  K.vignette(M3 ? 0.2 : 0.26);
  if (sh.snow) K.snow(t, sh.snow);
  if (EP.under) EP.under(t, st, c, sh);
  if (Math.abs(whip) > 0.02) { ctx.save(); ctx.globalAlpha = Math.min(0.75, Math.abs(whip) * 1.2); for (let j = 0; j < 26; j++) { const y = (j * 197 + Math.floor(t * 30) * 61) % H, h = 5 + (j * 37) % 26, x = ((j * 331) % 700) - 250; ctx.fillStyle = j % 3 ? 'rgba(255,255,255,0.55)' : 'rgba(134,214,255,0.7)'; ctx.fillRect(x, y, 700 + (j * 83) % 700, h); } ctx.restore(); }
  if (EP.caps) drawCaps(t); else drawLineBubble(t, sh);
  if (EP.overlay) EP.overlay(t, st, c, sh);
  if (EP.flash) { const a = EP.flash(t); if (a > 0) { ctx.fillStyle = `rgba(255,255,255,${a})`; ctx.fillRect(0, 0, W, H); } }
  K.grain(t);
  drawLabel();
  return K.toURL(fmt);
};
window.qaAt = (t) => { renderAt(t, 'none'); const r = {}; for (const code in c.balls) { const ch = c.balls[code]; if (ch.root.visible) { const h = K.headInfo(ch); r[code] = [Math.round(h.x), Math.round(h.y), Math.round(h.r)]; } } return r; };
window.ready = true;

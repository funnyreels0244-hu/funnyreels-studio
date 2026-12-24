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
const c = { K, S, P, THREE, V, L, T, E, balls: {}, SETS };
c.set = (key, name, opts = {}) => { const g = S[name](opts); g.userData.key = key; K.scene.add(g); SETS[key] = g; return g; };
c.ball = (code, o = {}) => { const ch = K.makeBall(code, { ...o, parent: castG }); ch.blob = K.blob(castG); c.balls[o.key || code] = ch; return ch; };
c.add = (parent, obj, x = 0, y = 0, z = 0, ry = 0, s = 1) => { obj.position.set(x, y, z); obj.rotation.y = ry; obj.scale.multiplyScalar(s); parent.add(obj); return obj; };
c.F = (o) => ({ fov: 34, az: 0, el: 4, d: 14.5, sx: 540, sy: 1220, ap: 0.0008, ...o, pivot: Array.isArray(o.pivot) ? V(...o.pivot) : o.pivot });
c.lineAt = t => { let k = -1; for (const l of L) if (t >= l.start - 0.05) k = l.i; return k; };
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
c.S = i => L[i].start; c.EN = i => L[i].end;
c.W = (i, re) => { const l = L[i]; const k = l.words.findIndex(w => re.test(w)); return l.start + l.wt[Math.max(0, k)]; };

if (EP.look) K.setLook(EP.look);
const st = EP.build(c);
const SHOTS = EP.shots(L, E, T, c);
function shotAt(t) { for (const s of SHOTS) if (t >= s.t0 && t < s.t1) return s; return SHOTS[SHOTS.length - 1]; }
function light(Lg) { K.hemi.intensity = Lg.hemi; K.hemi.color.set(Lg.hemiC); K.hemi.groundColor.set(Lg.groundC); K.sun.intensity = Lg.sun; K.sun.color.set(Lg.sunC); K.sun.position.set(5, 11, 8); K.sun.target.position.set(0, 0, -1); if (K.lookV >= 2) { K.hemi.intensity *= 0.86; K.sun.intensity *= 1.16; } }

// one bubble at a time: the current line, words revealed with the voice; held until the next line starts (max end+0.6 s)
function drawLineBubble(t, sh) {
  const i = c.lineAt(t); if (i < 0) return;
  const l = L[i]; if (t > l.end + 0.6) return; if (i + 1 < L.length && t >= L[i + 1].start - 0.05) return;
  if (sh.noBubble && sh.noBubble.includes(i)) return;
  const ch = c.balls[l.who]; const on = ch && ch.root.visible;
  if (!on && t > l.end + 0.05) return;
  const o = { wt: l.wt.map(w => l.start + w), size: 58, ...(EP.bubble ? EP.bubble(i, sh, t) || {} : {}) };
  if (o.skip) return;
  if (!on) { o.tail = false; o.name = o.name || (PLAN.cast[l.who] || {}).name || l.who.toUpperCase(); }
  else o.name = o.name || (PLAN.cast[l.who] || {}).name;
  K.bubble(l.text, on ? ch : null, t, l.start, o);
}
function drawLabel() { ctx.save(); ctx.font = '800 28px Nunito'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = '#000'; ctx.shadowBlur = 4; ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fillText('@funnyreels · ai voices', W / 2, 1876); ctx.restore(); }
c.place = (txt, t, t0, t1, y = 360) => { if (t < t0 || t > t1) return; const a = smooth(t0, t0 + 0.12, t) * (1 - smooth(t1 - 0.12, t1, t)); ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, y); ctx.rotate(-0.03); ctx.font = '62px Anton'; const tw = ctx.measureText(txt).width; ctx.fillStyle = '#f3e6c4'; ctx.strokeStyle = '#3a2a14'; ctx.lineWidth = 8; ctx.beginPath(); ctx.roundRect(-tw / 2 - 34, -52, tw + 68, 104, 12); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#3a2a14'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 4); ctx.restore(); };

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
  let pk = 0; for (const p of (sh.punch || [])) pk = Math.max(pk, (p.kick ?? 0.08) * Math.max(0, 1 - (t - p.t) / 0.25) * (t >= p.t ? 1 : 0));
  K.applyCam(F, (EP.shake ? EP.shake(t, sh) : 0) + pk, t);
  for (const code in c.balls) { c.balls[code].root.visible = false; c.balls[code]._vis = c.vis(code, t); }
  EP.pose(t, st, c, sh);
  // generic acting on top of the episode's poses: breathing, talk bob + rock, emphasis hops with stretch
  for (const code in c.balls) { const ch = c.balls[code]; if (!ch.root.visible || ch.noAct) continue;
    const ph = code.charCodeAt(0) * 0.7 + (code.charCodeAt(1) || 0) * 0.3; const env = c.talk(code, t), em = c.emph(code, t);
    ch.root.position.y += ch.R * (0.045 * env + 0.2 * em);
    const s2 = 1 + 0.016 * Math.sin(t * 2.5 + ph) + 0.035 * env + 0.09 * em;
    ch.sq.scale.y *= s2; ch.sq.scale.x /= Math.sqrt(s2); ch.sq.scale.z /= Math.sqrt(s2);
    ch.sq.rotation.z = (ch.rockBase || 0) + 0.06 * env * Math.sin(t * 6.3 + ph) + 0.012 * Math.sin(t * 1.3 + ph); }
  for (const code in c.balls) { const ch = c.balls[code]; K.blobUnder(ch.blob, ch, ch.floorY || 0); }
  K.drawGL(sh.filter || 'saturate(1.08) contrast(1.04)');
  K.vignette(0.26);
  if (sh.snow) K.snow(t, sh.snow);
  if (EP.under) EP.under(t, st, c, sh);
  drawLineBubble(t, sh);
  if (EP.overlay) EP.overlay(t, st, c, sh);
  if (EP.flash) { const a = EP.flash(t); if (a > 0) { ctx.fillStyle = `rgba(255,255,255,${a})`; ctx.fillRect(0, 0, W, H); } }
  K.grain(t);
  drawLabel();
  return K.toURL(fmt);
};
window.qaAt = (t) => { renderAt(t, 'none'); const r = {}; for (const code in c.balls) { const ch = c.balls[code]; if (ch.root.visible) { const h = K.headInfo(ch); r[code] = [Math.round(h.x), Math.round(h.y), Math.round(h.r)]; } } return r; };
window.ready = true;

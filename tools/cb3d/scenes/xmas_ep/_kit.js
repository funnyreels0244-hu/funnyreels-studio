// _kit.js: one engine for every storyteller video (Dec 25). A video is ONE short text file (stories/<slug>.json, compiled by tools/kit/make.py):
// lines + shots. A shot names a set, who stands where and what they do, what they hold, and a camera word. No new program per video.
// time words: "s" line start, "e" line end, "w3" fourth word, "wMOON" the word MOON, "+.2"/"-.1" after it, "12.s" another line, "T" the end.
import * as K from '../lib/cb_core.js'; import * as O from './_op.js'; import * as Q from './_props.js'; import * as R from './_street.js'; import * as Wr from './_war.js'; import * as X from '../lib/xmas_props.js'; import * as Y from '../lib/sets.js';
import { SETLIB, ITEMLIB, FITS } from './_kitlib.js';
const { THREE, V, clamp, lerp, smooth, ease, easeOut, bump } = K; const INF = 1e6;
const LIB = { ...R, ...Wr, ...Q, ...O, ...X };
const mk = (spec) => { const [n, ...a] = Array.isArray(spec) ? spec : [spec]; const f = ITEMLIB[n] || LIB[n]; if (!f) throw new Error('kit: no item called ' + n); return f(...a); };
let ST, SH, tm;
export default {
  look: 2, motion: 3, caps: 'mid', capsY: 1450, mouth: 1.45,
  build(c) {
    ST = c.D3.story; const s = { items: {}, puff: [] };
    for (const k in ST.sets) { const q = ST.sets[k], [n, o] = Array.isArray(q) ? q : [q, {}]; const f = SETLIB[n] || Y[n]; if (!f) throw new Error('kit: no set called ' + n); const g = f(o || {}); K.scene.add(g); g.userData.key = k; c.SETS[k] = g; for (const [spec, x, y, z, sc, ry] of (o && o.dress) || []) { const m = mk(spec); m.position.set(x, y || 0, z ?? -2); if (sc) m.scale.multiplyScalar(sc); if (ry) m.rotation.y = ry; g.add(m); } }
    for (const k in ST.cast) { const q = ST.cast[k], b = c.ball(q.flag, { key: k, R: q.R || 1 }); for (const f of [].concat(q.fit || [])) { const [n, ...a] = Array.isArray(f) ? f : [f]; const h = FITS[n](b, c, ...a); if (h && h.soft) c.soft(b, h.soft); } }
    s.props = new THREE.Group(); K.scene.add(s.props); for (const k in ST.items || {}) { const m = mk(ST.items[k].make || k); m.visible = false; const w = new THREE.Group(); w.add(m); m.visible = true; w.visible = false; m.scale.multiplyScalar(ST.items[k].s || 1); s.props.add(w); s.items[k] = w; }
    const pool = (n, geo, mat) => Array.from({ length: n }, () => { const m = new THREE.Mesh(geo, mat); m.visible = false; m.castShadow = false; s.props.add(m); return m; });
    s.pools = { crumbs: pool(46, new THREE.IcosahedronGeometry(0.075, 0), K.toon(0xd9a05a)), smoke: pool(40, new THREE.SphereGeometry(1, 14, 10), K.toon(0xf3f1ee)), fire: pool(16, new THREE.SphereGeometry(1, 12, 9), K.glow(0xffb02e)), confetti: pool(40, new THREE.BoxGeometry(0.14, 0.09, 0.02), K.glow(0xffd23f)) };
    return s; },
  shots(L, E, T, c) {
    tm = (e, i) => { if (typeof e === 'number') return e; let m = /^(?:(\d+)\.)?(s|e|T|w(\d+)|w([A-Za-z']+))([+-][\d.]+)?$/.exec(e); if (!m) throw new Error('kit: bad time ' + e); const l = L[m[1] !== undefined ? +m[1] : i], d = +(m[5] || 0); if (m[2] === 'T') return T + d; if (l.drop) return INF; if (m[2] === 's') return l.start + d; if (m[2] === 'e') return l.end + d; const k = m[3] !== undefined ? +m[3] : l.words.findIndex(w => w.toUpperCase().replace(/[^A-Z']/g, '').startsWith(m[4].toUpperCase())); if (k < 0) throw new Error(`kit: line ${i} has no word ${m[4]}`); return l.start + l.wt[Math.min(k, l.wt.length - 1)] + d; };
    SH = ST.shots.map((h, n) => { const t0 = n ? tm(h.at || 's', h.i) - (/^s$/.test(h.at || 's') ? 0.05 : 0) : 0; return { ...h, n, t0 }; });
    SH.forEach((h, n) => { h.t1 = n + 1 < SH.length ? SH[n + 1].t0 : T + 1; });
    return SH.map((h, n) => { const F = camOf(h, n), z = [].concat(h.punch || []);
      return { t0: h.t0, t1: h.t1, set: h.set, k: h, A: F.A, B: F.B, snap: n > 0 && !h.whip, whip: !!h.whip, ease: h.ease === 'late' ? k => smooth(0.5, 0.95, k) : k => k, dust: h.air ? false : undefined, punch: z.map(p => ({ t: tm(p, h.i) - 0.03, z: h.zoom || 1.08 })), light: h.light, focus: h.focus }; }); },
  pose(t, s, c, sh) {
    const h = sh.k, S = c.SETS[h.set]; if (S.userData.update) S.userData.update(t, t - h.t0, h);
    for (const w in s.items) s.items[w].visible = false;
    const P = {}; h._p = P; let j = 0;
    for (const k in h.who || {}) { const a = h.who[k], b = c.balls[k], q = actor(t, h, k, a, c, j++); P[k] = q; b.root.visible = q.on; if (!q.on) continue; K.poseBall(b, { t, ...q.p }); if (q.spin) { b.lean.rotateOnWorldAxis(V(0, 0, 1), q.spin); } }
    for (const k in h.items || {}) { const w = s.items[k]; if (!w) throw new Error('kit: item not listed ' + k); track(t, h, h.items[k], w, P, c); }
    for (const k in s.pools) s.pools[k].forEach(m => { m.visible = false; });
    const used = {}; for (const f of h.puffs || []) puffs(t, h, f, s, P, used, c); },
  after() {}, bubble() { return {}; },
  overlay(t, s, c, sh) {
    const h = sh.k; for (const f of h.over2d || []) if (OVER[f[0]]) OVER[f[0]](t, h, ...f.slice(1));
    for (const [txt, at, o = {}] of h.stamp || []) { const a = tm(at, h.i), b = Math.min(o.until ? tm(o.until, h.i) : INF, h.t1 - 0.04); if (t > a && t < b) K.stamp(txt, t, a, { y: o.y ?? 330, size: 128, rot: o.rot ?? -4, sub: o.sub, col: o.col || '#FFD23F', ...(o.size ? { size: o.size } : {}), ...(o.x ? { x: o.x } : {}) }); }
    for (const [txt, at, x, y, o = {}] of h.pow || []) { const a = tm(at, h.i); K.burst(x, y, (t - a) / 0.55, txt, { s: o.s || 1.2 }); }
    if (h.chip) { const a = clamp((t - h.t0) / 0.15) * (1 - smooth(h.t1 - 0.12, h.t1, t)); K.chip(h.chip, 540, 300, { size: 58, a }); } },
};
// ---------------------------------------------------------------- people
function actor(t, h, k, a, c, j) {
  const R1 = c.balls[k].R, i = h.i, u0 = a.t ? tm(a.t, i) : h.t0, d = a.d ?? 0.8, m = a.do || 'idle', ph = j * 2.1 + (k.charCodeAt(0) % 7), y0 = R1 * 1.0, air = h.air || a.air;
  let [x, z, y] = [a.at[0], a.at[1] ?? 0.6, a.at[2] ?? 0]; const u = t - u0; let hop = 0, lean = 0, spin = 0, on = true, scale = 1, sq;
  const go = a.from ? clamp(u / d) : 1, e = m === 'float' ? ease(go) : m === 'zip' ? easeOut(go) : go;
  if (a.from) { x = lerp(a.from[0], x, e); z = lerp(a.from[1] ?? z, z, e); y = lerp(a.from[2] ?? y, y, e); if (u < 0 && a.wait) on = false; }
  if (a.to) { const v0 = tm(a.to[3] || 's', i), g = clamp((t - v0) / (a.to[4] || 0.8)); x = lerp(x, a.to[0], ease(g)); z = lerp(z, a.to[1], ease(g)); y = lerp(y, a.to[2] || 0, ease(g)); if (g > 0 && g < 1 && !air) { hop += 0.2 * Math.abs(Math.sin(t * 13)); lean += 0.12 * Math.sign(a.to[0] - a.at[0]); } }
  if (m === 'walk' || (a.from && go < 1 && m === 'idle')) { const moving = m === 'walk' && !a.from ? 1 : go < 1 && u >= 0 ? 1 : 0; hop += moving * 0.2 * R1 * Math.abs(Math.sin(t * 12 + ph)); lean += moving * 0.13 * Math.sign(a.from ? x - a.from[0] : 1); }
  if (m === 'run') { hop += 0.26 * R1 * Math.abs(Math.sin(t * 17 + ph)); lean += 0.2 * Math.sign((a.from ? a.at[0] - a.from[0] : 1) || 1); }
  if (m === 'shake') x += 0.05 * Math.sin(t * 47 + ph); if (m === 'rumble') { x += 0.035 * Math.sin(t * 61 + ph); y += 0.03 * Math.sin(t * 53); }
  if (m === 'jump') { const v = (t - u0) / 0.5; if (v > 0) hop += 0.7 * R1 * Math.abs(Math.sin(Math.PI * v)) * (a.d ? 1 : v < 1 ? 1 : 0); }
  if (m === 'party') { hop += 0.35 * R1 * Math.abs(Math.sin(t * 8.5 + ph)); lean += 0.16 * Math.sin(t * 8.5 + ph); }
  if (m === 'pop') { const v = clamp(u / 0.28); y += -2.4 * R1 * (1 - easeOut(v)); if (u > 0.28) hop += 0.12 * Math.max(0, K.settle(t, u0 + 0.28, 18, 7)); }
  if (m === 'drop') { const v = clamp(u / 0.35); y += 7 * (1 - v * v); if (v >= 1) hop += 0.18 * Math.abs(K.settle(t, u0 + 0.35, 14, 7)); }
  if (m === 'lean') lean += 0.16 * smooth(0, 0.4, u) * (a.dir || 1); if (m === 'nod') hop -= 0.07 * Math.max(0, Math.sin(t * 9)); if (m === 'spin') spin = u * (a.v || 1.4);
  if (m === 'leap') { const v = clamp(u / d); y += (a.h ?? 2.6) * 4 * v * (1 - v); spin = (a.flip ? Math.PI * 2 * v * -Math.sign((a.at[0] - (a.from || a.at)[0]) || 1) : 0); lean += 0.25 * (1 - v) * Math.sign(a.at[0] - (a.from || a.at)[0]); if (v >= 1) hop += 0.2 * Math.abs(K.settle(t, u0 + d, 16, 6)); }
  if (m === 'tug') { const w = Math.sin(t * 9.5); x += 0.3 * w; lean += 0.24 * (a.dir || 1) + 0.12 * w; hop += 0.1 * Math.abs(Math.sin(t * 19 + ph)); }
  if (m === 'chase') { hop += 0.34 * R1 * Math.abs(Math.sin(t * 15 + ph)); lean += 0.24 * (a.dir || 1) + 0.06 * Math.sin(t * 15 + ph); x += 0.13 * Math.sin(t * 2.7 + ph); }
  if (m === 'rage') { hop += 0.42 * R1 * Math.abs(Math.sin(t * 11)); lean += 0.2 * Math.sin(t * 22); }
  if (m === 'pant') { hop -= 0.06 * (1 + Math.sin(t * 8)); lean += 0.12 + 0.04 * Math.sin(t * 4); }
  if (m === 'sag') lean += 0.05 * Math.sin(t * 2) + 0.1;
  if (air) { y += 0.14 * Math.sin(t * 1.35 + ph); x += 0.07 * Math.sin(t * 0.9 + ph * 1.3); lean += 0.09 * Math.sin(t * 1.05 + ph); }
  let mood = a.mood || 'neutral', mood2, mk1 = 0; for (const [mm, at] of a.then || []) { if (t >= tm(at, i) - 0.03) mood = mm; }
  let look = { x: 0.2 * Math.sin(t * 0.9 + ph), y: 0 }; const lk = typeof a.look === 'object' && !Array.isArray(a.look) ? Object.entries(a.look).filter(([at]) => at === '0' || t >= tm(at, i)).pop()[1] : a.look;
  if (Array.isArray(lk)) look = { x: lk[0], y: lk[1] }; else if (lk === 'around') look = { x: 0.8 * Math.sin(t * 2.3 + ph), y: 0.15 * Math.sin(t * 1.7) }; else if (lk === 'up') look = { x: 0.1, y: 0.9 }; else if (lk === 'down') look = { x: 0.1, y: -0.8 }; else if (lk === 'left') look = { x: -0.85, y: 0 }; else if (lk === 'right') look = { x: 0.85, y: 0 }; else if (typeof lk === 'string' && lk !== 'cam') { const q = (h.who || {})[lk], it = (h.items || {})[lk]; let tx, ty; if (q) { tx = q.to && t > tm(q.to[3] || 's', i) ? q.to[0] : q.at[0]; ty = (q.at[2] || 0); } else if (it) { const p = at(it, t, h, h._p, c); tx = p[0]; ty = p[1] - 1; } else { tx = 0; ty = 0; } look = { x: clamp((tx - x) / 1.6, -0.9, 0.9), y: clamp((ty - y) / 1.6, -0.8, 0.8) }; }
  const talk = c.talk(k, t), bl = c.blink(t, [0, 1, 2, 3].map(n => h.t0 + 0.9 + ph * 0.13 + n * 2.6));
  return { on: on && !a.hide, spin, x, y: y + hop + R1, z, p: { x, z, y, hop, lean, mood, talk, look, blink: bl, scale } }; }
// ---------------------------------------------------------------- things. path = [[time, where, {rot, s}], ...]; where = [x,y,z] | "yo" held in front | "yo.L" "yo.R" beside | "yo.pocket" tucked away | "yo.top" on the head
function spot(w, P, c) { if (Array.isArray(w)) return [w[0], w[1], w[2] ?? 0.8, 1]; const [k, pl] = w.split('.'), q = P[k]; if (!q) return [0, -20, 0, 0]; const r = c.balls[k].R; const o = { undefined: [0.55, -0.3, 1.25, 1], L: [-1.45, 0.0, 0.9, 1], R: [1.45, 0.0, 0.9, 1], pocket: [0.35, -0.72, 0.8, 0.12], top: [0, 1.25, 0.2, 1], mouth: [0, -0.42, 1.3, 1] }[pl]; return [q.x + o[0] * r, q.y + o[1] * r, q.z + o[2] * r, o[3]]; }
function at(it, t, h, P, c) { const p = it.path || [[0, it.at || [0, 1, 1]]]; let n = 0; for (let j = 0; j < p.length; j++) if (t >= (j ? tm(p[j][0], h.i) : -1)) n = j; const A = spot(p[n][1], P, c), a = p[n][2] || {}; let r = [...A], ro = a.rot || 0, sc = (a.s ?? 1);
  if (n > 0) { const t0 = tm(p[n][0], h.i), d = a.d ?? 0.35, k = clamp((t - t0) / d), B = spot(p[n - 1][1], P, c), b = p[n - 1][2] || {}; if (k < 1) { const e = a.lin ? k : ease(k); r = A.map((v, j) => lerp(B[j], v, e)); if (a.arc) r[1] += a.arc * Math.sin(Math.PI * k); ro = lerp(b.rot || 0, ro, e); sc = lerp(b.s ?? 1, sc, e); } } r[3] *= sc; return [...r, ro]; }
function track(t, h, it, w, P, c) { const [x, y, z, s, ro] = at(it, t, h, P, c); w.visible = s > 0.13 && (!it.from || t >= tm(it.from, h.i)) && (!it.until || t < tm(it.until, h.i)); const air = h.air && !it.still, ph = x; w.position.set(x + (air ? 0.05 * Math.sin(t * 1.1 + ph) : 0), y + (air ? 0.08 * Math.sin(t * 1.6 + ph) : 0), z); w.scale.setScalar(Math.max(0.001, s)); if (it.tug) w.position.x += 0.3 * Math.sin(t * 9.5); if (it.run) { w.position.y += 0.3 * Math.abs(Math.sin(t * 15)); } w.rotation.set(it.rx || 0, (it.ry || 0) + (it.turn || 0) * t + (air ? 0.25 * Math.sin(t * 0.8) : 0), ro + (it.wob ?? (air ? 0.18 : 0.04)) * Math.sin(t * 2.1 + ph)); if (it.shake && t > tm(it.shake, h.i)) w.position.x += 0.04 * Math.sin(t * 60); w.children[0].userData.update && w.children[0].userData.update(t, it.v ? (t > tm(it.v, h.i) ? 1 : 0) : 0); }
// ---------------------------------------------------------------- crumbs, smoke, fire, confetti: ["crumbs", time, where, {n, spread, v}]
function puffs(t, h, [kind, when, w, o = {}], s, P, used, c) { const pool = s.pools[kind], t0 = tm(when, h.i), u = t - t0; if (u < 0) return; const n = o.n || 18, r = K.rng((o.seed || 7) + h.n), p = spot(w, P, c), sp = o.spread || 1; let q = used[kind] || 0;
  for (let j = 0; j < n && q < pool.length; j++) { const m = pool[q++], a = r() * 6.283, b = r(), e = r(), f = r(); m.visible = true;
    if (kind === 'crumbs') { const k = 1 - Math.exp(-u * (0.7 + b)), l = sp * (0.6 + 1.7 * e) * k; m.position.set(p[0] + Math.cos(a) * l * 1.1, p[1] + Math.sin(a) * l * (h.air ? 1.25 : 0.6) - (h.air ? 0 : 2.2 * u * u * 0.6) + 0.06 * Math.sin(t * 2 + j), p[2] + 0.5 * (f - 0.3) * k + 0.1); m.rotation.set(t * 1.5 + j, t + j, 0); m.scale.setScalar((0.7 + 1.5 * f) * Math.min(1, u * 8)); }
    else if (kind === 'smoke' || kind === 'fire') { const life = o.life || (kind === 'fire' ? 0.35 : 1.3), v = ((u / life) + j / n) % 1; if (o.once && u > life + 0.2) { m.visible = false; continue; } if (u < life * (j / n) && !o.full) { m.visible = false; continue; } const g = kind === 'fire' ? 0.7 * (1 - v) : 0.25 + 1.0 * v; m.position.set(p[0] + (b - 0.5) * sp * (0.4 + 2.6 * v) * (kind === 'fire' ? 0.3 : 1), p[1] - (o.down ?? 0.4) - (kind === 'fire' ? 1.3 * v : 0.5 * v) + 0.4 * f, p[2] + (e - 0.5) * 1.2); m.scale.setScalar(g * (o.s || 0.6) * (0.7 + 0.6 * f) * (1 - smooth(0.75, 1, v))); }
    else { const v = u * (1.6 + e); m.position.set(p[0] + Math.cos(a) * sp * 2.2 * (1 - Math.exp(-u * 3)), p[1] + 2.4 * b * (1 - Math.exp(-u * 4)) - 0.9 * v * v * 0.35, p[2] + (f - 0.5)); m.rotation.set(t * 9 + j, t * 7, j); m.scale.setScalar(1.2); } } used[kind] = q; }
const OVER = { rain: t => { const x = K.ctx; x.save(); x.strokeStyle = 'rgba(210,222,255,.45)'; x.lineCap = 'round'; for (let i = 0; i < 110; i++) { const q = (i * 0.6180339) % 1, z = 0.5 + ((i * 0.377) % 1), v = (t * (1.9 + z) + (i * 0.7548) % 1) % 1, a = q * 1300 - 60 - v * 130, b = v * 2100 - 90; x.lineWidth = 2.2 * z; x.beginPath(); x.moveTo(a, b); x.lineTo(a - 4 * z, b + 46 * z); x.stroke(); } x.restore(); },
  zoom: (t, h, at0) => { const u = t - tm(at0 || 's', h.i); if (u < 0) return; const x = K.ctx; x.save(); x.strokeStyle = 'rgba(255,255,255,.35)'; for (let i = 0; i < 46; i++) { const a = i * 2.39, v = ((t * 1.7 + i * 0.618) % 1), r = 420 + 900 * v; x.lineWidth = 3 + 5 * v; x.beginPath(); x.moveTo(540 + Math.cos(a) * r, 850 + Math.sin(a) * r * 1.4); x.lineTo(540 + Math.cos(a) * (r + 150 * v), 850 + Math.sin(a) * (r + 150 * v) * 1.4); x.stroke(); } x.restore(); } };
// ---------------------------------------------------------------- cameras: "wide", "two", "close yo", "low", or [word, {anything to override}]
function camOf(h, n) { const [w0, o = {}] = Array.isArray(h.cam) ? h.cam : [h.cam || 'two']; const [w, tgt] = w0.split(' '), who = h.who || {}, ks = tgt ? [tgt] : Object.keys(who).filter(k => !who[k].bg); const px = k => who[k].to ? (who[k].at[0] + who[k].to[0]) / 2 : who[k].at[0]; const xs = ks.length ? ks.map(px) : [0], a = Math.min(...xs), b = Math.max(...xs), y = ks.length ? ks.reduce((q, k) => q + (who[k].at[2] || 0), 0) / ks.length : 0.6, z = ks.length ? Math.max(...ks.map(k => who[k].at[1] ?? 0.6)) : 0, s = n % 2 ? 1 : -1, rr = ST.cast[ks[0]]?.R || 1;
  const d = { wide: (b - a + 4.4) / 0.33 + 1.5, two: (b - a + 2.7) / 0.33, close: 8.6 * rr + 0.6, mid: 11.6 * rr }[w] ?? 14; // everything in the shot must fit: people and things (a thing thrown in from far away does not count)
  const box = ks.map(k => [px(k) - 1.2 * (ST.cast[k]?.R || 1), px(k) + 1.2 * (ST.cast[k]?.R || 1), who[k].at[1] ?? 0.6]); for (const k in h.items || {}) { const it = h.items[k], m = 0.72 * (ST.items[k]?.w || 1); for (const [q, sc] of it.path ? it.path.map(e => [e[1], (e[2] || {}).s ?? 1]) : [[it.at || [0, 1, 1], 1]]) if (Array.isArray(q) && Math.abs(q[0]) < 4 && q[1] > -0.6 && q[1] < 5.5 && sc < 3) box.push([q[0] - m * sc, q[0] + m * sc, q[2] ?? 0.8]); }
  let cx = (a + b) / 2, D = Math.max(d, 8.4); if (box.length && !o.pivot) { const lo = Math.min(...box.map(q => q[0])), hi = Math.max(...box.map(q => q[1])), pz = z * 0.6; const need = c0 => Math.max(...box.map(q => Math.max(c0 - q[0], q[1] - c0) / 0.158 + (q[2] - pz))); if (need(cx) * (h.push ?? 0.93) > D * 0.93) { cx = (lo + hi) / 2; D = Math.max(D, need(cx) / (h.push ?? 0.93)); } }
  const A = { az: s * (w === 'close' ? 4 : 2.5), el: w === 'wide' ? 4.5 : 3, sy: w === 'close' ? 800 : 860, d: D, pivot: [cx, y + (w === 'wide' ? 1.55 : 1.3) * rr, z * 0.6], ...o.A, ...pick(o) }; // the caption sits at y 1450: nobody's feet go under it
  for (const k in who) { if (who[k].bg || (who[k].at[1] ?? 0.6) < -1.4) continue; const y0 = Math.min(who[k].at[2] || 0, who[k].to ? who[k].to[2] || 0 : 9), dd = A.d * Math.min(1, h.push ?? 0.93) - ((who[k].at[1] ?? 0.6) - A.pivot[2]), low = A.sy + (A.pivot[1] - y0) * 3140 / dd; if (low > 1375 && y0 > -0.5 && !o.keep) A.sy -= low - 1375; }
  const B = { d: A.d * (h.push ?? 0.93), ...(o.B || {}) }; return { A, B }; }
const pick = o => { const q = {}; for (const k of ['az', 'el', 'sy', 'd', 'pivot', 'sx', 'roll', 'fov']) if (k in o) q[k] = o[k]; return q; };

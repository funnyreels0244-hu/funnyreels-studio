// xmas_preview.js — scene driver for the Christmas-week preview (and the base for the full videos).
// plan.json: { scene:'xmas_preview', total, fps, clips:[{t0,t1,kind:'card'|'shot'|'intro'|'outro', id, card:{...}}] }
// Each shot id is defined in scenes/xmas/<day>.js as { set:[builder, opts], build(c), cam(t,st,c), pose(t,st,c), overlay(t,st,c) }.
// Sets come from lib/sets.js, props from lib/xmas_props.js, balls/faces/overlays from lib/cb_core.js.
import * as K from './lib/cb_core.js';
import * as S from './lib/sets.js';
import * as P from './lib/xmas_props.js';
import MON from './xmas/mon.js';
import TUE from './xmas/tue.js';
import WED from './xmas/wed.js';
import THU from './xmas/thu.js';
import FRI from './xmas/fri.js';
import SAT from './xmas/sat.js';
import TEASER from './xmas/teaser.js';
const { THREE, V, ctx, W, H } = K;

const qs = new URLSearchParams(location.search);
const PLAN = await (await fetch(qs.get('plan'))).json();
const DEFS = { ...MON, ...TUE, ...WED, ...THU, ...FRI, ...SAT, ...TEASER };

const SETS = {};
function getSet(spec) {
  const [name, opts = {}] = spec; const key = name + JSON.stringify(opts);
  if (!SETS[key]) { SETS[key] = S[name](opts); K.scene.add(SETS[key]); }
  return SETS[key];
}
// helpers handed to every shot
function makeCtx(g) {
  const c = { K, S, P, THREE, V, g, balls: [] };
  c.ball = (code, o = {}) => { const ch = K.makeBall(code, { ...o, parent: g }); ch.blob = K.blob(g); c.balls.push(ch); return ch; };
  c.F = (o) => ({ fov: 34, az: 0, el: 8, d: 14, sx: 540, sy: 1100, ap: 0.0008, ...o, pivot: Array.isArray(o.pivot) ? V(...o.pivot) : o.pivot, focus: o.focus ? (Array.isArray(o.focus) ? V(...o.focus) : o.focus) : undefined });
  c.move = (A, B, t, dur, e = K.ease) => K.lerpFraming(c.F(A), c.F({ ...A, ...B }), e(K.clamp(t / dur)));
  c.add = (obj, x = 0, y = 0, z = 0, ry = 0, s = 1) => { obj.position.set(x, y, z); obj.rotation.y = ry; obj.scale.multiplyScalar(s); g.add(obj); return obj; };
  c.talk = (t, t0, text, wps = 3.4) => K.talkAmt(t, t0, text, wps);
  c.blink = (t, list) => { let b = 0; for (const t0 of list) b = Math.max(b, K.bump(t, t0, 0.16)); return b; };
  c.look = (ch, target) => { if (!target) return { x: 0, y: 0 }; const a = K.headInfo(ch), b = target.isVector3 ? { x: K.scr(target)[0], y: K.scr(target)[1] } : K.headInfo(target); return { x: K.clamp((b.x - a.x) / 300, -1, 1), y: K.clamp(-(b.y - a.y) / 400, -0.6, 0.6) }; };
  c.facing = (ch, target, amt = 0.5) => { if (!target) return 0; const a = ch.root.getWorldPosition(new THREE.Vector3()), b = target.isVector3 ? target : target.root.getWorldPosition(new THREE.Vector3()); const right = V(1, 0, 0).applyQuaternion(K.camera.quaternion); return K.clamp(b.clone().sub(a).dot(right), -1, 1) * amt; };
  return c;
}
const BUILT = {};
function getShot(id) {
  if (BUILT[id]) return BUILT[id];
  const def = DEFS[id]; if (!def) throw new Error('no shot ' + id);
  const g = new THREE.Group(); K.scene.add(g);
  const c = makeCtx(g); c.set = def.set ? getSet(def.set) : null;
  const st = def.build ? def.build(c) || {} : {};
  return (BUILT[id] = { def, g, c, st });
}
function light(L) {
  K.hemi.intensity = L.hemi; K.hemi.color.set(L.hemiC); K.hemi.groundColor.set(L.groundC);
  K.sun.intensity = L.sun; K.sun.color.set(L.sunC); K.sun.position.set(5, 11, 8); K.sun.target.position.set(0, 0, -1);
}

// ------------------------------------------------------------ title card (2D only, no GL)
const CATS = { 1: 'CHRISTMAS HISTORY', 2: 'CHRISTMAS COURTROOM', 3: '"WHAT IF...?" SERIES' };
function drawCard(card, lt, dur) {
  const gr = ctx.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#0f3d2a'); gr.addColorStop(0.55, '#14452f'); gr.addColorStop(1, '#5a1018');
  ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.globalAlpha = 0.08; ctx.fillStyle = '#fff'; for (let i = 0; i < 14; i++) ctx.fillRect(0, i * 140 + ((lt * 200) % 140), W, 40); ctx.restore();
  K.snow(lt + 3, 0.8, 90);
  const k = K.easeOut(K.clamp(lt / 0.18));
  K.chip(`${card.day}  ·  ${card.n}/3`, W / 2, 640, { bg: '#FFD23F', size: 64, s: 0.7 + 0.3 * k });
  ctx.save(); ctx.globalAlpha = k; ctx.font = '44px Anton'; ctx.fillStyle = '#ffe9a8'; ctx.textAlign = 'center'; ctx.fillText(CATS[card.n] || '', W / 2, 770); ctx.restore();
  K.hookText(card.lines, { y: 900, size: 92, pop: 0.9 + 0.1 * k });
  ctx.save(); ctx.font = '40px Anton'; ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.textAlign = 'center'; ctx.fillText('START  ▸  END', W / 2, 1380); ctx.restore();
}

// preview v2 stickers: day sticker slides in, episode counter, opening sticker (no full-screen cards)
function drawTags(tg, k) {
  if (tg.counter) { ctx.save(); ctx.font = '40px Anton'; const tw = ctx.measureText(tg.counter).width; const x = 1040 - tw - 40, y = 300; ctx.fillStyle = 'rgba(20,14,24,0.78)'; ctx.beginPath(); ctx.roundRect(x - 18, y - 30, tw + 36, 60, 30); ctx.fill(); ctx.fillStyle = '#fff'; ctx.textBaseline = 'middle'; ctx.fillText(tg.counter, x, y + 2); ctx.restore(); }
  if (tg.day) { const a = K.smooth(0, 0.12, k) * (1 - K.smooth(1.15, 1.35, k)); if (a > 0) { const sl = K.easeOut(K.clamp(k / 0.22)); ctx.save(); ctx.globalAlpha = a; ctx.translate(-420 * (1 - sl), 0); K.chip(tg.day, 250, 650, { bg: '#D6262E', fg: '#fff', size: 52, rot: -0.05, s: 1 + 0.08 * Math.sin(Math.PI * K.clamp(k / 0.3)) }); ctx.restore(); } }
  if (tg.sticker) { const a = 1 - K.smooth(1.3, 1.5, k); if (a > 0) K.chip(tg.sticker, 540, 650, { bg: '#FFD23F', size: 46, a, rot: 0.03 }); }
}
let LAST = null;
window.renderAt = function (t, fmt = 'jpeg') {
  const clip = PLAN.clips.find(c => t >= c.t0 && t < c.t1) || PLAN.clips[PLAN.clips.length - 1];
  const lt = t - clip.t0 + (clip.off || 0), dur = clip.t1 - clip.t0 + (clip.off || 0);
  if (clip.kind === 'card') { drawCard(clip.card, lt, dur); return K.toURL(fmt); }
  const S0 = getShot(clip.id); const { def, g, c, st } = S0;
  K.VO.list = clip.voices || null;
  if (def.twoD) { for (const id in BUILT) BUILT[id].g.visible = false; def.overlay(lt, st, c, dur); K.grain(lt); return K.toURL(fmt); }
  for (const k in SETS) SETS[k].visible = SETS[k] === c.set;
  for (const id in BUILT) BUILT[id].g.visible = BUILT[id] === S0;
  if (c.set) light({ ...c.set.userData.light, ...(def.light || {}) }); else light({ hemi: 1.5, hemiC: 0xfff0dc, groundC: 0x5e4a5c, sun: 2.4, sunC: 0xffdcb4, ...(def.light || {}) });
  K.warm.intensity = 0;
  const cm = def.cam(lt, st, c, dur);
  K.applyCam(cm.F || cm, cm.shake || 0, lt);
  if (def.pose) def.pose(lt, st, c, dur);
  for (const ch of c.balls) K.blobUnder(ch.blob, ch, ch.floorY || 0);
  K.drawGL(def.filter || 'saturate(1.08) contrast(1.04)');
  K.vignette(def.vig ?? 0.26);
  if (def.snow) K.snow(lt + (def.snowT || 0), def.snow);
  if (def.overlay) def.overlay(lt, st, c, dur);
  if (def.flash) { const a = def.flash(lt); if (a > 0) { ctx.fillStyle = `rgba(255,255,255,${a})`; ctx.fillRect(0, 0, W, H); } }
  if (clip.tags) drawTags(clip.tags, t - clip.t0);
  K.grain(lt);
  return K.toURL(fmt);
};
window.ready = true;

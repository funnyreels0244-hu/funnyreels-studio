// Teaser pieces: intro card (3D, "CHRISTMAS 2026"), slam cards (2D) and the channel shout-out end card (3D).
// Text stays inside the safe area (y 300..1350); faces sit in the middle.
import * as K from '../lib/cb_core.js';
import * as P from '../lib/xmas_props.js';
const { V, clamp, smooth, easeOut, bump, ctx, W, H } = K;

function rays(t, c1 = '#b3121e', c2 = '#8e0d17') {
  ctx.fillStyle = c2; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, H * 0.45); ctx.rotate(t * 0.35); ctx.fillStyle = c1;
  for (let i = 0; i < 16; i++) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 2000, i * Math.PI / 8, i * Math.PI / 8 + Math.PI / 16); ctx.closePath(); ctx.fill(); }
  ctx.restore();
  const vg = ctx.createRadialGradient(W / 2, H * 0.45, 100, W / 2, H * 0.45, H * 0.75); vg.addColorStop(0, 'rgba(255,220,140,0.25)'); vg.addColorStop(1, 'rgba(30,0,4,0.55)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
}
function ornament(x, y, r, col, t) { ctx.save(); ctx.translate(x, y + Math.sin(t * 3 + x) * 8); ctx.fillStyle = col; ctx.strokeStyle = '#1A1420'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#FFD23F'; ctx.fillRect(-r * 0.3, -r - 14, r * 0.6, 16); ctx.strokeRect(-r * 0.3, -r - 14, r * 0.6, 16); ctx.fillStyle = 'rgba(255,255,255,0.55)'; ctx.beginPath(); ctx.ellipse(-r * 0.35, -r * 0.35, r * 0.22, r * 0.14, -0.6, 0, 7); ctx.fill(); ctx.restore(); }
function slam(lines, t, { sub = null, col = '#FFD23F' } = {}) {
  rays(t);
  K.snow(t + 5, 0.85, 110);
  ornament(170, 1180, 54, '#2f7d3a', t); ornament(910, 1230, 48, '#2156B0', t); ornament(250, 470, 40, '#FFD23F', t); ornament(860, 420, 44, '#2f7d3a', t);
  const k = clamp(t * 30 / 4), s = K.lerp(2.3, 1, easeOut(k)) * (1 + 0.04 * Math.sin(Math.PI * clamp((t - 0.13) * 6)));
  K.hookText(lines, { y: 820, size: 150, pop: s, hi: col });
  if (sub) K.chip(sub, W / 2, 1110, { bg: '#fff', size: 52, a: smooth(0.12, 0.22, t), s: 0.8 + 0.2 * easeOut(clamp((t - 0.12) / 0.12)) });
}
function cast(c, codes, R = 0.95) { return codes.map(cd => { const b = c.ball(cd, { R }); K.santaHat(b); return b; }); }

export default {
  tz_intro: {
    set: ['snowField', {}],
    build(c) {
      const tree = c.add(P.xmasTree(5.5), 0, 0, -4.5);
      const balls = cast(c, ['us', 'de', 'jp', 'uk', 'fr'], 0.82);
      const gifts = [c.add(P.present(0.8, 0xd6262e), -1.3, 0, -3.2), c.add(P.present(0.7, 0x2156b0, 0xf7f5f0), 1.4, 0, -3.0), c.add(P.present(0.6, 0x2f7d3a), 0.6, 0, -2.6)];
      return { tree, balls };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 1.3, -0.4], az: -6, el: 6, d: 20.0, sy: 1130 }, { az: 4, d: 18.6 }, t, 1.8) }),
    pose(t, st, c) {
      st.balls.forEach((b, i) => { const x = (i - 2) * 1.3, z = 0.6 - Math.abs(i - 2) * 0.7; const t0 = -0.12 + i * 0.09; const h = bump(t, t0, 0.42); const land = K.settle(t, t0 + 0.42, 22, 7);
        K.poseBall(b, { x, z, hop: 1.0 * h, sq: 0.18 * h - 0.14 * land, mood: 'happy', t, look: { x: -(i - 2) * 0.3, y: 0.2 } }); });
      if (st.tree.userData.star) st.tree.userData.star.rotation.y = t * 2;
    },
    overlay(t, st, c) {
      const k = easeOut(clamp((t + 0.15) / 0.3));
      ctx.save(); ctx.globalAlpha = 1; ctx.font = '50px Anton'; ctx.textAlign = 'center'; ctx.lineJoin = 'round'; ctx.lineWidth = 12; ctx.strokeStyle = '#111'; ctx.strokeText('FUNNYREELS PRESENTS', W / 2, 345); ctx.fillStyle = '#fff'; ctx.fillText('FUNNYREELS PRESENTS', W / 2, 345); ctx.restore();
      K.hookText(['CHRISTMAS', '*2026*'], { y: 480, size: 190, pop: 0.85 + 0.15 * k, hi: '#FFD23F' });
    },
    snow: 0.9,
  },
  tz_slam1: { twoD: true, overlay: t => slam(['CHRISTMAS', '*WEEK*'], t, { sub: '18 NEW EPISODES' }) },
  tz_slam2: { twoD: true, overlay: t => slam(['3 A DAY', '*ALL WEEK*'], t, { sub: 'HISTORY · COURT · WHAT IF' }) },
  tz_slam3: { twoD: true, overlay: t => slam(['STARTS', '*MONDAY*'], t, { sub: 'DEC 21' }) },
  tz_outro: {
    set: ['snowField', {}],
    build(c) {
      const tree = c.add(P.xmasTree(6.0), 0, 0, -5.5);
      const balls = cast(c, ['tr', 'se', 'us', 'de', 'jp', 'uk', 'it'], 0.85);
      const kr = c.ball('krampus', { R: 0.7 }); K.horns(kr); K.tongue(kr);
      const goat = c.add(P.strawGoat(0.42), 3.6, 0, -3.8, -0.5);
      const gifts = [c.add(P.present(0.8, 0xd6262e), -2.2, 0, -3.4), c.add(P.present(0.7, 0x2156b0, 0xf7f5f0), 2.0, 0, -3.0), c.add(P.present(0.6, 0x2f7d3a), -1.0, 0, -2.6)];
      return { tree, balls, kr };
    },
    cam: (t, st, c) => ({ F: c.move({ pivot: [0, 0.85, -0.2], az: 3, el: 5, d: 16.5, sy: 960 }, { az: -3, d: 15.4 }, t, 3.4) }),
    pose(t, st, c) {
      st.balls.forEach((b, i) => { const a = (i - 3); const x = a * 1.3, z = 0.5 - Math.abs(a) * 0.5 - (i % 2) * 0.3;
        K.poseBall(b, { x, z, hop: 0.35 * Math.abs(Math.sin(t * 5 + i * 0.9)), mood: i % 3 === 1 ? 'laugh' : 'happy', t, look: { x: -a * 0.25, y: 0.2 }, blink: c.blink(t, [1.2 + i * 0.3]) }); });
      K.poseBall(st.kr, { x: -3.6, z: -2.0, hop: 0.3 * Math.abs(Math.sin(t * 6)), mood: 'happy', t, look: { x: 0.6, y: 0.2 } });
      if (st.tree.userData.star) st.tree.userData.star.rotation.y = t * 2;
    },
    overlay(t, st, c) {
      const k = easeOut(clamp(t / 0.3));
      K.hookText(['FUNNY*REELS*'], { y: 420, size: 172, pop: 0.8 + 0.2 * k + 0.02 * Math.sin(t * 4), hi: '#FFD23F' });
      ctx.save(); ctx.globalAlpha = smooth(0.15, 0.35, t); ctx.font = '58px Anton'; ctx.textAlign = 'center'; ctx.lineJoin = 'round'; ctx.lineWidth = 13; ctx.strokeStyle = '#111';
      ctx.strokeText('CHRISTMAS WEEK · STARTS MONDAY', W / 2, 560); ctx.fillStyle = '#fff'; ctx.fillText('CHRISTMAS WEEK · STARTS MONDAY', W / 2, 560); ctx.restore();
      const ka = clamp((t - 0.45) / 0.2);
      K.chip("FOLLOW SO YOU DON'T MISS IT", W / 2, 1365, { bg: '#FFD23F', size: 56, a: ka, s: 0.7 + 0.3 * easeOut(ka) + 0.03 * Math.sin(t * 7) });
      const kb = clamp((t - 0.8) / 0.2);
      if (kb > 0) { ctx.save(); ctx.globalAlpha = kb; ctx.font = '66px Anton'; ctx.textAlign = 'center'; ctx.lineWidth = 14; ctx.strokeStyle = '#111'; ctx.lineJoin = 'round'; ctx.strokeText('STAY TUNED', W / 2 - 30, 1250); ctx.fillStyle = '#fff'; ctx.fillText('STAY TUNED', W / 2 - 30, 1250);
        const tx = W / 2 + 175, ty = 1226; ctx.fillStyle = '#2f7d3a'; ctx.strokeStyle = '#111'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(tx, ty - 50); ctx.lineTo(tx + 34, ty + 18); ctx.lineTo(tx - 34, ty + 18); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#FFD23F'; K.starPath(ctx, tx, ty - 54, 14); ctx.fillStyle = '#7a4a22'; ctx.fillRect(tx - 7, ty + 18, 14, 14); ctx.restore(); }
    },
    snow: 0.9,
  },
};

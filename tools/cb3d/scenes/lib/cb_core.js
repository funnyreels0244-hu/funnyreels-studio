// cb_core.js — shared Funnyreels 3D core (renderer, toon look, outlines, flags, country balls, faces,
// camera solver, 2D overlays). Ported from scenes/garage_court.js (the approved bestcars2 look) and made
// generic so every new scene (Christmas week and later) imports it instead of copying 1300 lines.
// Text safe zone for Shorts/Reels/Stories: keep text between y 290 and y 1530 (out of top 15% / bottom 20%).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
export { THREE };

export const W = 1080, H = 1920;
export const SAFE_TOP = 290, SAFE_BOT = 1530;
for (const [fam, url, wt] of [['Anton', '/web/Anton-Regular.ttf', '400'], ['Nunito', '/web/nunito-latin-900-normal.woff2', '900']]) {
  const f = new FontFace(fam, `url(${url})`, { weight: wt }); await f.load(); document.fonts.add(f);
}

// ------------------------------------------------------------ renderer
export const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
export const out = document.createElement('canvas'); out.width = W; out.height = H;
export const ctx = out.getContext('2d');
document.body.appendChild(out);
export const scene = new THREE.Scene();
export const camera = new THREE.PerspectiveCamera(34, W / H, 0.1, 300);
const rt = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
export const composer = new EffectComposer(renderer, rt); composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
export const bokeh = new BokehPass(scene, camera, { focus: 10, aperture: 0.001, maxblur: 0.006 });
composer.addPass(bokeh);
composer.addPass(new OutputPass());
export const hemi = new THREE.HemisphereLight(0xfff0dc, 0x5e4a5c, 1.55); scene.add(hemi);
export const sun = new THREE.DirectionalLight(0xffdcb0, 2.45);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12, near: 1, far: 60 });
sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.03;
scene.add(sun); scene.add(sun.target);
export const warm = new THREE.PointLight(0xffa64a, 0, 12, 1.6); scene.add(warm);   // practical light (fireplace, lamps)

// ------------------------------------------------------------ helpers
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const ease = k => k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
export const easeOut = k => 1 - Math.pow(1 - k, 3);
export const smooth = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k); };
export const nz = (t, s) => Math.sin(t * 1.7 + s) * 0.5 + Math.sin(t * 3.1 + s * 2.3) * 0.3 + Math.sin(t * 5.3 + s * 0.7) * 0.2;
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const DEG = Math.PI / 180;
export function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
export const bump = (t, t0, d = 0.3) => { const k = (t - t0) / d; return k > 0 && k < 1 ? Math.sin(Math.PI * k) : 0; };
export const settle = (t, t0, f = 18, damp = 6) => { const a = t - t0; return a > 0 ? Math.exp(-a * damp) * Math.cos(a * f) : 0; };
export const hex = c => '#' + c.toString(16).padStart(6, '0');

const gradTex = (() => {
  const N = 32, d = new Uint8Array(N * 4);
  for (let i = 0; i < N; i++) { const x = i / (N - 1); const k = Math.min(1, Math.max(0, (x - 0.36) / 0.16)); const v = Math.round(255 * (0.64 + 0.36 * k * k * (3 - 2 * k))); d.set([v, v, v, 255], i * 4); }
  const t = new THREE.DataTexture(d, N, 1); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
})();
// ------------------------------------------------------------ LOOK 2 (sample, Dec 23): deeper shadow side, light edge on every shape, soft floor shade, glow on lights.
// Off by default. An episode turns it on with `look: 2`; everything else renders exactly as before.
export const LOOK = { on: { value: 0 }, rim: { value: new THREE.Color(0xcfe2ff) }, spec: { value: 0.16 } }; export let lookV = 1;
export function setLook(v) { lookV = v; LOOK.on.value = v >= 2 ? 1 : 0; if (v >= 2) { const d = gradTex.image.data, N = d.length / 4; for (let i = 0; i < N; i++) { const x = i / (N - 1), k = Math.min(1, Math.max(0, (x - 0.44) / 0.1)), k2 = Math.min(1, Math.max(0, (x - 0.86) / 0.06)); const q = Math.round(255 * (0.46 + 0.46 * k * k * (3 - 2 * k) + 0.08 * k2)); d.set([q, q, q, 255], i * 4); } gradTex.needsUpdate = true; } }
export function lookMat(m, ball = 0) {
  m.onBeforeCompile = sh => { sh.uniforms.uLook = LOOK.on; sh.uniforms.uRim = LOOK.rim; sh.uniforms.uSpec = LOOK.spec;
    sh.fragmentShader = 'uniform float uLook; uniform vec3 uRim; uniform float uSpec;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', `if (uLook > 0.5) {
      vec3 vN = normalize(normal), vV = normalize(vViewPosition); vec3 upV = normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz);
      float fr = pow(1.0 - clamp(dot(vN, vV), 0.0, 1.0), ${ball ? '2.2' : '3.2'}), up = dot(vN, upV);
      outgoingLight *= mix(${ball ? '0.62' : '0.8'}, 1.0, smoothstep(-0.95, 0.15, up));
      ${ball ? '' : 'vec3 wP = cameraPosition - transpose(mat3(viewMatrix)) * vViewPosition; float dk = smoothstep(0.55, 1.5, -wP.z) * smoothstep(0.0, 1.0, wP.y) * (0.7 + 0.3 * smoothstep(1.5, 6.5, wP.y)); outgoingLight = mix(outgoingLight, outgoingLight * vec3(0.44, 0.47, 0.74), dk * 0.85);'}
      outgoingLight += uRim * fr * smoothstep(-0.25, 0.75, up + vN.x * 0.55) * ${ball ? '0.62' : '0.22'};
      ${ball ? 'vec3 hV = normalize(vV + normalize(upV * 1.1 + vec3(0.75, 0.0, 0.5))); float sp = pow(clamp(dot(vN, hV), 0.0, 1.0), 42.0); outgoingLight += vec3(1.0, 0.97, 0.9) * smoothstep(0.35, 0.75, sp) * uSpec;' : ''}
    }
    #include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'look' + ball; return m;
}
const TOONC = {};
export function toon(color, o = {}) {
  const key = !o.map && !o.emissive && !o.transparent && !o.side ? String(color) : null;
  if (key && TOONC[key]) return TOONC[key];
  const m = new THREE.MeshToonMaterial({ color, map: o.map || null, gradientMap: gradTex });
  if (o.emissive) { m.emissive = new THREE.Color(o.emissive); m.emissiveIntensity = o.ei ?? 1; }
  if (o.transparent) { m.transparent = true; m.opacity = o.opacity ?? 1; }
  if (o.side) m.side = o.side;
  lookMat(m);
  if (key) TOONC[key] = m;
  return m;
}
export const glow = (color) => new THREE.MeshBasicMaterial({ color });
const OLM = {}; const OLK = 1.3;
function olMat(w, color = 0x17131a) {
  const k = `${w}_${color}`; if (OLM[k]) return OLM[k];
  return (OLM[k] = new THREE.ShaderMaterial({
    uniforms: { c: { value: new THREE.Color(color) }, w: { value: w } }, side: THREE.BackSide,
    vertexShader: `uniform float w; void main(){ vec3 p = position + normalize(normal) * w; gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0); }`,
    fragmentShader: `uniform vec3 c; void main(){ gl_FragColor = vec4(c, 1.0);
#include <colorspace_fragment>
}`,
  }));
}
export function ol(mesh, w = 0.03, color) {
  const o = new THREE.Mesh(mesh.geometry, olMat(w * OLK, color)); o.castShadow = false; o.receiveShadow = false;
  o.userData.isOutline = true; mesh.add(o); return mesh;
}
export function M(geo, mat, { cast = true, recv = true, outline = 0, olc } = {}) {
  const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = recv; if (outline) ol(m, outline, olc); return m;
}
export const rbox = (x, y, z, r = 0.06, s = 3) => new RoundedBoxGeometry(x, y, z, s, Math.min(r, x / 2.01, y / 2.01, z / 2.01));
export function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData.canvas = c; return t;
}
// flat printed board (sign, paper, screen): unlit by default so text always reads
export function board(w, h, draw, { pw = 512, ph, lit = false, outline = 0.02, depth = 0, back = 0x3a2a1c } = {}) {
  ph = ph || Math.round(pw * h / w);
  const tex = canvasTex(pw, ph, draw);
  const mat = lit ? toon(0xffffff, { map: tex }) : new THREE.MeshBasicMaterial({ map: tex });
  const g = new THREE.Group();
  if (depth > 0) { const b = M(rbox(w + 0.04, h + 0.04, depth, 0.02), toon(back), { outline }); b.position.z = -depth / 2 - 0.004; g.add(b); }
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); g.add(p);
  if (!depth && outline) { const fr = new THREE.Mesh(new THREE.PlaneGeometry(w + outline * 2.4, h + outline * 2.4), new THREE.MeshBasicMaterial({ color: 0x17131a })); fr.position.z = -0.004; g.add(fr); }
  g.userData.tex = tex; g.userData.plane = p; return g;
}
export function redraw(boardG, draw) { const tex = boardG.userData.tex, c = tex.userData.canvas; const x = c.getContext('2d'); x.clearRect(0, 0, c.width, c.height); draw(x, c.width, c.height); tex.needsUpdate = true; }

// ------------------------------------------------------------ flags
export const WHITE = '#F7F5F0';
export function starPath(x, cx, cy, r, rot = -Math.PI / 2, n = 5, inner = 0.42) {
  x.beginPath(); for (let i = 0; i < n * 2; i++) { const rr = i % 2 ? r * inner : r; const a = rot + i * Math.PI / n; x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); } x.closePath(); x.fill();
}
function bands(x, cols, vert) { cols.forEach((col, i) => { x.fillStyle = col; const a = Math.round(i * 512 / cols.length), b = Math.round((i + 1) * 512 / cols.length); vert ? x.fillRect(a, 0, b - a, 512) : x.fillRect(0, a, 512, b - a); }); }
function nordic(x, bg, c1, c2) {
  x.fillStyle = bg; x.fillRect(0, 0, 512, 512);
  x.fillStyle = c1; x.fillRect(150, 0, 100, 512); x.fillRect(0, 206, 512, 100);
  if (c2) { x.fillStyle = c2; x.fillRect(175, 0, 50, 512); x.fillRect(0, 231, 512, 50); }
}
function diag(x) { x.beginPath(); x.moveTo(0, 0); x.lineTo(512, 512); x.moveTo(512, 0); x.lineTo(0, 512); x.stroke(); }
function maple(x, cx, cy, s) {
  const p = [[0, -1], [0.12, -0.72], [0.3, -0.8], [0.24, -0.38], [0.52, -0.6], [0.5, -0.46], [0.86, -0.52], [0.74, -0.3], [0.92, -0.16], [0.5, 0.18], [0.56, 0.34], [0.08, 0.26], [0.08, 0.7], [-0.08, 0.7], [-0.08, 0.26], [-0.56, 0.34], [-0.5, 0.18], [-0.92, -0.16], [-0.74, -0.3], [-0.86, -0.52], [-0.5, -0.46], [-0.52, -0.6], [-0.24, -0.38], [-0.3, -0.8], [-0.12, -0.72]];
  x.fillStyle = '#D52B1E'; x.beginPath(); p.forEach(([a, b], i) => i ? x.lineTo(cx + a * s, cy + b * s) : x.moveTo(cx + a * s, cy + b * s)); x.closePath(); x.fill();
}
function beard(x) {
  x.fillStyle = '#f2c9b0'; x.fillRect(90, 200, 332, 110);
  x.fillStyle = WHITE; x.beginPath(); x.moveTo(0, 300);
  for (let i = 0; i <= 8; i++) { const px = i * 64; x.quadraticCurveTo(px - 32, 340 + (i % 2) * 16, px, 312); }
  x.lineTo(512, 512); x.lineTo(0, 512); x.closePath(); x.fill();
  x.fillStyle = WHITE; x.fillRect(0, 150, 512, 52);   // fur band under the hat line
}
// blue ball, small union jack top left, stars on the right (our own simplified drawing of both flags)
function ozFlag(x, star, big) { x.fillStyle = '#012169'; x.fillRect(0, 0, 512, 512); x.save(); x.beginPath(); x.rect(40, 84, 210, 150); x.clip(); x.translate(145, 159); x.strokeStyle = WHITE; x.lineWidth = 30; for (const q of [-1, 1]) { x.beginPath(); x.moveTo(-120, -90 * q); x.lineTo(120, 90 * q); x.stroke(); } x.strokeStyle = '#C8102E'; x.lineWidth = 11; for (const q of [-1, 1]) { x.beginPath(); x.moveTo(-120, -90 * q); x.lineTo(120, 90 * q); x.stroke(); } x.fillStyle = WHITE; x.fillRect(-24, -90, 48, 180); x.fillRect(-120, -24, 240, 48); x.fillStyle = '#C8102E'; x.fillRect(-14, -90, 28, 180); x.fillRect(-120, -14, 240, 28); x.restore();
  const st = (cx, cy, q, n = 7) => { if (star !== WHITE) { x.fillStyle = WHITE; starPath(x, cx, cy, q * 1.42, -Math.PI / 2, 5); } x.fillStyle = star; starPath(x, cx, cy, q, -Math.PI / 2, star === WHITE ? n : 5); }; if (big) st(142, 340, 46); st(378, 118, 27); st(316, 236, 25); st(440, 214, 25); st(378, 392, 29); if (big) st(414, 292, 14, 5); }
export const FLAG_DRAW = {
  ie: x => { x.fillStyle = '#2f9e4f'; x.fillRect(0, 0, 171, 512); x.fillStyle = '#ffffff'; x.fillRect(171, 0, 171, 512); x.fillStyle = '#ff8a2a'; x.fillRect(342, 0, 170, 512); },
  frk: x => { x.fillStyle = '#fbf8ee'; x.fillRect(0, 0, 512, 512); x.fillStyle = x.strokeStyle = '#dca01c'; x.lineCap = 'round'; for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { const a = 64 + i * 128 + (j % 2 ? 64 : 0), b = 62 + j * 128; x.beginPath(); x.moveTo(a, b - 48); x.quadraticCurveTo(a + 22, b - 14, a + 7, b + 14); x.lineTo(a - 7, b + 14); x.quadraticCurveTo(a - 22, b - 14, a, b - 48); x.fill(); x.lineWidth = 11; for (const q of [-1, 1]) { x.beginPath(); x.moveTo(a + q * 6, b + 12); x.bezierCurveTo(a + q * 10, b - 22, a + q * 40, b - 30, a + q * 36, b + 2); x.stroke(); x.beginPath(); x.moveTo(a + q * 4, b + 18); x.quadraticCurveTo(a + q * 8, b + 32, a + q * 20, b + 34); x.stroke(); } x.fillRect(a - 24, b + 11, 48, 9); x.beginPath(); x.moveTo(a - 7, b + 18); x.lineTo(a, b + 48); x.lineTo(a + 7, b + 18); x.fill(); } },
  pir: x => { x.fillStyle = '#17151b'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#c8202c'; x.fillRect(0, 0, 512, 128); x.fillStyle = '#f3eee0'; for (let i = 0; i < 14; i++) { x.beginPath(); x.arc(24 + (i % 7) * 78, 38 + Math.floor(i / 7) * 54, 11, 0, 7); x.fill(); } },
  pe: x => bands(x, ['#D91023', WHITE, '#D91023'], true),
  de: x => bands(x, ['#1B1B20', '#E0262E', '#F4C531']),
  it: x => bands(x, ['#109A4F', WHITE, '#D72A3C'], true),
  fr: x => bands(x, ['#2156B0', WHITE, '#EC3D33'], true),
  jp: x => { x.fillStyle = WHITE; x.fillRect(0, 0, 512, 512); x.fillStyle = '#C8102E'; x.beginPath(); x.arc(256, 256, 154, 0, 7); x.fill(); },
  lv: x => { x.fillStyle = '#9E3039'; x.fillRect(0, 0, 512, 512); x.fillStyle = WHITE; x.fillRect(0, 205, 512, 102); },
  ee: x => bands(x, ['#0072CE', '#141414', WHITE]),
  tr: x => { x.fillStyle = '#E30A17'; x.fillRect(0, 0, 512, 512); x.fillStyle = WHITE; x.beginPath(); x.arc(215, 256, 118, 0, 7); x.fill(); x.fillStyle = '#E30A17'; x.beginPath(); x.arc(245, 256, 95, 0, 7); x.fill(); x.fillStyle = WHITE; starPath(x, 345, 256, 48, Math.PI); },
  fi: x => nordic(x, WHITE, '#003580'),
  no: x => nordic(x, '#BA0C2F', WHITE, '#00205B'),
  dk: x => nordic(x, '#C8102E', WHITE),
  is: x => nordic(x, '#02529C', WHITE, '#DC1E35'),
  se: x => nordic(x, '#006AA7', '#FECC02'),
  ca: x => { x.fillStyle = WHITE; x.fillRect(0, 0, 512, 512); x.fillStyle = '#D52B1E'; x.fillRect(0, 0, 118, 512); x.fillRect(394, 0, 118, 512); maple(x, 256, 262, 112); },
  us: x => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? WHITE : '#B22234'; x.fillRect(0, i * 512 / 13, 512, 512 / 13 + 1); } x.fillStyle = '#3C3B6E'; x.fillRect(0, 0, 236, 276); x.fillStyle = WHITE; for (let r = 0; r < 5; r++) for (let c = 0; c < 6 - (r % 2); c++) starPath(x, 26 + c * 38 + (r % 2) * 19, 30 + r * 54, 13); },
  en: x => { x.fillStyle = WHITE; x.fillRect(0, 0, 512, 512); x.fillStyle = '#CE1124'; x.fillRect(206, 0, 100, 512); x.fillRect(0, 206, 512, 100); },
  uk: x => { x.fillStyle = '#012169'; x.fillRect(0, 0, 512, 512); x.strokeStyle = WHITE; x.lineWidth = 104; diag(x); x.strokeStyle = '#C8102E'; x.lineWidth = 34; diag(x);
    x.fillStyle = WHITE; x.fillRect(196, 0, 120, 512); x.fillRect(0, 196, 512, 120); x.fillStyle = '#C8102E'; x.fillRect(222, 0, 68, 512); x.fillRect(0, 222, 512, 68); },
  sco: x => { x.fillStyle = '#0065BD'; x.fillRect(0, 0, 512, 512); x.strokeStyle = WHITE; x.lineWidth = 96; diag(x); },
  ua: x => bands(x, ['#0057B7', '#FFD700']),
  pl: x => bands(x, [WHITE, '#DC143C']),
  et: x => { bands(x, ['#078930', '#FCDD09', '#DA121A']); x.fillStyle = '#0F47AF'; x.beginPath(); x.arc(256, 256, 118, 0, 7); x.fill(); x.fillStyle = '#FCDD09'; starPath(x, 256, 262, 92, -Math.PI / 2, 5, 0.36); },
  in: x => { bands(x, ['#FF9933', WHITE, '#138808']); x.strokeStyle = '#000080'; x.lineWidth = 9; x.beginPath(); x.arc(256, 256, 66, 0, 7); x.stroke(); x.lineWidth = 3; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; x.beginPath(); x.moveTo(256, 256); x.lineTo(256 + 64 * Math.cos(a), 256 + 64 * Math.sin(a)); x.stroke(); } },
  cn: x => { x.fillStyle = '#EE1C25'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#FFFF00'; starPath(x, 150, 150, 62); for (const [a, b] of [[244, 92], [274, 136], [270, 188], [234, 226]]) starPath(x, a, b, 20); },
  mc: x => bands(x, ['#CE1126', WHITE]), id: x => bands(x, ['#E70011', WHITE]),
  nl: x => bands(x, ['#AE1C28', WHITE, '#21468B']),
  br: x => { x.fillStyle = '#009739'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#FEDD00'; x.beginPath(); x.moveTo(256, 60); x.lineTo(470, 256); x.lineTo(256, 452); x.lineTo(42, 256); x.closePath(); x.fill(); x.fillStyle = '#012169'; x.beginPath(); x.arc(256, 256, 98, 0, 7); x.fill(); x.save(); x.beginPath(); x.arc(256, 256, 98, 0, 7); x.clip(); x.strokeStyle = WHITE; x.lineWidth = 16; x.beginPath(); x.arc(226, 380, 150, -2.2, -0.6); x.stroke(); x.restore(); },
  at: x => bands(x, ['#C8102E', WHITE, '#C8102E']),
  cz: x => { bands(x, [WHITE, '#D7141A']); x.fillStyle = '#11457E'; x.beginPath(); x.moveTo(0, 0); x.lineTo(250, 256); x.lineTo(0, 512); x.fill(); },
  es: x => { x.fillStyle = '#C60B1E'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#FFC400'; x.fillRect(0, 128, 512, 256); },
  mx: x => { bands(x, ['#006847', WHITE, '#CE1126'], true); x.fillStyle = '#8a5a2b'; x.beginPath(); x.ellipse(256, 248, 40, 46, 0, 0, 7); x.fill(); x.strokeStyle = '#2e7d32'; x.lineWidth = 13; x.beginPath(); x.arc(256, 258, 62, 0.2 * Math.PI, 0.8 * Math.PI); x.stroke(); },
  santa: x => { x.fillStyle = '#D6262E'; x.fillRect(0, 0, 512, 512); beard(x); },
  santag: x => { x.fillStyle = '#2E8B3E'; x.fillRect(0, 0, 512, 512); beard(x); },
  krampus: x => { x.fillStyle = '#80512e'; x.fillRect(0, 0, 512, 512); const r = rng(7); x.lineCap = 'round'; for (let i = 0; i < 700; i++) { const px = r() * 512, py = r() * 512; x.strokeStyle = r() < 0.5 ? 'rgba(70,40,20,0.5)' : 'rgba(170,114,70,0.45)'; x.lineWidth = 3 + r() * 4; x.beginPath(); x.moveTo(px, py); x.lineTo(px + (r() - 0.5) * 10, py + 12 + r() * 14); x.stroke(); } x.fillStyle = '#c99466'; x.beginPath(); x.ellipse(256, 345, 150, 100, 0, 0, 7); x.fill(); },
  cat: x => { x.fillStyle = '#4a4858'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#d6d0de'; x.beginPath(); x.ellipse(256, 345, 125, 85, 0, 0, 7); x.fill(); x.fillStyle = '#e88aa0'; x.beginPath(); x.moveTo(236, 300); x.lineTo(276, 300); x.lineTo(256, 322); x.closePath(); x.fill(); x.fillStyle = '#383644'; for (let i = 0; i < 3; i++) { x.beginPath(); x.ellipse(256 + (i - 1) * 60, 40, 16, 60, (i - 1) * 0.3, 0, 7); x.fill(); } },
  mouse: x => { x.fillStyle = '#a2a2ae'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#e2dfe6'; x.beginPath(); x.ellipse(256, 350, 120, 90, 0, 0, 7); x.fill(); x.fillStyle = '#e88aa0'; x.beginPath(); x.arc(256, 300, 22, 0, 7); x.fill(); },
  swallow: x => { x.fillStyle = '#22336e'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#c4452f'; x.beginPath(); x.ellipse(256, 330, 120, 54, 0, 0, 7); x.fill(); x.fillStyle = WHITE; x.beginPath(); x.ellipse(256, 470, 210, 110, 0, 0, 7); x.fill(); },
  jackdaw: x => { x.fillStyle = '#2a2a30'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#74747f'; x.beginPath(); x.ellipse(256, 110, 300, 110, 0, 0, 7); x.fill(); },
  ma: x => { x.fillStyle = WHITE; x.fillRect(0, 0, 512, 512); x.fillStyle = '#14327a'; x.fillRect(0, 430, 512, 82); x.fillStyle = '#5a3a1c'; x.fillRect(104, 300, 22, 70); x.fillStyle = '#1f6b34'; for (let k = 0; k < 4; k++) { const y0 = 150 + k * 48, hw = 34 + k * 16; x.beginPath(); x.moveTo(115, y0 - 40); x.lineTo(115 + hw, y0 + 46); x.lineTo(115 - hw, y0 + 46); x.closePath(); x.fill(); } },
  ye: x => bands(x, ['#CE1126', WHITE, '#16161a']),
  eg: x => { bands(x, ['#CE1126', WHITE, '#16161a']); x.fillStyle = '#C09300'; x.beginPath(); x.moveTo(256, 188); x.lineTo(300, 205); x.lineTo(316, 292); x.lineTo(276, 282); x.lineTo(272, 318); x.lineTo(240, 318); x.lineTo(236, 282); x.lineTo(196, 292); x.lineTo(212, 205); x.closePath(); x.fill(); x.beginPath(); x.arc(256, 192, 17, 0, 7); x.fill(); },
  ch: x => { x.fillStyle = '#D52B1E'; x.fillRect(0, 0, 512, 512); x.fillStyle = WHITE; x.fillRect(206, 106, 100, 300); x.fillRect(106, 206, 300, 100); },
  be: x => bands(x, ['#16161a', '#FAE042', '#ED2939'], true),
  li: x => { x.fillStyle = '#0B3B9E'; x.fillRect(0, 0, 512, 256); x.fillStyle = '#CE1126'; x.fillRect(0, 256, 512, 256); x.fillStyle = '#FFD83D'; x.strokeStyle = '#7a5a00'; x.lineWidth = 5; x.beginPath(); x.moveTo(206, 118); x.lineTo(198, 66); x.lineTo(228, 88); x.lineTo(256, 48); x.lineTo(284, 88); x.lineTo(314, 66); x.lineTo(306, 118); x.closePath(); x.fill(); x.stroke(); },
  au: x => ozFlag(x, WHITE, true),
  nz: x => ozFlag(x, '#CC142B', false),
  emu: x => { x.fillStyle = '#6a5140'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#7f9db4'; x.beginPath(); x.ellipse(256, 262, 178, 138, 0, 0, 7); x.fill(); const r = rng(12); x.lineCap = 'round'; for (let i = 0; i < 420; i++) { const a = r() * 6.283, d = 150 + r() * 130, px = 256 + Math.cos(a) * d, py = 256 + Math.sin(a) * d; x.strokeStyle = r() < 0.5 ? 'rgba(40,28,22,0.75)' : 'rgba(120,94,74,0.7)'; x.lineWidth = 6; x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * 26, py + Math.sin(a) * 26 + 8); x.stroke(); } x.fillStyle = '#241a18'; x.beginPath(); x.ellipse(256, 30, 190, 74, 0, 0, 7); x.fill(); },
  snow: x => { x.fillStyle = '#f4f8ff'; x.fillRect(0, 0, 512, 512); },
  lib: x => { x.fillStyle = '#7cc3a6'; x.fillRect(0, 0, 512, 512); const r = rng(9); for (let i = 0; i < 26; i++) { x.fillStyle = `rgba(${i % 2 ? '58,130,108' : '176,226,206'},0.28)`; x.beginPath(); x.ellipse(r() * 512, r() * 512, 10 + r() * 26, 40 + r() * 90, 0, 0, 7); x.fill(); } },
};
const FLAGC = {};
export function flagCanvas(code) {
  if (FLAGC[code]) return FLAGC[code];
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
  (FLAG_DRAW[code] || FLAG_DRAW.snow)(x); return (FLAGC[code] = c);
}
export const KEYC = { cz: '#11457E', et: '#078930', in: '#FF9933', cn: '#EE1C25', mc: '#CE1126', id: '#E70011', au: '#012169', nz: '#B01024', emu: '#4a382c', li: '#0B3B9E', ye: '#CE1126', eg: '#CE1126', ch: '#D52B1E', be: '#C8A400', pe: '#D91023', ma: '#14327a', de: '#E0262E', jp: '#C8102E', it: '#109A4F', fr: '#2156B0', lv: '#9E3039', ee: '#0072CE', tr: '#E30A17', fi: '#003580', no: '#BA0C2F', dk: '#C8102E', is: '#02529C', se: '#006AA7', ca: '#D52B1E', us: '#3C3B6E', en: '#CE1124', uk: '#012169', sco: '#0065BD', ua: '#0057B7', pl: '#DC143C', at: '#C8102E', nl: '#21468B', br: '#009739', es: '#C60B1E', mx: '#006847', santa: '#D6262E', santag: '#2E8B3E', krampus: '#80512e', cat: '#4a4858', mouse: '#7a7a86', swallow: '#22336e', jackdaw: '#2a2a30' };
export const NAMES = { cz: 'CZECHIA', et: 'ETHIOPIA', in: 'INDIA', cn: 'CHINA', mc: 'MONACO', id: 'INDONESIA', au: 'AUSTRALIA', nz: 'NEW ZEALAND', emu: 'EMU', li: 'LIECHTENSTEIN', ye: 'YEMEN', eg: 'EGYPT', ch: 'SWITZERLAND', be: 'BELGIUM', ma: 'MASSACHUSETTS', de: 'GERMANY', jp: 'JAPAN', it: 'ITALY', fr: 'FRANCE', lv: 'LATVIA', ee: 'ESTONIA', tr: 'TURKEY', fi: 'FINLAND', no: 'NORWAY', dk: 'DENMARK', is: 'ICELAND', se: 'SWEDEN', ca: 'CANADA', us: 'USA', en: 'ENGLAND', uk: 'UK', sco: 'SCOTLAND', ua: 'UKRAINE', pl: 'POLAND', at: 'AUSTRIA', nl: 'NETHERLANDS', br: 'BRAZIL', es: 'SPAIN', mx: 'MEXICO', santa: 'SANTA', santag: 'SANTA', krampus: 'KRAMPUS', cat: 'YULE CAT', mouse: 'MOUSE', swallow: 'SWALLOW', jackdaw: 'JACKDAW' };

// ------------------------------------------------------------ balls
function ballGeo() { const g = new THREE.SphereGeometry(1, 72, 54); const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) * 0.5 + 0.5, p.getY(i) * 0.5 + 0.5); return g; }
const BALLGEO = ballGeo();
export const EYEGEO = new THREE.SphereGeometry(1, 40, 28);
function eyeMat(lidC, side) {
  return new THREE.ShaderMaterial({
    uniforms: { lidT: { value: 0.2 }, lidTilt: { value: 0 }, lowT: { value: 0 }, lowArc: { value: 0 }, side: { value: side }, pup: { value: new THREE.Vector2() }, pupR: { value: 0.36 }, lidC: { value: new THREE.Color(lidC) } },
    vertexShader: `varying vec3 vP; varying vec3 vN; void main(){ vP = position; vN = normalize(normalMatrix * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float lidT, lidTilt, lowT, lowArc, side, pupR; uniform vec2 pup; uniform vec3 lidC; varying vec3 vP; varying vec3 vN;
      void main(){
        vec2 q = vP.xy; float ox = q.x * side; float aa = 0.03;
        vec3 ink = vec3(0.025, 0.02, 0.03); vec3 col = vec3(1.0);
        float d = length((q - pup) * vec2(1.0, 0.92));
        col = mix(col, vec3(0.03, 0.03, 0.045), 1.0 - smoothstep(pupR - aa, pupR + aa, d));
        vec2 hl = q - pup - vec2(-0.38, 0.4) * pupR;
        col = mix(col, vec3(1.0), 1.0 - smoothstep(0.3 * pupR - aa, 0.3 * pupR + aa, length(hl)));
        float sh = 0.8 + 0.2 * clamp(vN.z, 0.0, 1.0); col *= sh;
        float ly = 1.0 - 2.0 * lidT + lidTilt * ox;
        float by = -1.0 + 2.0 * lowT + lowArc * (1.0 - ox * ox);
        float lw = 0.17; float rr = length(q);
        if (lidT > 0.01) { col = mix(col, ink, smoothstep(ly - lw - aa, ly - lw + aa, q.y)); col = mix(col, lidC * sh, smoothstep(ly - aa, ly + aa, q.y)); }
        if (lowT > 0.01) { col = mix(col, ink, 1.0 - smoothstep(by + lw - aa, by + lw + aa, q.y)); col = mix(col, lidC * sh, 1.0 - smoothstep(by - aa, by + aa, q.y)); }
        float cl = smoothstep(0.7, 0.92, lidT + lowT * 0.5); float ay = -0.02 - 0.3 * (1.0 - ox * ox); // a shut eye is a curved line, not a coloured dot
        col = mix(col, lidC * sh, cl); col = mix(col, ink, cl * (1.0 - smoothstep(0.1 - aa, 0.1 + aa, abs(q.y - ay))));
        col = mix(col, ink, smoothstep(0.78 - aa, 0.78 + aa, rr));
        gl_FragColor = vec4(col, 1.0);
        #include <colorspace_fragment>
      }`,
  });
}
export const MOODS = {
  neutral: { lidT: 0.1, lidTilt: 0.0, lowT: 0.0, lowArc: 0, pupR: 0.37, es: 1.0, mouth: 'line0' },
  smug: { lidT: 0.36, lidTilt: -0.12, lowT: 0.14, lowArc: 0, pupR: 0.37, es: 1.0, mouth: 'smirk' },
  fury: { lidT: 0.16, lidTilt: 0.5, lowT: 0.06, lowArc: 0, pupR: 0.3, es: 1.22, mouth: 'frown' },
  angry: { lidT: 0.4, lidTilt: 0.62, lowT: 0.1, lowArc: 0, pupR: 0.34, es: 1.0, mouth: 'frown' },
  shock: { lidT: 0.0, lidTilt: 0.0, lowT: 0.0, lowArc: 0, pupR: 0.2, es: 1.22, mouth: 'o' },
  sad: { lidT: 0.34, lidTilt: -0.55, lowT: 0.0, lowArc: 0, pupR: 0.38, es: 1.0, mouth: 'frown' },
  happy: { lidT: 0.04, lidTilt: 0.0, lowT: 0.2, lowArc: 0.32, pupR: 0.37, es: 1.0, mouth: 'smile' },
  nervous: { lidT: 0.08, lidTilt: -0.35, lowT: 0.0, lowArc: 0, pupR: 0.24, es: 1.08, mouth: 'wavy' },
  laugh: { lidT: 0.3, lidTilt: 0.0, lowT: 0.42, lowArc: 0.5, pupR: 0.3, es: 1.0, mouth: 'open' },
  sleepy: { lidT: 0.55, lidTilt: 0.0, lowT: 0.1, lowArc: 0, pupR: 0.36, es: 1.0, mouth: 'line0' },
};
const MOUTH_SH = new THREE.ShaderMaterial({
  vertexShader: `varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `varying vec3 vP; void main(){ vec2 q = vP.xy; float aa = 0.05;
    vec3 col = vec3(0.26, 0.04, 0.07);
    col = mix(col, vec3(0.86, 0.36, 0.43), 1.0 - smoothstep(0.55 - aa, 0.55 + aa, length((q - vec2(0.0, -0.78)) * vec2(0.8, 1.0))));
    col = mix(col, vec3(0.03, 0.02, 0.03), smoothstep(0.78 - aa, 0.78 + aa, length(q)));
    gl_FragColor = vec4(col, 1.0);
    #include <colorspace_fragment>
  }`,
});
const INK = new THREE.MeshBasicMaterial({ color: 0x120e14 });
const FLAGMAT = {};
export function flagMat(code) { if (!FLAGMAT[code]) { const t = new THREE.CanvasTexture(flagCanvas(code)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; FLAGMAT[code] = lookMat(toon(0xffffff, { map: t }), 1); } return FLAGMAT[code]; }
export function makeBall(code, o = {}) {
  const R = o.R || 1;
  const root = new THREE.Group(), lean = new THREE.Group(); root.add(lean);
  const sq = new THREE.Group(); lean.add(sq);
  const body = new THREE.Group(); body.position.y = R; sq.add(body);
  const flagC = flagCanvas(code);
  const ball = M(BALLGEO, flagMat(code), { outline: 0.074 }); ball.scale.setScalar(R); body.add(ball);
  const face = new THREE.Group(); face.scale.setScalar(R); body.add(face);
  const fx = flagC.getContext('2d');
  const sample = (u, v) => { const d = fx.getImageData(Math.floor(clamp(u) * 511), Math.floor((1 - clamp(v)) * 511), 1, 1).data; const k = 0.62; return `rgb(${d[0] * k | 0},${d[1] * k | 0},${d[2] * k | 0})`; };
  const eyes = [];
  const ey = o.eyeY ?? 0.16, es0 = o.eyeS ?? 1;
  for (const s of [-1, 1]) {
    const dir = V(s * 0.35, ey, 0.92).normalize(); const pos = dir.clone().multiplyScalar(0.975);
    const em = eyeMat(o.lid || { au: '#0b1a48', nz: '#0b1a48' }[code] || sample(pos.x * 0.5 + 0.5, pos.y * 0.5 + 0.5), s);
    const eye = M(EYEGEO, em, { cast: false, recv: false }); const sx = 0.235 * es0, sy = 0.29 * es0, sz = 0.075; eye.scale.set(sx, sy, sz);
    const holder = new THREE.Group(); holder.position.copy(pos); holder.lookAt(pos.clone().multiplyScalar(2)); holder.add(eye);
    face.add(holder); eyes.push({ eye, em, holder, base: [sx, sy, sz] });
  }
  const mdir = V(0, o.mouthY ?? -0.34, 0.94).normalize(), mpos = mdir.clone().multiplyScalar(0.985);
  const mh = new THREE.Group(); mh.position.copy(mpos); mh.lookAt(mpos.clone().multiplyScalar(2)); face.add(mh);
  const mOpen = M(EYEGEO, MOUTH_SH, { cast: false, recv: false }); mOpen.scale.set(0.13, 0.08, 0.04); mh.add(mOpen);
  const arc = 1.7; const lineGeo = new THREE.TorusGeometry(0.13, 0.024, 8, 24, arc);
  const mkArc = (up) => { const g = new THREE.Group(); const m = new THREE.Mesh(lineGeo, INK); m.rotation.z = up ? (Math.PI / 2 - arc / 2) : (-Math.PI / 2 - arc / 2); m.position.y = up ? -0.11 : 0.11; g.add(m); mh.add(g); return g; };
  const mSmile = mkArc(false), mFrown = mkArc(true);
  const mFlat = new THREE.Mesh(new THREE.CapsuleGeometry(0.024, 0.16, 4, 8), INK); mFlat.rotation.z = Math.PI / 2; mh.add(mFlat);
  const ch = { code, R, root, lean, sq, body, ball, face, eyes, mh, mOpen, mSmile, mFrown, mFlat, flagC, hats: {} };
  (o.parent || scene).add(root);
  return ch;
}
export function setFace(ch, moodA, moodB = moodA, k = 0, look = { x: 0, y: 0 }, talk = 0, blink = 0, t = 0) {
  const A = MOODS[moodA] || MOODS.neutral, B = MOODS[moodB] || MOODS.neutral;
  const mix = key => lerp(A[key], B[key], k);
  const mood = k > 0.5 ? moodB : moodA;
  ch._mood = mood; ch._look = look;
  for (const e of ch.eyes) {
    const u = e.em.uniforms; let lidT = mix('lidT'); if (blink > 0) lidT = lerp(lidT, 1.0, blink);
    u.lidT.value = lidT; u.lidTilt.value = mix('lidTilt'); u.lowT.value = mix('lowT'); u.lowArc.value = mix('lowArc'); u.pupR.value = mix('pupR');
    let px = clamp(look.x, -1, 1) * 0.36, py = clamp(look.y, -1, 1) * 0.3;
    if (mood === 'nervous') px += Math.sin(t * 31) * 0.04;
    u.pup.value.set(px, py);
    const es = mix('es'); e.eye.scale.set(e.base[0] * es, e.base[1] * es * (1 - 0.15 * blink), e.base[2]);
  }
  const mshape = (MOODS[mood] || MOODS.neutral).mouth;
  let open = talk; if (mshape === 'open') open = Math.max(open, 0.55);
  ch.mOpen.visible = open > 0.06 || mshape === 'o';
  ch.mSmile.visible = !ch.mOpen.visible && (mshape === 'smile' || mshape === 'smirk');
  ch.mFrown.visible = !ch.mOpen.visible && mshape === 'frown';
  ch.mFlat.visible = !ch.mOpen.visible && (mshape === 'line0' || mshape === 'wavy');
  if (ch.mSmile.visible && mshape === 'smirk') { ch.mSmile.rotation.z = 0.25; ch.mSmile.position.x = 0.03; } else { ch.mSmile.rotation.z = 0; ch.mSmile.position.x = 0; }
  if (ch.mOpen.visible) {
    const o2 = mshape === 'o' && open < 0.06 ? 0.55 : open;
    const wide = mood === 'happy' || mood === 'angry' || mood === 'fury' || mood === 'laugh' ? 1.15 : 1.0;
    const vs = ch._vis && talk > 0.06 ? ch._vis : null;
    if (vs) ch.mOpen.scale.set((0.12 + 0.03 * o2) * wide * vs.w, 0.018 + 0.14 * o2 * vs.h, 0.05);
    else ch.mOpen.scale.set((mshape === 'o' && open < 0.06 ? 0.075 : 0.12 + 0.03 * o2) * wide, 0.02 + 0.13 * o2, 0.05);
  }
}
// per-frame pose: position, hop, squash, lean (rad, + = toward screen right), yaw offset from facing the camera, face
export function poseBall(ch, p) {
  // no sq given = the body moves with the voice by itself: bounces, swells on loud words, sways, stretches when it jumps
  const on = p.sq === undefined ? Math.min(1, (p.talk || 0) * 1.6) : 0, sd = (p.x || 0) * 1.7, tt = p.t || 0;
  const { x = 0, z = 0, y = 0, hop = 0, sq = on * (0.045 * Math.sin(tt * 19 + sd) + 0.07 * ((p.talk || 0) - 0.35)) + (p.sq === undefined ? 0.07 * Math.min(1, (p.hop || 0) / 0.5) : 0), lean: lean0 = 0, yaw = 0, mood = 'neutral', mood2, mk = 0, look = { x: 0, y: 0 }, talk = 0, blink = 0, t = 0, scale = 1 } = p;
  const lean = lean0 + 0.035 * on * Math.sin(tt * 7.5 + sd);
  ch.root.position.set(x, y + hop, z);
  const s = 1 + sq; ch.sq.scale.set(scale / Math.sqrt(s), scale * s, scale / Math.sqrt(s));
  const wp = new THREE.Vector3(); ch.root.getWorldPosition(wp);
  const camD = camera.position.clone().sub(wp); const camAng = Math.atan2(camD.x, camD.z);
  let parentYaw = 0; if (ch.root.parent && ch.root.parent !== scene) { const q = new THREE.Quaternion(); ch.root.parent.getWorldQuaternion(q); parentYaw = new THREE.Euler().setFromQuaternion(q, 'YXZ').y; }
  ch.body.rotation.y = camAng - parentYaw + yaw;
  ch.lean.rotation.set(0, 0, 0); ch.lean.rotateOnWorldAxis(camD.setY(0).normalize(), -lean);
  setFace(ch, mood, mood2 || mood, mk, look, talk, blink, t);
}

// squash-and-stretch acting: hits = [[time, height], ...] = crouch, jump stretched, land squashed; talk makes the body bounce and sway with the voice
export function act(t, { hits = [], talk = 0, seed = 0, sway = 0.05 } = {}) {
  let hop = 0, sq = 0; const A = 0.36;
  for (const [t0, h] of hits) { const u = t - t0, a = Math.min(1, 0.55 + h);
    if (u > -0.13 && u <= 0) sq -= 0.17 * a * Math.sin(Math.PI * (u + 0.13) / 0.13 * 0.5);
    else if (u > 0 && u < A) { const k = u / A; hop += h * 4 * k * (1 - k); sq += 0.15 * a * Math.abs(1 - 2 * k) - (k < 0.12 ? 0.17 * a * (1 - k / 0.12) : 0); }
    else if (u >= A && u < A + 0.55) { const v = u - A; sq -= 0.2 * a * Math.exp(-v * 9) * Math.cos(v * 24); } }
  const on = Math.min(1, talk * 1.6);
  return { hop, sq: sq + 0.045 * on * Math.sin(t * 19 + seed), lean: sway * on * Math.sin(t * 7.5 + seed) };
}

// ------------------------------------------------------------ hats & accessories (attach to ch.body, scaled by R)
export function santaHat(ch, o = {}) {
  const g = new THREE.Group(); const red = toon(o.color ?? 0xd6262e), wh = toon(0xf7f5f0);
  const cone = M(new THREE.ConeGeometry(0.6, 1.1, 28), red, { outline: 0.03 }); cone.position.set(0.14, 0.5, 0); cone.rotation.z = -0.34; g.add(cone);
  const rim = M(new THREE.TorusGeometry(0.62, 0.15, 12, 36), wh, { outline: 0.03 }); rim.rotation.x = Math.PI / 2; g.add(rim);
  const pom = M(new THREE.SphereGeometry(0.17, 16, 12), wh, { outline: 0.025 }); pom.position.set(0.5, 0.98, 0); g.add(pom);
  g.position.set(0, 0.8, -0.06); g.rotation.set(-0.25, 0, o.tilt ?? -0.12); g.scale.setScalar(ch.R * (o.s ?? 1)); ch.body.add(g); ch.hats.santa = g; return g;
}
export function pilgrimHat(ch) {
  const g = new THREE.Group(); const bk = toon(0x1e1c22);
  const brim = M(new THREE.CylinderGeometry(0.95, 0.95, 0.06, 36), bk, { outline: 0.025 }); g.add(brim);
  const crown = M(new THREE.CylinderGeometry(0.46, 0.55, 0.78, 32), bk, { outline: 0.025 }); crown.position.y = 0.42; g.add(crown);
  const band = M(new THREE.CylinderGeometry(0.556, 0.556, 0.14, 32), toon(0x3a3640)); band.position.y = 0.12; g.add(band);
  const buck = M(rbox(0.26, 0.2, 0.05, 0.02), toon(0xe8c240), { outline: 0.012 }); buck.position.set(0, 0.12, 0.56); g.add(buck);
  g.position.set(0, 0.84, -0.02); g.rotation.x = -0.18; g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.pilgrim = g; return g;
}
export function topHat(ch) {
  const g = new THREE.Group(); const bk = toon(0x1c1a20);
  const brim = M(new THREE.CylinderGeometry(0.78, 0.78, 0.06, 36), bk, { outline: 0.025 }); g.add(brim);
  const crown = M(new THREE.CylinderGeometry(0.5, 0.5, 0.9, 32), bk, { outline: 0.025 }); crown.position.y = 0.48; g.add(crown);
  const band = M(new THREE.CylinderGeometry(0.505, 0.505, 0.15, 32), toon(0xa0222c)); band.position.y = 0.12; g.add(band);
  g.position.set(0.05, 0.86, -0.02); g.rotation.set(-0.15, 0, -0.1); g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.top = g; return g;
}
export function officerCap(ch) {
  const g = new THREE.Group(); const c = toon(0x46553a);
  const top = M(new THREE.CylinderGeometry(0.74, 0.6, 0.32, 32), c, { outline: 0.025 }); top.position.y = 0.16; g.add(top);
  const visor = M(new THREE.CylinderGeometry(0.55, 0.55, 0.05, 24, 1, false, -Math.PI / 2, Math.PI), toon(0x18161a), { outline: 0.015 }); visor.position.set(0, 0.02, 0.3); visor.rotation.x = 0.25; g.add(visor);
  const badge = M(new THREE.CylinderGeometry(0.11, 0.11, 0.04, 5), toon(0xe8c240), { outline: 0.01 }); badge.rotation.x = Math.PI / 2; badge.position.set(0, 0.18, 0.64); g.add(badge);
  g.position.set(0, 0.86, 0); g.rotation.x = -0.14; g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.cap = g; return g;
}
export function judgeWig(ch) {
  const g = new THREE.Group(); const wm = toon(0xf3efe4);
  const cap = M(new THREE.SphereGeometry(1.05, 40, 20, 0, Math.PI * 2, 0, Math.PI * 0.3), wm, { outline: 0.035 }); cap.rotation.x = -0.32; g.add(cap);
  const curl = new THREE.CapsuleGeometry(0.085, 0.36, 6, 12);
  for (let row = 0; row < 3; row++) for (const s of [-1, 1]) for (let k = 0; k < 2; k++) {
    const y = 0.5 - row * 0.24, rr = Math.sqrt(Math.max(0.1, 1 - y * y)) + 0.06;
    const c = M(curl, wm, { outline: 0.03, cast: false }); const a = (s > 0 ? 0 : Math.PI) + s * (-0.3 + k * 0.45);
    c.position.set(Math.cos(a) * rr, y, -Math.abs(Math.sin(a)) * rr * 0.8 - 0.05); g.add(c);
  }
  g.scale.setScalar(ch.R * 1.02); ch.body.add(g); ch.hats.wig = g; return g;
}
export function crownHat(ch) {
  const g = new THREE.Group(); const gold = toon(0xf4bf2a);
  const band = M(new THREE.CylinderGeometry(0.42, 0.46, 0.2, 40, 1, true), toon(0xf4bf2a, { side: THREE.DoubleSide }), { outline: 0.02 }); g.add(band);
  for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; const sp = M(new THREE.ConeGeometry(0.11, 0.3, 4), gold, { outline: 0.015 }); sp.position.set(Math.sin(a) * 0.42, 0.24, Math.cos(a) * 0.42); g.add(sp); }
  g.position.set(0.12, 0.98, -0.05); g.rotation.set(-0.12, 0, -0.22); g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.crown = g; return g;
}
export function scarf(ch, c1 = 0xc8202c, c2 = 0xf7f5f0) {
  const g = new THREE.Group();
  const tx = canvasTex(256, 64, (x, w, h) => { x.fillStyle = hex(c1); x.fillRect(0, 0, w, h); x.fillStyle = hex(c2); for (let i = 0; i < 16; i++) starPath(x, 8 + i * 16, h / 2, 8, -Math.PI / 2, 4, 0.4); x.fillRect(0, 5, w, 5); x.fillRect(0, h - 10, w, 5); });
  tx.wrapS = THREE.RepeatWrapping; tx.repeat.set(4, 1);
  const ring = M(new THREE.TorusGeometry(0.84, 0.18, 14, 48), toon(0xffffff, { map: tx }), { outline: 0.03 }); ring.rotation.x = Math.PI / 2; ring.position.y = -0.5; g.add(ring);
  g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.scarf = g; return g;
}
export function horns(ch) {
  const g = new THREE.Group(); const hm = toon(0xeadfc4);
  for (const s of [-1, 1]) {
    const pts = [V(0, 0, 0), V(s * 0.12, 0.3, 0), V(s * 0.38, 0.5, -0.05), V(s * 0.62, 0.42, -0.08), V(s * 0.72, 0.2, -0.05), V(s * 0.66, 0.02, 0.02)];
    const crv = new THREE.CatmullRomCurve3(pts); const geo = new THREE.TubeGeometry(crv, 28, 0.12, 12, false);
    const p = geo.attributes.position; const nseg = 29, nrad = 13;   // taper toward the tip
    for (let i = 0; i < nseg; i++) { const k = 1 - 0.7 * (i / (nseg - 1)); const c0 = crv.getPointAt(i / (nseg - 1)); for (let j = 0; j < nrad; j++) { const idx = i * nrad + j; const v = V(p.getX(idx), p.getY(idx), p.getZ(idx)).sub(c0).multiplyScalar(k).add(c0); p.setXYZ(idx, v.x, v.y, v.z); } }
    geo.computeVertexNormals();
    const h = M(geo, hm, { outline: 0.02 }); h.position.set(s * 0.36, 0.78, 0.1); g.add(h);
    const base = M(new THREE.SphereGeometry(0.13, 12, 8), hm, { outline: 0.02 }); base.position.copy(h.position); g.add(base);
  }
  const fur = toon(0x5a3418); for (let i = 0; i < 5; i++) { const tf = M(new THREE.ConeGeometry(0.1, 0.32, 6), fur, { outline: 0.015 }); tf.position.set((i - 2) * 0.12, 0.98, 0.1 - Math.abs(i - 2) * 0.04); tf.rotation.z = -(i - 2) * 0.3; g.add(tf); }
  g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.horns = g; return g;
}
export function tongue(ch) {
  const t = M(new THREE.CapsuleGeometry(0.06, 0.12, 6, 10), toon(0xe0566a), { outline: 0.012 });
  t.position.set(0.05, -0.12, 0.04); t.rotation.z = 0.3; ch.mh.add(t); ch.hats.tongue = t; return t;
}
export function catEars(ch) {
  const g = new THREE.Group(); const m = toon(0x4a4858), pk = toon(0xe8a0b0);
  for (const s of [-1, 1]) { const e = M(new THREE.ConeGeometry(0.3, 0.55, 4), m, { outline: 0.025 }); e.position.set(s * 0.55, 0.8, 0); e.rotation.set(0, Math.PI / 4, s * -0.35); g.add(e); const ip = M(new THREE.ConeGeometry(0.15, 0.3, 3), pk); ip.position.set(s * 0.53, 0.78, 0.14); ip.rotation.z = s * -0.35; g.add(ip); }
  for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.7, 6), INK); w.rotation.z = Math.PI / 2 + s * (i - 1) * 0.18; w.position.set(s * 0.55, -0.2 + (i - 1) * 0.07, 0.86); g.add(w); }
  g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.ears = g; return g;
}
export function mouseEars(ch) {
  const g = new THREE.Group(); for (const s of [-1, 1]) { const e = M(new THREE.CylinderGeometry(0.36, 0.36, 0.08, 24), toon(0xa2a2ae), { outline: 0.02 }); e.rotation.x = Math.PI / 2; e.position.set(s * 0.62, 0.74, -0.1); g.add(e); const ip = M(new THREE.CylinderGeometry(0.24, 0.24, 0.09, 20), toon(0xe8a0b0)); ip.rotation.x = Math.PI / 2; ip.position.set(s * 0.62, 0.74, -0.08); g.add(ip); }
  g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.ears = g; return g;
}
export function birdBits(ch, beakC = 0xf2b632) {
  const g = new THREE.Group();
  const beak = M(new THREE.ConeGeometry(0.18, 0.42, 12), toon(beakC), { outline: 0.02 }); beak.rotation.x = Math.PI / 2; beak.position.set(0, -0.08, 1.05); g.add(beak);
  const wings = [];
  for (const s of [-1, 1]) { const w = M(new THREE.SphereGeometry(0.5, 16, 10), toon(0x1a1a24), { outline: 0.03 }); w.scale.set(0.22, 0.55, 0.85); const piv = new THREE.Group(); piv.position.set(s * 0.88, 0.15, -0.1); w.position.set(s * 0.12, -0.25, 0); piv.add(w); g.add(piv); wings.push(piv); }
  const tail = M(new THREE.ConeGeometry(0.25, 0.7, 3), toon(0x1a1a22), { outline: 0.02 }); tail.rotation.x = -Math.PI / 2 - 0.5; tail.position.set(0, -0.2, -1.1); g.add(tail);
  g.scale.setScalar(ch.R); ch.body.add(g); ch.hats.bird = g; ch.wings = wings; return g;
}

// ------------------------------------------------------------ contact shadows
const blobTex = canvasTex(128, 128, (x) => { const g = x.createRadialGradient(64, 64, 4, 64, 64, 64); g.addColorStop(0, 'rgba(20,12,16,0.55)'); g.addColorStop(0.55, 'rgba(20,12,16,0.3)'); g.addColorStop(1, 'rgba(20,12,16,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
export function blob(parent) { const b = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false })); b.rotation.x = -Math.PI / 2; b.renderOrder = 2; parent.add(b); return b; }
export function blobUnder(b, ch, floorY = 0) { const p = ch.root.position; const h = Math.max(0, p.y - floorY); b.visible = ch.root.visible; b.position.set(p.x + 0.1, floorY + 0.012, p.z + 0.08); b.scale.setScalar(ch.R * 1.08 / (1 + h * 0.35)); b.material.opacity = 1 / (1 + h * 0.6); }

// ------------------------------------------------------------ camera
// framing: pivot (Vector3), az/el degrees, d distance, sx/sy where the pivot lands on screen, fov, roll, ap (DOF)
export function solveCam(f) {
  const tf = Math.tan(f.fov * DEG / 2), d = f.d, pv = f.pivot;
  const dir = V(Math.sin(f.az * DEG) * Math.cos(f.el * DEG), Math.sin(f.el * DEG), Math.cos(f.az * DEG) * Math.cos(f.el * DEG));
  const pos = pv.clone().add(dir.clone().multiplyScalar(d));
  const fwd = dir.clone().negate();
  const right = new THREE.Vector3().crossVectors(fwd, V(0, 1, 0)).normalize();
  const up = new THREE.Vector3().crossVectors(right, fwd).normalize();
  const nx = ((f.sx ?? 540) - W / 2) / (W / 2), ny = -((f.sy ?? 960) - H / 2) / (H / 2);
  const look = pv.clone().sub(right.multiplyScalar(nx * d * tf * (W / H))).sub(up.multiplyScalar(ny * d * tf));
  return { pos, look };
}
export function lerpFraming(a, b, k) {
  const o = {}; for (const key of Object.keys(a)) { const x = a[key], y = b[key] ?? x; o[key] = x && x.isVector3 ? x.clone().lerp(y, k) : (typeof x === 'number' ? lerp(x, y, k) : x); } return o;
}
export function applyCam(F, shake = 0, t = 0) {
  const c = solveCam(F); camera.fov = F.fov ?? 34; camera.updateProjectionMatrix();
  camera.position.copy(c.pos).add(V(nz(t * 9, 1) * shake, nz(t * 9, 2) * shake, nz(t * 9, 3) * shake * 0.5));
  camera.up.set(0, 1, 0); camera.lookAt(c.look); if (F.roll) camera.rotateZ(F.roll * DEG); camera.updateMatrixWorld();
  bokeh.uniforms.focus.value = camera.position.distanceTo(F.focus || F.pivot);
  bokeh.uniforms.aperture.value = F.ap ?? 0.0008; bokeh.uniforms.maxblur.value = 0.006; bokeh.enabled = (F.ap ?? 0.0008) > 0;
}
export function scr(v) { const p = v.clone().project(camera); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; }
export function headInfo(ch) {
  const c = new THREE.Vector3(); ch.body.getWorldPosition(c);
  const right = V(1, 0, 0).applyQuaternion(camera.quaternion);
  const R = ch.R * ch.sq.scale.y;
  const [x, y] = scr(c), [x2] = scr(c.clone().add(right.multiplyScalar(ch.R))), [, yt] = scr(c.clone().add(V(0, R, 0)));
  return { x, y, r: Math.abs(x2 - x), top: yt, world: c };
}
export const onScreen = hi => hi.x > -hi.r && hi.x < W + hi.r && hi.y > -hi.r && hi.y < H + hi.r;

// ------------------------------------------------------------ 2D overlays
export function drawGL(filter = 'saturate(1.06) contrast(1.03)') {
  scene.updateMatrixWorld();
  renderer.setClearColor(0x000000, 1); composer.render();
  if (lookV >= 2) { drawLook2(); return; }
  ctx.save(); ctx.filter = filter; ctx.drawImage(renderer.domElement, 0, 0); ctx.restore();
}
const glowC = document.createElement('canvas'); glowC.width = 270; glowC.height = 480; const gx = glowC.getContext('2d');
function drawLook2() {
  ctx.save(); ctx.filter = 'saturate(1.2) contrast(1.09)'; ctx.drawImage(renderer.domElement, 0, 0); ctx.restore();
  // glow: only the brightest warm parts (windows, lamps, fairy lights), blurred and added back
  gx.save(); gx.filter = 'brightness(0.62) contrast(3.4) blur(9px)'; gx.drawImage(renderer.domElement, 0, 0, 270, 480); gx.restore();
  gx.save(); gx.globalCompositeOperation = 'multiply'; gx.fillStyle = '#ffb45a'; gx.fillRect(0, 0, 270, 480); gx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.5; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(glowC, 0, 0, W, H); ctx.restore();
  // night grade: cool top, warm floor
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(40,60,150,0.5)'); g.addColorStop(0.45, 'rgba(90,80,140,0.12)'); g.addColorStop(1, 'rgba(255,190,120,0.22)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
}
export function spotlight(x, y, r, a = 0.42, warm = 0.3) {
  const r0 = Math.max(250, r * 1.25), r1 = Math.max(860, r * 3.3);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; const g = ctx.createRadialGradient(x, y, r0, x, y, r1); const m = (k) => `rgb(${255 - 175 * a * k | 0},${255 - 185 * a * k | 0},${255 - 120 * a * k | 0})`;
  g.addColorStop(0, m(0)); g.addColorStop(0.35, m(0.55)); g.addColorStop(0.7, m(1)); g.addColorStop(1, m(1.25)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const q = ctx.createRadialGradient(x, y - r * 0.4, r * 0.1, x, y, r1 * 0.72); q.addColorStop(0, `rgba(255,236,196,${warm})`); q.addColorStop(1, 'rgba(255,236,196,0)'); ctx.fillStyle = q; ctx.fillRect(0, 0, W, H); ctx.restore();
}
export function vignette(a = 0.28, col = '0,0,0') { const vg = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.32, W / 2, H * 0.5, H * 0.74); vg.addColorStop(0, `rgba(${col},0)`); vg.addColorStop(1, `rgba(${col},${a})`); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H); }
const GRAIN = Array.from({ length: 4 }, (_, gi) => { const c = document.createElement('canvas'); c.width = 540; c.height = 960; const x = c.getContext('2d'); const im = x.createImageData(540, 960); const r = rng(101 + gi); for (let i = 0; i < im.data.length; i += 4) { const v = 128 + (r() + r() + r() - 1.5) * 120; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } x.putImageData(im, 0, 0); return c; });
export function grain(t, a = 0.07) { ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = a; ctx.drawImage(GRAIN[Math.round(t * 30) % 4], 0, 0, W, H); ctx.restore(); }
const FLAKES = (() => { const r = rng(77); return Array.from({ length: 160 }, () => ({ x: r() * W, y: r() * H, s: 3 + r() * 9, v: 60 + r() * 140, ph: r() * 6 })); })();
export function snow(t, a = 0.9, n = 140) {
  ctx.save(); ctx.fillStyle = '#ffffff';
  for (let i = 0; i < n; i++) { const f = FLAKES[i]; const y = (f.y + t * f.v) % (H + 40) - 20; const x = (f.x + Math.sin(t * 1.3 + f.ph) * 26 + W) % W; ctx.globalAlpha = a * (0.5 + 0.5 * (f.s / 12)); ctx.beginPath(); ctx.arc(x, y, f.s * 0.5 + 1, 0, 7); ctx.fill(); }
  ctx.restore();
}
export function fitFont(text, maxW, size, fam = 'Anton', min = 36) { ctx.font = `${size}px ${fam}`; while (ctx.measureText(text).width > maxW && size > min) { size -= 2; ctx.font = `${size}px ${fam}`; } return size; }
// hook text: up to 2 lines, Anton, white with thick ink stroke; words between *stars* are yellow
export function hookText(lines, { y = 400, size = 100, a = 1, pop = 1, color = '#fff', hi = '#FFD23F', box = false, maxW = 960 } = {}) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  const L = Array.isArray(lines) ? lines : [lines];
  let sz = size; for (const ln of L) sz = Math.min(sz, fitFont(ln.replace(/\*/g, ''), maxW, size));
  ctx.font = `${sz}px Anton`;
  const lh = sz * 1.1, cy = y + (L.length - 1) * lh / 2;
  ctx.translate(W / 2, cy); ctx.scale(pop, pop); ctx.translate(-W / 2, -cy);
  L.forEach((ln, i) => {
    const parts = ln.split('*'); const tw = ctx.measureText(parts.join('')).width; let x = W / 2 - tw / 2; const yy = y + i * lh;
    if (box) { ctx.fillStyle = 'rgba(20,14,24,0.8)'; ctx.beginPath(); ctx.roundRect(x - 26, yy - sz * 0.62, tw + 52, sz * 1.22, 18); ctx.fill(); }
    ctx.lineWidth = Math.max(10, sz * 0.2); ctx.strokeStyle = '#111'; ctx.textAlign = 'left';
    parts.forEach((p, j) => { ctx.strokeText(p, x, yy); ctx.fillStyle = j % 2 ? hi : color; ctx.fillText(p, x, yy); x += ctx.measureText(p).width; });
  });
  ctx.restore();
}
export const isKey = w => /\d/.test(w) || (w.replace(/\W/g, '').length > 1 && w.replace(/\W/g, '') === w.replace(/\W/g, '').toUpperCase());
function wrap(words, maxW) { const lines = [[]]; let w = 0; const sp = ctx.measureText(' ').width; for (let i = 0; i < words.length; i++) { const ww = ctx.measureText(words[i]).width; if (lines[lines.length - 1].length && w + sp + ww > maxW) { lines.push([]); w = 0; } lines[lines.length - 1].push(i); w += (lines[lines.length - 1].length > 1 ? sp : 0) + ww; } return lines; }
// speech bubble, subtitle style: the line is split into chunks of at most 2 lines (sentence breaks first);
// the chunk holding the current word pops in at full size with ALL its words, the word being spoken does a small pop.
export function bubbleChunks(words, size, maxW, maxLines = 2) {
  ctx.font = `900 ${size}px Nunito`;
  const fitsAt = (a, b, sz) => { ctx.font = `900 ${sz}px Nunito`; return wrap(words.slice(a, b), maxW).length <= maxLines; };
  const fits = (a, b) => fitsAt(a, b, size) || fitsAt(a, b, 56) || fitsAt(a, b, 50);
  const sent = []; let a = 0;
  words.forEach((w, i) => { if (/[.!?]$|\.\.\.$/.test(w) && i < words.length - 1) { sent.push([a, i + 1]); a = i + 1; } });
  sent.push([a, words.length]);
  const out = [];
  for (const [s0, s1] of sent) {
    if (out.length && fits(out[out.length - 1][0], s1) && (s1 - out[out.length - 1][0]) <= 7) { out[out.length - 1][1] = s1; continue; }
    if (fits(s0, s1)) { out.push([s0, s1]); continue; }
    let k = s0; while (k < s1) { let e = k + 1; while (e < s1 && fits(k, e + 1)) e++; out.push([k, e]); k = e; }
  }
  return out;
}
// voice override: when a clip carries real voice timings (teaser / voiced preview), bubbles and mouths follow them
export const VO = { list: null };
export function voFind(text) { return VO.list ? VO.list.find(v => v.text === text) : null; }
export const voStart = (text, d) => { const v = voFind(text); return v ? v.start : d; };
export function bubble(text, ch, t, t0, o = {}) {
  const vv = voFind(text); if (vv) { t0 = vv.start; o = { ...o, wt: vv.wt }; }
  if (t < t0 - 0.05) return null;
  const allWords = text.split(' '), wps = o.wps ?? 3.4;
  const wt = o.wt || allWords.map((_, i) => t0 + i / wps);
  const maxW = o.maxW ?? 820;
  let size = o.size ?? 64;
  const chunks = bubbleChunks(allWords, size, maxW, o.maxLines ?? 2);
  let ci = 0; chunks.forEach((c, k) => { if (t + 0.02 >= wt[c[0]]) ci = k; });
  const [c0, c1] = chunks[ci]; const words = allWords.slice(c0, c1); const tc = ci === 0 ? t0 : wt[c0];
  let cur = -1; for (let i = c0; i < c1; i++) if (t + 0.02 >= wt[i]) cur = i - c0;
  let lines; for (; size >= 48; size -= 2) { ctx.font = `900 ${size}px Nunito`; lines = wrap(words, maxW); if (lines.length <= (o.maxLines ?? 2)) break; }
  ctx.font = `900 ${size}px Nunito`; const sp = ctx.measureText(' ').width, wW = words.map(w => ctx.measureText(w).width);
  const lineW = lines.map(ln => ln.reduce((a, i, j) => a + wW[i] + (j ? sp : 0), 0));
  const lh = Math.round(size * 1.16), padX = 36, padY = 24, bw = Math.max(240, Math.max(...lineW) + padX * 2), bh = lines.length * lh + padY * 2;
  const hi = ch ? headInfo(ch) : null;
  let cx = o.cx ?? (hi ? hi.x : 540), yb = o.yb ?? (hi ? hi.top - 64 : 700);
  yb = clamp(yb, SAFE_TOP + 40 + bh, SAFE_BOT - 60);
  cx = clamp(cx, 60 + bw / 2, 1020 - bw / 2); const x0 = cx - bw / 2, y0 = yb - bh;
  const inK = tc < 0.15 ? 1 : smooth(tc - 0.05, tc + 0.08, t), sc = 0.82 + 0.18 * easeOut(inK) + 0.07 * Math.sin(Math.PI * inK);
  ctx.save(); ctx.globalAlpha = inK * (o.a ?? 1); ctx.translate(cx, yb); ctx.scale(sc, sc); ctx.translate(-cx, -yb);
  ctx.shadowColor = 'rgba(0,0,0,0.28)'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 8;
  ctx.lineJoin = 'round'; ctx.lineWidth = 10; ctx.strokeStyle = '#1A1420'; const bg = o.bg || '#fff'; ctx.fillStyle = bg;
  if (hi && o.tail !== false && onScreen(hi)) {
    const above = hi.y < y0; const below = hi.y > y0 + bh; const bx = clamp(hi.x, x0 + 60, x0 + bw - 60);
    const base = above ? [clamp(hi.x, x0 + bw * 0.6, x0 + bw - 60), y0] : below ? [bx, y0 + bh] : [hi.x < x0 ? x0 : x0 + bw, clamp(hi.y, y0 + 40, y0 + bh - 40)];
    const dx = base[0] - hi.x, dy = base[1] - hi.y, dl = Math.hypot(dx, dy) || 1, rr = hi.r + 16;
    const tip = [hi.x + dx / dl * rr, hi.y + dy / dl * rr]; if (below && tip[1] < base[1] + 22) tip[1] = base[1] + 22; if (above) { tip[0] = base[0] + clamp((hi.x - base[0]) * 0.3, -40, 40); tip[1] = y0 - 46; }
    const horiz = !below && !above, w2 = 28, ux = horiz ? 0 : 1, uy = horiz ? 1 : 0;
    ctx.beginPath(); ctx.roundRect(x0, y0, bw, bh, 36); ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.beginPath(); ctx.moveTo(base[0] - ux * w2, base[1] - uy * w2); ctx.quadraticCurveTo((base[0] + tip[0]) / 2 - ux * 8, (base[1] + tip[1]) / 2 - uy * 8, tip[0], tip[1]);
    ctx.quadraticCurveTo((base[0] + tip[0]) / 2 + ux * 12, (base[1] + tip[1]) / 2 + uy * 12, base[0] + ux * w2, base[1] + uy * w2); ctx.closePath(); ctx.stroke(); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x0, y0, bw, bh, 36); ctx.stroke(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(base[0] - ux * (w2 - 3), base[1] - uy * (w2 - 3)); ctx.lineTo(base[0] + ux * (w2 - 3), base[1] + uy * (w2 - 3)); ctx.lineWidth = 14; ctx.strokeStyle = bg; ctx.stroke();
  } else { ctx.beginPath(); ctx.roundRect(x0, y0, bw, bh, 36); ctx.fill(); ctx.shadowColor = 'transparent'; ctx.stroke(); }
  ctx.shadowColor = 'transparent';
  const nm = o.name ?? (ch ? NAMES[ch.code] : null);
  if (nm && o.chip !== false) { ctx.font = '36px Anton'; const nw = ctx.measureText(nm).width + 30; ctx.fillStyle = o.chipC || (ch && KEYC[ch.code]) || '#333'; ctx.strokeStyle = '#1A1420'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x0 + 24, y0 - 28, nw, 50, 12); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#fff'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillText(nm, x0 + 39, y0 - 2); }
  ctx.font = `900 ${size}px Nunito`; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  lines.forEach((ln, r) => { let x = x0 + (bw - lineW[r]) / 2; const y = y0 + padY + lh * (r + 1) - lh * 0.24;
    ln.forEach((i, j) => { if (j) x += sp; const wi = wt[c0 + i]; const said = i <= cur; const pk = Math.sin(Math.PI * clamp((t - wi + 0.03) / 0.18)), pop = 1 + 0.035 * pk;
      ctx.fillStyle = isKey(words[i]) ? '#D2232A' : '#16131a'; ctx.globalAlpha = inK * (o.a ?? 1) * (said || o.flat ? 1 : 0.92);
      ctx.save(); ctx.translate(x + wW[i] / 2, y - size * 0.35 - 9 * pk); ctx.scale(pop, pop); ctx.fillText(words[i], -wW[i] / 2, size * 0.35); ctx.restore(); x += wW[i]; }); });
  ctx.restore();
  return { x0, y0, bw, bh };
}
export const talkAmt = (t, t0, text, wps = 3.4) => { const v = voFind(text); if (v) { if (t < v.start || t > v.end) return 0; return clamp((v.env[Math.floor((t - v.start) * 30)] || 0) * 1.1); } const n = text.split(' ').length; return (t >= t0 && t < t0 + n / wps + 0.1) ? 0.25 + 0.6 * Math.abs(Math.sin((t - t0) * 17)) : 0; };
export function drawAnger(x, y, s, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 + 0.1 * Math.sin(t * 20)), s * (1 + 0.1 * Math.sin(t * 20))); ctx.strokeStyle = '#E0262E'; ctx.lineWidth = 9; ctx.lineCap = 'round'; for (let i = 0; i < 4; i++) { ctx.save(); ctx.rotate(i * Math.PI / 2); ctx.beginPath(); ctx.moveTo(10, 30); ctx.quadraticCurveTo(12, 12, 30, 10); ctx.stroke(); ctx.restore(); } ctx.restore(); }
export function drawSweat(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#8fd3ff'; ctx.strokeStyle = '#121014'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(0, -30); ctx.quadraticCurveTo(22, 2, 0, 18); ctx.quadraticCurveTo(-22, 2, 0, -30); ctx.fill(); ctx.stroke(); ctx.restore(); }
export function drawStar(x, y, s, rot, col = '#FFD23F') { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.fillStyle = col; ctx.strokeStyle = '#121014'; ctx.lineWidth = 4; ctx.beginPath(); for (let i = 0; i < 8; i++) { const r = i % 2 ? 9 : 28; const a = i * Math.PI / 4; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
export function drawNote(x, y, s, rot = 0, col = '#1A1420') { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.fillStyle = col; ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.beginPath(); ctx.ellipse(0, 0, 18, 13, -0.4, 0, 7); ctx.stroke(); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(15, -4); ctx.lineTo(15, -62); ctx.quadraticCurveTo(30, -50, 40, -34); ctx.stroke(); ctx.restore(); }
export function burst(x, y, k, txt, { s = 1, col = '#FFD23F', tc = '#E0262E', fs = 70 } = {}) {
  if (k < 0 || k > 1) return; ctx.save(); ctx.globalAlpha = 1 - smooth(0.8, 1, k); ctx.translate(x, y); const sc = s * (0.6 + 0.5 * easeOut(Math.min(1, k * 3))); ctx.scale(sc, sc);
  ctx.fillStyle = col; ctx.strokeStyle = '#121014'; ctx.lineWidth = 7; ctx.beginPath(); for (let i = 0; i < 20; i++) { const r = i % 2 ? 62 : 122; const a = i * Math.PI / 10; ctx.lineTo(Math.cos(a) * r * 1.35, Math.sin(a) * r * 0.85); } ctx.closePath(); ctx.fill(); ctx.stroke();
  if (txt) { ctx.fillStyle = tc; const fz = fitFont(txt, 280, fs); ctx.font = `${fz}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#121014'; ctx.strokeText(txt, 0, 4); ctx.fillText(txt, 0, 4); }
  ctx.restore();
}
export function stamp(txt, t, t0, { x = 540, y = 700, size = 200, rot = -7, col = '#FFD23F', sub = null, plate = false } = {}) {
  if (t < t0) return; const k = clamp((t - t0) * 30 / 4); const s2 = lerp(2.4, 1, easeOut(k));
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot * DEG); ctx.scale(s2, s2); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  const sz = fitFont(txt, plate ? 880 : 940, size); ctx.font = `${sz}px Anton`;
  if (plate) { const s3 = sub ? fitFont(sub, 900, 56) : 0; ctx.font = `${sz}px Anton`; const w = ctx.measureText(txt).width + 56, up = sub ? sz * 0.52 + s3 * 1.04 + 26 : sz * 0.62 + 12, h = up + sz * 0.62 + 12; // dark plate: the fact stays readable over any flag
    ctx.save(); ctx.globalAlpha *= 0.86; ctx.fillStyle = '#1A1420'; ctx.beginPath(); ctx.roundRect(-w / 2, -up, w, h, 26); ctx.fill(); ctx.restore(); }
  ctx.lineWidth = sz * 0.12; ctx.strokeStyle = '#1A1420'; ctx.strokeText(txt, 0, 0); ctx.fillStyle = col; ctx.fillText(txt, 0, 0);
  if (sub) { const s3 = fitFont(sub, 900, 56); ctx.font = `${s3}px Anton`; ctx.lineWidth = 13; const dy = -(sz * 0.52 + s3 * 0.52 + 10); ctx.strokeText(sub, 0, dy); ctx.fillStyle = '#fff'; ctx.fillText(sub, 0, dy); }
  ctx.restore();
}
export function chip(txt, x, y, { bg = '#FFD23F', fg = '#1A1420', size = 46, a = 1, rot = 0, s = 1 } = {}) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.font = `${size}px Anton`; const tw = ctx.measureText(txt).width, w = tw + size * 1.3, h = size * 1.55;
  ctx.fillStyle = bg; ctx.strokeStyle = '#1A1420'; ctx.lineWidth = 7; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, h / 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 3); ctx.restore();
}
export function symbolsFor(ch, mood, t) {
  if (!ch.root.visible) return; const hi = headInfo(ch); if (hi.r < 45 || !onScreen(hi)) return;
  if (mood === 'angry' || mood === 'fury') drawAnger(hi.x + hi.r * 0.72, hi.y - hi.r * 0.78, hi.r / 160, t);
  if (mood === 'nervous' || mood === 'shock') drawSweat(hi.x - hi.r * 0.92, hi.y - hi.r * 0.55 + ((t * 90) % 40), hi.r / 170);
}
export function toURL(fmt) { return fmt === 'none' ? null : out.toDataURL(fmt === 'png' ? 'image/png' : 'image/jpeg', 0.92); }

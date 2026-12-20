// Country Court 3D scene 'garage_court' (garage -> Mannheim 1886 -> courtroom, loops back to the garage).
// Deterministic renderAt(t) -> JPEG data URL. Sets, props and special behaviour live here; the per-episode
// timing data (marks, positions, moods, body acts, blinks, bubble splits, camera shots) comes from
// plan.json -> d3, which plan.py copies from eps/<slug>.3d.json. Time values there are JS expressions.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const W = 1080, H = 1920;
const qs = new URLSearchParams(location.search);
const P = await (await fetch(qs.get('plan'))).json();
const LAND = await (await fetch('/dl/ne_110m_land.geojson')).json();
for (const [fam, url, wt] of [['Anton', '/web/Anton-Regular.ttf', '400'], ['Nunito', '/web/nunito-latin-900-normal.woff2', '900']]) {
  const f = new FontFace(fam, `url(${url})`, { weight: wt }); await f.load(); document.fonts.add(f);
}

// ------------------------------------------------------------ renderer
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const out = document.createElement('canvas'); out.width = W; out.height = H;
const ctx = out.getContext('2d');
document.body.appendChild(out);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 200);
const rt = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
const composer = new EffectComposer(renderer, rt); composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
const bokeh = new BokehPass(scene, camera, { focus: 10, aperture: 0.002, maxblur: 0.008 });
composer.addPass(bokeh);
composer.addPass(new OutputPass());
const fireLight = new THREE.PointLight(0xff7a26, 0, 14, 1.6); scene.add(fireLight);
const hemi = new THREE.HemisphereLight(0xfff0dc, 0x5e4a5c, 1.5); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffdcb0, 2.45);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10, near: 1, far: 50 });
sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.03;
scene.add(sun); scene.add(sun.target);

// ------------------------------------------------------------ helpers
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
const easeOut = k => 1 - Math.pow(1 - k, 3);
const smooth = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const nz = (t, s) => Math.sin(t * 1.7 + s) * 0.5 + Math.sin(t * 3.1 + s * 2.3) * 0.3 + Math.sin(t * 5.3 + s * 0.7) * 0.2;
const V = (x, y, z) => new THREE.Vector3(x, y, z);

const gradTex = (() => {          // flat 2-tone cel with a soft terminator (no 3rd band, no gloss)
  const N = 32, d = new Uint8Array(N * 4);
  for (let i = 0; i < N; i++) { const x = i / (N - 1); const k = Math.min(1, Math.max(0, (x - 0.36) / 0.16)); const v = Math.round(255 * (0.64 + 0.36 * k * k * (3 - 2 * k))); d.set([v, v, v, 255], i * 4); }
  const t = new THREE.DataTexture(d, N, 1); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
})();
function toon(color, o = {}) {
  const m = new THREE.MeshToonMaterial({ color, map: o.map || null, gradientMap: gradTex });
  if (o.emissive) m.emissive = new THREE.Color(o.emissive);
  if (o.transparent) { m.transparent = true; m.opacity = o.opacity ?? 1; }
  const spec = 0, rim = o.rimKeep || 0;   // final look: no specular/gloss on anything
  if (spec || rim) {
    m.onBeforeCompile = sh => {
      sh.uniforms.uSpec = { value: spec }; sh.uniforms.uRim = { value: rim };
      sh.fragmentShader = 'uniform float uSpec; uniform float uRim;\n' + sh.fragmentShader.replace('#include <dithering_fragment>', `#include <dithering_fragment>
        vec3 Vd = normalize(vViewPosition);
        float fr = 1.0 - clamp(dot(normal, Vd), 0.0, 1.0);
        gl_FragColor.rgb += uRim * smoothstep(0.6, 0.78, fr) * vec3(0.85, 0.9, 1.0);
        vec3 Ld = normalize(vec3(-0.5, 0.7, 0.55));
        float sp = max(dot(normal, normalize(Ld + Vd)), 0.0);
        gl_FragColor.rgb += uSpec * (smoothstep(0.982, 0.987, sp) * 0.32 + smoothstep(0.88, 0.98, sp) * 0.05);`);
    };
    m.customProgramCacheKey = () => `t${spec}_${rim}`;
  }
  return m;
}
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
function ol(mesh, w = 0.03, color) {
  const o = new THREE.Mesh(mesh.geometry, olMat(w * OLK, color)); o.castShadow = false; o.receiveShadow = false;
  o.userData.isOutline = true; mesh.add(o); return mesh;
}
function M(geo, mat, { cast = true, recv = true, outline = 0, olc } = {}) {
  const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = recv; if (outline) ol(m, outline, olc); return m;
}
const rbox = (x, y, z, r = 0.06, s = 3) => new RoundedBoxGeometry(x, y, z, s, Math.min(r, x / 2.01, y / 2.01, z / 2.01));
function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData.canvas = c; return t;
}
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// ------------------------------------------------------------ flags
const WHITE = '#F7F5F0';
function flagCanvas(code) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
  const bands = (cols, vert) => cols.forEach((col, i) => { x.fillStyle = col; const a = Math.round(i * 512 / cols.length), b = Math.round((i + 1) * 512 / cols.length); vert ? x.fillRect(a, 0, b - a, 512) : x.fillRect(0, a, 512, b - a); });
  if (code === 'de') bands(['#1B1B20', '#E0262E', '#F4C531'], false);
  if (code === 'it') bands(['#109A4F', WHITE, '#D72A3C'], true);
  if (code === 'fr') bands(['#2156B0', WHITE, '#EC3D33'], true);
  if (code === 'jp') { x.fillStyle = WHITE; x.fillRect(0, 0, 512, 512); x.fillStyle = '#C8102E'; x.beginPath(); x.arc(256, 256, 154, 0, 7); x.fill(); }
  return c;
}
function earthCanvas() {
  const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 1024); g.addColorStop(0, '#2f78cf'); g.addColorStop(0.5, '#3a8de0'); g.addColorStop(1, '#2f78cf');
  x.fillStyle = g; x.fillRect(0, 0, 2048, 1024);
  const pt = ([lo, la]) => [(lo + 180) / 360 * 2048, (90 - la) / 180 * 1024];
  x.fillStyle = '#5cb84e'; x.strokeStyle = '#2f7d32'; x.lineWidth = 5; x.lineJoin = 'round';
  for (const f of LAND.features) {
    const polys = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
    for (const poly of polys) for (const ring of poly) {
      x.beginPath(); ring.forEach((p, i) => { const [a, b] = pt(p); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath(); x.fill(); x.stroke();
    }
  }
  x.fillStyle = '#f4f8ff'; x.fillRect(0, 0, 2048, 40); x.fillRect(0, 960, 2048, 64);   // ice caps
  return c;
}
function ballGeo(planar = true) {
  const g = new THREE.SphereGeometry(1, 80, 60);
  if (planar) { const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) * 0.5 + 0.5, p.getY(i) * 0.5 + 0.5); }
  return g;
}
const BALLGEO = ballGeo(true), EARTHGEO = ballGeo(false);
const EYEGEO = new THREE.SphereGeometry(1, 40, 28);

// ------------------------------------------------------------ eyes / mouth
function eyeMat(lidC, side) {
  return new THREE.ShaderMaterial({
    uniforms: {
      lidT: { value: 0.2 }, lidTilt: { value: 0 }, lowT: { value: 0 }, lowTilt: { value: 0 }, lowArc: { value: 0 },
      side: { value: side }, pup: { value: new THREE.Vector2() }, pupR: { value: 0.36 }, lidC: { value: new THREE.Color(lidC) },
    },
    vertexShader: `varying vec3 vP; varying vec3 vN; void main(){ vP = position; vN = normalize(normalMatrix * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float lidT, lidTilt, lowT, lowTilt, lowArc, side, pupR; uniform vec2 pup; uniform vec3 lidC; varying vec3 vP; varying vec3 vN;
      void main(){
        vec2 q = vP.xy; float ox = q.x * side; float aa = 0.03;
        vec3 ink = vec3(0.025, 0.02, 0.03);
        vec3 col = vec3(1.0);
        float d = length((q - pup) * vec2(1.0, 0.92));
        col = mix(col, vec3(0.03, 0.03, 0.045), 1.0 - smoothstep(pupR - aa, pupR + aa, d));
        vec2 hl = q - pup - vec2(-0.38, 0.4) * pupR;
        col = mix(col, vec3(1.0), 1.0 - smoothstep(0.3 * pupR - aa, 0.3 * pupR + aa, length(hl)));
        float sh = 0.8 + 0.2 * clamp(vN.z, 0.0, 1.0);
        col *= sh;
        float ly = 1.0 - 2.0 * lidT + lidTilt * ox;
        float by = -1.0 + 2.0 * lowT + lowTilt * ox + lowArc * (1.0 - ox * ox);
        float lw = 0.17;
        float rr = length(q);
        if (lidT > 0.01) { col = mix(col, ink, smoothstep(ly - lw - aa, ly - lw + aa, q.y)); col = mix(col, lidC * sh, smoothstep(ly - aa, ly + aa, q.y)); }
        if (lowT > 0.01) { col = mix(col, ink, 1.0 - smoothstep(by + lw - aa, by + lw + aa, q.y)); col = mix(col, lidC * sh, 1.0 - smoothstep(by - aa, by + aa, q.y)); }
        col = mix(col, ink, smoothstep(0.78 - aa, 0.78 + aa, rr));
        gl_FragColor = vec4(col, 1.0);
        #include <colorspace_fragment>
      }`,
  });
}
const MOODS = {
  neutral: { lidT: 0.1, lidTilt: 0.0, lowT: 0.0, lowTilt: 0, lowArc: 0, pupR: 0.37, es: 1.0, mouth: 'line0' },
  smug:    { lidT: 0.36, lidTilt: -0.12, lowT: 0.14, lowTilt: 0, lowArc: 0, pupR: 0.37, es: 1.0, mouth: 'smirk' },
  angry:   { lidT: 0.4, lidTilt: 0.62, lowT: 0.1, lowTilt: 0, lowArc: 0, pupR: 0.34, es: 1.0, mouth: 'frown' },
  shock:   { lidT: 0.0, lidTilt: 0.0, lowT: 0.0, lowTilt: 0, lowArc: 0, pupR: 0.2, es: 1.2, mouth: 'o' },
  sad:     { lidT: 0.34, lidTilt: -0.55, lowT: 0.0, lowTilt: 0, lowArc: 0, pupR: 0.38, es: 1.0, mouth: 'frown' },
  happy:   { lidT: 0.04, lidTilt: 0.0, lowT: 0.2, lowTilt: 0, lowArc: 0.32, pupR: 0.37, es: 1.0, mouth: 'smile' },
  nervous: { lidT: 0.08, lidTilt: -0.35, lowT: 0.0, lowTilt: 0, lowArc: 0, pupR: 0.24, es: 1.08, mouth: 'wavy' },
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

function makeBall(code, o = {}) {
  const R = o.R || 1;
  const root = new THREE.Group();            // on the floor
  const lean = new THREE.Group(); root.add(lean);
  const sq = new THREE.Group(); lean.add(sq); // scale about the contact point
  const body = new THREE.Group(); body.position.y = R; sq.add(body);
  let flagC, mat;
  if (code === 'earth') { flagC = earthCanvas(); const t = new THREE.CanvasTexture(flagC); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; mat = toon(0xffffff, { map: t, spec: 1, rim: 0.25 }); }
  else { flagC = flagCanvas(code); const t = new THREE.CanvasTexture(flagC); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; mat = toon(0xffffff, { map: t, spec: 1, rim: code === 'de' ? 0.55 : 0.22 }); }
  const ball = M(code === "earth" ? EARTHGEO : BALLGEO, mat, { outline: 0.074 });
  if (code === 'earth') ball.rotation.y = -Math.PI / 2 + 0.35;
  ball.scale.setScalar(R); body.add(ball);
  const face = new THREE.Group(); face.scale.setScalar(R); body.add(face);
  const fx = flagC.getContext('2d');
  const sample = (u, v) => {
    if (code === 'earth') return '#2a66b3';
    const d = fx.getImageData(Math.floor(clamp(u) * 511), Math.floor((1 - clamp(v)) * 511), 1, 1).data;
    const k = 0.62; return `rgb(${d[0] * k | 0},${d[1] * k | 0},${d[2] * k | 0})`;
  };
  const eyes = [];
  for (const s of [-1, 1]) {
    const dir = V(s * 0.35, 0.16, 0.92).normalize();
    const pos = dir.clone().multiplyScalar(0.975);
    const lidC = sample(pos.x * 0.5 + 0.5, pos.y * 0.5 + 0.5);
    const em = eyeMat(lidC, s);
    const eye = M(EYEGEO, em, { cast: false, recv: false });
    const sx = 0.235, sy = 0.29, sz = 0.075;
    eye.scale.set(sx, sy, sz);
    const holder = new THREE.Group(); holder.position.copy(pos); holder.lookAt(pos.clone().multiplyScalar(2)); holder.add(eye);
    face.add(holder); eyes.push({ eye, em, holder, base: [sx, sy, sz] });
  }
  // mouth: open ellipse + closed line shapes
  const mdir = V(0, -0.34, 0.94).normalize(), mpos = mdir.clone().multiplyScalar(0.985);
  const mh = new THREE.Group(); mh.position.copy(mpos); mh.lookAt(mpos.clone().multiplyScalar(2)); face.add(mh);
  const mOpen = M(EYEGEO, MOUTH_SH, { cast: false, recv: false }); mOpen.scale.set(0.13, 0.08, 0.04); mh.add(mOpen);
  const arc = 1.7;
  const lineGeo = new THREE.TorusGeometry(0.13, 0.024, 8, 24, arc);
  const mkArc = (up) => { const g = new THREE.Group(); const m = new THREE.Mesh(lineGeo, INK); m.rotation.z = up ? (Math.PI / 2 - arc / 2) : (-Math.PI / 2 - arc / 2); m.position.y = up ? -0.11 : 0.11; g.add(m); mh.add(g); return g; };
  const mSmile = mkArc(false), mFrown = mkArc(true);
  const mFlat = new THREE.Mesh(new THREE.CapsuleGeometry(0.024, 0.16, 4, 8), INK); mFlat.rotation.z = Math.PI / 2; mh.add(mFlat);
  const ch = { code, R, root, lean, sq, body, ball, face, eyes, mh, mOpen, mSmile, mFrown, mFlat, flagC };
  scene.add(root);
  return ch;
}

// face pose: mood blend + look + talk
function setFace(ch, moodA, moodB, k, look, talk, blink, t) {
  const A = MOODS[moodA] || MOODS.neutral, B = MOODS[moodB] || MOODS.neutral;
  const mix = key => lerp(A[key], B[key], k);
  const mood = k > 0.5 ? moodB : moodA;
  for (const e of ch.eyes) {
    const u = e.em.uniforms;
    let lidT = mix('lidT');
    if (blink > 0) lidT = lerp(lidT, 1.0, blink);
    u.lidT.value = lidT; u.lidTilt.value = mix('lidTilt'); u.lowT.value = mix('lowT'); u.lowArc.value = mix('lowArc');
    u.pupR.value = mix('pupR');
    let px = clamp(look.x, -1, 1) * 0.36, py = clamp(look.y, -1, 1) * 0.3;
    if (mood === 'nervous') { px += Math.sin(t * 31) * 0.04; }
    if (mood === 'happy') py = Math.max(py, 0.05);
    u.pup.value.set(px, py);
    const es = mix('es');
    e.eye.scale.set(e.base[0] * es, e.base[1] * es * (1 - 0.15 * blink), e.base[2]);
  }
  const mshape = mood === 'smug' ? 'smirk' : (MOODS[mood] || MOODS.neutral).mouth;
  const open = talk;
  ch.mOpen.visible = open > 0.06 || mshape === 'o';
  ch.mSmile.visible = !ch.mOpen.visible && (mshape === 'smile' || mshape === 'smirk');
  ch.mFrown.visible = !ch.mOpen.visible && (mshape === 'frown');
  ch.mFlat.visible = !ch.mOpen.visible && (mshape === 'line0' || mshape === 'wavy');
  ch.mh.rotation.z = 0;
  if (ch.mSmile.visible && mshape === 'smirk') { ch.mSmile.rotation.z = 0.25; ch.mSmile.position.x = 0.03; } else { ch.mSmile.rotation.z = 0; ch.mSmile.position.x = 0; }
  if (ch.mOpen.visible) {
    const o = mshape === 'o' && open < 0.06 ? 0.55 : open;
    const wide = mood === 'happy' || mood === 'angry' ? 1.15 : 1.0;
    ch.mOpen.scale.set((mshape === 'o' && open < 0.06 ? 0.075 : 0.12 + 0.03 * o) * wide, 0.02 + 0.13 * o, 0.05);
  }
}

// ------------------------------------------------------------ props
function makeCar() {
  const g = new THREE.Group();
  const paint = toon(0x3a6fc2, { spec: 0.9, rim: 0.25 }), dark = toon(0x2a2c33), glass = toon(0x3b5672, { spec: 1 }), chrome = toon(0xdfe3e8, { spec: 1 });
  const bodyM = M(rbox(3.8, 0.78, 1.8, 0.28), paint, { outline: 0.035 }); bodyM.position.y = 0.78; g.add(bodyM);
  const cab = M(rbox(1.9, 0.72, 1.62, 0.3), glass, { outline: 0.035 }); cab.position.set(-0.35, 1.45, 0); g.add(cab);
  const roof = M(rbox(1.7, 0.12, 1.66, 0.06), paint, { outline: 0.03 }); roof.position.set(-0.4, 1.82, 0); g.add(roof);
  const pillar = M(rbox(0.12, 0.7, 1.64, 0.05), paint); pillar.position.set(-0.35, 1.45, 0); g.add(pillar);
  for (const [x, z] of [[1.2, 0.9], [1.2, -0.9], [-1.25, 0.9], [-1.25, -0.9]]) {
    const w = M(new THREE.CylinderGeometry(0.42, 0.42, 0.34, 28), dark, { outline: 0.03 }); w.rotation.x = Math.PI / 2; w.position.set(x, 0.42, z); g.add(w);
    const hub = M(new THREE.CylinderGeometry(0.2, 0.2, 0.36, 18), chrome); hub.rotation.x = Math.PI / 2; hub.position.set(x, 0.42, z); g.add(hub);
  }
  for (const z of [0.55, -0.55]) {
    const hl = M(new THREE.CylinderGeometry(0.15, 0.15, 0.08, 18), toon(0xfff3c4, { emissive: 0x554422 })); hl.rotation.z = Math.PI / 2; hl.position.set(1.91, 0.88, z); g.add(hl);
  }
  const grille = M(rbox(0.06, 0.25, 0.8, 0.03), dark); grille.position.set(1.9, 0.7, 0); g.add(grille);
  const bump = M(rbox(0.16, 0.16, 1.84, 0.07), chrome, { outline: 0.025 }); bump.position.set(1.92, 0.45, 0); g.add(bump);
  // hood, hinged near the windshield, popped open
  const hinge = new THREE.Group(); hinge.position.set(0.55, 1.18, 0); g.add(hinge);
  const hood = M(rbox(1.35, 0.08, 1.7, 0.04), paint, { outline: 0.03 }); hood.position.set(0.66, 0, 0); hinge.add(hood);
  hinge.rotation.z = 0.95;
  const bay = M(rbox(1.2, 0.2, 1.4, 0.05), toon(0x1b1b1f)); bay.position.set(1.2, 1.12, 0); g.add(bay);
  // fire + smoke
  const fire = new THREE.Group(); fire.position.set(1.2, 1.15, 0); g.add(fire);
  const flameGeo = new THREE.LatheGeometry(Array.from({ length: 14 }, (_, i) => { const y = i / 13; return new THREE.Vector2(Math.pow(Math.sin(Math.PI * Math.min(1, y * 1.15)), 0.9) * (1 - y) * 0.55 + 0.001, y * 1.6); }), 20);
  const fOuter = new THREE.MeshBasicMaterial({ color: 0xff5a14 }), fMid = new THREE.MeshBasicMaterial({ color: 0xffa726 }), fCore = new THREE.MeshBasicMaterial({ color: 0xfff1a0 });
  const flames = [];
  const r = rng(7);
  for (let i = 0; i < 7; i++) {
    const f = new THREE.Group();
    const a = M(flameGeo, fOuter, { cast: false, recv: false }); ol(a, 0.05, 0x7a1d06); f.add(a);
    const b = M(flameGeo, fMid, { cast: false, recv: false }); b.scale.set(0.7, 0.72, 0.7); b.position.z = 0.08; f.add(b);
    const c = M(flameGeo, fCore, { cast: false, recv: false }); c.scale.set(0.4, 0.42, 0.4); c.position.z = 0.16; f.add(c);
    f.position.set((r() - 0.5) * 0.9, 0, (r() - 0.5) * 1.0);
    f.userData = { s: 0.7 + r() * 0.55, ph: r() * 10 };
    fire.add(f); flames.push(f);
  }
  const smokeMat = toon(0x5d5f66), smokeGeo = new THREE.SphereGeometry(1, 24, 18);
  const puffs = [];
  for (let i = 0; i < 12; i++) { const p = M(smokeGeo, smokeMat, { cast: false, recv: false, outline: 0.06, olc: 0x26262b }); p.userData = { ph: i / 12, dx: (r() - 0.5) * 0.9, s: 0.32 + r() * 0.28 }; g.add(p); puffs.push(p); }
  g.userData.fire = fire; g.userData.hinge = hinge;
  g.userData.update = (t, flare) => {
    const Q = f => Math.max(1, Math.round(f * T / (2 * Math.PI))) * 2 * Math.PI / T;   // loop-periodic frequencies
    const sp = T / Math.max(1, Math.round(T / 2.6));
    flames.forEach((f, i) => {
      const u = f.userData, fl = 1 + 0.22 * Math.sin(t * Q(14) + u.ph) + 0.12 * Math.sin(t * Q(23) + u.ph * 2);
      const s = u.s * (1 + 0.5 * flare);
      f.scale.set(s * (1 - 0.08 * Math.sin(t * Q(17) + u.ph)), s * fl, s);
      f.rotation.z = 0.12 * Math.sin(t * Q(6) + u.ph); f.rotation.x = 0.1 * Math.sin(t * Q(5) + u.ph * 1.3);
    });
    puffs.forEach(p => {
      const u = p.userData, ph = ((t / sp + u.ph) % 1 + 1) % 1;
      p.position.set(1.2 - ph * 1.2 + 0.25 * Math.sin(t * Q(1.3) + u.ph * 9), 1.8 + ph * 4.6, u.dx * 0.9 + 0.3 * Math.sin(t * Q(0.9) + u.ph * 5));
      p.scale.setScalar(u.s * (0.25 + 0.75 * Math.sin(Math.PI * Math.min(1, ph * 1.05))));
    });
  };
  return g;
}

function spokedWheel(R, mat, tyre) {
  const g = new THREE.Group();
  g.add(M(new THREE.TorusGeometry(R, R * 0.06, 10, 48), tyre, { outline: 0.02 }));
  g.add(M(new THREE.TorusGeometry(R * 0.9, R * 0.03, 8, 48), mat));
  const hub = M(new THREE.CylinderGeometry(R * 0.12, R * 0.12, R * 0.3, 16), mat, { outline: 0.015 }); hub.rotation.x = Math.PI / 2; g.add(hub);
  const sg = new THREE.CylinderGeometry(0.012, 0.012, R * 0.9, 6);
  for (let i = 0; i < 16; i++) { const s = M(sg, mat); const a = i / 16 * Math.PI * 2; s.position.set(Math.cos(a) * R * 0.45, Math.sin(a) * R * 0.45, 0); s.rotation.z = a - Math.PI / 2; g.add(s); }
  return g;
}
function makeBenz() {
  const g = new THREE.Group();
  const iron = toon(0x2b2f2a, { spec: 0.6 }), tyre = toon(0x18181a), brass = toon(0xc49a46, { spec: 1 }), leather = toon(0x6a2e22, { spec: 0.4 }), wood = toon(0x8a5a32);
  const wr = 0.72;
  for (const z of [-0.62, 0.62]) { const w = spokedWheel(wr, iron, tyre); w.position.set(-0.9, wr, z); g.add(w); }
  const fw = spokedWheel(0.42, iron, tyre); fw.position.set(1.35, 0.42, 0); g.add(fw);
  const tube = (pts, r = 0.035) => M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(...p))), 32, r, 8), iron, { outline: 0.012 });
  for (const z of [-0.42, 0.42]) g.add(tube([[-1.3, 0.78, z], [-0.4, 0.82, z], [0.5, 0.8, z * 0.8], [1.1, 0.72, z * 0.3], [1.35, 0.6, 0]]));
  g.add(tube([[-0.9, wr, -0.65], [-0.9, wr, 0.65]], 0.03));
  g.add(tube([[1.35, 0.42, 0], [1.3, 0.75, 0], [1.15, 1.35, 0]], 0.03));
  const tiller = tube([[1.15, 1.35, 0], [0.95, 1.5, 0]], 0.025); g.add(tiller);
  const knob = M(new THREE.SphereGeometry(0.06, 12, 10), wood, { outline: 0.01 }); knob.position.set(0.95, 1.5, 0); g.add(knob);
  const seat = M(rbox(0.6, 0.18, 1.0, 0.07), leather, { outline: 0.02 }); seat.position.set(-0.3, 1.18, 0); g.add(seat);
  const back = M(rbox(0.14, 0.5, 1.0, 0.06), leather, { outline: 0.02 }); back.position.set(-0.62, 1.45, 0); back.rotation.z = 0.15; g.add(back);
  const boxb = M(rbox(0.9, 0.36, 0.86, 0.05), wood, { outline: 0.02 }); boxb.position.set(-0.4, 0.92, 0); g.add(boxb);
  const dash = M(rbox(0.5, 0.06, 0.8, 0.03), wood, { outline: 0.015 }); dash.position.set(0.45, 0.86, 0); g.add(dash);
  const eng = M(new THREE.CylinderGeometry(0.16, 0.16, 0.6, 18), brass, { outline: 0.015 }); eng.rotation.z = Math.PI / 2; eng.position.set(-1.25, 0.95, 0.12); g.add(eng);
  const fly = M(new THREE.CylinderGeometry(0.38, 0.38, 0.05, 32), iron, { outline: 0.015 }); fly.position.set(-1.15, 0.72, -0.15); g.add(fly);
  const tank = M(new THREE.CylinderGeometry(0.12, 0.12, 0.5, 16), brass, { outline: 0.015 }); tank.rotation.x = Math.PI / 2; tank.position.set(-1.35, 1.25, 0); g.add(tank);
  g.userData.fly = fly; g.userData.wheels = [fw];
  return g;
}

function makeTrophy() {
  const g = new THREE.Group();
  const gold = toon(0xf2b632, { spec: 1, rim: 0.2 });
  const prof = [[0.001, 0], [0.32, 0], [0.32, 0.06], [0.12, 0.12], [0.07, 0.35], [0.07, 0.5], [0.16, 0.56], [0.36, 0.72], [0.44, 0.95], [0.46, 1.18], [0.44, 1.2], [0.4, 1.0], [0.001, 0.82]];
  const cup = M(new THREE.LatheGeometry(prof.map(p => new THREE.Vector2(p[0], p[1])), 36), gold, { outline: 0.025 }); cup.position.y = 0.32; g.add(cup);
  for (const s of [-1, 1]) { const h = M(new THREE.TorusGeometry(0.17, 0.035, 8, 20, Math.PI * 1.2), gold, { outline: 0.015 }); h.position.set(s * 0.46, 1.32, 0); h.rotation.z = s > 0 ? -Math.PI * 0.6 : Math.PI * 0.4 + Math.PI * 0; if (s < 0) h.rotation.y = Math.PI; g.add(h); }
  const base = M(rbox(0.78, 0.34, 0.6, 0.05), toon(0x1e1b20, { spec: 0.6 }), { outline: 0.025 }); base.position.y = 0.17; g.add(base);
  const plateTex = canvasTex(512, 220, (x, w, h) => drawPlate(x, w, h, false));
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(0.66, 0.28), new THREE.MeshBasicMaterial({ map: plateTex })); plate.position.set(0, 0.17, 0.302); g.add(plate);
  const cloth = M(new THREE.PlaneGeometry(0.8, 0.42, 6, 4), toon(0xc81e2e), { cast: false }); cloth.position.set(0, 0.2, 0.33); g.add(cloth);
  g.userData = { plateTex, cloth, revealed: false };
  return g;
}
function drawPlate(x, w, h, rev) {
  const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#f8d36a'); gr.addColorStop(1, '#c8932a');
  x.fillStyle = gr; x.fillRect(0, 0, w, h); x.strokeStyle = '#6b4a10'; x.lineWidth = 10; x.strokeRect(5, 5, w - 10, h - 10);
  x.fillStyle = '#3a2606'; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.font = '44px Anton'; x.fillText('LAST F1 TEAM TITLE', w / 2, 52);
  x.font = '120px Anton'; x.fillText(rev ? '2008' : '????', w / 2, 145);
}

function makeGavel() {
  const g = new THREE.Group();
  const wood = toon(0x7a4422, { spec: 0.5 }), band = toon(0xd9b04a, { spec: 1 });
  const handle = M(new THREE.CylinderGeometry(0.05, 0.06, 1.1, 14), wood, { outline: 0.018 }); handle.position.y = 0.55; g.add(handle);
  const head = M(new THREE.CylinderGeometry(0.17, 0.17, 0.62, 22), wood, { outline: 0.02 }); head.rotation.z = Math.PI / 2; head.position.y = 1.1; g.add(head);
  for (const s of [-1, 1]) { const b = M(new THREE.CylinderGeometry(0.18, 0.18, 0.05, 22), band); b.rotation.z = Math.PI / 2; b.position.set(s * 0.2, 1.1, 0); g.add(b); }
  return g;
}

function makeWig() {
  const g = new THREE.Group();
  const wm = toon(0xf3efe4, { spec: 0.3 });
  const cap = M(new THREE.SphereGeometry(1.05, 48, 24, 0, Math.PI * 2, 0, Math.PI * 0.3), wm, { outline: 0.035 }); cap.rotation.x = -0.32; g.add(cap);
  const curl = new THREE.CapsuleGeometry(0.085, 0.36, 6, 12);
  for (let row = 0; row < 4; row++) {
    const y = 0.56 - row * 0.22;
    const rr = Math.sqrt(Math.max(0.1, 1 - y * y)) + 0.05;
    for (const s of [-1, 1]) {
      for (let k = 0; k < 3; k++) {
        const a = (s > 0 ? 0 : Math.PI) + s * (-0.35 + k * 0.42);  // spread from the side towards the back
        const c = M(curl, wm, { outline: 0.03, cast: false });
        c.position.set(Math.cos(a) * rr, y, -Math.sin(Math.abs(a - (s > 0 ? 0 : Math.PI))) * rr * 0.9 - 0.05);
        c.rotation.x = Math.PI / 2; c.rotation.z = 0; c.lookAt(c.position.clone().multiplyScalar(2)); c.rotateX(Math.PI / 2); c.rotateZ(Math.PI / 2);
        g.add(c);
      }
    }
  }
  // top front roll
  const roll = M(new THREE.TorusGeometry(0.62, 0.09, 10, 40, Math.PI * 0.9), wm, { outline: 0.03 }); roll.position.set(0, 0.86, 0.22); roll.rotation.x = -Math.PI / 2 + 0.75; roll.rotation.z = Math.PI * 0.05; g.add(roll);
  return g;
}

// ------------------------------------------------------------ sets
const SETS = {};
function floorTex(kind) {
  return canvasTex(1024, 1024, (x, w, h) => {
    const r = rng(kind.length * 31);
    if (kind === 'concrete') {
      x.fillStyle = '#9a9a96'; x.fillRect(0, 0, w, h);
      for (let i = 0; i < 2200; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '60,60,58' : '200,200,195'},${0.05 + r() * 0.06})`; x.fillRect(r() * w, r() * h, 3 + r() * 8, 3 + r() * 8); }
      x.strokeStyle = 'rgba(60,60,60,0.5)'; x.lineWidth = 4; for (let i = 0; i <= 2; i++) { x.beginPath(); x.moveTo(i * w / 2, 0); x.lineTo(i * w / 2, h); x.stroke(); x.beginPath(); x.moveTo(0, i * h / 2); x.lineTo(w, i * h / 2); x.stroke(); }
      for (let i = 0; i < 4; i++) { x.fillStyle = 'rgba(40,40,45,0.28)'; x.beginPath(); x.ellipse(r() * w, r() * h, 40 + r() * 70, 25 + r() * 40, r() * 3, 0, 7); x.fill(); }
    } else if (kind === 'cobble') {
      x.fillStyle = '#6f6253'; x.fillRect(0, 0, w, h);
      const s = 64; for (let yy = 0; yy < h / s * 2; yy++) for (let xx = -1; xx < w / s + 1; xx++) {
        const cx = xx * s + (yy % 2) * s / 2 + (r() - 0.5) * 6, cy = yy * s / 2 + (r() - 0.5) * 6;
        const v = 140 + r() * 50 | 0; x.fillStyle = `rgb(${v},${v - 12},${v - 28})`; x.strokeStyle = '#3c342b'; x.lineWidth = 4;
        x.beginPath(); x.ellipse(cx, cy, s * 0.44, s * 0.2, 0, 0, 7); x.fill(); x.stroke();
      }
    } else if (kind === 'planks') {
      for (let i = 0; i < 8; i++) { const v = r(); x.fillStyle = `rgb(${150 + v * 30 | 0},${95 + v * 20 | 0},${55 + v * 12 | 0})`; x.fillRect(0, i * h / 8, w, h / 8); x.fillStyle = 'rgba(60,30,10,0.6)'; x.fillRect(0, i * h / 8, w, 5); const off = r() * w; x.fillRect(off, i * h / 8, 5, h / 8); }
      for (let i = 0; i < 300; i++) { x.strokeStyle = 'rgba(90,50,20,0.12)'; x.lineWidth = 2; const y0 = r() * h; x.beginPath(); x.moveTo(r() * w, y0); x.lineTo(r() * w, y0 + (r() - 0.5) * 6); x.stroke(); }
    }
  });
}
function wallTex(kind) {
  return canvasTex(2048, 1024, (x, w, h) => {
    const r = rng(kind.length * 17 + 3);
    if (kind === 'garage') {
      x.fillStyle = '#b9c7cf'; x.fillRect(0, 0, w, h);
      x.fillStyle = '#6f8796'; x.fillRect(0, h * 0.72, w, h * 0.28);
      x.fillStyle = '#e2a532'; x.fillRect(0, h * 0.7, w, 18);
      // roll-up door
      x.fillStyle = '#d8dde0'; x.fillRect(80, 120, 820, h * 0.72 - 120); x.strokeStyle = '#8f9aa1'; x.lineWidth = 6;
      for (let y = 150; y < h * 0.72; y += 46) { x.beginPath(); x.moveTo(80, y); x.lineTo(900, y); x.stroke(); }
      x.strokeStyle = '#4b5258'; x.lineWidth = 12; x.strokeRect(80, 120, 820, h * 0.72 - 120);
      // pegboard with tools
      x.fillStyle = '#c69a62'; x.fillRect(1180, 200, 700, 420); x.strokeStyle = '#6b4a24'; x.lineWidth = 10; x.strokeRect(1180, 200, 700, 420);
      x.fillStyle = 'rgba(80,50,20,0.5)'; for (let i = 0; i < 18; i++) for (let j = 0; j < 11; j++) { x.beginPath(); x.arc(1210 + i * 37, 230 + j * 37, 4, 0, 7); x.fill(); }
      x.fillStyle = '#4a5560'; x.strokeStyle = '#1c2024'; x.lineWidth = 6;
      for (let i = 0; i < 6; i++) { const cx = 1260 + i * 105, cy = 400; x.save(); x.translate(cx, cy); x.rotate(0.15 * (i % 2 ? 1 : -1)); x.beginPath(); x.roundRect(-12, -120, 24, 220, 10); x.fill(); x.stroke(); x.beginPath(); x.arc(0, -130, 30, 0, 7); x.fill(); x.stroke(); x.fillStyle = '#c6cdd3'; x.beginPath(); x.arc(0, -138, 14, 0, 7); x.fill(); x.fillStyle = '#4a5560'; x.restore(); }
      x.fillStyle = '#d23b2e'; x.fillRect(1950, 380, 60, 200); x.strokeRect(1950, 380, 60, 200);
    } else if (kind === 'court') {
      x.fillStyle = '#efe3c8'; x.fillRect(0, 0, w, h);
      for (let i = 0; i < 12; i++) { x.fillStyle = i % 2 ? '#7b4a28' : '#87542f'; x.fillRect(i * w / 12, h * 0.42, w / 12, h * 0.58); x.strokeStyle = '#4a2a14'; x.lineWidth = 8; x.strokeRect(i * w / 12 + 22, h * 0.48, w / 12 - 44, h * 0.44); }
      x.fillStyle = '#5a3218'; x.fillRect(0, h * 0.4, w, 30);
      for (let i = 0; i < 7; i++) { x.fillStyle = '#e4d4b0'; x.fillRect(80 + i * 300, 60, 34, h * 0.33); }
    } else if (kind === 'mannheim') {
      x.fillStyle = '#d8c7a6'; x.fillRect(0, 0, w, h);
      for (let b = 0; b < 5; b++) {
        const bx = b * 420 - 30, col = ['#c9a77d', '#b88d6a', '#d6bd8f', '#a88468', '#c59e74'][b];
        x.fillStyle = col; x.fillRect(bx, 40 + (b % 2) * 60, 400, h); x.strokeStyle = '#5b4330'; x.lineWidth = 8; x.strokeRect(bx, 40 + (b % 2) * 60, 400, h);
        for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { x.fillStyle = '#3e4a55'; x.fillRect(bx + 50 + i * 120, 160 + (b % 2) * 60 + j * 230, 70, 130); x.strokeStyle = '#f1e6cf'; x.lineWidth = 10; x.strokeRect(bx + 50 + i * 120, 160 + (b % 2) * 60 + j * 230, 70, 130); }
      }
    }
  });
}
function emblemTex() {
  return canvasTex(512, 512, (x) => {
    x.fillStyle = '#d9a93a'; x.beginPath(); x.arc(256, 256, 240, 0, 7); x.fill(); x.lineWidth = 16; x.strokeStyle = '#6b4a10'; x.stroke();
    x.beginPath(); x.arc(256, 256, 200, 0, 7); x.lineWidth = 6; x.stroke();
    x.strokeStyle = '#4a3208'; x.fillStyle = '#4a3208'; x.lineWidth = 14; x.lineCap = 'round';
    x.beginPath(); x.moveTo(256, 120); x.lineTo(256, 380); x.stroke(); x.beginPath(); x.moveTo(140, 170); x.lineTo(372, 170); x.stroke();
    for (const cx of [150, 362]) { x.beginPath(); x.moveTo(cx, 170); x.lineTo(cx - 50, 280); x.moveTo(cx, 170); x.lineTo(cx + 50, 280); x.lineWidth = 6; x.stroke(); x.beginPath(); x.ellipse(cx, 285, 62, 22, 0, 0, Math.PI); x.fill(); }
    x.beginPath(); x.moveTo(196, 395); x.lineTo(316, 395); x.lineWidth = 18; x.stroke();
    x.font = '40px Anton'; x.textAlign = 'center'; x.fillText('COUNTRY COURT', 256, 460);
  });
}
function nameTex(txt, bg) {
  return canvasTex(512, 128, (x, w, h) => { x.fillStyle = bg; x.fillRect(0, 0, w, h); x.strokeStyle = '#2a1a0a'; x.lineWidth = 10; x.strokeRect(5, 5, w - 10, h - 10); x.fillStyle = '#2a1a0a'; x.font = '78px Anton'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(txt, w / 2, h / 2 + 4); });
}

// garage at origin
{
  const g = new THREE.Group(); scene.add(g); SETS.garage = { g, o: V(0, 0, 0) };
  const ft = floorTex('concrete'); ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(4, 4);
  const floor = M(new THREE.PlaneGeometry(40, 40), toon(0xffffff, { map: ft }), { cast: false }); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const wall = M(new THREE.PlaneGeometry(20, 10), toon(0xffffff, { map: wallTex('garage') }), { cast: false }); wall.position.set(0, 5, -7.5); g.add(wall);
  const side = M(new THREE.PlaneGeometry(20, 10), toon(0x9fb0ba), { cast: false }); side.position.set(-8, 5, 0); side.rotation.y = Math.PI / 2; g.add(side);
  const side2 = side.clone(); side2.position.set(8, 5, 0); side2.rotation.y = -Math.PI / 2; g.add(side2);
  const car = makeCar(); car.position.set(0.15, 0, -2.4); car.rotation.y = -1.15; car.scale.setScalar(1.3); g.add(car); SETS.garage.car = car;
  // tyre stack + France with the 1769 sign
  const tyreM = toon(0x26262b, { spec: 0.4 });
  for (let i = 0; i < 3; i++) { const ty = M(new THREE.TorusGeometry(0.55, 0.2, 14, 32), tyreM, { outline: 0.025 }); ty.rotation.x = Math.PI / 2; ty.position.set(-2.0, 0.2 + i * 0.4, -4.6); g.add(ty); }
  const shelf = M(rbox(2.6, 0.12, 0.7, 0.03), toon(0x8b5a2b), { outline: 0.02 }); shelf.position.set(4.6, 2.2, -6.9); g.add(shelf);
  const r = rng(5);
  for (let i = 0; i < 5; i++) { const can = M(new THREE.CylinderGeometry(0.16, 0.16, 0.42, 16), toon([0xd2402f, 0x2f7fd2, 0xe6b52c, 0x3ba55d, 0xd2402f][i]), { outline: 0.015 }); can.position.set(3.6 + i * 0.48, 2.48, -6.85 + r() * 0.1); g.add(can); }
  const toolbox = M(rbox(1.3, 0.8, 0.7, 0.06), toon(0xc8322a, { spec: 0.6 }), { outline: 0.025 }); toolbox.position.set(4.3, 0.4, -6.4); g.add(toolbox);
  const lamp = M(new THREE.CylinderGeometry(0.5, 0.8, 0.4, 24, 1, true), toon(0x2d6e4e), { outline: 0.02 }); lamp.position.set(0.6, 7.2, -2); g.add(lamp);
}
// Mannheim 1886
{
  const o = V(60, 0, 0); const g = new THREE.Group(); g.position.copy(o); scene.add(g); SETS.benz = { g, o };
  const ft = floorTex('cobble'); ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(9, 9);
  const floor = M(new THREE.PlaneGeometry(40, 40), toon(0xffffff, { map: ft }), { cast: false }); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const wall = M(new THREE.PlaneGeometry(24, 12), toon(0xffffff, { map: wallTex('mannheim') }), { cast: false }); wall.position.set(0, 5.5, -6.5); g.add(wall);
  const benz = makeBenz(); benz.scale.setScalar(1.5); benz.position.set(1.15, 0, -1.3); benz.rotation.y = -1.05; g.add(benz); SETS.benz.benz = benz;
  const iron = toon(0x2a2a2a);
  const post = M(new THREE.CylinderGeometry(0.07, 0.1, 4.2, 12), iron, { outline: 0.02 }); post.position.set(-3.4, 2.1, -3.5); g.add(post);
  const lampH = M(rbox(0.5, 0.6, 0.5, 0.05), toon(0xf5e3a0, { emissive: 0x332a10 }), { outline: 0.02 }); lampH.position.set(-3.4, 4.5, -3.5); g.add(lampH);
}
// courtroom
{
  const o = V(120, 0, 0); const g = new THREE.Group(); g.position.copy(o); scene.add(g); SETS.court = { g, o };
  const ft = floorTex('planks'); ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(5, 5);
  const floor = M(new THREE.PlaneGeometry(40, 40), toon(0xffffff, { map: ft }), { cast: false }); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const wall = M(new THREE.PlaneGeometry(22, 11), toon(0xffffff, { map: wallTex('court') }), { cast: false }); wall.position.set(0, 5.5, -7); g.add(wall);
  const room = new THREE.Mesh(new THREE.BoxGeometry(34, 18, 30), toon(0xe9dcc0)); room.material.side = THREE.BackSide; room.position.set(0, 8.9, 0); g.add(room);
  for (const sx2 of [-11.5, 11.5]) { const sw = M(new THREE.PlaneGeometry(22, 11), toon(0xffffff, { map: wallTex('court') }), { cast: false }); sw.position.set(sx2, 5.5, 3); sw.rotation.y = -Math.sign(sx2) * Math.PI / 2; g.add(sw); }
  const wall2 = M(new THREE.PlaneGeometry(22, 11), toon(0xffffff, { map: wallTex('court') }), { cast: false }); wall2.position.set(-22 + 0.01, 5.5, -7.01); g.add(wall2); const wall3 = wall2.clone(); wall3.position.x = 22; g.add(wall3);
  const em = new THREE.Mesh(new THREE.CircleGeometry(1.25, 48), toon(0xffffff, { map: emblemTex() })); em.position.set(0, 7.9, -6.95); g.add(em);
  const woodD = toon(0x6e3d1f, { spec: 0.4 }), woodL = toon(0x9a6136, { spec: 0.4 });
  const bench = M(rbox(4.6, 3.8, 1.3, 0.08), woodD, { outline: 0.035 }); bench.position.set(0, 1.9, -3.7); g.add(bench);
  const top = M(rbox(4.9, 0.16, 1.6, 0.05), woodL, { outline: 0.03 }); top.position.set(0, 3.83, -3.65); g.add(top);
  const inlay = M(rbox(3.4, 2.5, 0.05, 0.04), woodL); inlay.position.set(0, 1.9, -3.03); g.add(inlay);
  const block = M(new THREE.CylinderGeometry(0.3, 0.34, 0.14, 24), woodL, { outline: 0.02 }); block.position.set(-1.55, 3.98, -3.3); g.add(block);
  const gavel = makeGavel(); const gp = new THREE.Group(); gp.position.set(-1.55, 4.12, -3.85); gp.add(gavel); g.add(gp); SETS.court.gavel = gp;
  // railing between the bench and the floor (depth layer)
  const rail = M(rbox(9, 0.14, 0.18, 0.05), woodL, { outline: 0.025 }); rail.position.set(0, 1.25, -1.9); g.add(rail);
  for (let i = -4; i <= 4; i++) { if (Math.abs(i) < 1) continue; const b = M(new THREE.CylinderGeometry(0.06, 0.07, 1.2, 10), woodD, { outline: 0.015 }); b.position.set(i * 1.05, 0.6, -1.9); g.add(b); }
  // debris + dust for Italy's entrance
  const deb = [], r = rng(11);
  for (let i = 0; i < 14; i++) {
    const d = M(rbox(0.25 + r() * 0.35, 0.08 + r() * 0.1, 0.2 + r() * 0.3, 0.03), i % 3 ? toon(0xe9e1cf) : woodL, { outline: 0.02 });
    d.userData = { x: (r() - 0.5) * 3.2, z: 1.2 + (r() - 0.5) * 2.0, delay: r() * 0.25, rx: r() * 6, ry: r() * 6, h: 8 + r() * 2 }; g.add(d); deb.push(d);
  }
  const dust = []; const dustM = toon(0xd9d2c3);
  for (let i = 0; i < 12; i++) { const d = M(new THREE.SphereGeometry(1, 16, 12), dustM, { cast: false, outline: 0.06, olc: 0x6d665a }); d.userData = { a: i / 12 * Math.PI * 2 }; g.add(d); dust.push(d); }
  SETS.court.deb = deb; SETS.court.dust = dust;
  const trophy = makeTrophy(); g.add(trophy); SETS.court.trophy = trophy;
  const tdust = []; for (let i = 0; i < 7; i++) { const d = M(new THREE.SphereGeometry(1, 14, 10), toon(0xbfb8a8), { cast: false, outline: 0.05, olc: 0x5a5448 }); d.userData = { a: i / 7 * Math.PI * 2 }; g.add(d); tdust.push(d); }
  SETS.court.tdust = tdust;
}

// ------------------------------------------------------------ cast
const C = {
  de: makeBall('de'), jp: makeBall('jp'), it: makeBall('it'), un: makeBall('earth', { R: 1.25 }),
};
const fr = makeBall('fr', { R: 0.5 });
const FR0 = V(-2.0, 1.2, -4.6);   // on the tyre stack, left of the car, clear of both rivals
fr.root.position.copy(FR0);
const sign = new THREE.Group();
{
  const st = M(new THREE.CylinderGeometry(0.02, 0.02, 0.9, 8), toon(0x7a4a22), { outline: 0.01 }); st.position.y = 0.45; sign.add(st);
  const bd = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.56), new THREE.MeshBasicMaterial({ map: canvasTex(256, 144, (x, w, h) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, w, h); x.strokeStyle = '#222'; x.lineWidth = 10; x.strokeRect(5, 5, w - 10, h - 10); x.fillStyle = '#1F55AE'; x.font = '96px Anton'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('1769', w / 2, h / 2 + 4); }) }));
  bd.position.y = 1.15; sign.add(bd); st.scale.y = 1.25; st.position.y = 0.56;
  sign.position.set(FR0.x + 0.62, FR0.y + 0.1, FR0.z + 0.15); sign.rotation.set(0, -0.12, -0.1);
  SETS.garage.g.add(sign);
}
const hubcap = new THREE.Group();
{
  const disc = M(new THREE.CylinderGeometry(0.27, 0.27, 0.06, 32), toon(0xe4e8ee, { spec: 1, rim: 0.3 }), { outline: 0.02 }); disc.rotation.x = Math.PI / 2; hubcap.add(disc);
  const boss = M(new THREE.CylinderGeometry(0.09, 0.09, 0.08, 16), toon(0x9aa3ad, { spec: 1 })); boss.rotation.x = Math.PI / 2; boss.position.z = 0.03; hubcap.add(boss);
  SETS.garage.g.add(hubcap);
}
const T_CAP = 1.0, T_CAP_FALL = 1.67; let T_FRHOP = 0;
function hubcapAt(t) {
  const car = SETS.garage.car; car.updateMatrixWorld();
  const att = V(1.2, 0.42, 1.08).applyMatrix4(car.matrixWorld);          // near front wheel, outside face
  const nrm = V(0, 0, 1).transformDirection(car.matrixWorld);
  const end = V(-0.05, 0, 2.75);
  if (t < T_CAP || t >= E.benz) { hubcap.position.copy(att); hubcap.lookAt(att.clone().add(nrm)); hubcap.scale.setScalar(1.3); return; }
  hubcap.scale.setScalar(1.3);
  const R0 = 0.27 * 1.3;
  if (t < T_CAP_FALL) {
    const k = (t - T_CAP) / (T_CAP_FALL - T_CAP);
    const p0 = att.clone().add(nrm.clone().multiplyScalar(0.25)); p0.y = R0;
    const pos = p0.clone().lerp(V(end.x, R0, end.z), easeOut(k));
    pos.y += 0.35 * Math.sin(Math.PI * Math.min(1, k * 4)) * (k < 0.25 ? 1 : 0);
    hubcap.position.copy(pos);
    const dir = V(end.x, R0, end.z).sub(p0).setY(0).normalize();
    hubcap.lookAt(pos.clone().add(V(dir.z, 0, -dir.x)));               // disc stands, rolling along dir
    hubcap.rotateZ(-k * 14);
    hubcap.rotateY(0.12 * Math.sin(k * 20));
  } else {
    const k = clamp((t - T_CAP_FALL) / 0.45);
    const tilt = Math.PI / 2 * (1 - Math.exp(-k * 5) * Math.cos(k * 18 * (1 - k)));
    hubcap.position.set(end.x, R0 * Math.cos(Math.min(tilt, Math.PI / 2)) + 0.04, end.z);
    hubcap.rotation.set(0, (t - T_CAP_FALL) * 9 * (1 - k * 0.8), 0);
    hubcap.rotateX(-Math.min(tilt, Math.PI / 2));
  }
}
const wig = makeWig(); C.un.body.add(wig); wig.scale.setScalar(1.25);
// gold crown that drops onto Japan on "number one" (court only)
const crown = new THREE.Group();
{
  const gold = toon(0xf4bf2a);
  const band = M(new THREE.CylinderGeometry(0.42, 0.46, 0.2, 40, 1, true), gold, { outline: 0.02 }); band.material.side = THREE.DoubleSide; crown.add(band);
  for (let i = 0; i < 5; i++) {
    const a = i / 5 * Math.PI * 2;
    const sp = M(new THREE.ConeGeometry(0.11, 0.3, 4), gold, { outline: 0.015 }); sp.position.set(Math.sin(a) * 0.42, 0.24, Math.cos(a) * 0.42); crown.add(sp);
    const gem = M(new THREE.SphereGeometry(0.06, 12, 8), toon(i % 2 ? 0x2f7fd2 : 0xd2402f), { outline: 0.01 }); gem.position.set(Math.sin(a) * 0.45, 0.0, Math.cos(a) * 0.45); crown.add(gem);
  }
  crown.position.set(0.12, 0.98, -0.05); crown.rotation.set(-0.12, 0, -0.22);
  C.jp.body.add(crown); crown.visible = false;
}
function crownAt(t, set) {
  const t0 = E.number_one - 0.04;
  crown.visible = set === 'court' && t >= t0;
  if (!crown.visible) return;
  const k = clamp((t - t0) / 0.16);
  crown.position.y = 0.98 + 1.4 * (1 - k * k);
  const b = t - t0 - 0.16; crown.scale.setScalar(b > 0 ? 1 + 0.18 * Math.exp(-b * 9) * Math.sin(b * 30) : 1);
}
// ceiling dust trickle before Italy's crash (sets up the question: what's up there?)
const trickle = [];
{
  const r = rng(23), m = toon(0xe9e1cf);
  for (let i = 0; i < 9; i++) { const d = M(rbox(0.1 + r() * 0.1, 0.06, 0.1 + r() * 0.08, 0.02), m, { cast: false, outline: 0.012 }); d.userData = { x: -2.3 + r() * 1.6, z: 1.6 + r() * 1.2, t0: (r() * 0.5), rx: r() * 6 }; SETS.court.g.add(d); trickle.push(d); }
}
function trickleAt(t) {
  for (const d of trickle) d.visible = false; return;   // final cut: Italy now crashes right after the court cut, no teaser needed
  const T_CREAK = 0;
  for (const d of trickle) {
    const u = d.userData, tt = t - (T_CREAK + u.t0);
    if (tt < 0 || t > E.crash + 0.05) { d.visible = false; continue; }
    const y = 7.5 - 4.9 * tt * tt; d.visible = y > 0.05;
    d.position.set(u.x, Math.max(0.05, y), u.z); d.rotation.set(u.rx + tt * 6, tt * 4, 0);
  }
}
// soft contact shadows (fake AO) under every ball
const blobTex = canvasTex(128, 128, (x, w, h) => { const g = x.createRadialGradient(64, 64, 4, 64, 64, 64); g.addColorStop(0, 'rgba(20,12,16,0.55)'); g.addColorStop(0.55, 'rgba(20,12,16,0.32)'); g.addColorStop(1, 'rgba(20,12,16,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const BLOBS = {};
for (const code of [...Object.keys(C), 'fr']) {
  const b = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false }));
  b.rotation.x = -Math.PI / 2; b.renderOrder = 2; scene.add(b); BLOBS[code] = b;
}
function blobsAt(set) {
  for (const code in BLOBS) {
    const ch = code === 'fr' ? fr : C[code], b = BLOBS[code];
    b.visible = ch.root.visible && code !== 'un' && code !== 'fr';
    if (!b.visible) continue;
    const p = ch.root.position, h = Math.max(0, p.y);
    b.position.set(p.x + 0.12, 0.012, p.z + 0.1);
    const s = ch.R * 1.08 * (1 / (1 + h * 0.35)); b.scale.setScalar(s);
    b.material.opacity = 1 / (1 + h * 0.6);
  }
}
const KEYC = { de: '#E0262E', jp: '#C8102E', it: '#109A4F', un: '#2f78cf' };

// ------------------------------------------------------------ timeline
const L = P.lines, E = P.ev, T = P.total;
const S = i => L[i].start, EN = i => L[i].end;
const WT = (i, k) => L[i].start + L[i].wt[Math.min(k, L[i].wt.length - 1)];
const wIdx = (i, re) => { const k = L[i].words.findIndex(w => re.test(w)); return k < 0 ? 0 : k; };
// final order: 0 de fine | 1 jp fire | 2 de invented | 3 jp fixed | 4 it ferrari | 5 de last one | 6 it 2008 | 7 jp toyota | 8 un ruling
const D3 = P.d3;
// D3 time expressions see S, EN, WT, wIdx, E (events), T (total) and the marks defined before them
const XENV = { S, EN, WT, wIdx, E, T };
const X = e => typeof e === 'number' ? e : Function(...Object.keys(XENV), `return (${e});`)(...Object.values(XENV));
for (const [k, e] of Object.entries(D3.marks)) XENV[k] = X(e);
const { T_WINS, T_GER, T_INV, T_TITLES, T_FERRARI, T_STILL, T_YOUR, T_TOYOTA, T_SIX, T_SIXTEEN, T_TIP, T_LAND } = XENV;
T_FRHOP = XENV.T_FRHOP;

// hood blast: peak on frame 0, decays; builds again on "still..." and the attack starts in the last 2 frames
const EMB = [];
{
  const r = rng(77);
  for (let i = 0; i < 18; i++) {
    const m = M(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshBasicMaterial({ color: [0xfff1a0, 0xffa726, 0xff5a14][i % 3] }), { cast: false, recv: false, outline: 0.02, olc: 0x5a1a06 });
    const a = r() * Math.PI * 2, up = 5 + r() * 5, out = 2.5 + r() * 3.5;
    m.userData = { v: V(Math.cos(a) * out, up, Math.sin(a) * out * 0.6 + 1.2), s: 0.13 + r() * 0.13 };
    SETS.garage.g.add(m); EMB.push(m);
  }
}
function embersAt(t, set) {
  let tp = -1;
  if (t < 0.9) tp = t + 0.14; else if (t > T - 2 / 30) tp = t - (T - 2 / 30);
  const o = SETS.garage.car.userData.fire.getWorldPosition(new THREE.Vector3());
  for (const m of EMB) {
    m.visible = set === 'garage' && tp >= 0;
    if (!m.visible) continue;
    const u = m.userData; m.position.set(o.x + u.v.x * tp, o.y + 0.3 + u.v.y * tp - 4.9 * tp * tp, o.z + u.v.z * tp);
    m.scale.setScalar(u.s * (1 - clamp((tp - 0.5) / 0.5)) + 0.001);
  }
}
function blastAt(t) {
  const peak = 1.7 * Math.exp(-t * 3.2);
  const build = 0.55 * smooth(T_STILL + 0.15, T - 2 / 30, t) + (t > T - 2 / 30 ? 0.9 * (t - (T - 2 / 30)) * 30 / 2 + 0.4 : 0);
  return peak + build;
}
function hoodAt(t) {
  const open = 0.95;
  const pop = 0.75 * Math.exp(-t * 5) * Math.cos(t * 16);              // hood slammed wide by the blast, bounces back
  const rattle = 0.07 * smooth(T_STILL + 0.15, T, t) * Math.sin(t * 61);   // bulges / rattles before it blows
  const kick = t > T - 2 / 30 ? 0.35 * (t - (T - 2 / 30)) * 15 : 0;
  return open + pop + rattle + kick;
}
function flashAt(t) {   // white-orange blast flash overlay alpha
  if (t < 0.24) return 0.36 * Math.pow(1 - t / 0.24, 2);
  if (t > T - 2 / 30) return 0.12 + 0.2 * (t - (T - 2 / 30)) * 15;
  return 0;
}
function segSet(t) {
  if (t < E.benz) return 'garage';
  if (t < E.court) return 'benz';
  if (t < E.t_back) return 'court';
  return 'garage';
}
// positions (set-local) by set
const POS = D3.pos;
const POS2 = D3.pos2;   // after Italy's crash knocks them aside
// knocked-aside offset: fly out, roll, land, settle at POS2
function knockAt(code, t) {
  const r = { dx: 0, dz: 0, y: 0, roll: 0, sq: 1 };
  if (!POS2[code]) return r;
  const k = (t - E.crash) / 0.75;
  const p0 = POS.court[code], p1 = POS2[code], s = Math.sign(p1[0]);
  if (k <= 0) return r;
  if (k >= 1) { r.dx = p1[0] - p0[0]; r.dz = p1[2] - p0[2]; return r; }
  const out = 0.45 * s;                         // overshoot distance past POS2
  const x = k < 0.45 ? lerp(0, (p1[0] - p0[0]) + out, easeOut(k / 0.45)) : lerp((p1[0] - p0[0]) + out, p1[0] - p0[0], ease((k - 0.45) / 0.55));
  r.dx = x; r.dz = lerp(0, p1[2] - p0[2], easeOut(Math.min(1, k * 2)));
  r.y = k < 0.45 ? 0.75 * Math.sin(Math.PI * k / 0.45) : 0.18 * Math.max(0, Math.sin(Math.PI * (k - 0.45) / 0.3));
  r.roll = -s * (k < 0.45 ? 0.9 * Math.sin(Math.PI * k / 0.45 * 0.5) : 0.9 * (1 - ease((k - 0.45) / 0.55)));
  r.sq = k > 0.43 && k < 0.58 ? 1 - 0.18 * Math.sin(Math.PI * (k - 0.43) / 0.15) : 1;
  return r;
}
function basePos(code, set, t) {
  const p = POS[set][code]; if (!p) return null;
  return p;
}
// moods: [t, mood]
const MOOD = Object.fromEntries(Object.entries(D3.mood).map(([c, a]) => [c, a.map(([t, m]) => [X(t), m])]));
function moodAt(code, t) {
  const m = MOOD[code]; let i = 0; while (i + 1 < m.length && m[i + 1][0] <= t) i++;
  const cur = m[i], prev = m[Math.max(0, i - 1)];
  const k = i === 0 ? 1 : smooth(cur[0], cur[0] + 0.12, t);
  return [prev[1], cur[1], k];
}
// body acts: [t, code, kind, dur, amp]
const ACTS = D3.acts.map(([t, c, k, d, a]) => [X(t), c, k, X(d), X(a)]);
function actPose(code, t) {
  const p = { y: 0, sx: 1, sy: 1, lean: 0, leanX: 0, leanZ: 0, dz: 0, dx: 0, yaw: 0, gloom: 0 };
  for (const [t0, c, kind, dur, amp] of ACTS) {
    if (c !== code || t < t0 - 0.15 || t > t0 + dur + 0.4) continue;
    const k = (t - t0) / dur;
    if (kind === 'hop') {
      if (k < 0) { const a = smooth(-0.15 / dur, 0, k); p.sy *= 1 - 0.18 * amp * a; p.sx *= 1 + 0.12 * amp * a; }
      else if (k < 1) { const h = Math.sin(Math.PI * k); p.y += 0.9 * amp * h; p.sy *= 1 + 0.16 * amp * h; p.sx *= 1 - 0.08 * amp * h; }
      else { const a = (t - t0 - dur) / 0.4; const s = Math.exp(-a * 5) * Math.cos(a * 14); p.sy *= 1 - 0.2 * amp * s; p.sx *= 1 + 0.14 * amp * s; }
    } else if (kind === 'puff') {
      const a = smooth(0, 0.25, k) * (1 - smooth(0.75, 1.0, k)); p.sy *= 1 + 0.1 * amp * a; p.sx *= 1 + 0.04 * amp * a; p.leanX -= 0.08 * amp * a;
    } else if (kind === 'nod') {
      const a = Math.sin(Math.PI * clamp(k)); p.leanX += 0.12 * amp * a;
    } else if (kind === 'lean') {
      const a = smooth(0, 0.3, k) * (1 - smooth(0.7, 1, k)); p.lean += 0.16 * amp * a;   // sign set per character below
    } else if (kind === 'recoil') {
      const a = smooth(0, 0.15, k) * (1 - smooth(0.6, 1, k)); p.lean -= 0.22 * amp * a; p.dz -= 0.25 * amp * a; p.sy *= 1 - 0.06 * amp * a;
    } else if (kind === 'shake') {
      if (k >= 0 && k <= 1) { const a = (1 - smooth(0.8, 1, k)) * amp; p.dx += Math.sin(t * 70) * 0.05 * a; p.sy *= 1 + 0.02 * Math.sin(t * 55) * a; }
    } else if (kind === 'laugh') {
      if (k >= 0 && k <= 1) { const a = (1 - k) * amp; p.laugh = Math.max(p.laugh || 0, Math.min(1, a * 1.6)); p.y += Math.abs(Math.sin(t * 16)) * 0.22 * a; p.sy *= 1 + 0.05 * Math.sin(t * 32) * a; p.leanX -= 0.08 * a; }
    } else if (kind === 'deflate') {
      const a = smooth(0, 0.4, k); p.sy *= 1 - 0.16 * amp * a; p.sx *= 1 + 0.07 * amp * a; p.leanX += 0.12 * amp * a;
    } else if (kind === 'jab') {          // back 6 deg, snap forward 12 deg with stretch, hold, ease back
      let a = 0; if (k < 0.15) a = -0.5 * smooth(0, 0.15, k); else if (k < 0.25) a = lerp(-0.5, 1, smooth(0.15, 0.25, k)); else if (k < 0.7) a = 1; else a = 1 - smooth(0.7, 1, k);
      p.lean += 0.21 * amp * a; if (k > 0.15 && k < 0.4) { const st = Math.sin(Math.PI * (k - 0.15) / 0.25); p.sy *= 1 + 0.06 * st; p.sx *= 1 - 0.03 * st; }
    } else if (kind === 'invent') {       // rise 40px, tilt -10 then +18, stretch 1.15, land squash 0.85
      if (k >= 0 && k <= 1) {
        const up = Math.sin(Math.PI * clamp(k / 0.75)); p.y += 0.55 * amp * up;
        p.leanZ = (k < 0.3 ? -0.17 * smooth(0, 0.3, k) : lerp(-0.17, 0.31, smooth(0.3, 0.5, k)) * (1 - smooth(0.75, 1, k)));
        if (k > 0.25 && k < 0.45) { p.sy *= 1.15; p.sx *= 0.93; }
        if (k > 0.75 && k < 0.88) { p.sy *= 0.85; p.sx *= 1.08; }
      }
    } else if (kind === 'take') {
      if (k >= 0 && k <= 1) { const h = Math.sin(Math.PI * k); p.y += 0.3 * amp * h; p.sy *= 1 + 0.08 * h; p.sx *= 1 - 0.04 * h; }
    } else if (kind === 'deflateHold') {
      if (k >= 0 && k <= 1) { const a = smooth(0, Math.min(0.6 / dur, 0.5), k) * (1 - smooth(1 - Math.min(0.25 / dur, 0.2), 1, k)); p.sy *= 1 - 0.15 * amp * a; p.sx *= 1 + 0.06 * amp * a; p.leanX += 0.14 * amp * a; p.gloom = Math.max(p.gloom || 0, a); }
    } else if (kind === 'shrink') {
      const a = smooth(0, 0.3, k) * (1 - smooth(0.8, 1, k)); p.sy *= 1 - 0.06 * amp * a; p.sx *= 1 - 0.03 * amp * a;
    }
  }
  return p;
}
function me0(ch) { return ch.root.position.clone().add(V(0, ch.R, 0)); }
function talkAt(code, t) {
  for (const l of L) {
    if (l.who !== code || t < l.start || t > l.end) continue;
    const f = (t - l.start) * P.fps, i = Math.floor(f), k = f - i;
    return lerp(l.env[i] || 0, l.env[i + 1] || 0, k);
  }
  return 0;
}
function speakerAt(t) {
  let best = null;
  for (const l of L) if (t >= l.start - 0.1 && t <= l.end + 0.5) best = l.who;
  return best;
}
const BLINK = D3.blink;
function blinkAt(code, t) { let b = 0; for (const t0 of BLINK[code] || []) { const k = (t - t0) / 0.16; if (k >= 0 && k <= 1) b = Math.sin(Math.PI * k); } return b; }

// Italy entrance + props
function italyY(t) {
  if (t < E.crash_start) return 30;
  if (t < E.crash) { const k = (t - E.crash_start) / (E.crash - E.crash_start); return 9.5 * (1 - k * k); }
  return 0;
}

// ------------------------------------------------------------ shots
// A shot interpolates framing PARAMETERS (orbit angle, elevation, distance, screen anchor), so every move is a
// real 3D orbit / push with parallax. frame() solves camera pos + look so the pivot lands at screen (sx, sy).
const DEG = Math.PI / 180;
function solveCam(f) {
  const tf = Math.tan(f.fov * DEG / 2);
  const d = f.d ?? (f.R * H / (f.dia * tf));
  const pv = f.pivot;
  const dir = V(Math.sin(f.az * DEG) * Math.cos(f.el * DEG), Math.sin(f.el * DEG), Math.cos(f.az * DEG) * Math.cos(f.el * DEG));
  const pos = pv.clone().add(dir.clone().multiplyScalar(d));
  const fwd = dir.clone().negate();
  const right = new THREE.Vector3().crossVectors(fwd, V(0, 1, 0)).normalize();
  const up = new THREE.Vector3().crossVectors(right, fwd).normalize();
  const nx = (f.sx - W / 2) / (W / 2), ny = -(f.sy - H / 2) / (H / 2);
  const xc = nx * d * tf * (W / H), yc = ny * d * tf;
  const look = pv.clone().sub(right.multiplyScalar(xc)).sub(up.multiplyScalar(yc));
  return { pos, look, d };
}
const lerpF = (a, b, k) => {
  const o = {};
  for (const key of Object.keys(a)) {
    const x = a[key], y = b[key] ?? x;
    o[key] = x && x.isVector3 ? x.clone().lerp(y, k) : (typeof x === 'number' ? lerp(x, y, k) : x);
  }
  return o;
};
let SHOTS = [];
function shots() {
  const s = [];
  const at = (set, x, y, z) => V(x, y, z).add(SETS[set].o);
  const ball = (set, code, dy = 0) => { const p = POS[set][code]; return V(p[0], p[1] + 1 * (code === 'un' ? 1.25 : 1) + dy, p[2]).add(SETS[set].o); };
  const ball2 = (code) => { const p = POS2[code]; return V(p[0], 1, p[2]).add(SETS.court.o); };
  const add = (t0, t1, set, A, B, o = {}) => s.push({ t0, t1, set, A: { fov: 34, R: 1, ...A }, B: { fov: 34, R: 1, ...A, ...B }, o });
  // framings + shots come from D3 (eps/<slug>.3d.json): pivot {at:[set,x,y,z]} | {ball:[set,code,dy?]} | {ball2:code}
  const PIV = p => p.at ? at(...p.at) : p.ball ? ball(...p.ball) : ball2(p.ball2);
  const FR = {};
  const res = f => { if (f == null) return {}; if (typeof f === 'string') return FR[f]; const { $, ...o } = f; const r = { ...($ ? FR[$] : {}), ...o }; if (o.pivot) r.pivot = PIV(o.pivot); return r; };
  for (const [k, f] of Object.entries(D3.framings || {})) FR[k] = res(f);
  for (const sh of D3.shots) add(X(sh.t0), X(sh.t1), sh.set, res(sh.A), res(sh.B), sh.o || {});
  return s;
}
function camAt(t) {
  let sh = SHOTS[SHOTS.length - 1];
  for (const s of SHOTS) if (t >= s.t0 && t < s.t1) { sh = s; break; }
  const o = sh.o;
  let k = clamp((t - sh.t0) / (sh.t1 - sh.t0));
  k = o.endEase ? easeOut(k) : ease(k);
  const F = lerpF(sh.A, sh.B, k);
  const c = solveCam(F);
  let fov = F.fov;
  // snap: 2-frame hold at 1.03 zoom then settle to 1.00 over 6 frames
  if (o.snap) { const a = clamp((t - sh.t0 - 2 / 30) / (6 / 30)); fov = fov / (1.03 - 0.03 * easeOut(a)); }
  return { pos: c.pos, look: c.look, fov, set: sh.set, sh, o, t0: sh.t0, F, d: c.d };
}
function shakeAt(t) {
  let a = 0;
  const hit = (t0, amp, d) => { if (t >= t0 && t < t0 + d) a += amp * Math.pow(1 - (t - t0) / d, 2); };
  hit(E.crash, 0.3, 0.5); hit(E.court, 0.08, 0.25); hit(0, 0.14, 0.4); if (t > T - 2 / 30) a += 0.06; a += 0.025 * smooth(T_STILL + 0.3, T, t); hit(E.gavel, 0.09, 0.27); hit(E.gavel + 0.33, 0.07, 0.27); hit(E.reveal, 0.16, 0.3); hit(T_TIP + 0.12, 0.04, 0.2);
  return a;
}
SHOTS = shots();

// ------------------------------------------------------------ overlay (2D)
function scr(v) { const p = v.clone().project(camera); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; }
function headInfo(ch) {
  const c = new THREE.Vector3(); ch.body.getWorldPosition(c);
  const right = V(1, 0, 0).applyQuaternion(camera.quaternion);
  const R = ch.R * ch.sq.scale.y;
  const [x, y] = scr(c), [x2] = scr(c.clone().add(right.multiplyScalar(ch.R)));
  const [, yt] = scr(c.clone().add(V(0, R, 0)));
  return { x, y, r: Math.abs(x2 - x), top: yt, world: c };
}
function wrapWords(words, maxW, font) {
  ctx.font = font; const lines = [[]]; let w = 0; const sp = ctx.measureText(' ').width;
  for (let i = 0; i < words.length; i++) {
    const ww = ctx.measureText(words[i]).width;
    if (lines[lines.length - 1].length && w + sp + ww > maxW) { lines.push([]); w = 0; }
    lines[lines.length - 1].push(i); w += (lines[lines.length - 1].length > 1 ? sp : 0) + ww;
  }
  return lines;
}
const isKey = w => /\d/.test(w) || (w.replace(/\W/g, '').length > 1 && w.replace(/\W/g, '') === w.replace(/\W/g, '').toUpperCase());
const FIRST_LINE = {}; for (const l of L) if (FIRST_LINE[l.who] === undefined) FIRST_LINE[l.who] = l.i;
// ---- speech bubbles v3: one bubble at a time, big type (56 px), max 2 lines, chunked like subtitles,
// placed per (chunk x shot) so it never covers a face; the tail tracks the speaker's head every frame.
const SPLIT = D3.split;          // word index where a new bubble starts
const CHUNKS = [];
for (const l of L) {
  if ((D3.no_bubble || []).includes(l.i)) continue;    // e.g. "2008" is the kinetic stamp
  const cuts = [0, ...(SPLIT[l.i] || []), l.words.length];
  for (let c = 0; c + 1 < cuts.length; c++) {
    const k0 = cuts[c], k1 = cuts[c + 1];
    CHUNKS.push({ id: CHUNKS.length, li: l.i, who: l.who, words: l.words.slice(k0, k1), wt: l.wt.slice(k0, k1).map(w => l.start + w),
      t0: c === 0 ? l.start : l.start + l.wt[k0] - 0.06, last: c + 2 === cuts.length, lineEnd: l.end });
  }
}
CHUNKS.forEach((c, i) => { const n = CHUNKS[i + 1]; c.t1 = c.last ? Math.min(c.lineEnd + 0.3, n ? n.t0 - 0.12 : E.title_back - 0.02) : n.t0; });
const BFONT = s => `900 ${s}px Nunito`;
function chunkLayout(ch) {
  if (ch.lay) return ch.lay;
  let size = 58, lines;
  for (; size >= 50; size -= 2) { lines = wrapWords(ch.words, 820, BFONT(size)); if (lines.length <= 2) break; }
  if (lines.length > 2) console.log('BUBBLE >2 LINES', ch.words.join(' '));
  ctx.font = BFONT(size); const sp = ctx.measureText(' ').width, wW = ch.words.map(w => ctx.measureText(w).width);
  const lineW = lines.map(ln => ln.reduce((a, i, j) => a + wW[i] + (j ? sp : 0), 0));
  const lh = Math.round(size * 1.16), padX = 34, padY = 24;
  const bw = Math.max(200, Math.max(...lineW) + padX * 2), bh = lines.length * lh + padY * 2;
  return (ch.lay = { size, lines, sp, wW, lineW, lh, padX, padY, bw, bh });
}
const FACES = () => {
  const f = [];
  for (const code in C) { const c = C[code]; if (!c.root.visible) continue; const h = headInfo(c); if (onScreen(h)) f.push({ code, x: h.x, y: h.y, r: h.r, top: h.top }); }
  if (fr.root.visible) { const h = headInfo(fr); if (onScreen(h)) f.push({ code: 'fr', x: h.x, y: h.y, r: h.r * 1.25, top: h.top }); }
  if (sign.visible) { const p = new THREE.Vector3(); sign.children[1].getWorldPosition(p); const [x, y] = scr(p); const [x2] = scr(p.clone().add(V(0.5, 0, 0))); f.push({ code: 'sign', x, y, r: Math.abs(x2 - x) * 1.1 }); }
  return f;
};
const PLACE = {};
let OVL = { title: false, cta: false };
function zoneTop(t) { return (titleOnAt(t) || ctaAt(t) > 0) ? 330 : 190; }
function placeChunk(ch, shIdx, tA, tB) {
  const key = ch.id + '_' + shIdx; if (PLACE[key]) return PLACE[key];
  const lay = chunkLayout(ch);
  const ts = []; { const n = Math.max(3, Math.ceil((tB - tA) / 0.05)); for (let i = 0; i <= n; i++) ts.push(lerp(tA + 0.01, tB - 0.02, i / n)); }
  const faces = [], spk = [];
  let top = 0;
  for (const tt of ts) { layoutAt(tt); for (const f of FACES()) { faces.push(f); if (f.code === ch.who) spk.push(f); } top = Math.max(top, zoneTop(tt)); }
  const onS = spk.length >= ts.length * 0.8 && spk.every(h => h.x > 0 && h.x < W && h.y > 0 && h.y < H && h.r > 40);
  const bottomLim = 1470;
  let best = null;
  const hx = onS ? spk.reduce((a, h) => a + h.x, 0) / spk.length : 540;
  const htop = onS ? Math.min(...spk.map(h => h.y - h.r)) : top;
  for (let dx = -460; dx <= 460; dx += 20) for (let yb = top + lay.bh; yb <= bottomLim; yb += 16) {
    const cx = clamp(hx + dx, 40 + lay.bw / 2, 1040 - lay.bw / 2), x0 = cx - lay.bw / 2, y0 = yb - lay.bh;
    let pen = 0;
    for (const f of faces) {
      const nx = clamp(f.x, x0, x0 + lay.bw), ny = clamp(f.y, y0, y0 + lay.bh); const d = Math.hypot(f.x - nx, f.y - ny);
      const rr = f.r + 14; if (d < rr) pen += (rr - d) * (f.code === ch.who ? 40 : 60);
    }
    let score = pen;
    if (onS) { const gap = htop - yb; score += Math.abs(gap - 70) * (gap < 30 ? 6 : 1.2) + Math.abs(cx - hx) * 0.5; }
    else score += Math.abs(y0 - top) * 1.5 + Math.abs(cx - 540) * 0.3;
    if (!best || score < best.score) best = { score, cx, x0, y0, yb, pen };
  }
  best.onS = onS; best.lay = lay;
  return (PLACE[key] = best);
}
function drawBubble(ch, t, cam) {
  const shIdx = SHOTS.indexOf(cam.sh);
  const tA = Math.max(ch.t0 - 0.06, cam.sh.t0), tB = Math.min(ch.t1, cam.sh.t1);
  const pl = placeChunk(ch, shIdx, tA, tB);
  layoutAt(t);                                                         // restore this frame's layout
  if (!pl.onS && (t > ch.lineEnd + 0.04 || ch.lineEnd - tA < 0.3)) return null;
  if (t > ch.lineEnd && cam.sh.t0 > ch.lineEnd - 0.05) return null;
  if (cam.o.noLinger && t > ch.lineEnd + 0.03) return null;   // a cut after the line ended clears the bubble               // never leave an off-screen speaker's bubble over someone else's shot
  const lay = pl.lay, x0 = pl.x0, y0 = pl.y0, bw = lay.bw, bh = lay.bh;
  const c = C[ch.who];
  const inK = smooth(ch.t0 - 0.06, ch.t0 + 0.08, t), outK = ch.last ? 1 - smooth(ch.t1 - 0.12, ch.t1, t) : 1;
  const firstOfLine = CHUNKS.find(q => q.li === ch.li) === ch;
  const a = Math.min(firstOfLine ? inK : 1, outK); if (a <= 0) return null;
  const sc = firstOfLine ? 0.82 + 0.18 * easeOut(inK) + 0.05 * Math.sin(Math.PI * inK) : 1;
  ctx.save(); ctx.globalAlpha = a;
  const pcx = x0 + bw / 2, pcy = y0 + bh;
  ctx.translate(pcx, pcy); ctx.scale(sc, sc); ctx.translate(-pcx, -pcy);
  ctx.lineJoin = 'round'; ctx.lineWidth = 9; ctx.strokeStyle = '#1A1420'; ctx.fillStyle = '#ffffff';
  // tail: from the bubble edge nearest the speaker to 18 px off the speaker's outline (live head position)
  let base, tip;
  const hi = c.root.visible ? headInfo(c) : null;
  if (pl.onS && hi && onScreen(hi)) {
    const bx = clamp(hi.x, x0 + 56, x0 + bw - 56);
    const below = hi.y > y0 + bh;
    base = below ? [bx, y0 + bh] : [hi.x < x0 ? x0 : x0 + bw, clamp(hi.y, y0 + 40, y0 + bh - 40)];
    const dx = base[0] - hi.x, dy = base[1] - hi.y, dl = Math.hypot(dx, dy) || 1;
    const rr = hi.r * (below ? 1 : 1) + 18;
    tip = [hi.x + dx / dl * rr, hi.y + dy / dl * rr];
    if (below && tip[1] < base[1] + 22) tip[1] = base[1] + 22;
  } else {                                                             // off-screen speaker: tail points off frame, toward the bench
    base = [x0 + bw - 70, y0]; tip = [Math.min(1060, x0 + bw + 10), y0 - 62];
  }
  const horiz = base[1] !== y0 && base[1] !== y0 + bh;
  const w2 = 26, ux = horiz ? 0 : 1, uy = horiz ? 1 : 0;
  ctx.beginPath(); ctx.moveTo(base[0] - ux * w2, base[1] - uy * w2);
  ctx.quadraticCurveTo((base[0] + tip[0]) / 2 - ux * 8, (base[1] + tip[1]) / 2 - uy * 8, tip[0], tip[1]);
  ctx.quadraticCurveTo((base[0] + tip[0]) / 2 + ux * 12, (base[1] + tip[1]) / 2 + uy * 12, base[0] + ux * w2, base[1] + uy * w2);
  ctx.closePath(); ctx.stroke(); ctx.fill();
  ctx.beginPath(); ctx.roundRect(x0, y0, bw, bh, 34); ctx.stroke(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(base[0] - ux * (w2 - 3), base[1] - uy * (w2 - 3)); ctx.lineTo(base[0] + ux * (w2 - 3), base[1] + uy * (w2 - 3)); ctx.lineWidth = 13; ctx.strokeStyle = '#fff'; ctx.stroke();
  // name chip on a speaker's first bubble, or whenever the speaker is off screen
  if ((FIRST_LINE[ch.who] === ch.li && firstOfLine) || !pl.onS) {
    const nm = P.cast[ch.who].name; ctx.font = '34px Anton'; const nw = ctx.measureText(nm).width + 30;
    ctx.fillStyle = KEYC[ch.who]; ctx.strokeStyle = '#1A1420'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x0 + 22, y0 - 26, nw, 48, 12); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#fff'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillText(nm, x0 + 37, y0 - 1);
  }
  ctx.font = BFONT(lay.size); ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  lay.lines.forEach((ln, r) => {
    let x = x0 + (bw - lay.lineW[r]) / 2; const y = y0 + lay.padY + lay.lh * (r + 1) - lay.lh * 0.24;
    ln.forEach((i, j) => {
      if (j) x += lay.sp;
      const w = ch.words[i], wt = ch.wt[i];
      const pop = 1 + 0.06 * Math.sin(Math.PI * clamp((t - wt + 0.03) / 0.16));
      ctx.fillStyle = isKey(w) ? '#D2232A' : '#16131a';
      ctx.save(); ctx.translate(x + lay.wW[i] / 2, y - lay.size * 0.35); ctx.scale(pop, pop); ctx.fillText(w, -lay.wW[i] / 2, lay.size * 0.35); ctx.restore();
      x += lay.wW[i];
    });
  });
  ctx.restore();
  return { x0, y0, bw, bh, tip, base, onS: pl.onS, pen: pl.pen };
}
function titleOnAt(t) { return t < E.title_end || t >= E.title_back; }
function ctaAt(t) { return smooth(E.t_back + 0.15, E.t_back + 0.35, t) * (1 - smooth(T - 0.5, T - 0.34, t)); }
function drawCTA(t) {
  const a = ctaAt(t); if (a <= 0) return;
  const k = smooth(E.t_back + 0.15, E.t_back + 0.35, t), s2 = 0.85 + 0.15 * easeOut(k) + 0.06 * Math.sin(Math.PI * k);
  const txt = 'YOUR VERDICT? COMMENT BELOW'; ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, 252); ctx.scale(s2, s2);
  ctx.font = '46px Anton'; const tw = ctx.measureText(txt).width; const w = tw + 120, h = 72;
  ctx.fillStyle = '#FFD23F'; ctx.strokeStyle = '#1A1420'; ctx.lineWidth = 7; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 36); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#1A1420'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(txt, -w / 2 + 34, 3);
  const bob = 5 * Math.sin(t * 9); ctx.beginPath(); ctx.moveTo(w / 2 - 66, -9 + bob); ctx.lineTo(w / 2 - 36, -9 + bob); ctx.lineTo(w / 2 - 51, 12 + bob); ctx.closePath(); ctx.fill();
  ctx.restore();
}
function drawLabel() {
  ctx.save(); ctx.font = '800 28px Nunito'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.shadowColor = '#000'; ctx.shadowBlur = 4; ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fillText('@funnyreels · ai voices', W / 2, 1876); ctx.restore();
}
const GRAIN = Array.from({ length: 4 }, (_, gi) => { const c = document.createElement('canvas'); c.width = 540; c.height = 960; const x = c.getContext('2d'); const im = x.createImageData(540, 960); const r = rng(101 + gi);
  for (let i = 0; i < im.data.length; i += 4) { const v = 128 + (r() + r() + r() - 1.5) * 120; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } x.putImageData(im, 0, 0); return c; });
function drawGrain(t) { ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.085; ctx.drawImage(GRAIN[Math.round(t * 30) % 4], 0, 0, W, H); ctx.restore(); }
function drawTitle(t) {          // ONE line, top third; on at frame 0, off by 1.45 s; back (identical, no animation) for the last 0.3 s
  let a = 0;
  if (t < E.title_end) a = 1 - smooth(E.title_end - 0.15, E.title_end, t);
  if (t >= E.title_back) a = 1;
  if (a <= 0) return false;
  ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  const ln = P.title.replace(/\n/g, ' ');
  let size = 98; ctx.font = `${size}px Anton`; while (ctx.measureText(ln).width > 960 && size > 60) { size -= 4; ctx.font = `${size}px Anton`; }
  const y = 252;
  ctx.lineWidth = 18; ctx.strokeStyle = '#111'; ctx.strokeText(ln, W / 2, y);
  const half = ln.indexOf('. ') + 1;
  if (half > 0) { const l1 = ln.slice(0, half), l2 = ln.slice(half); const w1 = ctx.measureText(l1).width, w2 = ctx.measureText(l2).width; const x0 = W / 2 - (w1 + w2) / 2;
    ctx.textAlign = 'left'; ctx.fillStyle = '#ffffff'; ctx.fillText(l1, x0, y); ctx.fillStyle = '#FFD23F'; ctx.fillText(l2, x0 + w1, y); }
  else { ctx.fillStyle = '#fff'; ctx.fillText(ln, W / 2, y); }
  ctx.restore(); return true;
}
function drawAnger(x, y, s, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 + 0.1 * Math.sin(t * 20)), s * (1 + 0.1 * Math.sin(t * 20)));
  ctx.strokeStyle = '#E0262E'; ctx.lineWidth = 9; ctx.lineCap = 'round';
  for (let i = 0; i < 4; i++) { ctx.save(); ctx.rotate(i * Math.PI / 2); ctx.beginPath(); ctx.moveTo(10, 30); ctx.quadraticCurveTo(12, 12, 30, 10); ctx.stroke(); ctx.restore(); }
  ctx.restore();
}
function drawSweat(x, y, s) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#8fd3ff'; ctx.strokeStyle = '#121014'; ctx.lineWidth = 5;
  ctx.beginPath(); ctx.moveTo(0, -30); ctx.quadraticCurveTo(22, 2, 0, 18); ctx.quadraticCurveTo(-22, 2, 0, -30); ctx.fill(); ctx.stroke(); ctx.restore();
}
function drawStar(x, y, s, rot, col = '#FFD23F') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.fillStyle = col; ctx.strokeStyle = '#121014'; ctx.lineWidth = 4;
  ctx.beginPath(); for (let i = 0; i < 8; i++) { const r = i % 2 ? 9 : 28; const a = i * Math.PI / 4; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
}
function drawPlace(t) {
  if (t < E.benz || t >= E.court) return;
  const a = smooth(E.benz + 0.1, E.benz + 0.3, t);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, 250); ctx.rotate(-0.03);
  ctx.fillStyle = '#f3e6c4'; ctx.strokeStyle = '#3a2a14'; ctx.lineWidth = 8;
  ctx.beginPath(); ctx.roundRect(-300, -62, 600, 124, 12); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#3a2a14'; ctx.font = '76px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('MANNHEIM · 1886', 0, 4);
  ctx.restore();
}
function drawImpact(x, y, t0, t, txt) {
  const k = (t - t0) / 0.35; if (k < 0 || k > 1) return;
  x = clamp(x, 190, 860); y = clamp(y, 300, 1450);
  ctx.save(); ctx.globalAlpha = 1 - smooth(0.7, 1, k); ctx.translate(x, y); const s = 0.6 + 0.6 * easeOut(Math.min(1, k * 3));
  ctx.scale(s, s); ctx.fillStyle = '#FFD23F'; ctx.strokeStyle = '#121014'; ctx.lineWidth = 7;
  ctx.beginPath(); for (let i = 0; i < 20; i++) { const r = i % 2 ? 60 : 120; const a = i * Math.PI / 10; ctx.lineTo(Math.cos(a) * r * 1.3, Math.sin(a) * r * 0.85); } ctx.closePath(); ctx.fill(); ctx.stroke();
  if (txt) { ctx.fillStyle = '#E0262E'; ctx.font = '70px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeText(txt, 0, 4); ctx.fillText(txt, 0, 4); }
  ctx.restore();
}

// ------------------------------------------------------------ frame
let CUR = null;
function layoutAt(t) {
  const cam = camAt(t); CUR = cam;
  const set = cam.set;
  for (const k in SETS) SETS[k].g.visible = (k === set);
  fr.root.visible = sign.visible = (set === 'garage') && !cam.o.hideFr;
  const so = SETS[set].o;
  sun.position.set(so.x + 5, 11, so.z + 8); sun.target.position.set(so.x, 0, so.z - 1);
  hemi.intensity = set === 'benz' ? 1.75 : 1.55;
  sun.color.set(set === 'benz' ? 0xffd79a : (set === 'court' ? 0xffdcb4 : 0xffe0b8));
  // camera (+ shake, + dutch roll)
  const sk = shakeAt(t);
  camera.fov = cam.fov; camera.updateProjectionMatrix();
  camera.position.copy(cam.pos).add(V(nz(t * 9, 1) * sk, nz(t * 9, 2) * sk, nz(t * 9, 3) * sk * 0.5));
  camera.up.set(0, 1, 0); camera.lookAt(cam.look);
  if (cam.F.roll) camera.rotateZ(cam.F.roll * DEG);
  camera.updateMatrixWorld();
  const spk = speakerAt(t);
  for (const code in C) {
    const ch = C[code];
    const pos = basePos(code, set, t);
    let vis = !!pos;
    if (code === 'it' && set === 'court' && t < E.crash_start) vis = false;
    if (code === 'it' && set !== 'court') vis = false;
    ch.root.visible = vis; if (!vis) continue;
    const ap = actPose(code, t);
    const kn = set === 'court' ? knockAt(code, t) : { dx: 0, dz: 0, y: 0, roll: 0, sq: 1 };
    const base = V(...pos).add(so);
    const ch8 = cam.o.cheat && cam.o.cheat[code]; if (ch8 === 'hide') { ch.root.visible = false; continue; } if (ch8) base.add(V(ch8[0], 0, ch8[1]));   // per-shot position cheat (standard film practice)
    let y = base.y + ap.y + kn.y;
    let sx = ap.sx, sy = ap.sy * kn.sq;
    if (code === 'it') {
      const iy = italyY(t); y += iy;
      if (t < E.crash) { sy *= 1.2; sx *= 0.88; }
      else { const a = t - E.crash; const sq = Math.exp(-a * 6) * Math.cos(a * 18); sy *= 1 - 0.36 * sq; sx *= 1 + 0.22 * sq; }
    }
    const breathe = 1 + 0.0175 * Math.sin(t * 2 * Math.PI * Math.round(T * 0.5) / T + code.length * 1.7);
    const tk = Math.max(talkAt(code, t), ap.laugh ? (0.3 + 0.5 * Math.abs(Math.sin(t * 15))) * ap.laugh : 0);
    sy *= breathe * (1 + 0.02 * tk); sx *= (1 / Math.sqrt(breathe)) * (1 - 0.01 * tk);
    // egg clamp: grounded balls stay round
    const air = ap.y + kn.y + (code === 'it' ? italyY(t) : 0) > 0.05;
    const lim = air ? 1.22 : 1.16;
    const ratio = sy / sx; if (ratio > lim) { const m = Math.sqrt(sx * sy); sy = m * Math.sqrt(lim); sx = m / Math.sqrt(lim); } if (ratio < 1 / lim) { const m = Math.sqrt(sx * sy); sy = m / Math.sqrt(lim); sx = m * Math.sqrt(lim); }
    ch.root.position.set(base.x + ap.dx + kn.dx, y, base.z + ap.dz + kn.dz);
    ch.sq.scale.set(sx, sy, sx);
    ch.gloom = ap.gloom || 0;
    // facing: toward the speaker / partner
    let target = null;
    const cpos = c2 => C[c2].root.position.clone();
    if (spk && spk !== code && C[spk].root.visible) target = cpos(spk);
    if (!target) { if (code === 'de' && C.jp.root.visible) target = cpos('jp'); else if (code === 'jp' && C.de.root.visible) target = cpos('de'); }
    if (code === 'jp' && set === 'garage' && t < S(1) - 0.1) target = SETS.garage.car.userData.fire.getWorldPosition(new THREE.Vector3());
    if (code === 'de' && set === 'benz') target = SETS.benz.benz.position.clone().add(so).add(V(0, 1.2, 0));
    if (code === 'de' && set === 'benz' && t > T_INV) target = null;
    if (code === 'it' && t > S(6) - 0.4 && t < S(8)) target = SETS.court.trophy.getWorldPosition(new THREE.Vector3());
    if (code === 'un') target = (t > T_GER - 0.1) ? cpos('de') : (t > T_WINS - 0.1 ? cpos('jp') : null);
    if ((code === 'de' || code === 'jp') && set === 'court' && t > S(8) - 0.15 && t < T_WINS) target = cpos('un');
    if ((code === 'de' || code === 'jp') && set === 'court' && t > E.crash_start - 0.25 && t < E.crash) target = me0(ch).add(V(0, 6, 1.5));   // look up: something is coming through the roof
    if (cam.o.faceCam === code) target = null;
    const me = ch.root.position.clone().add(V(0, ch.R, 0));
    let yaw = 0, look = { x: 0, y: 0 };
    const camD = camera.position.clone().sub(me); const camAng = Math.atan2(camD.x, camD.z);
    if (target) {
      const d = target.clone().add(V(0, 1, 0)).sub(me);
      const ang = Math.atan2(d.x, d.z);
      let rel = ang - camAng; while (rel > Math.PI) rel -= 2 * Math.PI; while (rel < -Math.PI) rel += 2 * Math.PI;
      yaw = camAng + clamp(rel, -1, 1) * 0.42;
      look.x = clamp(rel / 1.2, -1, 1); look.y = clamp(d.y / 4, -0.5, 0.5);
    } else yaw = camAng;
    ch.body.rotation.y = yaw;
    // lean toward the target in camera space
    const camRight = V(1, 0, 0).applyQuaternion(camera.quaternion);
    const side = target ? (Math.sign(target.clone().sub(me).dot(camRight)) || 1) : 1;
    ch.lean.rotation.set(ap.leanX, 0, 0);
    ch.lean.rotateOnWorldAxis(camD.clone().setY(0).normalize(), -(ap.lean * side) + ap.leanZ + kn.roll);
    if (code === 'it' && t < E.crash) ch.lean.rotation.z += (t - E.crash_start) * 8;
    const [ma, mb, mk] = moodAt(code, t);
    setFace(ch, ma, mb, mk, look, tk, blinkAt(code, t), t);
  }
  { const k = (t - T_FRHOP) / 0.42; const h = k > 0 && k < 1 ? Math.sin(Math.PI * k) : 0;
    const pre = k > -0.3 && k <= 0 ? smooth(-0.3, 0, k) : 0, post = k >= 1 && k < 1.8 ? Math.exp(-(k - 1) * 5) * Math.cos((k - 1) * 14) : 0;
    fr.root.position.set(FR0.x, FR0.y + 0.55 * h, FR0.z); fr.sq.scale.set(1 + 0.1 * pre + 0.1 * post, 1 - 0.14 * pre + 0.12 * h - 0.14 * post, 1 + 0.1 * pre + 0.1 * post);
    sign.position.y = FR0.y + 0.1 + 0.55 * h; sign.rotation.z = -0.1 + 0.15 * h; }
  fr.body.rotation.y = -0.15 + 0.12 * Math.sin(t * Math.PI * 2 / T * 2);
  setFace(fr, 'smug', 'smug', 1, { x: 0.5, y: 0.1 }, 0, 0, t);
  fireLight.intensity = 0;
  if (set === 'garage') {
    const fl = blastAt(t);
    const hb = hoodAt(t); SETS.garage.car.userData.hinge.rotation.z = hb;
    // fire time is periodic over the episode so the loop seam matches
    const ft = t;
    SETS.garage.car.userData.update(ft, fl);
    const fw = SETS.garage.car.userData.fire.getWorldPosition(new THREE.Vector3());
    fireLight.position.copy(fw).add(V(0.3, 1.3, 0.6));
    fireLight.intensity = (22 + 6 * Math.sin(ft * 2 * Math.PI * 58 / T) + 4 * Math.sin(ft * 2 * Math.PI * 99 / T)) * (1 + 0.8 * fl);
  }
  if (set === 'garage') hubcapAt(t);
  embersAt(t, set);
  if (set === 'benz') {
    const b = SETS.benz.benz; b.userData.fly.rotation.y = t * 8; b.position.y = 0.012 * Math.abs(Math.sin(t * 34)); b.rotation.z = 0.004 * Math.sin(t * 34);
  }
  if (set === 'court') courtProps(t);
  crownAt(t, set); trickleAt(t); blobsAt(set);
  scene.updateMatrixWorld();
  return cam;
}
// fire/smoke clock: runs normally but blends so that t=T matches t=0
function loopT(t) { const b = 0.7; if (t < T - b) return t; const k = smooth(T - b, T, t); return lerp(t, t - T, k); }
function courtProps(t) {
  const c = SETS.court;
  for (const d of c.deb) {
    const u = d.userData, t0 = E.crash_start + u.delay;
    if (t < t0) { d.visible = false; continue; }
    d.visible = true; const tt = t - t0; const fall = u.h - 9.8 * tt * tt;
    if (fall > 0.06) { d.position.set(u.x, fall, u.z); d.rotation.set(u.rx + tt * 5, u.ry + tt * 4, 0); }
    else { const tl = Math.sqrt((u.h - 0.06) / 9.8); const tb = tt - tl; const hb = Math.max(0, 1.2 * tb - 4.9 * tb * tb) * 0.6; d.position.set(u.x + Math.min(tb, 0.25) * u.x * 0.6, 0.06 + hb, u.z + Math.min(tb, 0.25) * 0.4); d.rotation.set(u.rx + tl * 5 + Math.min(tb, 0.3) * 3, u.ry + tl * 4, 0); }
  }
  for (const d of c.dust) {
    const k = (t - E.crash) / 0.9; if (k < 0 || k > 1) { d.visible = false; continue; }
    d.visible = true; const r = 0.6 + 2.4 * easeOut(k); d.position.set(Math.cos(d.userData.a) * r, 0.3 + 0.3 * k, 2.6 + Math.sin(d.userData.a) * r * 0.7);
    d.scale.setScalar(0.42 * Math.sin(Math.PI * Math.min(1, k * 1.2 + 0.1)));
  }
  // trophy: falls with Italy, lands at his side, tips over after "2008"
  const tr = c.trophy, it = C.it;
  tr.visible = t >= E.crash_start;
  const ip = it.root.position.clone().sub(c.o);
  const land = clamp((t - E.crash - 0.05) / 0.2);
  const TS = 0.95, TX = -1.0, TZ = 3.6, hw = 0.39 * TS;
  let th = 0;
  if (t > S(6) + 0.3 && t < T_TIP) th = 0.05 * smooth(S(6) + 0.3, T_TIP - 0.2, t) + 0.03 * Math.sin((t - S(6)) * 20) * smooth(T_TIP - 0.5, T_TIP - 0.1, t);
  if (t >= T_TIP) { const k = (t - T_TIP) / 0.32; th = k < 1 ? lerp(0.08, 1.38, k * k) : 1.38 + 0.08 * Math.exp(-(k - 1) * 5) * Math.sin((k - 1) * 14); }
  const yFall = t < E.crash + 0.05 ? (ip.y + 0.6) : (1 - easeOut(land)) * 0.6;
  tr.rotation.set(0, 0.95, th);
  tr.position.set(TX - hw * (1 - Math.cos(th)), Math.max(0, yFall) + hw * Math.sin(th), TZ);
  tr.scale.setScalar(TS);
  const rev = t >= E.reveal;
  if (rev !== tr.userData.revealed) { const cv = tr.userData.plateTex.userData.canvas; drawPlate(cv.getContext('2d'), cv.width, cv.height, rev); tr.userData.plateTex.needsUpdate = true; tr.userData.revealed = rev; }
  const cl = tr.userData.cloth; const ck = clamp((t - E.reveal + 0.05) / 0.35);
  cl.visible = ck < 1; cl.position.set(-1.1 * easeOut(ck), 0.2 + 0.5 * ck - 0.6 * ck * ck, 0.33 + 0.6 * ck); cl.rotation.set(0, 0, 2.2 * ck);
  for (const d of c.tdust) {
    const k = (t - T_TIP - 0.3) / 0.8; if (k < 0 || k > 1) { d.visible = false; continue; }
    d.visible = true; const r = 0.3 + 1.0 * easeOut(k);
    d.position.set(TX - 0.6 + Math.cos(d.userData.a) * r, 0.15 + 0.25 * k + Math.abs(Math.sin(d.userData.a)) * 0.2, TZ + Math.sin(d.userData.a) * r * 0.6);
    d.scale.setScalar(0.16 * Math.sin(Math.PI * k));
  }
  // gavel: 4-frame wind-up, smear frame, impact (two knocks)
  const gv = c.gavel; let gr = -0.3;
  for (const g0 of [E.court, E.gavel, E.gavel + 0.33]) { const k = (t - g0 + 0.17) / 0.4; if (k >= 0 && k <= 1) gr = k < 0.33 ? lerp(-0.3, -1.1, easeOut(k / 0.33)) : (k < 0.42 ? lerp(-1.1, 1.25, (k - 0.33) / 0.09) : (k < 0.6 ? 1.25 : lerp(1.25, -0.3, ease((k - 0.6) / 0.4)))); }
  gv.rotation.set(0, 0, 0); gv.children[0].rotation.set(0, Math.PI / 2, 0); gv.rotation.x = gr;
}
function focusDist(cam, t) {
  const F = cam.F;
  const pv = F.focusOn === 'italy' ? C.it.root.position.clone().add(V(0, 1, 0)) : F.focusOn === 'trophy' ? SETS.court.trophy.getWorldPosition(new THREE.Vector3()).add(V(0, 0.25, 0.3)) : F.pivot;
  let d = F.focus ?? camera.position.distanceTo(pv);
  if (cam.o.rack) { const k = smooth(cam.o.rack[0], cam.o.rack[1], t); d = lerp(d, camera.position.distanceTo(C.it.root.position.clone().add(V(0, 1, 0))), k); }
  return d;
}
window.renderAt = function (t, fmt = 'jpeg') {
  const cam = layoutAt(t);
  const set = cam.set;
  // DOF focused on the shot's subject
  bokeh.uniforms.focus.value = focusDist(cam, t);
  bokeh.uniforms.aperture.value = cam.F.ap ?? 0.001;
  bokeh.uniforms.maxblur.value = 0.006;
  bokeh.enabled = (cam.F.ap ?? 0.001) > 0;
  renderer.setClearColor(0x000000, 1);
  composer.render();
  ctx.save();
  ctx.filter = set === 'benz' ? 'sepia(0.35) saturate(1.05) contrast(1.04)' : 'saturate(1.06) contrast(1.03)';
  ctx.drawImage(renderer.domElement, 0, 0);
  ctx.restore();
  // vignette
  const vg = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.32, W / 2, H * 0.5, H * 0.74);
  vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, set === 'benz' ? 'rgba(50,28,6,0.42)' : 'rgba(0,0,0,0.28)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  { const fa = cam.set === 'garage' ? flashAt(t) : 0; if (fa > 0) { const fg = ctx.createRadialGradient(W * 0.55, H * 0.42, 50, W * 0.55, H * 0.42, H * 0.7); fg.addColorStop(0, `rgba(255,246,214,${fa})`); fg.addColorStop(1, `rgba(255,170,80,${fa * 0.55})`); ctx.fillStyle = fg; ctx.fillRect(0, 0, W, H); } }
  // gavel flash on the impact frames
  for (const g0 of [E.court, E.gavel, E.gavel + 0.33]) { const k = (t - g0) * 30; if (k >= 0 && k < 2 && set === 'court') { ctx.fillStyle = 'rgba(255,255,255,0.3)'; ctx.fillRect(0, 0, W, H); } }
  // character symbols
  for (const code in C) {
    const ch = C[code]; if (!ch.root.visible) continue;
    const [ma, mb, mk] = moodAt(code, t); const m = mk > 0.5 ? mb : ma;
    const hi = headInfo(ch); if (hi.r < 60 || !onScreen(hi)) continue;
    if (m === 'angry') drawAnger(hi.x + hi.r * 0.72, hi.y - hi.r * 0.78, hi.r / 160, t);
    if (m === 'nervous' || (m === 'shock' && code !== 'un')) drawSweat(hi.x - hi.r * 0.92, hi.y - hi.r * 0.55 + ((t * 90) % 40), hi.r / 170);
    if (ch.gloom > 0.3 && hi.y < H && hi.top > 0) drawGloom(hi.x, hi.top - hi.r * 0.25, hi.r / 170, t, ch.gloom);
  }
  if (t > E.number_one && t < E.number_one + 0.9 && C.jp.root.visible) {
    const hi = headInfo(C.jp), k = (t - E.number_one) / 0.9;
    for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + k * 2; drawStar(hi.x + Math.cos(a) * hi.r * 1.2, hi.y + Math.sin(a) * hi.r * 1.05, (1 - k) * hi.r / 160 + 0.1, k * 4); }
  }
  if (set === 'court') {
    const gw = new THREE.Vector3(); SETS.court.gavel.getWorldPosition(gw); const [gx, gy] = scr(gw.clone().add(V(0, 0.1, 0.4)));
    if (cam.o.gavelTxt) { drawImpact(gx, gy, E.court, t, 'ORDER!'); drawImpact(gx, gy, E.gavel, t, 'ORDER!'); drawImpact(gx, gy, E.gavel + 0.33, t, ''); }
    if (t >= E.crash && t < E.crash + 0.4) { const [ix, iy] = scr(C.it.root.position.clone().add(V(0, 0.2, 0))); drawImpact(ix, iy, E.crash, t, 'CRASH!'); }
  }
  // impact frames on the 2008 slam (2 frames: inverted high-contrast, then hard B/W)
  { const fi = Math.round((t - E.reveal) * 30); if (fi === 0 || fi === 1) { const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H; tmp.getContext('2d').drawImage(out, 0, 0);
      ctx.save(); ctx.filter = fi === 0 ? 'grayscale(1) invert(1) contrast(3.2) brightness(1.1)' : 'grayscale(1) contrast(2.6)'; ctx.drawImage(tmp, 0, 0); ctx.restore(); } }
  drawGrain(t);
  drawTitle(t);
  drawCTA(t);
  drawPlace(t);
  drawStamp(t);
  let bub = null;
  { const live = CHUNKS.filter(c => t >= c.t0 - 0.06 && t < c.t1); const ch = live[live.length - 1]; if (ch) bub = drawBubble(ch, t, cam); }
  drawLabel();
  window.lastBubble = bub;
  if (fmt === 'none') return null;
  return out.toDataURL(fmt === 'png' ? 'image/png' : 'image/jpeg', 0.93);
};
function drawStamp(t) {
  const t0 = E.reveal, t1 = T_TIP + 0.42; if (t < t0 || t >= t1) return;
  const k = clamp((t - t0) * 30 / 4), s2 = lerp(2.6, 1, easeOut(k)) * (1 + 0.05 * Math.sin(Math.PI * clamp((t - t0 - 0.13) * 30 / 4)));
  const x = 540, y = 600;
  // burst lines behind the number for the first 0.4 s
  const bk = clamp((t - t0) / 0.4);
  if (bk < 1) { ctx.save(); ctx.translate(x, y); ctx.globalAlpha = 1 - bk; ctx.strokeStyle = '#FFF4C2'; ctx.lineCap = 'round';
    for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2 + 0.13; const r0 = 260 + 120 * bk, r1 = r0 + 160 + (i % 3) * 60; ctx.lineWidth = 14 - (i % 3) * 3; ctx.beginPath(); ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0 * 0.8); ctx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1 * 0.8); ctx.stroke(); }
    ctx.restore(); }
  ctx.save(); ctx.translate(x, y); ctx.rotate(-7 * DEG); ctx.scale(s2, s2);
  ctx.font = '330px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  ctx.lineWidth = 34; ctx.strokeStyle = '#1A1420'; ctx.strokeText('2008', 0, 0);
  ctx.fillStyle = '#FFD23F'; ctx.fillText('2008', 0, 0);
  ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.save(); ctx.beginPath(); ctx.rect(-400, -170, 800, 90); ctx.clip(); ctx.fillText('2008', 0, 0); ctx.restore();
  ctx.font = '58px Anton'; ctx.lineWidth = 14; ctx.strokeText('LAST F1 TEAM TITLE', 0, -196); ctx.fillStyle = '#fff'; ctx.fillText('LAST F1 TEAM TITLE', 0, -196);
  ctx.restore();
}
function onScreen(hi) { return hi.x > -hi.r && hi.x < W + hi.r && hi.y > -hi.r && hi.y < H + hi.r; }
function drawGloom(x, y, s, t, a) {
  ctx.save(); ctx.globalAlpha = clamp(a); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = '#3b3f66'; ctx.lineWidth = 7; ctx.lineCap = 'round';
  for (let i = -1; i <= 1; i++) { ctx.beginPath(); for (let k = 0; k <= 8; k++) { const yy = -k * 9; const xx = i * 46 + Math.sin(k * 1.4 + t * 8 + i) * 7; k ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
  ctx.restore();
}
// QA: per-frame layout of every visible ball on screen (no GL render)
window.qaAt = (t) => {
  let cam = layoutAt(t); const r = { shot: SHOTS.indexOf(cam.sh), set: cam.set };
  const live = CHUNKS.filter(c => t >= c.t0 - 0.06 && t < c.t1); const ch = live[live.length - 1];
  if (ch) { const tA = Math.max(ch.t0 - 0.06, cam.sh.t0), tB = Math.min(ch.t1, cam.sh.t1); const pl = placeChunk(ch, r.shot, tA, tB); cam = layoutAt(t);
    r.bub = { who: ch.who, txt: ch.words.join(' '), x0: Math.round(pl.x0), y0: Math.round(pl.y0), w: Math.round(pl.lay.bw), h: Math.round(pl.lay.bh), onS: pl.onS, pen: Math.round(pl.pen), size: pl.lay.size, nl: pl.lay.lines.length }; }
  for (const c in C) if (C[c].root.visible) { const h = headInfo(C[c]); r[c] = [Math.round(h.x), Math.round(h.y), Math.round(h.r)]; }
  if (fr.root.visible) { const h = headInfo(fr); r.fr = [Math.round(h.x), Math.round(h.y), Math.round(h.r)]; }
  return r;
};
window.debugInfo = window.qaAt;
window.ready = true;

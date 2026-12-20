// usage: node qa.mjs <work> [fps]  -> per-shot framing flags (edge crops, slivers, faces in bottom 20% / right 15%)
import puppeteer from 'puppeteer-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = path.dirname(new URL(import.meta.url).pathname);
const [work, fpsA, fromA, toA] = process.argv.slice(2); const fps = +(fpsA || 10); const T0 = +(fromA || 0), T1 = toA ? +toA : 1e9;
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); const p = u.startsWith('/work/') ? path.join(path.resolve(work), u.slice(6)) : path.join(root, u);
  fs.readFile(p, (e, d) => { if (e) { s.writeHead(404); s.end(); return; } s.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); s.end(d); }); }).listen(0);
const b = await puppeteer.launch({ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const pg = await b.newPage(); await pg.setViewport({ width: 1080, height: 1920 });
pg.on('pageerror', e => { console.log('[pageerror]', e.message); process.exitCode = 1; });
await pg.goto(`http://127.0.0.1:${srv.address().port}/web/scene.html?plan=/work/plan.json&scene=/scenes/${JSON.parse(fs.readFileSync(path.join(work, 'plan.json'))).scene}.js`);
await pg.waitForFunction('window.ready === true', { timeout: 120000 });
const plan = JSON.parse(fs.readFileSync(path.join(work, 'plan.json')));
const W = 1080, H = 1920; const shots = {};
for (let i = Math.ceil(T0 * fps); i < Math.min(plan.total, T1) * fps; i++) {
  const t = i / fps; const r = await pg.evaluate(t => qaAt(t), t);
  const sh = shots[r.shot] ||= { t0: t, t1: t, flags: new Set(), sizes: {} };
  sh.t1 = t;
  for (const c of ['de', 'jp', 'it', 'un', 'fr']) {
    if (!r[c]) continue; const [x, y, rad] = r[c];
    const inX = x + rad > 0 && x - rad < W, inY = y + rad > 0 && y - rad < H; if (!(inX && inY)) continue;
    const cut = [];
    if (x - rad < 0) cut.push('L' + Math.round(x - rad)); if (x + rad > W) cut.push('R' + Math.round(x + rad - W)); if (y - rad < 0) cut.push('T' + Math.round(y - rad));
    if (y + rad > H) cut.push('B');
    const visFrac = (Math.min(W, x + rad) - Math.max(0, x - rad)) / (2 * rad);
    if (cut.filter(k => k !== 'B').length) sh.flags.add(`${c}:cut${cut.join('')}${visFrac < 0.6 ? ' SLIVER' : ''}@${t.toFixed(1)}`);
    if (y > 1536 && y < H) sh.flags.add(`${c}:faceLow y${y}@${t.toFixed(1)}`);
    if (x > 918 && x < W) sh.flags.add(`${c}:faceRight x${x}@${t.toFixed(1)}`);
    sh.sizes[c] = Math.max(sh.sizes[c] || 0, rad * 2);
    if (r.bub) { const b = r.bub; const nx = Math.max(b.x0, Math.min(x, b.x0 + b.w)), ny = Math.max(b.y0, Math.min(y, b.y0 + b.h)); const d = Math.hypot(x - nx, y - ny);
      if (d < rad * 0.97) sh.flags.add(`${c}:BUBBLE-OVER-${c === b.who ? 'speaker' : 'OTHER'} by${Math.round(rad - d)}@${t.toFixed(1)}`); }
  }
  const vis = ['de', 'jp', 'it', 'un', 'fr'].filter(c => r[c]);
  for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++) { const [a, b] = [r[vis[i]], r[vis[j]]]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]);
    if (d < (a[2] + b[2]) * 0.9 && a[0] > -a[2] && a[0] < W + a[2] && b[0] > -b[2] && b[0] < W + b[2]) sh.flags.add(`${vis[i]}-${vis[j]}:OVERLAP ${Math.round((a[2] + b[2]) - d)}@${t.toFixed(1)}`); }
  if (r.bub) { sh.bubs = sh.bubs || new Set(); sh.bubs.add(`${r.bub.who}:"${r.bub.txt}" ${r.bub.size}px ${r.bub.nl}L onS=${r.bub.onS} pen=${r.bub.pen} at ${r.bub.x0},${r.bub.y0} ${r.bub.w}x${r.bub.h}`); }
}
for (const [k, s] of Object.entries(shots)) {
  const fl = [...s.flags]; const by = {}; for (const f of fl) { const key = f.split('@')[0].replace(/-?\d+/g, '#'); (by[key] ||= []).push(f); }
  console.log(`shot ${k} ${s.t0.toFixed(1)}-${s.t1.toFixed(1)} dia ${JSON.stringify(s.sizes)}`);
  for (const v of Object.values(by)) console.log('   ', v[0], v.length > 1 ? `(+${v.length - 1}, last ${v[v.length - 1]})` : '');
  for (const b of s.bubs || []) console.log('    bub', b);
}
await b.close(); srv.close();

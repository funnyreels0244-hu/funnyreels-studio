// usage: node render.mjs <work> <out.mp4|stills_dir> [--stills=t1,t2,..] [--fps=30] [--from=0] [--to=T]
import puppeteer from 'puppeteer-core';
import http from 'http'; import fs from 'fs'; import path from 'path'; import { spawn } from 'child_process';
const root = path.dirname(new URL(import.meta.url).pathname);
const [work, outp, ...rest] = process.argv.slice(2);
const opt = Object.fromEntries(rest.map(a => a.replace(/^--/, '').split('=')));
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.ttf': 'font/ttf', '.woff2': 'font/woff2', '.geojson': 'application/json' };
const srv = http.createServer((q, s) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  const p = u.startsWith('/work/') ? path.join(path.resolve(work), u.slice(6)) : path.join(root, u);
  fs.readFile(p, (e, d) => { if (e) { s.writeHead(404); s.end(); return; } s.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); s.end(d); });
}).listen(0);
const port = srv.address().port;
const b = await puppeteer.launch({ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome', headless: 'new', protocolTimeout: 600000,
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await b.newPage(); await pg.setViewport({ width: 1080, height: 1920 });
pg.on('console', m => { const t = m.text(); if (!/GPU stall|GL Driver/.test(t)) console.log('[page]', t); });
pg.on('pageerror', e => { console.log('[pageerror]', e.message); process.exitCode = 1; });
await pg.goto(`http://127.0.0.1:${port}/web/scene.html?plan=/work/plan.json&scene=/scenes/${JSON.parse(fs.readFileSync(path.join(work, 'plan.json'))).scene}.js`);
await pg.waitForFunction('window.ready === true', { timeout: 120000 });
const plan = JSON.parse(fs.readFileSync(path.join(work, 'plan.json')));
const t0 = Date.now();
if (opt.stills) {
  fs.mkdirSync(outp, { recursive: true });
  for (const ts of opt.stills.split(',')) {
    const t = parseFloat(ts);
    const u = await pg.evaluate(t => renderAt(t, 'jpeg'), t);
    fs.writeFileSync(path.join(outp, `s_${t.toFixed(2)}.jpg`), Buffer.from(u.split(',')[1], 'base64'));
  }
  if (opt.debug) for (const ts of opt.stills.split(',')) console.log(ts, JSON.stringify(await pg.evaluate(t => debugInfo(t), parseFloat(ts))));
} else {
  const fps = +(opt.fps || 30), from = +(opt.from || 0), to = +(opt.to || plan.total);
  const n = Math.round((to - from) * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', String(fps), outp], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    const t = from + i / fps;
    const u = await pg.evaluate(t => renderAt(t, 'jpeg'), t);
    const buf = Buffer.from(u.split(',')[1], 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) console.log(`frame ${i}/${n} ${((Date.now() - t0) / 1000 / (i + 1)).toFixed(2)} s/frame`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
console.log(`done in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
await b.close(); srv.close();

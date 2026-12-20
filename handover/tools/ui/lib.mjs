// Shared by the other scripts: a static server and a headless browser.
import http from 'http'; import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const MIME = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.glb': 'model/gltf-binary' };

export function serve(root) {
  const missing = [], used = new Set();
  const server = http.createServer((q, r) => {
    const url = decodeURIComponent(q.url.split('?')[0]), file = path.join(root, url);
    fs.readFile(file, (e, d) => { if (e) { missing.push(url); r.writeHead(404); return r.end(); } used.add(url); r.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' }); r.end(d); });
  });
  return new Promise((ok) => server.listen(0, () => ok({ base: `http://localhost:${server.address().port}/`, missing, used, close: () => server.close() })));
}

/** npm i playwright-core, in the folder you run from or any folder above it. Set CHROME to the browser if it is not found. */
export async function browser({ gl = false } = {}) {
  const need = createRequire(path.join(process.cwd(), 'x.js')); let pw;
  try { pw = need('playwright-core'); } catch { try { pw = need('playwright'); } catch { console.error('Run: npm i playwright-core'); process.exit(2); } }
  const found = [process.env.CHROME, '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find((p) => p && fs.existsSync(p));
  return pw.chromium.launch({ ...(found ? { executablePath: found } : {}), args: gl ? ['--use-angle=swiftshader', '--use-gl=angle', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : [] });
}

export async function openUi(dir, ids = '') {
  const s = await serve(dir), b = await browser(), p = await b.newPage({ viewport: { width: 1500, height: 900 } }), errors = [];
  p.on('pageerror', (e) => errors.push(String(e).slice(0, 300))); p.on('console', (m) => { if (m.type() === 'error' || m.text().startsWith('bad image')) errors.push(m.text().slice(0, 200)); });
  await p.goto(s.base + 'index.html' + (ids ? '?s=' + ids : ''));
  try { await p.waitForFunction('window.READY', null, { timeout: 60000 }); } catch { console.error('The page never got ready.', errors, s.missing); process.exit(1); }
  return { page: p, errors, missing: s.missing, used: s.used, close: async () => { await b.close(); s.close(); } };
}
export const slug = (n) => n.replace(/[^\w]+/g, '-').replace(/^-|-$/g, '').toLowerCase();

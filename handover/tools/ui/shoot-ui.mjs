// node shoot-ui.mjs <ui folder> <out folder> [01,02]   One PNG per screen, named like 01-title.png
import fs from 'fs'; import { openUi, slug } from './lib.mjs';
const [, , dir, out, ids] = process.argv; if (!out) { console.error('node shoot-ui.mjs <ui folder> <out folder> [ids]'); process.exit(2); }
fs.mkdirSync(out, { recursive: true }); const ui = await openUi(dir, ids); let n = 0;
for (const h of await ui.page.$$('.screen')) { await h.screenshot({ path: `${out}/${slug(await h.getAttribute('data-name'))}.png` }); n++; }
console.log(n, 'screens'); if (ui.errors.length || ui.missing.length) console.log('PROBLEMS', ui.errors, ui.missing); await ui.close();

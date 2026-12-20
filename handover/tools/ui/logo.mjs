// node logo.mjs <ui folder> "First line" ["Second line"]   Writes <ui folder>/logo.js from Jersey 10, one unit per pixel.
import fs from 'fs'; import { openUi } from './lib.mjs';
const [, , dir, ...lines] = process.argv; if (!lines.length) { console.error('node logo.mjs <ui folder> "First line" ["Second line"]'); process.exit(2); }
// Jersey's own capital R reads as an A once the red edge sits under it, so it is redrawn.
const REDRAW = { R: ['######.', '#######', '##...##', '##...##', '######.', '#####..', '##.##..', '##..##.', '##...##', '##...##'] };
const ui = await openUi(dir);
const grids = await ui.page.evaluate(async ([lines, redraw]) => {
  await document.fonts.load("18.6667px 'Jersey 10'"); const s = 8, W = 160, H = 20, BASE = 14;
  const ctx = () => { const c = document.createElement('canvas'); c.width = W * s; c.height = H * s; const x = c.getContext('2d', { willReadFrequently: true }); x.font = `${18.66667 * s}px 'Jersey 10'`; return x; };
  const raster = (t) => { const x = ctx(); x.fillText(t, s, BASE * s); const d = x.getImageData(0, 0, W * s, H * s).data; return Array.from({ length: H }, (_, j) => Array.from({ length: W }, (_, i) => d[((j * s + 4) * W * s + i * s + 4) * 4 + 3] > 128)); };
  const left = (t) => Math.round(ctx().measureText(t).width / s) + 1;
  return lines.map((t) => { const g = raster(t); [...t].forEach((ch, k) => { const n = redraw[ch]; if (!n) return; const own = raster(ch), cols = own[0].map((_, i) => own.some((r) => r[i])), a = cols.indexOf(true), b = cols.lastIndexOf(true), rows = own.map((r) => r.some(Boolean)), y0 = rows.lastIndexOf(true) - n.length + 1, x0 = left(t.slice(0, k)) + a - 1;
    for (let j = 0; j < H; j++) for (let i = x0; i <= x0 + b - a; i++) g[j][i] = false; n.forEach((r, j) => [...r].forEach((q, i) => { if (q === '#') g[y0 + j][x0 + i] = true; })); }); return g; });
}, [lines, REDRAW]); await ui.close();
let d = '', w = 0, h = 0, show = []; const x0 = Math.min(...grids.map((g) => Math.min(...g.map((r) => (r.indexOf(true) < 0 ? 999 : r.indexOf(true))))));
const top0 = grids[0].findIndex((r) => r.some(Boolean));
grids.forEach((g, n) => g.forEach((r, j) => { const y = n * 14 + j - top0; if (r.some(Boolean)) show[y] = r.map((q) => (q ? '#' : ' ')).join('').slice(x0).trimEnd(); for (let i = 0; i < r.length;) { if (!r[i]) { i++; continue; } let e = i; while (r[e]) e++; d += `M${i - x0} ${y}h${e - i}v1h-${e - i}z`; w = Math.max(w, e - x0); h = Math.max(h, y + 1); i = e; } }));
fs.writeFileSync(`${dir}/logo.js`, `// Made by scripts/logo.mjs. One unit per pixel.\nexport const LOGO = { w: ${w}, h: ${h}, d: '${d}' };\n`);
console.log(show.map((r) => r || '').join('\n')); console.log(`${w} x ${h} units`);

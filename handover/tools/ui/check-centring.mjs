// node check-centring.mjs <ui folder> [tolerance px]
// Measures, for every one-line panel and button, the gap between the face you can see and the capital letters, above and below.
// Prints the ones that are off. "feels off centre" was his fastest complaint and the hardest to see in a screenshot.
import { openUi } from './lib.mjs';
const [, , dir, tol = 1.5] = process.argv; const ui = await openUi(dir);
const rows = await ui.page.evaluate(() => {
  const FACE = { ink: [4, 4], slot: [2, 2], pick: [8, 8], line: [4, 4], paper: [2, 6], mustard: [2, 6], red: [2, 6], teal: [2, 6], mint: [2, 6] };
  const x = document.createElement('canvas').getContext('2d'), out = [];
  const font = (el) => { const c = getComputedStyle(el); x.font = `${c.fontSize} ${c.fontFamily}`; const m = x.measureText('H'); return { asc: m.fontBoundingBoxAscent, desc: m.fontBoundingBoxDescent, cap: m.actualBoundingBoxAscent }; };
  for (const e of document.querySelectorAll('[class*="p-"]')) {
    const kind = [...e.classList].map((c) => c.slice(2)).find((c) => FACE[c] && e.classList.contains('p-' + c)); if (!kind) continue;
    const r = e.getBoundingClientRect(); let top = 1e9, base = -1e9, text = ''; const tops = new Set(), w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const n = w.currentNode; if (!n.data.trim() || n.parentElement.closest('.cap')) continue; const g = document.createRange(); g.selectNodeContents(n); const m = font(n.parentElement);
      for (const q of g.getClientRects()) { const b = q.top + (q.height - m.asc - m.desc) / 2 + m.asc; top = Math.min(top, b - m.cap); base = Math.max(base, b); tops.add(Math.round(b / 8)); } text += n.data + ' '; }
    if (!text || tops.size > 1 || e.querySelector('img,[data-name="You"]') || r.height > 60) continue;
    const above = top - r.top - FACE[kind][0], below = r.bottom - FACE[kind][1] - base;
    out.push({ screen: e.closest('.screen').dataset.name, kind, text: text.trim().slice(0, 40), height: r.height, above: +above.toFixed(1), below: +below.toFixed(1) });
  }
  return out;
});
await ui.close(); const bad = rows.filter((r) => Math.abs(r.above - r.below) > +tol);
for (const r of bad) console.log(`${r.screen} | ${r.kind} | "${r.text}" | ${r.above} above, ${r.below} below`);
console.log(`${rows.length} one-line panels, ${bad.length} off centre`); process.exit(bad.length ? 1 : 0);

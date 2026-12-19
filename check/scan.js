// Runs inside a VS Code window (check/vscode.mjs injects it): every visible text node against the background it
// really sits on (semi-transparent layers composited, element opacity applied). Returns the ones under 3:1.
(() => {
  const parse = c => {
    const m = c.match(/[\d.]+/g); if (!m) return null;
    const [r, g, b, a = 1] = m.map(Number);
    return c.startsWith('color(srgb') ? [r * 255, g * 255, b * 255, a] : [r, g, b, a];
  };
  const over = (top, bot) => [0, 1, 2].map(i => top[i] * top[3] + bot[i] * (1 - top[3])).concat(1);
  const lum = c => {
    const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
  };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const bgOf = el => {
    const layers = [];
    for (let e = el; e; e = e.parentElement) {
      const b = parse(getComputedStyle(e).backgroundColor);
      if (b && b[3] > 0) { layers.push(b); if (b[3] >= 1) break; }
    }
    return layers.reverse().reduce((acc, l) => over(l, acc), [255, 255, 255, 1]);
  };
  const out = [], seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const text = walker.currentNode.textContent.trim(); if (text.length < 2) continue;
    const el = walker.currentNode.parentElement; if (!el || !el.offsetParent) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || r.bottom < 0 || r.top > innerHeight) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden') continue;
    let op = 1; for (let e = el; e; e = e.parentElement) op *= +getComputedStyle(e).opacity;
    if (op < 0.05) continue;
    const bg = bgOf(el), fg0 = parse(cs.color); if (!fg0) continue;
    const k = ratio(over([fg0[0], fg0[1], fg0[2], fg0[3] * op], bg), bg); if (k >= 3) continue;
    const part = el.closest('.part')?.classList[1] || '-';
    const key = part + text.slice(0, 40); if (seen.has(key)) continue; seen.add(key);
    out.push({ ratio: +k.toFixed(2), part, text: text.slice(0, 40), cls: String(el.className || '').slice(0, 40),
               where: el.closest('.monaco-aria-container, .notifications-toasts') ? 'ignore' : '' });
  }
  return out;
})()

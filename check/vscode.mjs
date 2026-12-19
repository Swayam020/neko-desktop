// Contrast check for the installed VS Code theme. Starts VS Code in a throwaway profile, visits the main views and the
// unfocused title bar, runs scan.js in each and prints text under 3:1. Exit 1 if anything under 2.8:1 is not a known,
// accepted spot.
// Usage: node check/vscode.mjs ["Wallpaper Nekodo"]      (needs node >= 22 for the built-in WebSocket)
// Try colours before editing gen.py: CHECK_COLORS='{"textLink.foreground":"#3F6B1C"}' node check/vscode.mjs
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const HERE = path.dirname(new URL(import.meta.url).pathname), REPO = path.dirname(HERE);
const THEME = process.argv[2] || 'Wallpaper Nekodo', PORT = 9339;
const SCAN = fs.readFileSync(path.join(HERE, 'scan.js'), 'utf8');
// Spots that stay under 3:1 on purpose; each keeps a reason (see STATE.md / gen.py comments).
const KNOWN = [
  [/line-numbers/, 'line numbers are muted on purpose'],
  [/TextEditorDecorationType/, 'colour swatch: text drawn on its own colour'],
];
const VIEWS = [   // [name, key, code, keyCode, modifiers (2 ctrl, 1 alt, 8 shift)]
  ['explorer'], ['search', 'f', 'KeyF', 70, 10], ['source control', 'g', 'KeyG', 71, 10],
  ['run', 'd', 'KeyD', 68, 10], ['extensions', 'x', 'KeyX', 88, 10], ['problems', 'm', 'KeyM', 77, 10],
  ['chat', 'i', 'KeyI', 73, 3], ['settings', ',', 'Comma', 188, 2], ['command palette', 'p', 'KeyP', 80, 10],
  ['unfocused window'],   // title bar in its .inactive state (dimmed to 60%), forced since the test window keeps focus
];
const sleep = ms => new Promise(r => setTimeout(r, ms));

// A test window left on this port would answer instead of ours and show a stale theme (19 Dec), so refuse to start
if (await fetch(`http://127.0.0.1:${PORT}/json/version`).then(() => true, () => false)) {
  console.error(`port ${PORT} is busy: close the old test window (pgrep -af theme-check) and retry`); process.exit(2);
}
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'theme-check-'));
fs.mkdirSync(path.join(profile, 'User'));
fs.writeFileSync(path.join(profile, 'User', 'settings.json'), JSON.stringify({
  'workbench.colorTheme': THEME, 'workbench.startupEditor': 'none', 'extensions.ignoreRecommendations': true,
  'security.workspace.trust.enabled': false,
  'workbench.colorCustomizations': JSON.parse(process.env.CHECK_COLORS || '{}') }, null, 2));
const code = spawn('/usr/share/code/code', ['--user-data-dir', profile, `--remote-debugging-port=${PORT}`,
  '--new-window', REPO, path.join(REPO, 'gen.py')], { stdio: 'ignore', detached: true });
const stop = () => { try { process.kill(-code.pid, 'SIGTERM'); } catch { /* already gone */ } };
process.on('exit', stop);

let ws;
for (let i = 0; i < 40 && !ws; i++) {
  await sleep(500);
  try {
    const pages = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
    ws = pages.find(p => p.type === 'page')?.webSocketDebuggerUrl;
  } catch { /* not up yet */ }
}
if (!ws) { console.error('VS Code did not start'); stop(); process.exit(2); }
await sleep(7000);   // let the workbench, theme and git decorations settle

const sock = new WebSocket(ws); let id = 0; const pend = {};
await new Promise(r => { sock.onopen = r; });
sock.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) pend[m.id](m.result ?? m); };
const call = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; sock.send(JSON.stringify({ id: i, method, params })); });
const key = async (k, c, vk, mod) => {
  await call('Input.dispatchKeyEvent', { type: 'rawKeyDown', key: k, code: c, modifiers: mod, windowsVirtualKeyCode: vk });
  await call('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: c, modifiers: mod, windowsVirtualKeyCode: vk });
};

const active = await call('Runtime.evaluate', { expression:
  "getComputedStyle(document.querySelector('.monaco-workbench')).getPropertyValue('--vscode-editor-background')",
  returnByValue: true });
console.log(`theme: ${THEME} (editor background ${active.result?.value})`);
// a fresh profile opens the welcome / Copilot sign-in tour over everything (1.151); close it
await call('Runtime.evaluate', { expression: "document.querySelector('.onboarding-a-close-btn')?.click()" });
await sleep(1000);
for (const type of ['mousePressed', 'mouseReleased'])   // keyboard focus for the shortcuts below
  await call('Input.dispatchMouseEvent', { type, x: 700, y: 300, button: 'left', clickCount: 1 });
const shown = "[...document.querySelectorAll('.part.sidebar .title-label h2, .part.panel .action-item.checked .action-label," +
  " .part.auxiliarybar .action-item.checked .action-label, .quick-input-widget[style*=\"display: flex\"] .quick-input-title')]" +
  ".filter(e => e.offsetParent).map(e => e.textContent.trim()).filter(Boolean).join(' | ')";
let failures = 0, borderline = 0; const reported = new Set();
for (const [name, ...k] of VIEWS) {
  if (k.length) { await key(...k); await sleep(2500); }
  const pre = name === 'unfocused window' ? "document.querySelector('.part.titlebar').classList.add('inactive');" : '';
  const res = (await call('Runtime.evaluate', { expression: pre + SCAN, returnByValue: true })).result?.value || [];
  const real = res.filter(f => !reported.has(f.part + f.text) && f.where !== 'ignore' &&
    !KNOWN.some(([re, , part]) => re.test(f.cls) && (!part || part === f.part)));
  const bad = real.filter(f => f.ratio < 2.8), warn = real.filter(f => f.ratio >= 2.8);
  failures += bad.length; borderline += warn.length; real.forEach(f => reported.add(f.part + f.text));
  const open = (await call('Runtime.evaluate', { expression: shown, returnByValue: true })).result?.value;
  console.log(`${bad.length ? 'FAIL' : warn.length ? 'warn' : ' ok '}  ${name.padEnd(16)} (showing: ${open})`);
  for (const f of [...bad, ...warn]) console.log(`      ${f.ratio.toFixed(2)}  [${f.part}] "${f.text}"  .${f.cls}`);
  if (name === 'command palette') await key('Escape', 'Escape', 27, 0);
}
console.log(`\n${failures} under 2.8:1, ${borderline} borderline (2.8-3.0). Accepted on purpose:`);
for (const [, why] of KNOWN) console.log(`  - ${why}`);
sock.close(); stop();
await sleep(1000); fs.rmSync(profile, { recursive: true, force: true });
process.exit(failures ? 1 : 0);

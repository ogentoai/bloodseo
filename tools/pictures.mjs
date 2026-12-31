// Takes the pictures in docs/ of the demo shop, light and dark: node tools/pictures.mjs ./bloodseo [only these, with commas]
// Needs Chrome, and Python with Pillow.
import { createRequire } from 'node:module'; import { spawn, execFileSync } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright-core'), root = new URL('..', import.meta.url).pathname, port = +(process.env.PORT ?? 7890), home = 'http://localhost:' + port, wait = ms => new Promise(r => setTimeout(r, ms));
const only = (process.argv[3] ?? '').split(',').filter(Boolean), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'pictures-')), server = spawn(process.argv[2], ['demo', '--data', dir + '/d', '--port', String(port)], { env: { ...process.env, BLOODSEO_KEY: 'k' }, stdio: 'ignore' });
while (!await fetch(home + '/health').then(r => r.ok, () => false)) await wait(100);
// The audit of the shop needs a few seconds.
while (JSON.parse(fs.readFileSync(dir + '/d/p1/audits.json'))[0].state !== 'done') await wait(200);
const pages = { overview: '', keywords: '/keywords?q=wooden+stake', rankings: '/rankings', links: '/links', audit: '/audit', ai: '/ai', map: '/local' };
const b = await chromium.launch({ channel: 'chrome' }), taken = [];
for (const colorScheme of ['light', 'dark']) {
  const p = await (await b.newContext({ viewport: { width: 1360, height: 850 }, deviceScaleFactor: 1.5, colorScheme })).newPage(); await p.goto(home + '/login?key=k');
  if (colorScheme === 'light') await p.request.post(home + '/1/keywords', { form: { q: 'wooden stake', country: '2826', lang: 'en', ok: '1' } });
  for (const [name, to] of Object.entries(pages)) {
    if (only.length && !only.includes(name)) continue;
    await p.goto(home + '/1' + to); await p.evaluate(() => document.fonts.ready); await wait(400);
    const file = `${root}docs/${name}${colorScheme === 'dark' ? '-dark' : ''}.png`; await p.screenshot({ path: file }); taken.push(file); console.log(path.basename(file));
  }
}
await b.close(); server.kill(); await wait(400); fs.rmSync(dir, { recursive: true });
// 256 colours are enough for these pages, and take a third of the space.
execFileSync('python3', ['-c', `import sys; from PIL import Image\nfor f in sys.argv[1:]: Image.open(f).convert('RGB').quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)`, ...taken]);

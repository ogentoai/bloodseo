// Takes pictures of the real product for the film: node shoot.mjs BASE KEY
// Everything that moves in the film is left out of the pictures. Where it was goes into places.json.
import { createRequire } from 'node:module'; import fs from 'node:fs';
const { chromium } = createRequire(import.meta.dirname + '/../tools/package.json')('playwright-core');
const [,, base, key] = process.argv, out = import.meta.dirname + '/shots'; fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ channel: 'chrome', headless: true }), places = {};
const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2.4, colorScheme: 'light' }), p = await ctx.newPage();
await p.goto(`${base}/login?key=${key}`);
const open = async path => { await p.goto(base + '/1' + path); await p.evaluate(() => document.fonts.ready); await p.evaluate(() => { for (const e of document.querySelectorAll('aside *, nav *')) if (!e.children.length && e.textContent.startsWith('This is the demo')) e.textContent = ''; }); await p.waitForTimeout(250); };
const boxes = sel => p.evaluate(sel => [...document.querySelectorAll(sel)].map(e => { const r = e.getBoundingClientRect(), y = getComputedStyle(e); return { x: r.x, y: r.y, w: r.width, h: r.height, text: e.innerText, size: parseFloat(y.fontSize), fill: y.backgroundColor, ink: y.color, glow: y.boxShadow }; }), sel);
const without = async (name, css) => { const tag = await p.addStyleTag({ content: css }); await p.screenshot({ path: `${out}/${name}.png` }); await tag.evaluate(e => e.remove()); };

// The price on the button: what somebody sees who looks for keywords
await p.request.post(base + '/1/keywords', { form: { q: 'wooden stake', country: '2826', lang: 'en', ok: '1' } });
await open('/keywords?q=wooden+stake');
places.keywords = { rows: await boxes('tbody tr'), table: (await boxes('table'))[0], pay: (await boxes('.pay'))[0], price: (await boxes('.pay span'))[0], ask: (await boxes('form.ask'))[0], input: (await boxes('form.ask input.grow'))[0] };
await p.screenshot({ path: `${out}/keywords.png` }); await without('keywords-empty', 'tbody{visibility:hidden}');

// The drips, without what stands below them
await open(''); places.drips = { edge: (await boxes('.drips .edge'))[0], box: (await boxes('.drips'))[0], now: await boxes('.drips a'), was: await boxes('.drips i'), figures: await boxes('.figure b') };
await without('overview-empty', '.drips ol,.drips .edge,.figure b{visibility:hidden} .drips~*,section:has(.drips)~*{display:none}');

// The veins, as points along each of them
await open('/links'); places.veins = { box: (await boxes('.veins svg'))[0], names: await boxes('.veins ol:first-child li'), pages: await boxes('.veins ol:last-child li'), paths: await p.evaluate(() => { const svg = document.querySelector('.veins svg'), r = svg.getBoundingClientRect(), v = svg.viewBox.baseVal; return [...svg.querySelectorAll('path')].map(e => { const n = e.getTotalLength(); return { w: parseFloat(getComputedStyle(e).strokeWidth), quiet: e.classList.contains('quiet'), pts: Array.from({ length: 81 }, (_, i) => { const q = e.getPointAtLength(n * i / 80); return [r.x + q.x / v.width * r.width, r.y + q.y / v.height * r.height]; }) }; }); }) };
await without('links-empty', '.veins svg,.veins li{visibility:hidden}');

// The town
await open('/local'); places.map = { box: (await boxes('.map'))[0], points: await boxes('.map i') };

// The tubes
await open('/ai'); places.ai = { tubes: await boxes('.tube'), names: await boxes('.tubes h3'), shares: await boxes('.tubes p b'), said: await boxes('.tubes p'), title: (await boxes('h1'))[0], levels: await p.evaluate(() => [...document.querySelectorAll('.tube i')].map(e => parseFloat(e.style.height) / 100)) };
fs.writeFileSync(`${out}/places.json`, JSON.stringify(places)); await b.close();
console.log(places.drips.now.length, 'drips', places.veins.paths.length, 'veins', places.map.points.length, 'points', places.ai.tubes.length, 'tubes', places.keywords.rows.length, 'rows', places.keywords.pay.text.replace(/\s+/g, ' '));

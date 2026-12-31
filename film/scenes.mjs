// The film, shot by shot. Every function draws one moment `t` (in seconds) and remembers nothing.
import fs from 'node:fs'; import path from 'node:path';
import { loadImage } from 'skia-canvas';
import { W, H, C, clamp, lerp, at, ease, spring, ring, rnd, text, width, box, circle, around, drop, DROP_AREA, wave, under, splash, tube, caption, Path2D } from './draw.mjs';
const here = import.meta.dirname, file = f => path.join(here, f);
const N = JSON.parse(fs.readFileSync(file('numbers.json'))), P = JSON.parse(fs.readFileSync(file('shots/places.json')));
const img = {}; for (const n of ['keywords', 'keywords-empty', 'overview-empty', 'links-empty']) img[n] = await loadImage(file(`shots/${n}.png`));
// Wet blood runs off the screen while the film begins. blood.py has drawn it.
const wet = []; for (let i = 0; fs.existsSync(file(`shots/intro/${String(i).padStart(3, '0')}.png`)); i++) wet.push(file(`shots/intro/${String(i).padStart(3, '0')}.png`));
export const INTRO = .62; const pour = new Map(), wetAt = t => Math.min(Math.floor(t * 60 + 1e-6), wet.length);
export const prepare = async film => { const w = wetAt(film); if (wet[w] && !pour.has(w)) { pour.set(w, await loadImage(wet[w])); if (pour.size > 3) pour.delete(pour.keys().next().value); } };

/** When each shot starts. A beat is half a second. */
export const T = { crates: 0, drop: 2.5, dive: 3.65, price: 4.25, drain: 6.75, words: 9.25, veins: 10.75, map: 12.25, ai: 13.75, agent: 15.25, race: 18.25, memory: 20.75, end: 23.25, stop: 26.75 };
const PX = 2.4, STAIN = '#e3a9bb';
/** A page of the product, with the place (x, y) of the page in the corner of the picture. */
const page = (c, name, z, x, y, over) => { c.fillStyle = C.page; c.fillRect(0, 0, W, H); c.save(); c.scale(z, z); c.translate(-x, -y); c.drawImage(img[name], 0, 0, 1600, 900); over?.(); c.restore(); };

// --- 1. Four boxes -------------------------------------------------------------------------------------------
const CW = 590, CH = 420, X0 = 96, FLOOR = 948, TOP = FLOOR - 2 * CH;
export const LANDS = [.16, .56, .96, 1.36];
const LAND = T.drop + .02, DR = Math.sqrt(4 * CW * CH * N.ours_mb / N.openseo_mb / DROP_AREA), DX = 1398;
const crate = (c, i, x, y, dim) => {
  const w = CW - 10, h = CH - 10; box(c, x + 5, y + 5, w, h, 16, ['#36112f', '#321038', '#2b0b2e', '#36112f'][i]); box(c, x + 5, y + 5, w, 44, [16, 16, 0, 0], '#4a2152');
  c.save(); c.globalAlpha *= 1 - dim; text(c, N.containers[i], x + 40, y + CH - 52, 62, { font: 'Bold', fill: '#c9b3dd' }); c.restore();
};
export const crates = (c, t, beat = 0) => {
  const dive = at(t, T.dive, T.price), full = 1200 / DR, z = Math.exp(Math.log(full) * ease.in(dive));
  // The camera ends in the middle of the small drop.
  c.save(); c.translate(lerp(DX, W / 2, Math.min(1, dive * 1.15)), lerp(FLOOR - DR, H / 2, Math.min(1, dive * 1.15))); c.scale(z, z); c.translate(-DX, -(FLOOR - DR));
  let shake = 0; for (const q of LANDS) shake += ring(t - q, 9, 13) * 11;
  const slam = t - 1.86; shake += ring(slam, 9, 9) * 15 + ring(t - LAND, 8, 14) * 5;
  c.fillStyle = C.page; c.fillRect(-4000, -4000, 9000, 9000); c.save(); c.translate(0, shake); c.fillStyle = '#d9ceec'; c.fillRect(-4000, FLOOR, 9000, 6000);
  const dim = .82 * ease.out(at(t, 1.8, 2.05));
  if (dim > 0) { c.save(); c.globalAlpha = dim / .82; box(c, X0 + 5, TOP + 5, 2 * CW - 10, 2 * CH - 10, 16, '#1d0620'); c.restore(); }
  LANDS.forEach((q, i) => {
    const s = t - q, x = X0 + (i % 2) * CW, y = FLOOR - (Math.floor(i / 2) + 1) * CH; if (s < -.3) return;
    const fall = s < 0 ? (1 - ((s + .3) / .3) ** 2) * -(y + 520) : 0, squash = s > 0 ? ring(s, 6, 11) * .07 : 0;
    around(c, x + CW / 2, y + CH, { sx: 1 + squash, sy: 1 - squash, dy: fall }, () => crate(c, i, x, y, dim / .82));
    if (s > 0 && s < .34 && i < 2) for (let j = 0; j < 8; j++) { c.globalAlpha = .5 * (1 - s / .34); circle(c, x + (j < 4 ? -8 - s * 260 * rnd(i, j) : CW + 8 + s * 260 * rnd(i, j)), FLOOR - 8 - s * 110 * rnd(j, i), 17 * (1 - s / .36), '#cdbfe6'); c.globalAlpha = 1; }
  });
  const n = LANDS.filter(q => q <= t).length;
  if (t < 1.86) { c.save(); c.globalAlpha = (1 - at(t, 1.78, 1.86)) * at(t, -.2, -.04); text(c, 'OpenSEO', 1370, 300, 118); text(c, 'on your own server', 1376, 366, 50, { font: 'Mid', fill: C.soft }); if (n) { text(c, `${n}`, 1366, 640, 270, { track: -.04 }); text(c, n === 1 ? 'container' : 'containers', 1376, 716, 62, { font: 'Mid', fill: C.soft }); } c.restore(); }
  if (slam > 0) {
    const big = lerp(1.5, 1, spring(slam, 3.4, 12));
    c.save(); c.globalAlpha = at(slam, 0, .05); around(c, X0 + 40, FLOOR - 60, { s: big }, () => { text(c, N.openseo, X0 + 34, FLOOR - 54, 268, { fill: C.white, track: -.035 }); text(c, '4 containers', X0 + 42, FLOOR - 310, 74, { font: 'Bold', fill: C.white }); }); text(c, 'OpenSEO', X0 + 40, TOP + 112, 84, { fill: C.white }); text(c, 'on your own server', X0 + 44, TOP + 170, 46, { font: 'Mid', fill: '#c9b3dd' }); c.restore();
  }
  // The drop
  const s = t - LAND, y0 = FLOOR - DR;
  if (s > -.34) { const fall = s < 0 ? -((-s) / .34) * 1050 * (2 - (-s) / .34) : 0, q = s > 0 ? ring(s, 6, 9) * .5 : 0; around(c, DX, FLOOR, { sx: 1 + q + beat, sy: 1 - q + beat, dy: fall }, () => drop(c, DX, y0, DR * (s < 0 ? .9 : 1), C.blood, s < 0 ? 1.4 : 1)); }
  splash(c, DX, FLOOR - 4, s, { n: 22, power: 560, r: 10, seed: 3 });
  if (s > 0) { const k = spring(s - .06, 3, 11), k2 = spring(s - .14, 3, 11), x = DX + DR + 22; c.save(); c.globalAlpha = at(s, .04, .1); around(c, x, FLOOR, { sx: lerp(.6, 1, k), sy: lerp(.4, 1, k) }, () => text(c, N.ours, x, FLOOR - 14, 150, { fill: C.blood, track: -.035 })); c.restore();
    c.save(); c.globalAlpha = at(s, .12, .18); text(c, 'Blood SEO', DX - DR, FLOOR - 206 + (1 - k2) * 40, 88); text(c, '1 program', DX - DR + 4, FLOOR - 308 + (1 - k2) * 60, 50, { font: 'Mid', fill: C.soft }); c.restore(); }
  text(c, 'What you download. Areas drawn to scale.', X0 + 2, 1012, 30, { font: 'Mid', fill: C.soft, alpha: ease.out(at(t, 2.0, 2.3)), track: 0 });
  c.restore(); c.restore();
};

// --- 2. The price is on the button ---------------------------------------------------------------------------
const LEVEL = 790; // where the surface is in the shots with a page above it
const band = (c, t, k, hits = [], power = 13) => { const kick = hits.reduce((a, q) => a + ring(t - q, 3.2, 5) * power, 0); under(c, 0, W, H, x => lerp(-60, LEVEL, k) + wave(x, t, 12, 0) + kick * Math.sin(x * .0052 + 1.1), C.blood, 6); };
export const CLICK = T.price + 1.75, FALL = CLICK + .06, SPLASH = CLICK + .4;
export const priceShot = (c, t) => {
  const s = t - T.price, near = ease.io(at(s, .72, 1.3)), b = P.keywords.pay, bx = b.x + b.w / 2, by = b.y + b.h / 2, press = at(t, CLICK, CLICK + .05) * (1 - at(t, CLICK + .1, CLICK + .24));
  const z = lerp(1.4, 5.1, near), fx = lerp(906, bx - 16, near), fy = lerp(262, by, near), sx = lerp(W / 2, W / 2, near), sy = lerp(372, 330, near);
  page(c, 'keywords-empty', z, fx - sx / z, fy - sy / z, () => {
    // The button is drawn again, so that it can be pressed.
    c.fillStyle = C.page; c.fillRect(b.x - 6, b.y - 6, b.w + 12, b.h + 12);
    around(c, bx, by, { s: 1 - press * .07 }, () => { box(c, b.x, b.y, b.w, b.h, 8, press > .3 ? C.clot : C.blood); text(c, 'Find ideas', b.x + 14, by + 5.4, 15, { font: 'Bold', fill: C.white, track: 0 }); text(c, P.keywords.price.text, P.keywords.price.x, by + 5.4, 15, { font: 'Mid', fill: '#ffd3db', track: 0 }); });
  });
  // The hand
  const come = ease.io(at(s, .9, 1.62)); if (s > .8) { const x = lerp(1560, W / 2 + 96, come), y = lerp(960, 366, come) + press * 6; c.save(); c.translate(x, y); c.scale(3.1, 3.1); c.beginPath(); for (const [i, [a, d]] of [[0, 0], [0, 17], [3.9, 13.4], [6.6, 19.6], [9.4, 18.4], [6.8, 12.4], [12, 12.2]].entries()) i ? c.lineTo(a, d) : c.moveTo(a, d); c.closePath(); c.fillStyle = C.ink; c.strokeStyle = C.white; c.lineWidth = 1.6; c.lineJoin = 'round'; c.stroke(); c.fill(); c.restore(); }
  // What it costs is one drop.
  const f = t - FALL; if (f > 0 && t < SPLASH) { const q = f / (SPLASH - FALL); drop(c, W / 2 - 60, lerp(430, LEVEL, q * q), 30 * Math.min(1, q * 4 + .3), C.blood, 1 + q * .5); }
  // Before the next shot the blood comes up and takes the whole picture.
  const up = ease.in(at(t, T.drain - .34, T.drain)), slide = ease.io(at(s, -.05, .5));
  band(c, t, Math.min(slide, 1 - up), [SPLASH], 26); splash(c, W / 2 - 60, LEVEL, t - SPLASH, { n: 26, power: 760, r: 13, seed: 5, spread: .8 });
  caption(c, 'No subscription.', t, T.price + .16, T.price + 1.18, { y: 980, size: 160 }); caption(c, 'You pay by the drop.', t, T.price + 1.42, T.drain - .3, { y: 980, size: 160 });
};

// --- 3. The drips --------------------------------------------------------------------------------------------
const VZ = W / 1388, VX = 212, VY = 44, D = P.drips, edgeTop = (D.edge.y - VY) * VZ, edgeLow = (D.edge.y + D.edge.h - VY) * VZ;
/** Where a drip ends. They run back up, one after the other, and come to rest where the page has them. */
const hang = (i, t) => { const s = t - T.drain - rnd(i, 9) * .22, end = D.now[i].h * VZ, from = H + 160 - edgeLow; return s < 0 ? from : end + (from - end) * (1 - ease.io(at(s, .02, .9))) - ring(s - .82, 2.2, 5.5) * 16; };
export const dripShot = (c, t) => {
  const s = t - T.drain, back = ease.io(at(s, .1, .92)), flow = ease.io(at(s, 0, .8));
  page(c, 'overview-empty', VZ, VX, VY);
  const count = ease.out(at(s, .5, 1.6)); D.figures.forEach(f => text(c, Math.round(parseFloat(f.text.replace(/,/g, '')) * count).toLocaleString('en-US'), (f.x - VX) * VZ, (f.y + 30.5 - VY) * VZ, 38 * VZ, { font: 'Bold' }));
  // Where they were before
  const was = ease.out(at(s, 1.25, 1.6)); if (was > 0) D.was.forEach((d, i) => { const x = (d.x - VX) * VZ, w = d.w * VZ, h = lerp(D.now[i].h, d.h, was) * VZ; if (d.h > D.now[i].h) box(c, x, edgeLow, w, h, [0, 0, w / 2, w / 2], STAIN); });
  D.now.forEach((d, i) => { const x = (d.x - VX) * VZ, w = d.w * VZ, h = Math.max(4, hang(i, t)), r = Math.min(w / 2, h), n = 9 * VZ; c.beginPath(); c.moveTo(x - n, edgeLow - 2); c.quadraticCurveTo(x, edgeLow, x, edgeLow + n); c.lineTo(x, edgeLow + h - r); c.arc(x + w / 2, edgeLow + h - r, r, Math.PI, 0, true); c.lineTo(x + w, edgeLow + n); c.quadraticCurveTo(x + w, edgeLow, x + w + n, edgeLow - 2); c.closePath(); c.fillStyle = C.blood; c.fill(); });
  // The mass goes back into the line that everything hangs from.
  const top = x => lerp(-80, edgeTop, back) + wave(x, t, 18 * (1 - back)), low = x => lerp(H + 120, edgeLow, flow) + wave(x, t, 26 * (1 - flow), 40 * Math.exp(-3 * s) * (1 - flow));
  c.beginPath(); c.moveTo(-10, top(-10)); for (let x = 0; x <= W + 10; x += 8) c.lineTo(x, top(x)); for (let x = W + 10; x >= -10; x -= 8) c.lineTo(x, low(x)); c.closePath(); c.fillStyle = C.blood; c.fill();
  caption(c, 'Where you are in Google.', t, T.drain + .8, T.words - .1, { y: 930, size: 150, fill: C.ink });
};

// --- 4. What people search for -------------------------------------------------------------------------------
export const ROWS = Array.from({ length: 10 }, (_, i) => T.words + .125 + i * .125);
export const wordsShot = (c, t) => {
  const s = t - T.words, K = P.keywords, rh = K.rows[0].h, first = K.rows[0].y, z = lerp(1.68, 1.58, ease.out(at(s, 0, 1.4))), x0 = lerp(256, 248, ease.out(at(s, 0, 1.4))), y0 = first - 34;
  const done = ROWS.reduce((a, q) => a + ease.out(at(t, q, q + .13)), 0), offset = -(ROWS.length - done) * rh;
  page(c, 'keywords-empty', z, x0, y0, () => {
    c.save(); c.beginPath(); c.rect(0, first, 1600, 1200); c.clip(); c.drawImage(img.keywords, K.table.x * PX, first * PX, K.table.w * PX, (900 - first) * PX, K.table.x, first + offset, K.table.w, 900 - first);
    ROWS.forEach((q, i) => { const a = 1 - at(t, q + .05, q + .75); if (t > q && a > 0) { c.globalAlpha = a * .3; c.fillStyle = C.blood; c.fillRect(K.table.x, first + offset + (ROWS.length - 1 - i) * rh, K.table.w, rh); c.globalAlpha = 1; } }); c.restore();
  });
  band(c, t, ease.io(at(t, T.words - .25, T.words + .28)), ROWS.filter((_, i) => i % 3 === 0)); caption(c, 'What people look for.', t, T.words + .02, T.veins - .1, { y: 985, size: 160 });
};

// --- 5. Who links to you -------------------------------------------------------------------------------------
export const veinsShot = (c, t) => {
  const s = t - T.veins, z = lerp(1.36, 1.42, ease.out(at(s, 0, 1.5))), x0 = 906 - W / 2 / z, y0 = 218;
  page(c, 'links-empty', z, x0, y0, () => {
    P.veins.names.forEach((n, i) => text(c, n.text, n.x + n.w, n.y + 19, 15, { font: 'Text', align: 'right', track: 0, alpha: ease.out(at(s, i * .025, .15 + i * .025)) }));
    P.veins.paths.forEach((v, i) => {
      const p = ease.io(at(s, .04 + i * .035, .62 + i * .035)), last = p * (v.pts.length - 1), n = Math.floor(last); if (p <= 0) return;
      c.save(); c.globalAlpha = .9; c.lineCap = 'round'; c.lineJoin = 'round'; c.lineWidth = v.w; c.strokeStyle = v.quiet ? STAIN : C.blood; c.beginPath(); c.moveTo(...v.pts[0]); for (let k = 1; k <= n; k++) c.lineTo(...v.pts[k]); if (n < v.pts.length - 1) c.lineTo(lerp(v.pts[n][0], v.pts[n + 1][0], last - n), lerp(v.pts[n][1], v.pts[n + 1][1], last - n)); c.stroke(); c.restore();
      // Cells that go with the stream
      if (!v.quiet) for (let k = 0; k < 7; k++) { const u = (s * .8 + k / 7 + rnd(i, k) * .1) % 1; if (u > p - .03) continue; const f = u * (v.pts.length - 1), m = Math.floor(f), a = v.pts[m], b = v.pts[m + 1] ?? a, r = v.w * .27; c.save(); c.translate(lerp(a[0], b[0], f - m), lerp(a[1], b[1], f - m)); c.rotate(Math.atan2(b[1] - a[1], b[0] - a[0])); c.beginPath(); c.ellipse(0, 0, r * 1.7, r, 0, 0, 7); c.fillStyle = '#ff7d93'; c.globalAlpha = .85; c.fill(); c.restore(); }
    });
    P.veins.pages.forEach((n, i) => text(c, n.text, n.x + 14, n.y + 19, 15, { font: 'Text', track: 0, alpha: ease.out(at(s, .5 + i * .03, .65 + i * .03)) }));
  });
  band(c, t, 1, [T.veins, T.veins + .62]); caption(c, 'Who links to you.', t, T.veins + .02, T.map - .1, { y: 985, size: 160 });
};

// --- 6. From every corner of the town ------------------------------------------------------------------------
const M = P.map, mx = M.box.x + M.box.w / 2, my = M.box.y + M.box.h / 2, far = q => Math.hypot(q.x + q.w / 2 - mx, q.y + q.h / 2 - my);
const order = [...M.points.keys()].sort((a, b) => far(M.points[a]) - far(M.points[b])), rings = far(M.points[order.at(-1)]);
export const POPS = M.points.map((q, i) => T.map + .06 + .74 * far(q) / rings + (order.indexOf(i) ? rnd(i, 4) * .07 : 0));
const MS = 1.383, MX = W / 2, MY = 394, TOP3 = M.points.filter(q => +q.text <= 3).length, MEAN = M.points.reduce((a, q) => a + +q.text, 0) / M.points.length;
export const mapShot = (c, t) => {
  const s = t - T.map, seen = POPS.filter(q => q <= t).length / POPS.length, z = lerp(1.05, 1, ease.out(at(s, 0, 1.5)));
  c.fillStyle = C.page; c.fillRect(0, 0, W, H);
  around(c, MX, MY, { s: z }, () => {
    // The rings go on outside of the map, and one runs out from the shop with the drops.
    c.lineWidth = 2; c.strokeStyle = C.line; for (let i = 1; i < 9; i++) { c.beginPath(); c.arc(MX, MY, i * 111, 0, 7); c.stroke(); }
    box(c, MX - 387, MY - 387, 774, 774, 28, C.raised); c.save(); c.beginPath(); c.roundRect(MX - 387, MY - 387, 774, 774, 28); c.clip(); for (let i = 1; i < 6; i++) { c.beginPath(); c.arc(MX, MY, i * 111, 0, 7); c.stroke(); } c.restore();
    const out = at(s, .06, 1); if (out < 1) { c.beginPath(); c.arc(MX, MY, 40 + out * 1100, 0, 7); c.lineWidth = 10 * (1 - out); c.strokeStyle = STAIN; c.stroke(); }
    M.points.forEach((q, i) => {
      const k = spring(t - POPS[i], 3, 10), x = MX + (q.x + q.w / 2 - mx) * MS, y = MY + (q.y + q.h / 2 - my) * MS, r = q.w / 2 * MS; if (k <= 0) return;
      const wide = at(t - POPS[i], 0, .4); if (wide < 1) { c.globalAlpha = .35 * (1 - wide); circle(c, x, y, r * (1 + wide * .9), C.blood); c.globalAlpha = 1; }
      if (i === order[0]) { circle(c, x, y, (r + 7) * k, C.ink); circle(c, x, y, (r + 3.6) * k, C.raised); }
      circle(c, x, y, r * k, +q.text > 3 ? '#d23e57' : C.blood); around(c, x, y, { s: Math.max(.01, k) }, () => text(c, q.text, x, y + 9, 25, { font: 'Bold', fill: C.white, align: 'center', track: 0 }));
    });
  });
  const come = ease.out(at(s, .1, .35)); c.save(); c.globalAlpha = come;
  text(c, `${Math.round(TOP3 / M.points.length * 100 * seen)}%`, 286, 400, 170, { align: 'center', track: -.03 }); text(c, 'of the town has you', 286, 460, 38, { font: 'Mid', fill: C.soft, align: 'center', track: 0 }); text(c, 'in the first three', 286, 506, 38, { font: 'Mid', fill: C.soft, align: 'center', track: 0 });
  text(c, (MEAN * seen).toFixed(1), 1634, 400, 170, { align: 'center', track: -.03 }); text(c, 'your place on', 1634, 460, 38, { font: 'Mid', fill: C.soft, align: 'center', track: 0 }); text(c, 'average', 1634, 506, 38, { font: 'Mid', fill: C.soft, align: 'center', track: 0 }); c.restore();
  band(c, t, 1, [T.map]); caption(c, 'From every corner.', t, T.map + .02, T.ai - .1, { y: 985, size: 160 });
};

// --- 7. What AI says -----------------------------------------------------------------------------------------
export const FILLS = P.ai.levels.map((_, i) => T.ai + .1 + i * .1);
export const aiShot = (c, t) => {
  const s = t - T.ai, n = P.ai.levels.length, w = 168, gap = (W - 200 - n * w) / (n - 1); c.fillStyle = C.page; c.fillRect(0, 0, W, H);
  P.ai.levels.forEach((l, i) => {
    const x = 100 + i * (w + gap), k = spring(s + .04 - i * .03, 2.4, 10), q = t - FILLS[i], up = ease.io(at(q, 0, .62)), dy = (1 - k) * 260, words = P.ai.names[i].text.replace('Google AI', 'Google AI|').split('|').map(v => v.trim()).filter(Boolean);
    words.forEach((v, j) => text(c, v, x + w / 2, 72 + (j + 2 - words.length) * 38 + dy, 34, { font: 'Bold', align: 'center' }));
    tube(c, x, 186 + dy, w, 400, { level: l * up * .96, t: t + i, edge: '#8b76a6', capH: 44, amp: 8 + 30 * (1 - at(q, .3, 1.1)) });
    text(c, `${Math.round(parseFloat(P.ai.shares[i].text) * up)}%`, x + w / 2, 682 + dy, 82, { align: 'center', track: -.03, alpha: at(q, 0, .08) });
  });
  band(c, t, 1, [T.ai, FILLS.at(-1) + .3]); caption(c, 'And what AI says.', t, T.ai + .02, T.agent - .1, { y: 985, size: 160 });
};

// --- 8. The agent --------------------------------------------------------------------------------------------
const ASK = ['Why does ChatGPT recommend our', 'competitor, and what can we do about it?'], CALLS = ['get_ai_visibility_results', 'get_ai_visibility_sources', 'get_backlinks_profile'];
export const TYPED = T.agent + .2, TYPES = .95, CALLED = CALLS.map((_, i) => T.agent + 1.375 + i * .25), ANSWER = T.agent + 2.125;
const mono = (c, s, x, y, fill, size = 44, alpha = 1) => { c.save(); c.font = `bold ${size}px Menlo`; c.fillStyle = fill; c.globalAlpha *= alpha; c.textBaseline = 'alphabetic'; c.fillText(s, x, y); const w = c.measureText(s).width; c.restore(); return x + w; };
export const agentShot = (c, t) => {
  c.fillStyle = C.blood; c.fillRect(0, 0, W, H); const s = t - T.agent, k = spring(s + .1, 2.2, 9), leave = ease.in(at(t, T.race - .22, T.race)), hit = CALLED.reduce((a, q) => a + ring(t - q, 8, 13), 0), w = 1540, h = 640, x = (W - w) / 2, y = 84;
  around(c, W / 2, y + h / 2, { s: lerp(.8, 1, k), dy: (1 - k) * 420 - leave * 900 + hit * 5, r: -leave * .04 }, () => {
    box(c, x, y, w, h, 34, C.velvet); for (let i = 0; i < 3; i++) circle(c, x + 46 + i * 34, y + 44, 10, C.velvet3);
    const L = x + 64, shown = Math.floor(at(t, TYPED, TYPED + TYPES) * (ASK[0].length + ASK[1].length)); let Y = y + 142;
    mono(c, '>', L, Y, '#ff5d78'); const a = mono(c, ASK[0].slice(0, shown), L + 54, Y, C.white); const b = shown > ASK[0].length ? mono(c, ASK[1].slice(0, shown - ASK[0].length), L + 54, Y + 62, C.white) : 0;
    if (t < TYPED + TYPES + .1) { c.fillStyle = '#ff5d78'; c.fillRect((b || a) + 6, (b ? Y + 62 : Y) - 36, 22, 44); }
    Y += 156; CALLS.forEach((name, i) => { const q = t - CALLED[i], m = spring(q, 3, 11); if (q <= 0) return; const yy = Y + i * 66; circle(c, L + 14, yy - 14, 13 * m, C.blood); mono(c, name, L + 54 + (1 - m) * 60, yy, '#d9c7ee', 40, at(q, 0, .06)); });
    const q = t - ANSWER; if (q > 0) { const m = spring(q, 2.8, 11); mono(c, "They are in 3 guides that it reads. You aren't.", L + 54, Y + 3 * 66 + 34 + (1 - m) * 30, C.white, 44, at(q, 0, .08)); }
  });
  caption(c, 'Or let your agent ask.', t, T.agent + .12, T.agent + 1.24, { y: 950, size: 140 }); caption(c, `${N.tools} tools.`, t, T.agent + 1.42, T.race - .1, { y: 960, size: 180 });
};

// --- 9. The start --------------------------------------------------------------------------------------------
export const GO = T.race + .5, JUMP = GO + .5, THERE = T.memory - .62;
/** Seconds on the clock. After a while it runs faster, so that nobody has to wait. */
export const clockAt = t => { const s = t - GO; if (s <= 0) return 0; if (t < JUMP) return s; return Math.min(N.openseo_ready_s, .5 + (N.openseo_ready_s - .5) * ease.io(at(t, JUMP, THERE))); };
export const raceShot = (c, t) => {
  const s = t - T.race, k = spring(s + .06, 2.4, 10), now = clockAt(t), won = t - THERE - .04; c.fillStyle = C.velvet; c.fillRect(0, 0, W, H);
  c.save(); c.translate(0, (1 - k) * 120); c.globalAlpha = 1 - at(won, -.08, .04); text(c, 'Ready in', W / 2, 176, 150, { fill: C.white, align: 'center', track: -.03 }); c.restore();
  if (won > 0) { const q = spring(won, 3, 10); c.save(); c.globalAlpha = at(won, 0, .06); around(c, W / 2, 130, { s: lerp(1.7, 1, q) }, () => text(c, N.sooner, W / 2, 180, 156, { fill: '#ff5d78', align: 'center', track: -.03 })); c.restore(); }
  const dy = (1 - k) * 200, side = (x, name, n, end, fill) => {
    const w = 760, gap = 30, tw = n === 1 ? 170 : (w - gap * (n - 1)) / n, x0 = n === 1 ? x + (w - tw) / 2 : x, v = Math.min(now, end), over = now >= end;
    for (let i = 0; i < n; i++) { const level = clamp(now / end * n - i) * .82; tube(c, x0 + i * (tw + gap), 470 + dy, tw, 440, { level: t < GO ? 0 : level, t: t + i, fill, glass: '#4b2254', amp: level >= .81 ? 9 : 24, capH: 40 }); }
    text(c, name, x + w / 2, 300 + dy, 64, { fill: C.white, align: 'center' }); text(c, `${v < 10 ? v.toFixed(2) : v.toFixed(1)} s`, x + w / 2, 400 + dy, 104, { fill: over && t > GO ? C.white : '#cdb6df', align: 'center', track: -.03 });
  };
  side(110, 'Blood SEO', 1, N.ours_ready_s, C.blood); side(1050, 'OpenSEO', 4, N.openseo_ready_s, '#cdb6df');
  text(c, N.ready_note, W / 2, 1030, 27, { font: 'Mid', fill: '#a98fbb', align: 'center', track: 0, alpha: k });
};

// --- 10. Doing nothing ---------------------------------------------------------------------------------------
export const FEW = T.memory + 1.3;
export const memoryShot = (c, t) => {
  const s = t - T.memory; c.fillStyle = C.page; c.fillRect(0, 0, W, H); c.fillStyle = '#d9ceec'; c.fillRect(0, FLOOR, W, H - FLOOR);
  const k = spring(s + .05, 2.2, 9), fill = ease.io(at(s, .22, 1.05)), few = spring(t - FEW, 3, 10), w = 400, h = 700, y = 206, x1 = 890, x2 = 1412;
  text(c, 'Memory', 96, 300 + (1 - k) * 120, 150); text(c, 'when nothing happens', 102, 372 + (1 - k) * 160, 56, { font: 'Mid', fill: C.soft });
  around(c, x1 + w / 2, 960, { dy: (1 - spring(s + .02, 2.2, 9)) * 700 }, () => tube(c, x1, y, w, h, { level: fill * .9, t, fill: C.velvet, edge: '#8b76a6', capH: 74, amp: 9 + 30 * (1 - at(s, .7, 1.7)) }));
  const f = s - .8, r = Math.sqrt((w * (h * .9 - w / 2) + Math.PI * w * w / 8) * N.ours_memory_mb / N.openseo_memory_mb / DROP_AREA), yb = y + h - r - 9;
  around(c, x2 + w / 2, 960, { dy: (1 - spring(s - .08, 2.2, 9)) * 700 }, () => tube(c, x2, y, w, h, { level: 0, t, edge: '#8b76a6', capH: 74, inside: () => { if (f <= 0) return; const q = Math.min(1, f / .28), z = f > .28 ? ring(f - .28, 6, 9) * .4 : 0; around(c, x2 + w / 2, yb + r, { sx: 1 + z, sy: 1 - z }, () => drop(c, x2 + w / 2, lerp(y - 40, yb, q * q), r, C.blood, f < .28 ? 1.4 : 1)); splash(c, x2 + w / 2, yb + r, f - .28, { n: 12, power: 340, r: 7, seed: 8 }); } }));
  text(c, `${Math.round(N.openseo_memory_mb * fill)} MB`, x1 + w / 2, 470, 104, { fill: fill > .72 ? C.white : C.ink, align: 'center', alpha: at(s, .22, .34), track: -.035 }); text(c, 'OpenSEO', x1 + w / 2, 800, 58, { font: 'Bold', fill: C.white, align: 'center', alpha: at(fill, .3, .42) });
  c.save(); c.globalAlpha = at(s, 1.08, 1.14); around(c, x2 + w / 2, 520, { s: lerp(.7, 1, spring(s - 1.06, 3, 11)) }, () => { text(c, N.ours_memory, x2 + w / 2, 560, 128, { fill: C.blood, align: 'center', track: -.035 }); text(c, 'Blood SEO', x2 + w / 2, 632, 58, { font: 'Bold', align: 'center' }); }); c.restore();
  if (t > FEW) { c.save(); c.globalAlpha = at(t, FEW, FEW + .08); around(c, 100, 640, { s: lerp(.6, 1, few) }, () => { text(c, N.less, 96, 660, 240, { fill: C.blood, track: -.04 }); text(c, 'less', 104, 780, 120, { fill: C.blood }); }); c.restore(); }
  N.memory_note.forEach((l, i) => text(c, l, 102, 1000 + i * 36, 27, { font: 'Mid', fill: C.soft, track: 0, alpha: ease.out(at(s, .3, .6)) }));
};

// --- 11. The name --------------------------------------------------------------------------------------------
const mark = new Path2D(fs.readFileSync(file('../web/wordmark.txt'), 'utf8').trim());
export const HIT = T.end + .42;
export const endShot = (c, t) => {
  c.fillStyle = C.page; c.fillRect(0, 0, W, H); const s = t - HIT, cx = W / 2, cy = 470, z = 3.72;
  if (s < 0) { const q = at(t, T.end, HIT); drop(c, cx, lerp(-160, cy, q * q), 26, C.blood, 1.35); return; }
  const k = spring(s, 2.8, 8); c.save(); c.translate(cx, cy + 40); c.scale(z * lerp(.2, 1, k) * (1 + ring(s, 5, 7) * .05), z * lerp(.2, 1, k) * (1 - ring(s, 5, 7) * .08)); c.translate(-3 - 433 / 2, 34); c.fillStyle = C.blood; c.fill(mark); c.restore();
  splash(c, cx, cy, s, { n: 44, power: 1500, r: 17, spread: 2.1, seed: 21, life: 1.3 });
  const a = spring(s - .55, 2.6, 10), b = ease.out(at(s, .95, 1.25));
  if (s > .55) text(c, 'Written in Blood.', cx, 740 + (1 - a) * 70, 92, { align: 'center', alpha: at(s, .55, .62) });
  text(c, 'github.com/ogentoai/bloodseo', cx, 850, 52, { font: 'Mid', fill: C.soft, align: 'center', alpha: b, track: 0 });
};

/** A post has to say it in its first picture. That film (FILM=x) begins with the comparison, which stands still while the
 *  drop beats twice. CUT is what it leaves out: everything before the blow of the big number. */
export const SHORT = process.env.FILM === 'x', CUT = INTRO + 1.85, BEATS = [.92, 1.14];
const stand = T.dive + INTRO - CUT, first = INTRO + LAND + .24, dive = T.dive + INTRO;
const clock = t => t < stand ? lerp(first, dive, 1 - (1 - t / stand) ** 2) : t + CUT;
const drawShort = (c, t) => around(c, W / 2, H / 2, { s: 1 + .05 * Math.exp(-t * 10) }, () => play(c, clock(t) - INTRO, BEATS.reduce((a, q, i) => a + ring(t - q, 1.6, 9) * [.3, .2][i], 0)));

/** The film at a time, with the blood of the beginning over it. */
export const draw = (c, film) => { if (SHORT) return drawShort(c, film); play(c, film - INTRO); const w = pour.get(wetAt(film)); if (w) c.drawImage(w, 0, 0); };
const play = (c, t, beat) => { const shots = [[T.price, crates], [T.drain, priceShot], [T.words, dripShot], [T.veins, wordsShot], [T.map, veinsShot], [T.ai, mapShot], [T.agent, aiShot], [T.race, agentShot], [T.memory, raceShot], [T.end, memoryShot], [1e9, endShot]]; shots.find(([end]) => t < end)[1](c, t, beat); };

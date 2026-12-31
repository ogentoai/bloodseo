// What every shot needs: colours, easing, text and the things that belong to the house (tubes, drops, waves).
import { FontLibrary, Path2D } from 'skia-canvas';
import path from 'node:path';
const here = import.meta.dirname, font = f => path.join(here, f);
FontLibrary.use('Black', font('gabarito-black.ttf')); FontLibrary.use('Bold', font('gabarito-bold.ttf'));
FontLibrary.use('Mid', font('gabarito-mid.ttf')); FontLibrary.use('Text', font('gabarito-text.ttf'));

export const W = 1920, H = 1080, FPS = 60;
export const C = { page: '#ece8f3', lilac: '#cfc0ec', floor: '#bfadE4', raised: '#f8f6fc', line: '#d3cbe0', ink: '#2b0b2e', soft: '#6b5a7d', blood: '#c8102e', clot: '#960a21', cap: '#9a7be0', capDark: '#7a59c9', velvet: '#2b0b2e', velvet2: '#401a47', velvet3: '#5a2c62', white: '#ffffff' };
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
/** How far `t` is between `a` and `b`, from 0 to 1. */
export const at = (t, a, b) => clamp((t - a) / (b - a));
export const ease = {
  out: x => 1 - (1 - x) ** 3, out5: x => 1 - (1 - x) ** 5, in: x => x ** 3, in2: x => x * x, io: x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2,
  back: x => 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2, expo: x => x >= 1 ? 1 : 1 - 2 ** (-10 * x),
};
/** A spring that starts at 0 and settles at 1. `s` is in seconds. */
export const spring = (s, f = 3.2, d = 7) => s <= 0 ? 0 : 1 - Math.exp(-d * s) * Math.cos(2 * Math.PI * f * s);
/** A shake that dies out. */
export const ring = (s, f = 9, d = 11) => s <= 0 ? 0 : Math.exp(-d * s) * Math.sin(2 * Math.PI * f * s);
/** Always the same number from 0 to 1 for the same input. */
export const rnd = (i, k = 0) => { let x = Math.sin(i * 127.1 + k * 311.7 + 74.7) * 43758.5453; return x - Math.floor(x); };

export const text = (c, s, x, y, size, { font = 'Black', fill = C.ink, align = 'left', track = -.02, alpha = 1 } = {}) => {
  c.save(); c.font = `${size}px ${font}`; c.fillStyle = fill; c.textAlign = align; c.textBaseline = 'alphabetic'; c.letterSpacing = `${size * track}px`; c.globalAlpha *= alpha; c.fillText(s, x, y); c.restore();
};
export const width = (c, s, size, { font = 'Black', track = -.02 } = {}) => { c.save(); c.font = `${size}px ${font}`; c.letterSpacing = `${size * track}px`; const w = c.measureText(s).width; c.restore(); return w; };
export const box = (c, x, y, w, h, r, fill) => { c.beginPath(); c.roundRect(x, y, w, h, r); if (fill) { c.fillStyle = fill; c.fill(); } };
export const circle = (c, x, y, r, fill) => { c.beginPath(); c.arc(x, y, Math.max(0, r), 0, 7); c.fillStyle = fill; c.fill(); };
/** Runs `f` with the sheet moved, scaled and turned around a point. */
export const around = (c, x, y, { s = 1, sx = s, sy = s, r = 0, dx = 0, dy = 0 }, f) => { c.save(); c.translate(x + dx, y + dy); c.rotate(r); c.scale(sx, sy); c.translate(-x, -y); f(); c.restore(); };

/** A drop with its point up. `r` is the radius of its round part, and (x, y) the middle of that. `tall` stretches it. */
export const drop = (c, x, y, r, fill = C.blood, tall = 1) => {
  const h = r * 2.05 * tall; c.beginPath(); c.moveTo(x, y - h);
  c.bezierCurveTo(x + r * .28, y - h * .62, x + r, y - r * .62, x + r, y); c.arc(x, y, r, 0, Math.PI); c.bezierCurveTo(x - r, y - r * .62, x - r * .28, y - h * .62, x, y - h); c.closePath(); c.fillStyle = fill; c.fill();
};
/** The area of that drop, for r = 1. */
export const DROP_AREA = (() => { let a = Math.PI / 2; const n = 2000, h = 2.05, B = (p0, p1, p2, p3, k) => (1 - k) ** 3 * p0 + 3 * (1 - k) ** 2 * k * p1 + 3 * (1 - k) * k * k * p2 + k ** 3 * p3; let px = 0, py = -h; for (let i = 1; i <= n; i++) { const k = i / n, x = B(0, .28, 1, 1, k), y = B(-h, -h * .62, -.62, 0, k); a += (x + px) * (y - py); px = x; py = y; } return a; })();

/** The surface of a liquid: small waves that never repeat, and `slosh` for a big one. */
export const wave = (x, t, amp = 8, slosh = 0) => Math.sin(x * .0062 + t * 3.1) * amp * .6 + Math.sin(x * .0137 - t * 4.3 + 1.7) * amp * .4 + Math.sin(x * .0021 + t * 7) * slosh;
/** Fills everything under a line. `y` gives the height at each x. */
export const under = (c, x0, x1, bottom, y, fill, step = 8) => { c.beginPath(); c.moveTo(x0, bottom); for (let x = x0; x <= x1 + step - 1; x += step) { const q = Math.min(x, x1); c.lineTo(q, y(q)); } c.lineTo(x1, bottom); c.closePath(); c.fillStyle = fill; c.fill(); };

/** Drops that fly up from a point and fall again. */
export const splash = (c, x, y, s, { n = 16, power = 520, r = 7, spread = 1, seed = 1, fill = C.blood, g = 1900, life = .9 } = {}) => {
  if (s <= 0 || s > life) return;
  for (let i = 0; i < n; i++) {
    const a = -Math.PI / 2 + (rnd(i, seed) - .5) * 2.5 * spread, v = power * (.35 + .65 * rnd(i, seed + 1)), size = r * (.35 + .65 * rnd(i, seed + 2));
    const px = x + Math.cos(a) * v * s, py = y + Math.sin(a) * v * s + g * s * s / 2, vx = Math.cos(a) * v, vy = Math.sin(a) * v + g * s;
    if (py > y + 6 && s > .1) continue;
    const speed = Math.hypot(vx, vy); c.save(); c.translate(px, py); c.rotate(Math.atan2(vy, vx)); c.beginPath(); c.ellipse(0, 0, size * (1 + speed / 1500), size, 0, 0, 7); c.fillStyle = fill; c.fill(); c.restore();
  }
};

/** A test tube with a lavender cap. `level` is how full it is, from 0 to 1. */
export const tube = (c, x, y, w, h, { level = 0, t = 0, fill = C.blood, glass = '#fff', edge = null, cap = C.cap, amp = 6, slosh = 0, inside = null, capH = w * .3 } = {}) => {
  const r = w / 2, body = () => { c.beginPath(); c.moveTo(x, y); c.lineTo(x + w, y); c.lineTo(x + w, y + h - r); c.arc(x + r, y + h - r, r, 0, Math.PI); c.closePath(); };
  body(); c.fillStyle = glass; c.fill();
  c.save(); body(); c.clip();
  if (level > 0) { const top = y + h - h * level; under(c, x - 2, x + w + 2, y + h + 4, q => top + wave((q - x) * (900 / w), t, amp, slosh), fill, 4); }
  if (inside) inside();
  c.restore();
  if (edge) { body(); c.strokeStyle = edge; c.lineWidth = Math.max(3, w * .035); c.stroke(); }
  if (cap) { const o = w * .13; box(c, x - o, y - capH, w + 2 * o, capH + w * .02, capH * .26, cap); }
};

/** The caption at the bottom, that comes up word by word. */
export const caption = (c, s, t, from, to, { y = 968, size = 132, fill = C.white } = {}) => {
  if (t < from || t > to + .2) return;
  const words = s.split(' '), space = size * .235; let total = -space; for (const w of words) total += width(c, w, size) + space;
  let x = (W - total) / 2; const leave = ease.in(at(t, to, to + .2));
  words.forEach((w, i) => { const s1 = t - from - i * .07, k = spring(s1, 2.6, 11), ww = width(c, w, size); if (s1 > 0) { c.save(); c.globalAlpha *= at(s1, 0, .06) * (1 - leave); text(c, w, x, y + (1 - k) * 90 + leave * 40, size, { fill }); c.restore(); } x += ww + space; });
};
export { Path2D };

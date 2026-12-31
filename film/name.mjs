// Draws the name in white on black, for blood.py: node name.mjs
import { Canvas, Path2D } from 'skia-canvas'; import fs from 'node:fs'; import { W, H } from './draw.mjs';
const c = new Canvas(W * 2, H * 2), x = c.getContext('2d'), w = 1560, k = w / 433; x.fillStyle = '#000'; x.fillRect(0, 0, W * 2, H * 2);
x.scale(2, 2); x.translate((W - w) / 2, 412); x.scale(k, k); x.translate(-3, 34); x.fillStyle = '#fff'; x.fill(new Path2D(fs.readFileSync(new URL('../web/wordmark.txt', import.meta.url), 'utf8').trim())); fs.writeFileSync('shots/name.png', c.toBufferSync('png'));

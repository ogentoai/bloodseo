// A contact sheet: node stills.mjs out.jpg 4 480 1.5,8.3,23.4 (columns, width of each, times)
import { Canvas } from 'skia-canvas'; import fs from 'node:fs'; import { draw, prepare } from './scenes.mjs'; import { W, H } from './draw.mjs';
const [,, out, cols = '4', w = '480', times] = process.argv, ts = times.split(',').map(Number), cw = +w, ch = cw * H / W, sheet = new Canvas(cw * +cols, ch * Math.ceil(ts.length / +cols)), s = sheet.getContext('2d');
for (const [i, t] of ts.entries()) { await prepare(t); const c = new Canvas(W, H), x = c.getContext('2d'); draw(x, t); s.drawImage(c, (i % +cols) * cw, Math.floor(i / +cols) * ch, cw - 4, ch - 4); }
fs.writeFileSync(out, sheet.toBufferSync('jpeg', { quality: .9 }));

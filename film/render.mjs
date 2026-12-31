// Films it: node render.mjs OUT.mp4 [workers] [shutter pictures], and with FILM=x the one for a post. Every worker draws a part, and ffmpeg puts them together.
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import { Canvas } from 'skia-canvas';
import { W, H, FPS } from './draw.mjs'; import { draw, prepare, T, INTRO, SHORT, CUT } from './scenes.mjs';
const [,, out, workers = '4', blur = '5', part] = process.argv, length = T.stop + INTRO - (SHORT ? CUT : 0), total = Math.round(length * FPS);
if (part === undefined) {
  const n = +workers, dir = fs.mkdtempSync('/tmp/bloodseo-film-'), t0 = Date.now();
  await Promise.all(Array.from({ length: n }, (_, i) => new Promise((ok, no) => spawn(process.execPath, [process.argv[1], `${dir}/${i}.mp4`, workers, blur, String(i)], { stdio: 'inherit' }).on('exit', c => c ? no(new Error('worker ' + i)) : ok()))));
  fs.writeFileSync(`${dir}/list.txt`, Array.from({ length: n }, (_, i) => `file '${dir}/${i}.mp4'`).join('\n'));
  const args = ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', `${dir}/list.txt`, '-i', SHORT ? 'sound-x.wav' : 'sound.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '256k', '-t', String(length), out];
  await new Promise((ok, no) => spawn('ffmpeg', args, { stdio: 'inherit' }).on('exit', c => c ? no(new Error('ffmpeg')) : ok()));
  fs.rmSync(dir, { recursive: true }); console.log(out, Math.round(fs.statSync(out).size / 1e4) / 100, 'MB in', Math.round((Date.now() - t0) / 1000), 's');
} else {
  const i = +part, n = +workers, a = Math.floor(total * i / n), b = Math.floor(total * (i + 1) / n), k = +blur;
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '8', '-pix_fmt', 'yuv444p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const sheet = new Canvas(W, H), s = sheet.getContext('2d');
  for (let f = a; f < b; f++) {
    // The shutter is open for half of the time, as in a film camera.
    for (let j = 0; j < k; j++) { const t = (f + j / k * .5) / FPS; await prepare(t); const c = new Canvas(W, H), x = c.getContext('2d'); draw(x, t); s.globalAlpha = 1 / (j + 1); s.drawImage(c, 0, 0); }
    if (!ff.stdin.write(sheet.toBufferSync('raw'))) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('exit', r));
}

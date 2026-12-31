// Packs everything a browser needs into src/assets.blood: our own page files and the font. Run it after changing
// something in web/.
//
//   cd tools && npm install && node assets.mjs
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url'; import { promisify } from 'node:util'; import { build } from 'esbuild'; import zopfli from '@gfx/zopfli';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), web = f => path.join(root, 'web', f);
const small = async (file, extra = {}) => (await build({ entryPoints: [web(file)], bundle: true, minify: true, write: false, format: 'iife', target: 'es2022', legalComments: 'none', ...extra })).outputFiles[0].contents;

const files = [
  ['app.css', 'text/css; charset=utf-8', await small('app.css', { format: undefined, external: ['*.woff2'] })],
  ['app.js', 'text/javascript; charset=utf-8', await small('app.js')],
  ['tools.json', 'application/json', Buffer.from(JSON.stringify(JSON.parse(fs.readFileSync(web('tools.json')))))],
  ['report.md', 'text/markdown; charset=utf-8', fs.readFileSync(web('report.md'))],
  ['icon.svg', 'image/svg+xml', fs.readFileSync(web('icon.svg'))],
  ['gabarito.woff2', 'font/woff2', fs.readFileSync(web('gabarito.woff2')), false],
];

const literal = b => { let s = ''; for (const c of b) s += c === 34 ? '\\"' : c === 92 ? '\\\\' : c >= 32 && c < 127 ? String.fromCharCode(c) : '\\x' + c.toString(16).padStart(2, '0'); return s; };
let out = `/// Made by tools/assets.mjs from web/. Don't edit this file.\nnamespace bloodseo\n\n/// The name, drawn in Gabarito.\npub const NAME_PATH: str = "${fs.readFileSync(web('wordmark.txt'), 'utf8').trim()}"\n\n`, table = '', total = 0;
const hash = crypto.createHash('sha256');
// Zopfli takes a second for each file, and makes the same gzip a few percent smaller.
const gzip = async b => { const out = Buffer.from(await promisify(zopfli.gzip)(b, { numiterations: 30 })); if (!zlib.gunzipSync(out).equals(b)) throw new Error('gzip'); return out; };
for (const [i, [name, type, raw, zip = true]] of files.entries()) {
  const body = Buffer.from(raw); hash.update(body);
  const packed = zip ? await gzip(body) : body; total += packed.length;
  console.log(`${String(body.length).padStart(7)} ${String(packed.length).padStart(7)}  ${name}`);
  out += `priv const FILE_${i}: [u8; ${packed.length}] = b"${literal(packed)}"\n`;
  table += `        "${name}" => .Some(Asset { kind: "${type}", zipped: ${zip}, bytes: FILE_${i}[..].to_vec() })\n`;
}
out += `\npub struct Asset { pub kind: str, pub zipped: bool, pub bytes: Vec<u8> }\n\n/// Changes with every change to a file, so browsers can keep files for good.\npub const ASSETS: str = "${hash.digest('hex').slice(0, 10)}"\n\npub fn asset(name: str) -> Option<Asset> {\n    match name {\n${table}        _ => .None\n    }\n}\n`;
fs.writeFileSync(path.join(root, 'src/assets.blood'), out);
console.log(`${total} bytes packed`);

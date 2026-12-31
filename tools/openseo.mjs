// Takes the names and the inputs of all tools from a copy of OpenSEO, so that skills for OpenSEO work here, and writes
// web/tools.json with our own texts. Run it when OpenSEO has new tools:
//
//   git clone https://github.com/every-app/open-seo && cd tools && npm install && node openseo.mjs ../../open-seo
//
// Only the schemas of OpenSEO run. Everything else in it is replaced by an empty stand-in.
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { pathToFileURL, fileURLToPath } from 'node:url'; import { build } from 'esbuild';
import { tools as texts, inputs } from './texts.mjs';

const here = path.dirname(fileURLToPath(import.meta.url)), root = path.resolve(process.argv[2] ?? '../../open-seo'), src = path.join(root, 'src');
const find = p => { for (const e of ['', '.ts', '.tsx', '/index.ts', '.md', '.json']) if (fs.existsSync(p + e) && fs.statSync(p + e).isFile()) return p + e; return null; };
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : /\.tsx?$/.test(e.name) && !/\.test\./.test(e.name) ? [path.join(d, e.name)] : []);

// Which names every module is asked for, so that a stand-in can have them.
const names = {};
for (const f of walk(src)) for (const m of fs.readFileSync(f, 'utf8').matchAll(/(?:import|export)\s+(?!type\b)(?:(\w+)\s*,?\s*)?(?:\{([^}]*)\})?\s*(?:\*\s+as\s+\w+\s*)?from\s+"([^"]+)"/g)) {
  const key = m[3].startsWith('@/') ? find(path.join(src, m[3].slice(2))) || m[3] : m[3].startsWith('.') ? find(path.resolve(path.dirname(f), m[3])) || m[3] : m[3];
  const set = names[key] ??= new Set(); if (m[1]) set.add('default');
  for (const n of (m[2] || '').split(',')) { const x = n.trim().replace(/^type\s+.*/, '').split(/\s+as\s+/)[0].trim(); if (x) set.add(x); }
}
const real = f => ['shared', 'types', 'server/mcp'].some(d => f.startsWith(path.join(src, d))) || /schemas?\.ts$|\/(pricing|filters)\.ts$|server\/features\/gsc\/searchAnalytics\.ts$|server\/lib\/context\/(web-research|scrape-page|people-research)\.ts$/.test(f);
const stand = { name: 'stand-ins', setup(b) {
  b.onResolve({ filter: /.*/ }, a => {
    if (a.kind === 'entry-point' || a.path === 'zod' || a.path.startsWith('zod/') || a.resolveDir.includes('node_modules')) return;
    const f = a.path.startsWith('@/') ? find(path.join(src, a.path.slice(2))) : a.path.startsWith('.') ? find(path.resolve(a.resolveDir, a.path.replace(/\?.*$/, ''))) : null;
    return f && real(f) ? { path: f } : { path: f || a.path, namespace: 'stand' };
  });
  b.onLoad({ filter: /.*/, namespace: 'stand' }, a => ({ contents: 'const any = new Proxy(function(){ return any }, { get: (t, k) => k === Symbol.toPrimitive ? () => 1 : k === Symbol.iterator ? function*(){} : k === "then" ? undefined : any, apply: () => any, construct: () => ({}) });\nexport default any;\n' + [...(names[a.path] || [])].filter(n => n !== 'default' && /^\w+$/.test(n)).map(n => `export const ${n} = any;`).join('\n'), loader: 'js' }));
  b.onLoad({ filter: /\.md$/ }, a => ({ contents: fs.readFileSync(a.path, 'utf8'), loader: 'text' }));
} };
const made = await build({ stdin: { contents: 'import { registerOpenSeoTools } from "./catalog"; import { z } from "zod";\nexport const all = []; registerOpenSeoTools(t => all.push({ name: t.name, title: t.config.title, annotations: t.config.annotations, inputSchema: z.toJSONSchema(t.config.inputSchema?._zod ? t.config.inputSchema : z.object(t.config.inputSchema ?? {}), { io: "input", unrepresentable: "any" }) }));', resolveDir: path.join(src, 'server/mcp'), loader: 'ts' }, bundle: true, write: false, format: 'esm', platform: 'node', plugins: [stand], nodePaths: [path.join(here, 'node_modules')], logLevel: 'error' });
const file = path.join(os.tmpdir(), `openseo-${process.pid}.mjs`);
fs.writeFileSync(file, made.outputFiles[0].text);
const { all } = await import(pathToFileURL(file)); fs.unlinkSync(file);

// Our numbers are plain numbers, and not the long names of OpenSEO.
const far = 9007199254740991;
const clean = (s, at) => {
  if (Array.isArray(s)) return s.map(x => clean(x, at));
  if (!s || typeof s !== 'object') return s;
  const o = {};
  for (const [k, v] of Object.entries(s)) {
    if (k === '$schema' || (k === 'maximum' && v === far) || (k === 'minimum' && v === -far) || (k === 'format' && v === 'uuid') || (k === 'pattern' && String(v).includes('0-9a-fA-F]{8}'))) continue;
    o[k] = k === 'properties' ? Object.fromEntries(Object.entries(v).map(([n, x]) => [n, { ...clean(x, `${at}.${n}`), ...text(`${at}.${n}`, x) }])) : clean(v, at);
  }
  return o;
};
const said = new Set(), missing = [];
const text = (at, x) => {
  const key = inputs[at] ? at : at.endsWith('.projectId') ? '*.projectId' : null;
  if (key) { said.add(key); return { description: inputs[key] }; }
  if (/credit|OpenSEO|[Hh]osted|Same (base )?price/.test(x.description ?? '')) missing.push(`${at}: ${x.description}`);
  return {};
};
const list = all.map(t => {
  if (!texts[t.name]) throw new Error(`Write a text for the tool ${t.name}`);
  const inputSchema = clean(t.inputSchema, t.name);
  return { name: t.name, title: t.title, description: texts[t.name], inputSchema, annotations: { readOnlyHint: !!t.annotations?.readOnlyHint, destructiveHint: !!t.annotations?.destructiveHint, openWorldHint: !!t.annotations?.openWorldHint } };
});
if (missing.length) throw new Error(`Write a text for\n${missing.join('\n')}`);
for (const k of Object.keys(inputs)) if (!said.has(k)) throw new Error(`Nothing has the input ${k} anymore`);
for (const k of Object.keys(texts)) if (!all.some(t => t.name === k)) throw new Error(`OpenSEO has no tool ${k} anymore`);
fs.writeFileSync(path.join(here, '../web/tools.json'), JSON.stringify(list, null, 1) + '\n');
console.log(`${list.length} tools`);

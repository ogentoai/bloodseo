// Writes the moments that need a sound: node timing.mjs > timing.json
import * as S from './scenes.mjs';
// Everything in the film comes after the blood of the beginning.
const later = v => Array.isArray(v) ? v.map(later) : v + S.INTRO, { T } = S;
console.log(JSON.stringify({ ...Object.fromEntries(Object.entries({ ...T, lands: S.LANDS, click: S.CLICK, splash: S.SPLASH, rows: S.ROWS, pops: [...S.POPS].sort((a, b) => a - b), fills: S.FILLS, typed: [S.TYPED, S.TYPED + S.TYPES], called: S.CALLED, answer: S.ANSWER, go: S.GO, there: S.THERE, few: S.FEW, hit: S.HIT }).map(([k, v]) => [k, later(v)])), intro: S.INTRO, cut: S.CUT, beats: S.BEATS }, null, 1));

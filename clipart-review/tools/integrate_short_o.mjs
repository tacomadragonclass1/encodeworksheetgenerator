// Put the reviewed short-o picks into the worksheet generator.
// Run from the repo root:  node clipart-review/tools/integrate_short_o.mjs
// Idempotent: re-running changes nothing.
import fs from 'fs';
import { phonicsData } from '../../src/data/phonicsData.js';

const CHOICES = 'clipart-review/short-o/choices-final.txt';
const picks = fs.readFileSync(CHOICES, 'utf8').split('\n')
  .find(l => l.startsWith('PICK:')).slice(5).trim().split(/\s+/);

// 1. images + overrides
const ovPath = 'src/data/clipartOverrides.json';
const ov = JSON.parse(fs.readFileSync(ovPath, 'utf8'));
for (const id of picks) {
  const word = id.replace(/_\d+$/, '');
  const file = `word_${word}.png`;
  fs.copyFileSync(`clipart-review/short-o/img/${id}.png`, `public/images/${file}`);
  ov[word] = file;
}
fs.writeFileSync(ovPath, JSON.stringify(ov, null, 2) + '\n');

// 2. new families + words added to existing lists
const P = phonicsData.patterns;
const w = list => list.map(word => ({ word, hasClipart: false }));   // pictures come from overrides
const fam = (rime, category, words) => ({
  id: `cvc-short-o-families-${rime.slice(1)}`,
  displayName: `Short O Families  ${rime}`,
  category, family: 'Short O Families',
  templateType: category === 'CVC' ? 'cvc' : 'blends',
  rime, words: w(words),
});
const insertAfter = (id, pats) => {
  const fresh = pats.filter(p => !P.some(q => q.id === p.id));
  if (fresh.length) P.splice(P.findIndex(p => p.id === id) + 1, 0, ...fresh);
};
insertAfter('cvc-short-o-families-ob', [
  fam('-od', 'CVC', ['nod', 'pod', 'rod', 'cod', 'prod']),
  fam('-ox', 'CVC', ['ox', 'box', 'fox']),
]);
insertAfter('cvc-short-o-families-ong', [
  fam('-ock', 'Ending Blends', ['dock', 'lock', 'rock', 'sock', 'block', 'shock', 'clock', 'flock']),
  fam('-oss', 'Ending Blends', ['boss', 'moss', 'toss', 'floss', 'cross']),
  fam('-oth', 'Ending Blends', ['moth', 'broth', 'cloth']),
  fam('-oft', 'Ending Blends', ['soft']),
  fam('-olf', 'Ending Blends', ['golf']),
  fam('-oll', 'Ending Blends', ['doll']),
  fam('-onk', 'Ending Blends', ['honk']),
]);
const addTo = (id, word) => {
  const p = P.find(p => p.id === id);
  if (!p) throw new Error('no pattern ' + id);
  if (!p.words.some(x => x.word === word)) p.words.push({ word, hasClipart: false });
};
const patId = (cat, rime) => P.find(p => p.category === cat && p.rime === rime).id;
addTo(patId('Beginning Blends', 'pr-'), 'prod');
addTo(patId('Beginning Blends', 'fl-'), 'floss');
addTo('ending-blends-nasal-endings-nk', 'honk');

const src = 'src/data/phonicsData.js';
fs.writeFileSync(src,
  '// Hand-maintained since 2026-12 (the source .docx files are gone; do NOT run extract_assets.py)\n' +
  'export const phonicsData = ' + JSON.stringify(phonicsData, null, 2) + ';\n');

// 3. check: every pick has an image and appears in the bank
const bank = new Set(P.flatMap(p => p.words.map(x => x.word)));
const missing = picks.map(id => id.replace(/_\d+$/, '')).filter(x => !bank.has(x));
console.log(`${picks.length} picks copied; not in bank: ${missing.join(' ') || 'none'}`);

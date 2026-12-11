// Put the reviewed short-a picks into the worksheet generator.
// Run from the repo root:  node clipart-review/tools/integrate_short_a.mjs
// Idempotent: re-running changes nothing.
import fs from 'fs';
import { phonicsData } from '../../src/data/phonicsData.js';

const picks = fs.readFileSync('clipart-review/short-a/choices-final.txt', 'utf8').split('\n')
  .find(l => l.startsWith('PICK:')).slice(5).trim().split(/\s+/);

// 1. images + overrides
const ovPath = 'src/data/clipartOverrides.json';
const ov = JSON.parse(fs.readFileSync(ovPath, 'utf8'));
const copies = picks.map(id => [id.replace(/_\d+$/, ''), id]);
for (const [word, id] of copies) {
  const file = `word_${word}.png`;
  fs.copyFileSync(`clipart-review/short-a/img/${id}.png`, `public/images/${file}`);
  ov[word] = file;
}
fs.writeFileSync(ovPath, JSON.stringify(ov, null, 2) + '\n');

// 2. new families (words without a picture are kept as words, per the review notes)
const P = phonicsData.patterns;
const w = list => list.map(word => ({ word, hasClipart: false }));   // pictures come from overrides
const fam = (rime, category, words) => ({
  id: `cvc-short-a-families-${rime.slice(1)}`,
  displayName: `Short A Families  ${rime}`,
  category, family: 'Short A Families',
  templateType: category === 'CVC' ? 'cvc' : 'blends',
  rime, words: w(words),
});
const insertAfter = (id, pats) => {
  const fresh = pats.filter(p => !P.some(q => q.id === p.id));
  if (fresh.length) P.splice(P.findIndex(p => p.id === id) + 1, 0, ...fresh);
};
insertAfter('cvc-short-a-families-ab', [
  fam('-ad', 'CVC', ['bad', 'dad', 'had', 'mad', 'pad', 'sad', 'glad']),
  fam('-ax', 'CVC', ['wax', 'tax']),
]);
insertAfter('cvc-short-a-families-ank', [
  fam('-ash', 'Ending Blends', ['cash', 'dash', 'mash', 'rash', 'clash', 'crash', 'flash', 'slash', 'smash', 'splash', 'trash']),
  fam('-ass', 'Ending Blends', ['pass', 'class', 'glass', 'grass']),
  fam('-ath', 'Ending Blends', ['bath', 'math', 'path']),
  fam('-ask', 'Ending Blends', ['mask', 'task']),
  fam('-aft', 'Ending Blends', ['raft', 'craft']),
]);

// 3. words dropped in review (user's call, 2026-12-11)
const DROPPED = ['sham', 'tang', 'dank', 'spank', 'vamp', 'tramp'];
for (const p of P) p.words = p.words.filter(x => !DROPPED.includes(x.word));

const src = 'src/data/phonicsData.js';
fs.writeFileSync(src,
  '// Hand-maintained since 2026-12 (the source .docx files are gone; do NOT run extract_assets.py)\n' +
  'export const phonicsData = ' + JSON.stringify(phonicsData, null, 2) + ';\n');

// 4. check: every picture word appears in the bank, dropped words are gone
const bank = new Set(P.flatMap(p => p.words.map(x => x.word)));
const missing = copies.map(([word]) => word).filter(x => !bank.has(x));
const left = DROPPED.filter(x => bank.has(x));
console.log(`${copies.length} pictures copied; not in bank: ${missing.join(' ') || 'none'}; dropped still present: ${left.join(' ') || 'none'}`);

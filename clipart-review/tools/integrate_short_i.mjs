// Put the reviewed short-i picks into the worksheet generator.
// Run from the repo root:  node clipart-review/tools/integrate_short_i.mjs
// Idempotent: re-running changes nothing.
import fs from 'fs';
import { phonicsData } from '../../src/data/phonicsData.js';

const picks = fs.readFileSync('clipart-review/short-i/choices-final.txt', 'utf8').split('\n')
  .find(l => l.startsWith('PICK:')).slice(5).trim().split(/\s+/);

// 1. images + overrides
const ovPath = 'src/data/clipartOverrides.json';
const ov = JSON.parse(fs.readFileSync(ovPath, 'utf8'));
const copies = picks.map(id => [id.replace(/_\d+$/, ''), id]);
for (const [word, id] of copies) {
  const file = `word_${word}.png`;
  fs.copyFileSync(`clipart-review/short-i/img/${id}.png`, `public/images/${file}`);
  ov[word] = file;
}
fs.writeFileSync(ovPath, JSON.stringify(ov, null, 2) + '\n');

// 2. new families (words without a picture are kept as words, per the review notes)
const P = phonicsData.patterns;
const w = list => list.map(word => ({ word, hasClipart: false }));   // pictures come from overrides
const fam = (rime, category, words) => ({
  id: `cvc-short-i-families-${rime.slice(1)}`,
  displayName: `Short I Families  ${rime}`,
  category, family: 'Short I Families',
  templateType: category === 'CVC' ? 'cvc' : 'blends',
  rime, words: w(words),
});
const insertAfter = (id, pats) => {
  const fresh = pats.filter(p => !P.some(q => q.id === p.id));
  if (fresh.length) P.splice(P.findIndex(p => p.id === id) + 1, 0, ...fresh);
};
insertAfter('cvc-short-i-families-id', [
  fam('-ib', 'CVC', ['bib', 'rib', 'crib']),
  fam('-im', 'CVC', ['dim', 'him', 'rim', 'grim', 'slim', 'swim', 'trim']),
  fam('-ix', 'CVC', ['fix', 'mix', 'six']),
]);
insertAfter('cvc-short-i-families-ink', [
  fam('-ick', 'Ending Blends', ['kick', 'lick', 'pick', 'sick', 'tick', 'brick', 'chick', 'click', 'stick', 'trick']),
  fam('-ish', 'Ending Blends', ['dish', 'fish', 'wish']),
  fam('-ift', 'Ending Blends', ['gift', 'lift', 'drift']),
  fam('-iss', 'Ending Blends', ['hiss', 'kiss', 'miss']),
]);

// 2b. app.js reads pictures per entry (or from overrides), so a new family entry for a word
// whose picture lives only on its old entry (e.g. fish, swim, fix, mix) borrows it.
const pic = {};
for (const p of P) for (const x of p.words) if (x.hasClipart && x.image) pic[x.word] = x.image;
for (const p of P) for (const x of p.words)
  if (!x.hasClipart && !ov[x.word] && pic[x.word]) Object.assign(x, { hasClipart: true, image: pic[x.word] });

// 3. words dropped in review (user's call, 2026-12-11, short i)
const DROPPED = ['din', 'kin', 'sin', 'kill', 'brink', 'stint'];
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

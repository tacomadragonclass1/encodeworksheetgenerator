// Put the reviewed short-u picks into the worksheet generator.
// Run from the repo root:  node clipart-review/tools/integrate_short_a.mjs
// Idempotent: re-running changes nothing.
import fs from 'fs';
import { phonicsData } from '../../src/data/phonicsData.js';

const picks = fs.readFileSync('clipart-review/short-u/choices-final.txt', 'utf8').split('\n')
  .find(l => l.startsWith('PICK:')).slice(5).trim().split(/\s+/);

// 1. images + overrides
const ovPath = 'src/data/clipartOverrides.json';
const ov = JSON.parse(fs.readFileSync(ovPath, 'utf8'));
const copies = picks.map(id => [id.replace(/_\d+$/, ''), id]);
for (const [word, id] of copies) {
  const file = `word_${word}.png`;
  fs.copyFileSync(`clipart-review/short-u/img/${id}.png`, `public/images/${file}`);
  ov[word] = file;
}
fs.writeFileSync(ovPath, JSON.stringify(ov, null, 2) + '\n');

// 2. new families (words without a picture are kept as words, per the review notes)
const P = phonicsData.patterns;
const w = list => list.map(word => ({ word, hasClipart: false }));   // pictures come from overrides
const fam = (rime, category, words) => ({
  id: `cvc-short-u-families-${rime.slice(1)}`,
  displayName: `Short U Families  ${rime}`,
  category, family: 'Short U Families',
  templateType: category === 'CVC' ? 'cvc' : 'blends',
  rime, words: w(words),
});
const insertAfter = (id, pats) => {
  const fresh = pats.filter(p => !P.some(q => q.id === p.id));
  if (fresh.length) P.splice(P.findIndex(p => p.id === id) + 1, 0, ...fresh);
};
insertAfter('cvc-short-u-families-ud', [
  fam('-ub', 'CVC', ['cub', 'rub', 'sub', 'tub', 'club', 'scrub']),
  fam('-um', 'CVC', ['gum', 'hum', 'sum', 'yum', 'drum', 'plum']),
  fam('-up', 'CVC', ['cup', 'pup']),
  fam('-us', 'CVC', ['bus', 'plus']),
]);
insertAfter('cvc-short-u-families-ump', [
  fam('-uff', 'Ending Blends', ['cuff', 'puff', 'fluff', 'gruff', 'scruff', 'stuff']),
  fam('-ush', 'Ending Blends', ['hush', 'mush', 'rush', 'blush', 'brush', 'crush']),
  fam('-ull', 'Ending Blends', ['dull', 'gull']),
  fam('-uzz', 'Ending Blends', ['buzz', 'fuzz']),
  fam('-unch', 'Ending Blends', ['lunch', 'bunch', 'punch', 'crunch', 'munch']),
]);

// 2b. app.js reads pictures per entry (or from overrides), so a new family entry for a word
// whose picture lives only on its old entry (drum in dr-, plus in pl-, brush in br-) borrows it.
const pic = {};
for (const p of P) for (const x of p.words) if (x.hasClipart && x.image) pic[x.word] = x.image;
for (const p of P) for (const x of p.words)
  if (!x.hasClipart && !ov[x.word] && pic[x.word]) Object.assign(x, { hasClipart: true, image: pic[x.word] });

// 3. words dropped in review (user's call, 2026-12-11)
const DROPPED = ['drug', 'thug', 'suck', 'drunk', 'gun', 'glut', 'rump', 'slum', 'punk', 'funk'];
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

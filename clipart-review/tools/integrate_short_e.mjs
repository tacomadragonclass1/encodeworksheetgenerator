// Put the reviewed short-e picks into the worksheet generator.
// Run from the repo root:  node clipart-review/tools/integrate_short_e.mjs
// Idempotent: re-running changes nothing.
import fs from 'fs';
import { phonicsData } from '../../src/data/phonicsData.js';

const picks = fs.readFileSync('clipart-review/short-e/choices-final.txt', 'utf8').split('\n')
  .find(l => l.startsWith('PICK:')).slice(5).trim().split(/\s+/);

// 1. images + overrides ("sent" reuses send's picture, per the review notes)
const ovPath = 'src/data/clipartOverrides.json';
const ov = JSON.parse(fs.readFileSync(ovPath, 'utf8'));
const copies = picks.map(id => [id.replace(/_\d+$/, ''), id]);
copies.push(['sent', picks.find(id => id.startsWith('send_'))]);
for (const [word, id] of copies) {
  const file = `word_${word}.png`;
  fs.copyFileSync(`clipart-review/short-e/img/${id}.png`, `public/images/${file}`);
  ov[word] = file;
}
fs.writeFileSync(ovPath, JSON.stringify(ov, null, 2) + '\n');

// 2. new families + word-list changes
const P = phonicsData.patterns;
const w = list => list.map(word => ({ word, hasClipart: false }));   // pictures come from overrides
const fam = (rime, category, words) => ({
  id: `cvc-short-e-families-${rime.slice(1)}`,
  displayName: `Short E Families  ${rime}`,
  category, family: 'Short E Families',
  templateType: category === 'CVC' ? 'cvc' : 'blends',
  rime, words: w(words),
});
const insertAfter = (id, pats) => {
  const fresh = pats.filter(p => !P.some(q => q.id === p.id));
  if (fresh.length) P.splice(P.findIndex(p => p.id === id) + 1, 0, ...fresh);
};
insertAfter('cvc-short-e-families-eg', [
  fam('-eb', 'CVC', ['web']),
  fam('-em', 'CVC', ['hem', 'gem', 'stem']),
  fam('-es', 'CVC', ['yes']),
]);
insertAfter('cvc-short-e-families-end', [
  fam('-ell', 'Ending Blends', ['bell', 'fell', 'sell', 'tell', 'well', 'yell', 'shell', 'spell']),
  fam('-ess', 'Ending Blends', ['mess', 'less', 'chess']),
  fam('-eck', 'Ending Blends', ['neck', 'deck', 'peck', 'check', 'speck']),
  fam('-elt', 'Ending Blends', ['belt', 'melt', 'felt']),
  fam('-elp', 'Ending Blends', ['help', 'yelp']),
  fam('-ept', 'Ending Blends', ['slept', 'wept', 'kept']),
  fam('-ench', 'Ending Blends', ['bench']),
  fam('-elf', 'Ending Blends', ['elf', 'shelf']),
  fam('-eft', 'Ending Blends', ['left']),
  fam('-ext', 'Ending Blends', ['next']),
]);
const addTo = (id, word) => {
  const p = P.find(p => p.id === id);
  if (!p) throw new Error('no pattern ' + id);
  if (!p.words.some(x => x.word === word)) p.words.push({ word, hasClipart: false });
};
const patId = (cat, rime) => P.find(p => p.category === cat && p.rime === rime).id;
addTo('cvc-short-e-families-eg', 'egg');
addTo('cvc-short-e-families-et', 'yet');
addTo(patId('Beginning Blends', 'sl-'), 'slept');
addTo(patId('Beginning Blends', 'sp-'), 'spell');
addTo(patId('Beginning Blends', 'sp-'), 'speck');
addTo(patId('Beginning Blends', 'st-'), 'stem');
for (const p of P) p.words = p.words.filter(x => x.word !== 'trend');   // dropped in review

const src = 'src/data/phonicsData.js';
fs.writeFileSync(src,
  '// Hand-maintained since 2026-12 (the source .docx files are gone; do NOT run extract_assets.py)\n' +
  'export const phonicsData = ' + JSON.stringify(phonicsData, null, 2) + ';\n');

// 3. check: every picture word appears in the bank
const bank = new Set(P.flatMap(p => p.words.map(x => x.word)));
const missing = copies.map(([word]) => word).filter(x => !bank.has(x));
console.log(`${copies.length} pictures copied; not in bank: ${missing.join(' ') || 'none'}; trend left: ${bank.has('trend')}`);

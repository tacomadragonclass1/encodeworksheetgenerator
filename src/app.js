import { phonicsData }   from './data/phonicsData.js';
import { getGraphemes }  from './phonicsUtils.js';
import { initDeveloper } from './developer.js';

// ── Overrides (populated from clipartOverrides.json at startup) ──────────────
// Maps word string → image filename for words added via the Developer tab.
const overrides = new Map();

// ── State ────────────────────────────────────────────────────────────────────
const state = {
  selectedPatternIds: new Set(),
  selectedWords: [],
  mode: 'encode',
  cvcOnset: '',    // '' = off; otherwise CVC words with this onset are offered
  cvcEnding: '',   // same for the final sound; both set → must match both
};

const CVC_PATTERNS = phonicsData.patterns.filter(p => p.category === 'CVC');

// ── DOM refs ─────────────────────────────────────────────────────────────────
const patternSelector    = document.getElementById('pattern-selector');
const patternCountEl     = document.getElementById('pattern-selection-count');
const wordListContainer  = document.getElementById('word-list-container');
const selectionBadge     = document.getElementById('selection-badge');
const generateBtn        = document.getElementById('generate-btn');
const previewPlaceholder = document.getElementById('preview-placeholder');
const worksheet          = document.getElementById('worksheet');
const modeSelect         = document.getElementById('mode-select');

// Tab elements
const tabBtns       = document.querySelectorAll('.tab-btn');
const panelGenerator = document.getElementById('panel-generator');
const panelDeveloper = document.getElementById('panel-developer');
const devWorkspace   = document.getElementById('dev-workspace');

// ── Tab switching ─────────────────────────────────────────────────────────────
let activeTab = 'generator';
let devInstance = null;
// Remember whether the generator had a worksheet showing when we left it
let generatorMainState = 'placeholder';

function switchTab(name) {
  if (name === activeTab) return;

  if (name === 'generator') {
    panelDeveloper.style.display = 'none';
    devWorkspace.style.display   = 'none';
    panelGenerator.style.display = '';
    // Restore generator main area to its previous state
    if (generatorMainState === 'worksheet') {
      previewPlaceholder.style.display = 'none';
      worksheet.style.display          = 'block';
    } else {
      previewPlaceholder.style.display = '';
      worksheet.style.display          = 'none';
    }
    devInstance?.teardown();
  } else {
    // Save generator main state before hiding it
    generatorMainState = worksheet.style.display === 'none' ? 'placeholder' : 'worksheet';
    panelGenerator.style.display     = 'none';
    previewPlaceholder.style.display = 'none';
    worksheet.style.display          = 'none';
    panelDeveloper.style.display     = '';
    devWorkspace.style.display       = '';

    if (!devInstance) {
      devInstance = initDeveloper(
        phonicsData, overrides, panelDeveloper, devWorkspace, onOverrideSaved
      );
    } else {
      devInstance.refresh();
    }
  }

  activeTab = name;
  tabBtns.forEach(b => b.classList.toggle('active', b.dataset.tab === name));
}

function onOverrideSaved(word, _filename) {
  // overrides Map already updated by developer.js before this is called.
  // If any patterns are currently selected, the new word should now be
  // visible and selectable in the generator word list.
  refreshOnsetOptions();
  if (hasSource()) {
    renderWordList();
    updateGenerateButton();
  }
}

// ── Init ─────────────────────────────────────────────────────────────────────
async function init() {
  await loadOverrides();
  buildPatternPanel();
  setupModeSelect();
  generateBtn.addEventListener('click', onGenerate);
  tabBtns.forEach(btn => btn.addEventListener('click', () => switchTab(btn.dataset.tab)));
  updateGenerateButton();
}

async function loadOverrides() {
  try {
    const res = await fetch('src/data/clipartOverrides.json');
    if (!res.ok) return;
    const obj = await res.json();
    for (const [word, filename] of Object.entries(obj)) {
      overrides.set(word, filename);
    }
  } catch {
    // File missing or invalid JSON — start with empty overrides
  }
}

// ── Pattern panel (toggle buttons) ───────────────────────────────────────────
function buildPatternPanel() {
  const groups = {};
  for (const pat of phonicsData.patterns) {
    if (!groups[pat.category]) groups[pat.category] = [];
    groups[pat.category].push(pat);
  }

  patternSelector.innerHTML = '';

  for (const [cat, pats] of Object.entries(groups)) {
    const group = document.createElement('div');
    group.className = 'pattern-category-group';

    const catLabel = document.createElement('div');
    catLabel.className   = 'pattern-category-label';
    catLabel.textContent = cat;
    group.appendChild(catLabel);

    const btnRow = document.createElement('div');
    btnRow.className = 'pattern-btns';

    for (const pat of pats) {
      const btn = document.createElement('button');
      btn.className    = 'pattern-btn';
      btn.dataset.id   = pat.id;
      btn.textContent  = pat.rime;
      btn.title        = pat.displayName;
      btn.addEventListener('click', () => togglePattern(pat.id, btn));
      btnRow.appendChild(btn);
    }

    group.appendChild(btnRow);
    if (cat === 'CVC') SOUND_FILTERS.forEach(f => group.appendChild(buildSoundFilterRow(f)));
    patternSelector.appendChild(group);
  }
  refreshOnsetOptions();
}

// ── Same-onset / same-ending filters (CVC) ───────────────────────────────────
// Onset = every grapheme before the vowel, ending = every grapheme after it,
// so onset "b" means b-a-t words only; bl/br words sit under their own entry.
// Both set → words must match both (b + g → bag, beg, big, bug).
function splitAtVowel(word) {
  const gs = getGraphemes(word);
  const v  = gs.findIndex(g => g.isVowel);
  if (v === -1) return { onset: '', ending: '' };
  const join = a => a.map(g => g.grapheme).join('').toLowerCase();
  return { onset: join(gs.slice(0, v)), ending: join(gs.slice(v + 1)) };
}

const SOUND_FILTERS = [
  { key: 'onset',  stateKey: 'cvcOnset',  label: 'Same onset',  select: null },
  { key: 'ending', stateKey: 'cvcEnding', label: 'Same ending', select: null },
];

function hasSoundFilter() {
  return !!(state.cvcOnset || state.cvcEnding);
}

// Does this word pass every active sound filter, optionally ignoring one?
function matchesSoundFilters(word, skipKey = null) {
  const parts = splitAtVowel(word);
  return SOUND_FILTERS.every(f =>
    f.key === skipKey || !state[f.stateKey] || parts[f.key] === state[f.stateKey]);
}

function buildSoundFilterRow(f) {
  const row = document.createElement('div');
  row.className = 'onset-row';

  const lbl = document.createElement('label');
  lbl.className   = 'onset-label';
  lbl.htmlFor     = `${f.key}-select`;
  lbl.textContent = f.label;

  f.select    = document.createElement('select');
  f.select.id = `${f.key}-select`;
  f.select.className = 'sound-filter-select';
  f.select.addEventListener('change', () => {
    state[f.stateKey] = f.select.value;
    refreshOnsetOptions();   // the other dropdown's counts depend on this one
    onSourceChanged();
  });

  row.appendChild(lbl);
  row.appendChild(f.select);
  return row;
}

// Each dropdown lists values that still have words given the OTHER filter,
// with that count — so no combination leads to an empty list.
function refreshOnsetOptions() {
  for (const f of SOUND_FILTERS) {
    if (!f.select) continue;
    const counts = {};
    for (const pat of CVC_PATTERNS) {
      for (const w of pat.words) {
        if (!matchesSoundFilters(w.word, f.key)) continue;
        const v = splitAtVowel(w.word)[f.key];
        if (v) counts[v] = (counts[v] || 0) + 1;
      }
    }

    f.select.innerHTML = '';
    f.select.appendChild(new Option('— none —', ''));
    const groups = [
      ['Single letters',    v => v.length === 1],
      ['Digraphs & blends', v => v.length > 1],
    ];
    for (const [name, test] of groups) {
      const og = document.createElement('optgroup');
      og.label = name;
      for (const v of Object.keys(counts).filter(test).sort()) {
        og.appendChild(new Option(`${v}  (${counts[v]} word${counts[v] > 1 ? 's' : ''})`, v));
      }
      if (og.children.length) f.select.appendChild(og);
    }
    // Keep the current choice even if the other filter emptied it, so a
    // value never silently disappears; the word list will just say so.
    const cur = state[f.stateKey];
    if (cur && !counts[cur]) f.select.appendChild(new Option(`${cur}  (0 words)`, cur));
    f.select.value = cur;
    f.select.classList.toggle('active', !!cur);
  }
}

function hasSource() {
  return state.selectedPatternIds.size > 0 || hasSoundFilter();
}

// Every [pattern, word] pair the current selection offers (may repeat words).
function* selectedWordEntries() {
  for (const patId of state.selectedPatternIds) {
    const pat = phonicsData.patterns.find(p => p.id === patId);
    if (!pat) continue;
    for (const w of pat.words) yield [pat, w];
  }
  if (hasSoundFilter()) {
    for (const pat of CVC_PATTERNS) {
      for (const w of pat.words) {
        if (matchesSoundFilters(w.word)) yield [pat, w];
      }
    }
  }
}

function togglePattern(patId, btn) {
  if (state.selectedPatternIds.has(patId)) {
    state.selectedPatternIds.delete(patId);
    btn.classList.remove('active');
  } else {
    state.selectedPatternIds.add(patId);
    btn.classList.add('active');
  }
  onSourceChanged();
}

function onSourceChanged() {
  pruneDeselectedWords();
  updatePatternCount();
  renderWordList();
  updateGenerateButton();
  worksheet.innerHTML      = '';
  worksheet.style.display  = 'none';
  previewPlaceholder.style.display = '';
}

function updatePatternCount() {
  const n = state.selectedPatternIds.size;
  let text = `${n} pattern${n === 1 ? '' : 's'} selected`;
  const sounds = [
    state.cvcOnset  && `onset ${state.cvcOnset}`,
    state.cvcEnding && `ending ${state.cvcEnding}`,
  ].filter(Boolean).join(' + ');
  if (sounds) text = n === 0 ? sounds[0].toUpperCase() + sounds.slice(1) : `${text} + ${sounds}`;
  patternCountEl.textContent = text;
  patternCountEl.classList.toggle('has-selection', hasSource());
}

function pruneDeselectedWords() {
  const available = new Set(getAvailableWords().map(e => e.word));
  state.selectedWords = state.selectedWords.filter(w => available.has(w));
}

// ── Word pool ─────────────────────────────────────────────────────────────────
// Every word in the selection is offered. Words without clipart (from
// phonicsData or overrides) are flagged so the list can show them in red;
// the worksheet leaves a dashed box to paste a picture into by hand.
function getAvailableWords() {
  const seen   = new Set();
  const result = [];
  for (const [pat, w] of selectedWordEntries()) {
    if (seen.has(w.word)) continue;
    seen.add(w.word);
    const hasImage = !!(w.hasClipart || overrides.has(w.word));
    const image    = w.image || overrides.get(w.word) || null;
    result.push({ word: w.word, image, hasImage, rime: pat.rime });
  }
  return result;
}

function buildWordMap() {
  const map = {};
  for (const [pat, w] of selectedWordEntries()) {
    if (!map[w.word]) {
      const hasImage = w.hasClipart || overrides.has(w.word);
      const image    = w.image || overrides.get(w.word) || null;
      map[w.word]    = { ...w, hasClipart: hasImage, image, category: pat.category };
    }
  }
  return map;
}

// ── Word list ─────────────────────────────────────────────────────────────────
function renderWordList() {
  wordListContainer.innerHTML = '';

  const available = getAvailableWords();

  if (available.length === 0) {
    wordListContainer.classList.add('empty');
    wordListContainer.innerHTML =
      `<p style="font-size:12px;color:#5a5a7a;text-align:center;padding:8px;">${hasSource() ? 'No words for this selection' : 'Select patterns above'}</p>`;
    updateBadge();
    return;
  }

  wordListContainer.classList.remove('empty');

  const hdr = document.createElement('div');
  hdr.className   = 'word-list-header';
  const noPic = available.filter(e => !e.hasImage).length;
  hdr.textContent = `${available.length} word${available.length > 1 ? 's' : ''} available`
    + (noPic ? ` · ${noPic} without picture` : '');
  wordListContainer.appendChild(hdr);

  const byRime     = {};
  for (const e of available) {
    if (!byRime[e.rime]) byRime[e.rime] = [];
    byRime[e.rime].push(e);
  }

  // Onset/ending words span several rimes, so tag them too
  const showTags = state.selectedPatternIds.size > 1 || hasSoundFilter();

  // Pictured words first, red (no picture) words after — each still grouped
  // by rime — so usable words aren't buried, whatever order patterns were picked.
  const grouped = Object.values(byRime).flat();
  const tiers   = [grouped.filter(e => e.hasImage), grouped.filter(e => !e.hasImage)];

  for (const entries of tiers) {
    for (const e of entries) {
      const rime = e.rime;
      const row = document.createElement('div');
      row.className = 'word-item';
      if (!e.hasImage) {
        row.classList.add('no-picture');
        row.title = 'No picture yet — the worksheet leaves a blank box to paste one into';
      }

      const cb    = document.createElement('input');
      cb.type     = 'checkbox';
      cb.id       = `word-${e.word}`;
      cb.value    = e.word;
      cb.checked  = state.selectedWords.includes(e.word);

      const lbl       = document.createElement('label');
      lbl.htmlFor     = `word-${e.word}`;
      lbl.textContent = e.word;

      cb.addEventListener('change', () => {
        if (cb.checked) {
          if (!state.selectedWords.includes(e.word)) state.selectedWords.push(e.word);
        } else {
          state.selectedWords = state.selectedWords.filter(x => x !== e.word);
        }
        updateBadge();
        updateGenerateButton();
      });

      row.appendChild(cb);
      row.appendChild(lbl);

      if (showTags) {
        const tag       = document.createElement('span');
        tag.className   = 'word-pattern-tag';
        tag.textContent = rime;
        row.appendChild(tag);
      }

      row.addEventListener('click', e => { if (e.target !== cb) cb.click(); });
      wordListContainer.appendChild(row);
    }
  }

  updateBadge();
}

function updateBadge() {
  const n = state.selectedWords.length;
  if (n === 0) {
    selectionBadge.textContent = '';
    return;
  }
  if (n > 10) {
    selectionBadge.textContent = `${n} selected — first 10 will be used`;
    selectionBadge.style.color = '#66aaff';
  } else {
    selectionBadge.textContent = `${n} selected — ready!`;
    selectionBadge.style.color = '#66cc88';
  }
}

// ── Worksheet mode (encode / decode / onset / vowel / final) ─────────────────
function setupModeSelect() {
  modeSelect.addEventListener('change', () => {
    state.mode = modeSelect.value;
    // Clear any displayed worksheet so it doesn't misrepresent the new mode
    worksheet.innerHTML     = '';
    worksheet.style.display = 'none';
    previewPlaceholder.style.display = '';
  });
}

// ── Generate button state ─────────────────────────────────────────────────────
function updateGenerateButton() {
  generateBtn.disabled = !hasSource() || state.selectedWords.length === 0;
}

// ── Generate ──────────────────────────────────────────────────────────────────
function onGenerate() {
  if (!hasSource()) return;

  const words = state.selectedWords.slice(0, 10);

  const wordMap = buildWordMap();
  if (state.mode === 'decode') {
    renderWorksheetDecode(words, wordMap);
  } else {
    renderWorksheet(words, wordMap);
  }
}

// ── Missing-sound modes ───────────────────────────────────────────────────────
// Returns the set of grapheme indexes to leave blank for onset/vowel/final modes.
function getBlankIndexes(word, category, mode) {
  const gs = getGraphemes(word, category === 'CVCe');
  let v = gs.findIndex(g => g.isVowel);
  if (v === -1) v = gs.findIndex(g => g.grapheme.toLowerCase() === 'y');  // cry, my
  switch (mode) {
    case 'onset': return new Set(v > 0 ? Array.from({ length: v }, (_, i) => i) : []);
    case 'vowel': return new Set(v >= 0 ? [v] : []);
    case 'final': return new Set([gs.length - 1]);
    default:      return new Set();
  }
}

// ── Worksheet render ──────────────────────────────────────────────────────────
function renderWorksheet(words, wordMap) {
  previewPlaceholder.style.display = 'none';
  worksheet.style.display          = 'block';
  worksheet.innerHTML              = '';

  for (const wordStr of words) {
    const entry = wordMap[wordStr] || { word: wordStr, hasClipart: false };
    worksheet.appendChild(buildRow(entry));
  }
}

function buildRow(entry) {
  const missing = ['onset', 'vowel', 'final'].includes(state.mode);
  const row = document.createElement('div');
  row.className = 'worksheet-row';
  row.appendChild(buildClipartCell(entry));

  const boxesAndLines = document.createElement('div');
  boxesAndLines.className = 'boxes-and-lines';
  boxesAndLines.appendChild(missing
    ? buildSoundBoxes(entry.word, entry.category, true, getBlankIndexes(entry.word, entry.category, state.mode))
    : buildSoundBoxes(entry.word, entry.category));
  boxesAndLines.appendChild(buildWritingLines());
  row.appendChild(boxesAndLines);

  return row;
}

function buildClipartCell(entry) {
  const cell = document.createElement('div');
  cell.className = 'clipart-cell';

  if (entry.hasClipart && entry.image) {
    const img    = document.createElement('img');
    img.src      = `public/images/${entry.image}`;
    img.alt      = entry.word;
    img.loading  = 'lazy';
    img.onerror  = () => {
      cell.innerHTML = '';
      const miss       = document.createElement('div');
      miss.className   = 'clipart-missing';
      miss.textContent = entry.word;
      cell.appendChild(miss);
    };
    cell.appendChild(img);
  } else {
    const miss       = document.createElement('div');
    miss.className   = 'clipart-missing';
    miss.textContent = entry.word;
    cell.appendChild(miss);
  }

  return cell;
}

function buildSoundBoxes(word, category, showLetters = false, blanks = new Set()) {
  const container = document.createElement('div');
  container.className = 'sound-boxes';

  getGraphemes(word, category === 'CVCe').forEach((g, idx) => {
    const box = document.createElement('div');
    box.className = 'sound-box';
    if (g.isVowel)  box.classList.add('vowel');
    if (g.isDouble) box.classList.add('double');

    if (showLetters && !blanks.has(idx)) {
      const span = document.createElement('span');
      span.className = 'sound-box-letter';
      const len = g.grapheme.length;
      span.style.fontSize = len <= 2 ? '97px' : '68px';
      span.textContent = g.grapheme;
      box.appendChild(span);
    }

    container.appendChild(box);
  });

  return container;
}

function buildWritingLines() {
  const cell   = document.createElement('div');
  cell.className = 'writing-lines-cell';

  const img    = document.createElement('img');
  img.src      = 'public/images/writing_lines.png';
  img.alt      = '';
  img.className = 'writing-lines-img';
  cell.appendChild(img);

  return cell;
}

// ── Decode worksheet ──────────────────────────────────────────────────────────

/**
 * Sattolo's algorithm — returns a new array that is a derangement of the
 * input (guaranteed: no element stays at its original index).
 */
function derange(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    // j in [0, i) — the strict upper bound is what makes it a single cycle
    const j = Math.floor(Math.random() * i);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function renderWorksheetDecode(words, wordMap) {
  previewPlaceholder.style.display = 'none';
  worksheet.style.display          = 'block';
  worksheet.innerHTML              = '';

  const entries = words.map(w => wordMap[w] || { word: w, hasClipart: false, image: null, category: '' });
  const images  = entries.map(e => e.image);
  const shuffled = derange(images);

  for (let i = 0; i < entries.length; i++) {
    worksheet.appendChild(buildDecodeRow(entries[i], shuffled[i]));
  }
}

function buildDecodeRow(entry, shuffledImage) {
  const row = document.createElement('div');
  row.className = 'worksheet-row worksheet-row--decode';

  // Left: sound boxes with letters + blank writing lines
  const decodeLeft = document.createElement('div');
  decodeLeft.className = entry.word.length >= 5
    ? 'decode-left decode-left--long'
    : 'decode-left';
  decodeLeft.appendChild(buildSoundBoxes(entry.word, entry.category, true));
  decodeLeft.appendChild(buildWritingLines());
  row.appendChild(decodeLeft);

  // Right: shuffled image (belongs to a different word, pinned to far right by CSS)
  const cell = document.createElement('div');
  cell.className = 'clipart-cell';
  if (shuffledImage) {
    const img    = document.createElement('img');
    img.src      = `public/images/${shuffledImage}`;
    img.alt      = '';
    img.loading  = 'lazy';
    cell.appendChild(img);
  }
  row.appendChild(cell);

  return row;
}

// ── Boot ──────────────────────────────────────────────────────────────────────
init();

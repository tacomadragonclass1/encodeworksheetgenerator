import { phonicsData }   from './data/phonicsData.js';
import { getGraphemes }  from './phonicsUtils.js';
import { initDeveloper } from './developer.js';
import { initPanelResize } from './panelResize.js';

// ── Overrides (populated from clipartOverrides.json at startup) ──────────────
// Maps word string → image filename for words added via the Developer tab.
const overrides = new Map();

const MAX_WORDS = 10;   // rows on one worksheet

// ── State ────────────────────────────────────────────────────────────────────
const state = {
  selectedPatternIds: new Set(),
  selectedWords: [],      // in the order they were checked = row order
  mode: 'encode',
  cvcOnset: '',    // '' = off; otherwise CVC words with this onset are offered
  cvcEnding: '',   // same for the final sound; both set → must match both
  category: 'CVC', // which pattern tab is showing
};

const CVC_PATTERNS = phonicsData.patterns.filter(p => p.category === 'CVC');

// Tab order follows teaching order, not the order of the data file.
const CATEGORY_ORDER = ['CVC', 'CVCe', 'Beginning Blends', 'Ending Blends', 'Vowel Teams & Diphthongs'];
const CATEGORY_SHORT = {
  'CVC': 'CVC',
  'CVCe': 'CVCe',
  'Beginning Blends': 'Begin blends',
  'Ending Blends': 'End blends',
  'Vowel Teams & Diphthongs': 'Vowel teams',
};
const CATEGORIES = [
  ...CATEGORY_ORDER.filter(c => phonicsData.patterns.some(p => p.category === c)),
  ...[...new Set(phonicsData.patterns.map(p => p.category))].filter(c => !CATEGORY_ORDER.includes(c)),
];

// ── DOM refs ─────────────────────────────────────────────────────────────────
const $ = id => document.getElementById(id);
const categoryTabs       = $('category-tabs');
const patternSelector    = $('pattern-selector');
const soundFiltersEl     = $('sound-filters');
const chosenSoundsEl     = $('chosen-sounds');
const clearSoundsBtn     = $('clear-sounds');
const modeButtons        = $('mode-buttons');
const wordListContainer  = $('word-list-container');
const wordCountEl        = $('word-count');
const wordToolsEl        = $('word-tools');
const wordSummaryEl      = $('word-summary');
const stageScroll        = $('stage-scroll');
const previewPlaceholder = $('preview-placeholder');
const sheetFrame         = $('sheet-frame');
const sheetScaler        = $('sheet-scaler');
const worksheet          = $('worksheet');
const viewBar            = $('view-bar');
const viewScaleEl        = $('view-scale');
const copyBtn            = $('copy-btn');
const downloadBtn        = $('download-btn');
const shuffleBtn         = $('shuffle-btn');
const actionStatus       = $('action-status');
const devToggle          = $('dev-toggle');
const panelGenerator     = $('panel-generator');
const panelDeveloper     = $('panel-developer');
const devWorkspace       = $('dev-workspace');

// ── Developer mode ───────────────────────────────────────────────────────────
// Developer is a maintenance tool (add clipart for words without a picture),
// so it lives behind a top-bar button instead of a tab next to the generator.
let devMode = false;
let devInstance = null;

function setDevMode(on) {
  devMode = on;
  document.body.classList.toggle('dev-mode', on);
  devToggle.classList.toggle('active', on);
  devToggle.textContent = on ? '← Back to maker' : '⚙ Developer';
  panelGenerator.style.display = on ? 'none' : '';
  panelDeveloper.style.display = on ? '' : 'none';
  devWorkspace.style.display   = on ? '' : 'none';

  if (on) {
    if (!devInstance) {
      devInstance = initDeveloper(phonicsData, overrides, panelDeveloper, devWorkspace, onOverrideSaved);
    } else {
      devInstance.refresh();
    }
  } else {
    devInstance?.teardown();
    fitSheet();
  }
}

function onOverrideSaved(word, _filename) {
  // overrides Map already updated by developer.js before this is called.
  // The new picture should show up in the word list and on the sheet.
  refreshOnsetOptions();
  renderWordList();
  renderSheet();
}

// ── Init ─────────────────────────────────────────────────────────────────────
async function init() {
  await loadOverrides();
  buildCategoryTabs();
  buildSoundFilters();
  renderPatternGrid();
  renderChips();
  setupModeButtons();
  setupWordTools();
  setupView();
  setupOutput();
  devToggle.addEventListener('click', () => setDevMode(!devMode));
  initPanelResize();
  renderWordList();
  renderSheet();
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

// ── 1 · Sounds: category tabs ────────────────────────────────────────────────
function buildCategoryTabs() {
  categoryTabs.innerHTML = '';
  for (const cat of CATEGORIES) {
    const tab = document.createElement('button');
    tab.type = 'button';
    tab.className = 'cat-tab';
    tab.dataset.cat = cat;
    tab.setAttribute('role', 'tab');
    tab.title = cat;
    tab.innerHTML = `<span>${CATEGORY_SHORT[cat] || cat}</span><span class="cat-badge" hidden></span>`;
    tab.addEventListener('click', () => {
      state.category = cat;
      renderPatternGrid();
    });
    categoryTabs.appendChild(tab);
  }
}

function updateCategoryTabs() {
  for (const tab of categoryTabs.children) {
    const cat = tab.dataset.cat;
    tab.classList.toggle('active', cat === state.category);
    tab.setAttribute('aria-selected', cat === state.category);
    let n = 0;
    for (const id of state.selectedPatternIds) {
      if (phonicsData.patterns.find(p => p.id === id)?.category === cat) n++;
    }
    if (cat === 'CVC' && hasSoundFilter()) n += (state.cvcOnset ? 1 : 0) + (state.cvcEnding ? 1 : 0);
    const badge = tab.querySelector('.cat-badge');
    badge.hidden = n === 0;
    badge.textContent = n;
  }
}

// Sub-groups inside a tab so 50 buttons aren't one undifferentiated wall.
function subgroupOf(pat) {
  const r = pat.rime.toLowerCase();
  if (pat.category === 'Beginning Blends') {
    if (r.startsWith('s')) return 's-blends';
    if (r[1] === 'l') return 'l-blends';
    if (r[1] === 'r') return 'r-blends';
    return 'Other';
  }
  if (pat.category === 'Vowel Teams & Diphthongs') return '';
  const v = [...r].find(ch => 'aeiou'.includes(ch));
  if (!v) return 'Any vowel';
  return `${pat.category === 'CVCe' ? 'Long' : 'Short'} ${v}`;
}

function renderPatternGrid() {
  const pats = phonicsData.patterns.filter(p => p.category === state.category);
  const groups = new Map();
  for (const p of pats) {
    const g = subgroupOf(p);
    if (!groups.has(g)) groups.set(g, []);
    groups.get(g).push(p);
  }

  patternSelector.innerHTML = '';
  for (const [label, list] of groups) {
    const group = document.createElement('div');
    group.className = 'pattern-category-group';
    if (label) {
      const lbl = document.createElement('div');
      lbl.className   = 'pattern-category-label';
      lbl.textContent = label;
      group.appendChild(lbl);
    }
    const row = document.createElement('div');
    row.className = 'pattern-btns';
    for (const pat of list) {
      const btn = document.createElement('button');
      btn.type         = 'button';
      btn.className    = 'pattern-btn';
      btn.dataset.id   = pat.id;
      btn.textContent  = pat.rime;
      btn.title        = pat.displayName;
      btn.classList.toggle('active', state.selectedPatternIds.has(pat.id));
      btn.addEventListener('click', () => togglePattern(pat.id));
      row.appendChild(btn);
    }
    group.appendChild(row);
    patternSelector.appendChild(group);
  }
  patternSelector.scrollTop = 0;

  soundFiltersEl.hidden = state.category !== 'CVC';
  updateCategoryTabs();
}

function togglePattern(patId) {
  if (state.selectedPatternIds.has(patId)) state.selectedPatternIds.delete(patId);
  else state.selectedPatternIds.add(patId);
  patternSelector.querySelector(`[data-id="${CSS.escape(patId)}"]`)
    ?.classList.toggle('active', state.selectedPatternIds.has(patId));
  onSourceChanged();
}

// Everything picked, across all tabs, as removable chips.
function renderChips() {
  chosenSoundsEl.innerHTML = '';
  const chips = [];
  for (const id of state.selectedPatternIds) {
    const pat = phonicsData.patterns.find(p => p.id === id);
    if (pat) chips.push([pat.rime, () => togglePatternFromChip(id)]);
  }
  for (const f of SOUND_FILTERS) {
    const v = state[f.stateKey];
    if (v) chips.push([`${f.key} ${v}`, () => setSoundFilter(f, '')]);
  }

  if (chips.length === 0) {
    const none = document.createElement('span');
    none.className = 'chips-empty';
    none.textContent = 'Nothing picked yet';
    chosenSoundsEl.appendChild(none);
  }
  for (const [text, remove] of chips) {
    const chip = document.createElement('span');
    chip.className = 'chip';
    chip.textContent = text;
    const x = document.createElement('button');
    x.type = 'button';
    x.textContent = '×';
    x.title = `Remove ${text}`;
    x.addEventListener('click', remove);
    chip.appendChild(x);
    chosenSoundsEl.appendChild(chip);
  }
  clearSoundsBtn.hidden = chips.length === 0;
}

function togglePatternFromChip(id) {
  state.selectedPatternIds.delete(id);
  patternSelector.querySelector(`[data-id="${CSS.escape(id)}"]`)?.classList.remove('active');
  onSourceChanged();
}

clearSoundsBtn.addEventListener('click', () => {
  state.selectedPatternIds.clear();
  for (const f of SOUND_FILTERS) setSoundFilter(f, '', false);
  patternSelector.querySelectorAll('.pattern-btn.active').forEach(b => b.classList.remove('active'));
  onSourceChanged();
});

function onSourceChanged() {
  pruneDeselectedWords();
  renderChips();
  updateCategoryTabs();
  renderWordList();
  renderSheet();
}

// ── Same-onset / same-ending filters (CVC) ───────────────────────────────────
// Onset = every grapheme before the vowel, ending = every grapheme after it,
// so onset "b" means b-a-t words only; bl/br words sit under their own entry.
// Both set → words matching EITHER (b + g → bat, bed… plus bag, dog, rug…).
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

// Does this word match ANY active sound filter? (Filters don't narrow each
// other: onset b + ending g offers every b- word and every -g word.)
function matchesSoundFilters(word) {
  const parts = splitAtVowel(word);
  return SOUND_FILTERS.some(f => state[f.stateKey] && parts[f.key] === state[f.stateKey]);
}

function buildSoundFilters() {
  soundFiltersEl.innerHTML = '';
  for (const f of SOUND_FILTERS) soundFiltersEl.appendChild(buildSoundFilterRow(f));
  refreshOnsetOptions();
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
  f.select.addEventListener('change', () => setSoundFilter(f, f.select.value));

  row.appendChild(lbl);
  row.appendChild(f.select);
  return row;
}

function setSoundFilter(f, value, notify = true) {
  state[f.stateKey] = value;
  if (f.select) {
    f.select.value = value;
    f.select.classList.toggle('active', !!value);
  }
  if (notify) onSourceChanged();
}

// Each dropdown lists every onset/ending in the CVC bank, with its word count.
function refreshOnsetOptions() {
  for (const f of SOUND_FILTERS) {
    if (!f.select) continue;
    const counts = {};
    for (const pat of CVC_PATTERNS) {
      for (const w of pat.words) {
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
    const cur = state[f.stateKey];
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

// ── 3 · Words ─────────────────────────────────────────────────────────────────
function renderWordList() {
  wordListContainer.innerHTML = '';
  const available = getAvailableWords();

  if (available.length === 0) {
    wordListContainer.classList.add('empty');
    wordListContainer.innerHTML =
      `<p class="empty-note">${hasSource() ? 'No words for this selection' : 'Pick sounds on the left'}</p>`;
    wordToolsEl.hidden = true;
    updateWordCount();
    return;
  }

  wordListContainer.classList.remove('empty');
  wordToolsEl.hidden = false;
  const noPic = available.filter(e => !e.hasImage).length;
  wordSummaryEl.textContent = `${available.length} word${available.length > 1 ? 's' : ''}`
    + (noPic ? ` · ${noPic} no picture` : '');

  const byRime = {};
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
      const row = document.createElement('div');
      row.className = 'word-item';
      row.dataset.word = e.word;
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
          if (state.selectedWords.length >= MAX_WORDS) { cb.checked = false; return; }
          if (!state.selectedWords.includes(e.word)) state.selectedWords.push(e.word);
        } else {
          state.selectedWords = state.selectedWords.filter(x => x !== e.word);
        }
        updateWordCount();
        renderSheet();
      });

      row.appendChild(cb);
      row.appendChild(lbl);

      if (showTags) {
        const tag       = document.createElement('span');
        tag.className   = 'word-pattern-tag';
        tag.textContent = e.rime;
        row.appendChild(tag);
      }

      row.addEventListener('click', ev => {
        if (ev.target !== cb && ev.target !== lbl && !cb.disabled) cb.click();
      });
      wordListContainer.appendChild(row);
    }
  }

  updateWordCount();
}

// Counter in the card header; at the cap, unchecked words grey out.
function updateWordCount() {
  const n = state.selectedWords.length;
  wordCountEl.textContent = `${n} / ${MAX_WORDS}`;
  wordCountEl.classList.toggle('some', n > 0 && n < MAX_WORDS);
  wordCountEl.classList.toggle('full', n >= MAX_WORDS);
  wordCountEl.title = n >= MAX_WORDS ? 'The sheet is full — uncheck a word to swap it' : '';

  const full = n >= MAX_WORDS;
  for (const row of wordListContainer.querySelectorAll('.word-item')) {
    const cb = row.querySelector('input');
    const capped = full && !cb.checked;
    cb.disabled = capped;
    row.classList.toggle('capped', capped);
  }
}

function setupWordTools() {
  $('clear-words').addEventListener('click', () => {
    state.selectedWords = [];
    renderWordList();
    renderSheet();
  });
  // Random fill: pictured words first, so a random sheet isn't full of blanks.
  $('random-words').addEventListener('click', () => {
    const avail = getAvailableWords();
    const shuffle = a => a.map(v => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map(p => p[1]);
    const pick = [...shuffle(avail.filter(e => e.hasImage)), ...shuffle(avail.filter(e => !e.hasImage))]
      .slice(0, MAX_WORDS).map(e => e.word);
    state.selectedWords = pick;
    renderWordList();
    renderSheet();
  });
}

// ── 2 · Worksheet type ───────────────────────────────────────────────────────
function setupModeButtons() {
  modeButtons.addEventListener('click', ev => {
    const btn = ev.target.closest('button[data-mode]');
    if (!btn) return;
    state.mode = btn.dataset.mode;
    for (const b of modeButtons.querySelectorAll('button')) {
      b.classList.toggle('active', b === btn);
      b.setAttribute('aria-checked', b === btn);
    }
    renderSheet();
  });
}

// ── The sheet: rebuilt live on every change ──────────────────────────────────
function renderSheet() {
  const words = state.selectedWords.slice(0, MAX_WORDS);
  const ready = words.length > 0;

  previewPlaceholder.style.display = ready ? 'none' : '';
  sheetFrame.hidden = !ready;
  viewBar.hidden    = !ready;
  copyBtn.disabled     = !ready;
  downloadBtn.disabled = !ready;
  shuffleBtn.hidden    = state.mode !== 'decode';
  shuffleBtn.disabled  = !ready || words.length < 2;
  setStatus('');

  worksheet.innerHTML = '';
  if (!ready) return;

  const wordMap = buildWordMap();
  if (state.mode === 'decode') renderWorksheetDecode(words, wordMap);
  else                         renderWorksheet(words, wordMap);
  fitSheet();
}

// ── Preview size: Fit (whole page in view) or 100% ───────────────────────────
// Fit is recomputed whenever the window, a panel, or the browser zoom changes
// the space in the middle. The copied image is always full size either way.
const VIEW_KEY = 'cvc.view';
let viewMode = 'fit';

function setupView() {
  try { if (localStorage.getItem(VIEW_KEY) === 'actual') viewMode = 'actual'; } catch {}
  for (const b of viewBar.querySelectorAll('button[data-view]')) {
    b.classList.toggle('active', b.dataset.view === viewMode);
    b.addEventListener('click', () => {
      viewMode = b.dataset.view;
      try { localStorage.setItem(VIEW_KEY, viewMode); } catch {}
      for (const o of viewBar.querySelectorAll('button[data-view]')) o.classList.toggle('active', o === b);
      fitSheet();
    });
  }
  const ro = new ResizeObserver(() => fitSheet());
  ro.observe(stageScroll);
  ro.observe(worksheet);     // grows as pictures load
}

function fitSheet() {
  if (sheetFrame.hidden || devMode) return;
  const w = worksheet.offsetWidth;
  const h = worksheet.offsetHeight;
  if (!w || !h) return;

  const cs   = getComputedStyle(stageScroll);
  const padX = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
  const padY = parseFloat(cs.paddingTop)  + parseFloat(cs.paddingBottom);
  const availW = stageScroll.clientWidth  - padX;
  const availH = stageScroll.clientHeight - padY;

  let s = 1;
  if (viewMode === 'fit') s = Math.max(0.2, Math.min(1, availW / w, availH / h));

  sheetScaler.style.transform = s === 1 ? '' : `scale(${s})`;
  sheetFrame.style.width  = `${Math.floor(w * s)}px`;
  sheetFrame.style.height = `${Math.floor(h * s)}px`;
  stageScroll.classList.toggle('fit', viewMode === 'fit');

  const zoom = Math.round(window.devicePixelRatio * 100);
  viewScaleEl.textContent = viewMode === 'fit'
    ? (s < 1 ? `Showing ${Math.round(s * 100)}% so the whole page fits` : 'Showing actual size')
    : 'Actual size — scroll to see it all';
  viewScaleEl.title = `Browser zoom/pixel ratio ≈ ${zoom}%. Copy image always makes a full-size picture.`;
}

// ── Output: copy / download a full-resolution picture of the sheet ───────────
const EXPORT_SCALE = 2;   // 740px sheet → 1480px image: crisp when printed

function setStatus(text, isError = false) {
  actionStatus.textContent = text;
  actionStatus.classList.toggle('error', isError);
}

async function waitForImages(root) {
  await Promise.all([...root.querySelectorAll('img')].map(img =>
    img.complete ? null : new Promise(r => { img.onload = img.onerror = r; })));
  if (document.fonts?.ready) await document.fonts.ready;
}

async function sheetBlob() {
  if (!window.htmlToImage) throw new Error('image library did not load');
  await waitForImages(worksheet);
  return window.htmlToImage.toBlob(worksheet, {
    pixelRatio: EXPORT_SCALE,
    backgroundColor: '#ffffff',
    style: { boxShadow: 'none', borderRadius: '0', margin: '0' },
  });
}

function downloadBlob(blob) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  const words = state.selectedWords.slice(0, 3).join('-');
  a.download = `cvc-${state.mode}-${words || 'worksheet'}.png`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}

function setupOutput() {
  copyBtn.addEventListener('click', async () => {
    copyBtn.disabled = true;
    setStatus('Making picture…');
    try {
      if (!navigator.clipboard?.write || !window.ClipboardItem) throw new Error('no clipboard');
      // Pass the promise straight in so the click still counts as the user's
      // permission by the time the image is ready (Chrome/Safari need this).
      await navigator.clipboard.write([new ClipboardItem({ 'image/png': sheetBlob() })]);
      setStatus('Copied! Paste it into your document (Ctrl+V).');
    } catch (err) {
      console.warn('[cvc] clipboard copy failed, downloading instead', err);
      try {
        downloadBlob(await sheetBlob());
        setStatus('This browser blocked copying, so it was downloaded instead.');
      } catch (err2) {
        console.error('[cvc] export failed', err2);
        setStatus('Could not make the picture. Take a screenshot instead.', true);
      }
    } finally {
      copyBtn.disabled = false;
    }
  });

  downloadBtn.addEventListener('click', async () => {
    downloadBtn.disabled = true;
    setStatus('Making picture…');
    try {
      downloadBlob(await sheetBlob());
      setStatus('Downloaded.');
    } catch (err) {
      console.error('[cvc] export failed', err);
      setStatus('Could not make the picture. Take a screenshot instead.', true);
    } finally {
      downloadBtn.disabled = false;
    }
  });

  shuffleBtn.addEventListener('click', () => renderSheet());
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
    cell.appendChild(img);
  }
  row.appendChild(cell);

  return row;
}

// ── Boot ──────────────────────────────────────────────────────────────────────
init();

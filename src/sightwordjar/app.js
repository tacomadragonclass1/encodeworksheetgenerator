// Sight Word Jar Generator
//
// Geometry is taken straight from "sight word jar2.docx". Everything is in
// points, in Word's coordinate frame: x from the left margin, y from the top
// of the anchoring paragraph. The SVG viewBox crops that frame to the drawing.

import { JAR_W, JAR_H, BODY_RUNS, LID_RUNS } from './jarMask.js';

// ── Layout constants (points) ────────────────────────────────────────────────
const JAR_X = -34;                     // jar picture offset in the template
const JAR_Y = 0;
const VIEW = { x: -12, y: 46, w: 570, h: 428 };   // white space above/below clipped

const GUIDE_W = 213.9;                 // guide-line picture width
const GUIDE_LINES = { top: 20.7, mid: 51.7, base: 82.8 };   // measured from its image
const GUIDE_X = 340;
const GUIDE_ROWS = [                   // [trace row y, write row y]
  [53, 142],
  [262, 352],
];
const TRACE_FONT = 'KG Primary Dots';
const TRACE_SIZE = 95;                 // template size; x-height lands on the dashed line
const TRACE_TEXT_X = GUIDE_X + 7.2;    // text box left inset
const TRACE_MAX_W = VIEW.x + VIEW.w - TRACE_TEXT_X - 4;

const JAR_FONT = 'KG Red Hands';
const WORD_SIZE = 9;                   // decoy + target words (template: 9 pt)
const NAME_W_RANGE = [24, 36];         // a name's printed width varies inside this
const NAME_SIZE_RANGE = [5.5, 8.5];
const STUDENT_BOXES = 20;              // 3 in the lid + 17 in the body
const LID_BOXES = 3;
const BODY_MIN_ITEMS = 36;             // the template's body holds 36 boxes
const TARGET_RANGE = [3, 6];
const DECOY_RANGE = [2, 4];
const DECOY_MAX = 8;

// Lid: three flaps, each with its own tilt (from the template's lid boxes).
const LID_SECTIONS = [
  { x0: 30,  x1: 122, rot: -35 },
  { x0: 122, x1: 252, rot: -11 },
  { x0: 252, x1: 350, rot: 41 },
];

// Glyph box of KG Red Hands relative to the baseline, in em.
const EM_UP = 0.9;
const EM_DOWN = 0.25;
const PAD = 1.6;                       // clear space kept around every word

// ── DOM ──────────────────────────────────────────────────────────────────────
const $ = (id) => document.getElementById(id);
const els = {
  target1: $('target-1'),
  target2: $('target-2'),
  decoys: $('decoys'),
  names: $('names'),
  zoom: $('zoom'),
  btn: $('generate-btn'),
  status: $('status'),
  placeholder: $('preview-placeholder'),
  sheet: $('worksheet'),
};

const STORE_KEY = 'sightWordJar.inputs.v1';

// ── Helpers ──────────────────────────────────────────────────────────────────
const rand = (a, b) => a + Math.random() * (b - a);
const randInt = (a, b) => Math.floor(rand(a, b + 1));
const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
function shuffle(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function splitList(text) {
  return text.split(/[\n,;\t]+/).map((s) => s.trim()).filter(Boolean);
}
const capitalize = (s) => s.charAt(0).toUpperCase() + s.slice(1);

const measureCtx = document.createElement('canvas').getContext('2d');
function textWidth(text, font, size) {
  measureCtx.font = `${size}px "${font}"`;
  return measureCtx.measureText(text).width;
}

// ── Masks + occupancy (jar coordinates, 1 pt cells) ──────────────────────────
const GW = Math.ceil(JAR_W);
const GH = Math.ceil(JAR_H);

function runsToGrid(runs) {
  const g = new Uint8Array(GW * GH);
  runs.forEach((row, y) => row.forEach(([x0, x1]) => g.fill(1, y * GW + x0, y * GW + x1)));
  return g;
}
const BODY = runsToGrid(BODY_RUNS);
const LID = runsToGrid(LID_RUNS);

function cellsOf(grid, filter = () => true) {
  const out = [];
  for (let y = 0; y < GH; y++) for (let x = 0; x < GW; x++) {
    if (grid[y * GW + x] && filter(x, y)) out.push([x + 0.5, y + 0.5]);
  }
  return out;
}
const BODY_CELLS = cellsOf(BODY);
const LID_CELLS = LID_SECTIONS.map((s) => cellsOf(LID, (x) => x >= s.x0 && x < s.x1));

// Points covering a rotated w×h box centred on (cx, cy).
function boxPoints(cx, cy, w, h, deg, inflate = 0) {
  const r = (deg * Math.PI) / 180, c = Math.cos(r), s = Math.sin(r);
  const hw = w / 2 + inflate, hh = h / 2 + inflate;
  const pts = [];
  const step = 1;
  for (let u = -hw; u <= hw + 0.001; u += Math.min(step, hw)) {
    for (let v = -hh; v <= hh + 0.001; v += Math.min(step, hh)) {
      pts.push([cx + u * c - v * s, cy + u * s + v * c]);
    }
  }
  return pts;
}
const at = (g, x, y) => {
  const xi = Math.floor(x), yi = Math.floor(y);
  return xi >= 0 && yi >= 0 && xi < GW && yi < GH ? g[yi * GW + xi] : 0;
};

// ── Placement ────────────────────────────────────────────────────────────────
// Best-candidate sampling: of K random spots that fit, keep the one farthest
// from everything already placed. Even spread, different every run.
function place(item, zone, cells, occ, placed, rotFn, K = 30, tries = 2500) {
  let best = null, bestD = -1, found = 0;
  for (let t = 0; t < tries && found < K; t++) {
    const [cx, cy] = pick(cells);
    const rot = rotFn();
    const pts = boxPoints(cx, cy, item.w, item.h, rot);
    if (!pts.every(([x, y]) => at(zone, x, y) && !at(occ, x, y))) continue;
    found++;
    let d = Infinity;
    for (const p of placed) d = Math.min(d, Math.hypot(p.cx - cx, p.cy - cy));
    if (d > bestD) { bestD = d; best = { cx, cy, rot }; }
  }
  if (!best) return false;
  Object.assign(item, best);
  for (const [x, y] of boxPoints(best.cx, best.cy, item.w, item.h, best.rot, PAD)) {
    const xi = Math.floor(x), yi = Math.floor(y);
    if (xi >= 0 && yi >= 0 && xi < GW && yi < GH) occ[yi * GW + xi] = 1;
  }
  placed.push(item);
  return true;
}

function bodyRotation() {
  const r = Math.random();
  if (r < 0.15) return rand(-3, 3);
  if (r < 0.25) return (Math.random() < 0.5 ? -1 : 1) * rand(55, 72);
  return rand(-36, 36);
}

function makeItem(text, kind, size) {
  const w = textWidth(text, JAR_FONT, size);
  return { text, kind, size, w, h: (EM_UP + EM_DOWN) * size };
}

function nameItem(name) {
  const w1 = textWidth(name, JAR_FONT, 1);
  const size = Math.min(NAME_SIZE_RANGE[1], Math.max(NAME_SIZE_RANGE[0], rand(...NAME_W_RANGE) / w1));
  return makeItem(name, 'name', size);
}

function buildJar({ targets, decoys, names }) {
  // Students: every name at least once, repeats fill out to 20 boxes.
  let studentList = names.length ? names.slice() : Array(STUDENT_BOXES).fill('Student');
  if (studentList.length < STUDENT_BOXES) {
    const extra = [];
    while (studentList.length + extra.length < STUDENT_BOXES) extra.push(...shuffle(names.slice()));
    studentList = studentList.concat(extra.slice(0, STUDENT_BOXES - studentList.length));
  }
  shuffle(studentList);
  const lidNames = studentList.slice(0, LID_BOXES);
  const bodyNames = studentList.slice(LID_BOXES);

  // Word counts.
  const targetCounts = targets.map(() => randInt(...TARGET_RANGE));
  const decoyCounts = decoys.map(() => randInt(...DECOY_RANGE));
  const total = () => bodyNames.length + targetCounts.reduce((a, b) => a + b, 0) + decoyCounts.reduce((a, b) => a + b, 0);
  let guard = 0;
  while (total() < BODY_MIN_ITEMS && guard++ < 200) {
    const i = randInt(0, decoys.length - 1);
    if (decoyCounts[i] < DECOY_MAX) decoyCounts[i]++;
    else if (decoyCounts.every((c) => c >= DECOY_MAX)) break;
  }

  for (let attempt = 0; attempt < 8; attempt++) {
    const occ = new Uint8Array(GW * GH);
    const placed = [];
    const out = [];
    let ok = true;

    // Lid: one name per flap.
    lidNames.forEach((n, i) => {
      const s = LID_SECTIONS[i];
      const it = nameItem(n);
      if (place(it, LID, LID_CELLS[i], occ, placed, () => s.rot + rand(-7, 7), 20)) out.push(it);
    });

    // Body: targets first so they are guaranteed, then names, then decoys.
    const targetItems = [];
    targets.forEach((t, i) => { for (let k = 0; k < targetCounts[i]; k++) targetItems.push(makeItem(t, 'target', WORD_SIZE)); });
    const nameItems = bodyNames.map(nameItem);
    const decoyItems = [];
    decoys.forEach((d, i) => { for (let k = 0; k < decoyCounts[i]; k++) decoyItems.push(makeItem(d, 'decoy', WORD_SIZE)); });

    for (const it of shuffle(targetItems)) {
      if (!place(it, BODY, BODY_CELLS, occ, placed, bodyRotation)) { ok = false; break; }
      out.push(it);
    }
    if (!ok) continue;
    let dropped = 0;
    for (const it of shuffle(nameItems.concat(decoyItems))) {
      if (place(it, BODY, BODY_CELLS, occ, placed, bodyRotation)) out.push(it);
      else if (it.kind === 'name') { ok = false; break; }
      else dropped++;
    }
    if (!ok) continue;
    return { items: out, targetCounts, dropped };
  }
  return null;
}

// ── SVG rendering ────────────────────────────────────────────────────────────
let jarSvgInner = null;
async function loadJar() {
  if (jarSvgInner) return jarSvgInner;
  const txt = await (await fetch('public/sightwordjar/jar.svg')).text();
  jarSvgInner = txt.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '');
  return jarSvgInner;
}

function guideSvg(x, y) {
  const x1 = x + GUIDE_W;
  return `
    <line x1="${x}" x2="${x1}" y1="${y + GUIDE_LINES.top}"  y2="${y + GUIDE_LINES.top}"  stroke="#a9a9a9" stroke-width="2.2"/>
    <line x1="${x}" x2="${x1}" y1="${y + GUIDE_LINES.mid}"  y2="${y + GUIDE_LINES.mid}"  stroke="#868686" stroke-width="1.6" stroke-dasharray="6.5 6" stroke-dashoffset="-3"/>
    <line x1="${x}" x2="${x1}" y1="${y + GUIDE_LINES.base}" y2="${y + GUIDE_LINES.base}" stroke="#7e7e7e" stroke-width="1.8"/>`;
}

function traceSvg(word, guideY) {
  // Long words: squeeze letter spacing first (keeps the x-height on the dashed
  // line), and only shrink the letters once spacing alone can't make it fit.
  const SQUEEZE = 0.85;
  let size = TRACE_SIZE;
  let fit = '';
  const w = textWidth(word, TRACE_FONT, size);
  if (w > TRACE_MAX_W) {
    if (w * SQUEEZE > TRACE_MAX_W) size *= TRACE_MAX_W / (w * SQUEEZE);
    fit = ` textLength="${TRACE_MAX_W.toFixed(1)}" lengthAdjust="spacing"`;
  }
  return `<text x="${TRACE_TEXT_X}" y="${guideY + GUIDE_LINES.base}" font-family="${TRACE_FONT}" font-size="${size.toFixed(2)}"${fit} fill="#000">${esc(word)}</text>`;
}

function wordSvg(it) {
  const x = JAR_X + it.cx, y = JAR_Y + it.cy;
  const baseline = ((EM_UP - EM_DOWN) / 2) * it.size;   // centre of the glyph box → baseline
  return `<text transform="translate(${x.toFixed(2)} ${y.toFixed(2)}) rotate(${it.rot.toFixed(1)})" x="0" y="${baseline.toFixed(2)}" text-anchor="middle" font-family="${JAR_FONT}" font-size="${it.size.toFixed(2)}" fill="#000">${esc(it.text)}</text>`;
}

function renderSvg(jarInner, items, targets) {
  const z = parseFloat(els.zoom.value) || 1.5;
  const parts = [];
  parts.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${VIEW.x} ${VIEW.y} ${VIEW.w} ${VIEW.h}" width="${VIEW.w * z}" height="${VIEW.h * z}">`);
  parts.push(`<rect x="${VIEW.x}" y="${VIEW.y}" width="${VIEW.w}" height="${VIEW.h}" fill="#fff"/>`);
  parts.push(`<svg x="${JAR_X}" y="${JAR_Y}" width="${JAR_W}" height="${JAR_H}" viewBox="0 0 ${JAR_W} ${JAR_H}">${jarInner}</svg>`);
  items.forEach((it) => parts.push(wordSvg(it)));
  GUIDE_ROWS.forEach(([traceY, writeY], i) => {
    parts.push(guideSvg(GUIDE_X, traceY));
    parts.push(guideSvg(GUIDE_X, writeY));
    parts.push(traceSvg(targets[i], traceY));
  });
  parts.push('</svg>');
  return parts.join('\n');
}

// ── Inputs ───────────────────────────────────────────────────────────────────
function readInputs() {
  const targets = [els.target1.value.trim(), els.target2.value.trim()];
  const decoysRaw = splitList(els.decoys.value);
  const lowerTargets = targets.map((t) => t.toLowerCase());
  const decoys = [...new Set(decoysRaw)].filter((d) => !lowerTargets.includes(d.toLowerCase()));
  const names = splitList(els.names.value).map(capitalize);
  return { targets, decoys, decoysRaw, names };
}

function validate({ targets, decoys }) {
  if (!targets[0] || !targets[1]) return 'Enter both target words.';
  if (targets[0].toLowerCase() === targets[1].toLowerCase()) return 'The two target words must be different.';
  if (decoys.length < 2) return 'Add at least 2 decoy words.';
  if (decoys.length > 5) return 'Use no more than 5 decoy words.';
  return '';
}

function saveInputs() {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify({
      t1: els.target1.value, t2: els.target2.value, d: els.decoys.value, n: els.names.value, z: els.zoom.value,
    }));
  } catch { /* storage unavailable — fine */ }
}
function restoreInputs() {
  try {
    const s = JSON.parse(localStorage.getItem(STORE_KEY) || 'null');
    if (!s) return;
    els.target1.value = s.t1 ?? ''; els.target2.value = s.t2 ?? '';
    els.decoys.value = s.d ?? ''; els.names.value = s.n ?? '';
    if (s.z) els.zoom.value = s.z;
  } catch { /* ignore */ }
}

function refresh() {
  const input = readInputs();
  const err = validate(input);
  els.btn.disabled = !!err;
  const notes = [];
  if (err) notes.push(err);
  else {
    const n = input.names.length;
    notes.push(n === 0 ? 'No names yet — the jar will say "Student".'
      : n < STUDENT_BOXES ? `${n} names — some repeat to fill ${STUDENT_BOXES} boxes.`
      : `${n} names.`);
    if (input.decoysRaw.length !== input.decoys.length) notes.push('Duplicate decoys (or decoys matching a target) were skipped.');
  }
  els.status.textContent = notes.join(' ');
  els.status.classList.toggle('error', !!err);
}

let lastShown = null;
async function generate() {
  const input = readInputs();
  if (validate(input)) return;
  saveInputs();
  await Promise.all([
    document.fonts.load(`20px "${JAR_FONT}"`),
    document.fonts.load(`20px "${TRACE_FONT}"`),
  ]);
  const [jarInner] = await Promise.all([loadJar()]);
  const res = buildJar(input);
  if (!res) {
    els.status.textContent = 'Could not fit everything in the jar — try fewer names or decoys.';
    els.status.classList.add('error');
    return;
  }
  lastShown = { input, res };
  draw();
  const counts = input.targets.map((t, i) => `${t} ×${res.targetCounts[i]}`).join(', ');
  els.status.classList.remove('error');
  els.status.textContent = `In the jar: ${counts}.` + (res.dropped ? ` (${res.dropped} decoy cop${res.dropped === 1 ? 'y' : 'ies'} didn't fit.)` : '');
}

function draw() {
  if (!lastShown || !jarSvgInner) return;
  els.sheet.innerHTML = renderSvg(jarSvgInner, lastShown.res.items, lastShown.input.targets);
  els.placeholder.style.display = 'none';
  els.sheet.style.display = 'block';
}

[els.target1, els.target2, els.decoys, els.names].forEach((el) => el.addEventListener('input', refresh));
els.zoom.addEventListener('change', () => { saveInputs(); draw(); });
els.btn.addEventListener('click', generate);

restoreInputs();
refresh();

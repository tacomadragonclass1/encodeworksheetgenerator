// Drag-to-resize for the left control panel.
//  • Right edge of #sidebar  → panel width   (CSS var --sidebar-w)
//  • Bar between the Patterns and Words boxes → Words box height (--words-h);
//    the Patterns box takes whatever height is left.
// Sizes are remembered per browser; double-click a handle to reset it.

const WIDTH_KEY  = 'cvc.sidebarWidth';
const WORDS_KEY  = 'cvc.wordsHeight';
const MIN_WIDTH  = 300;
const MIN_MAIN   = 320;   // always leave this much for the worksheet preview
const MIN_WORDS  = 90;
const MIN_PATTERNS = 120;

function load(key) {
  try { const v = parseFloat(localStorage.getItem(key)); return Number.isFinite(v) ? v : null; }
  catch { return null; }
}
function save(key, v) {
  try { v == null ? localStorage.removeItem(key) : localStorage.setItem(key, String(Math.round(v))); }
  catch { /* storage blocked — size just won't persist */ }
}

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

// Pointer-capture drag; onMove gets the pointer delta from drag start.
function makeDraggable(handle, bodyClass, onStart, onMove, onEnd) {
  handle.addEventListener('pointerdown', ev => {
    if (ev.button !== 0) return;
    ev.preventDefault();
    handle.setPointerCapture(ev.pointerId);
    const x0 = ev.clientX, y0 = ev.clientY;
    onStart();
    handle.classList.add('dragging');
    document.body.classList.add(bodyClass);

    const move = e => onMove(e.clientX - x0, e.clientY - y0);
    const up = () => {
      handle.removeEventListener('pointermove', move);
      handle.removeEventListener('pointerup', up);
      handle.removeEventListener('pointercancel', up);
      handle.classList.remove('dragging');
      document.body.classList.remove(bodyClass);
      onEnd();
    };
    handle.addEventListener('pointermove', move);
    handle.addEventListener('pointerup', up);
    handle.addEventListener('pointercancel', up);
  });
}

export function initSidebarResize() {
  const root      = document.documentElement;
  const sidebar   = document.getElementById('sidebar');
  const edge      = document.getElementById('sidebar-resize-handle');
  const split     = document.getElementById('split-handle');
  const wordsWrap = document.getElementById('word-list-wrap');
  const patWrap   = document.getElementById('pattern-selector-wrap');
  if (!sidebar || !edge || !split || !wordsWrap || !patWrap) return;

  // ── Width ──────────────────────────────────────────────────────────────────
  const maxWidth = () => Math.max(MIN_WIDTH, window.innerWidth - MIN_MAIN);
  const setWidth = w => root.style.setProperty('--sidebar-w', `${clamp(w, MIN_WIDTH, maxWidth())}px`);

  const savedW = load(WIDTH_KEY);
  if (savedW != null) setWidth(savedW);

  let w0 = 0;
  makeDraggable(edge, 'resizing-col',
    () => { w0 = sidebar.getBoundingClientRect().width; },
    dx => setWidth(w0 + dx),
    () => save(WIDTH_KEY, sidebar.getBoundingClientRect().width));
  edge.addEventListener('dblclick', () => { root.style.removeProperty('--sidebar-w'); save(WIDTH_KEY, null); });

  // ── Words-box height ───────────────────────────────────────────────────────
  // Max = current words height + whatever the Patterns box can give up.
  let h0 = 0, hMax = 0;
  const setWords = h => root.style.setProperty('--words-h', `${clamp(h, MIN_WORDS, Math.max(MIN_WORDS, hMax))}px`);

  const savedH = load(WORDS_KEY);
  if (savedH != null) { hMax = savedH; setWords(savedH); }

  makeDraggable(split, 'resizing-row',
    () => {
      h0   = wordsWrap.getBoundingClientRect().height;
      hMax = h0 + patWrap.getBoundingClientRect().height - MIN_PATTERNS;
    },
    (_dx, dy) => setWords(h0 - dy),   // drag up → Words box grows
    () => save(WORDS_KEY, wordsWrap.getBoundingClientRect().height));
  split.addEventListener('dblclick', () => { root.style.removeProperty('--words-h'); save(WORDS_KEY, null); });

  // Keep a saved width sane if the window gets smaller.
  window.addEventListener('resize', () => {
    if (root.style.getPropertyValue('--sidebar-w')) setWidth(sidebar.getBoundingClientRect().width);
  });
}

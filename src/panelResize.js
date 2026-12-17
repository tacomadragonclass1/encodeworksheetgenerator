// Drag-to-resize for the two side panels.
// Each .edge-handle[data-panel] sits on the panel's inner edge; dragging it
// sets --left-w / --right-w. Sizes are remembered per browser; double-click a
// handle to reset. The middle always keeps MIN_STAGE px for the sheet.

const MIN_PANEL = 240;
const MAX_PANEL = 640;
const MIN_STAGE = 360;

const PANELS = {
  left:  { el: 'left-panel',  cssVar: '--left-w',  key: 'cvc.leftWidth',  dir: +1 },
  right: { el: 'right-panel', cssVar: '--right-w', key: 'cvc.rightWidth', dir: -1 },
};

function load(key) {
  try { const v = parseFloat(localStorage.getItem(key)); return Number.isFinite(v) ? v : null; }
  catch { return null; }
}
function save(key, v) {
  try { v == null ? localStorage.removeItem(key) : localStorage.setItem(key, String(Math.round(v))); }
  catch { /* storage blocked — size just won't persist */ }
}

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

export function initPanelResize() {
  const root = document.documentElement;
  const width = name => document.getElementById(PANELS[name].el)?.getBoundingClientRect().width || 0;

  // Largest this panel may be without squeezing the middle below MIN_STAGE.
  const maxFor = name => {
    const other = name === 'left' ? 'right' : 'left';
    const room  = window.innerWidth - width(other) - MIN_STAGE;
    return Math.max(MIN_PANEL, Math.min(MAX_PANEL, room));
  };
  const setWidth = (name, w) =>
    root.style.setProperty(PANELS[name].cssVar, `${clamp(w, MIN_PANEL, maxFor(name))}px`);

  for (const name of Object.keys(PANELS)) {
    const saved = load(PANELS[name].key);
    if (saved != null) setWidth(name, saved);
  }

  for (const handle of document.querySelectorAll('.edge-handle[data-panel]')) {
    const name = handle.dataset.panel;
    const cfg  = PANELS[name];
    if (!cfg) continue;

    handle.addEventListener('pointerdown', ev => {
      if (ev.button !== 0) return;
      ev.preventDefault();
      handle.setPointerCapture(ev.pointerId);
      const x0 = ev.clientX;
      const w0 = width(name);
      handle.classList.add('dragging');
      document.body.classList.add('resizing-col');

      const move = e => setWidth(name, w0 + cfg.dir * (e.clientX - x0));
      const up = () => {
        handle.removeEventListener('pointermove', move);
        handle.removeEventListener('pointerup', up);
        handle.removeEventListener('pointercancel', up);
        handle.classList.remove('dragging');
        document.body.classList.remove('resizing-col');
        save(cfg.key, width(name));
      };
      handle.addEventListener('pointermove', move);
      handle.addEventListener('pointerup', up);
      handle.addEventListener('pointercancel', up);
    });

    handle.addEventListener('dblclick', () => {
      root.style.removeProperty(cfg.cssVar);
      save(cfg.key, null);
    });
  }

  // A saved width can be too big for a smaller window: re-clamp on resize.
  window.addEventListener('resize', () => {
    for (const name of Object.keys(PANELS)) {
      if (root.style.getPropertyValue(PANELS[name].cssVar)) setWidth(name, width(name));
    }
  });
}

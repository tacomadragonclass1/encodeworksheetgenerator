# Phonics Worksheet Generator

Generates screenshot-ready phonics encoding problems for classroom worksheets.
Matches the layout of the provided `.docx` templates exactly.

---

## First-time setup

The clipart images and data are extracted from the Word documents in `../assets/` and `../paradigm documents/`.
You only need to run this once (or again if the source `.docx` files change).

```bash
# From the worksheetgenerator/ folder:
python3 -m venv /tmp/wsg_env
/tmp/wsg_env/bin/pip install python-docx
/tmp/wsg_env/bin/python3 scripts/extract_assets.py
```

This will:
- Extract all 291 clipart images → `public/images/`
- Generate `src/data/phonicsData.js` with all 96 phonics patterns

---

## Running locally

Open `index.html` (the landing page) with VS Code Live Server, or run:

```bash
python3 -m http.server 8000
```
then visit `http://localhost:8000`.

> **Why a server?** The app uses ES modules (`type="module"`), which browsers block when opened as `file://`. A local HTTP server fixes this.

---

## How to use (`cvc.html`)

Three columns: **sounds** on the left, the **sheet** in the middle, **type, words and output** on the right.

1. **Sounds** — pick a category tab (CVC, CVCe, blends, vowel teams), then click patterns.
   CVC also has *Same onset / Same ending*. Everything picked shows as chips (× to remove).
2. **Worksheet type** — Encode, Decode, or one missing sound (Onset / Vowel / Final).
3. **Words** — check up to 10 (one row each, in the order checked). *Random* fills 10, pictured words first.
4. The sheet updates live. **Fit** scales it to the window (and to browser zoom); **100%** is actual size.
5. **Copy image** puts a full-resolution PNG (2×) on the clipboard — paste into your document.
   *Download PNG* saves it instead. Decode adds *Shuffle pictures*.

Drag either side panel's inner edge to resize it (double-click to reset). Sizes are remembered per browser.
**⚙ Developer** (top right) is the add-missing-clipart tool.

The image export uses `public/vendor/html-to-image.js` (html-to-image 1.11.11, MIT), vendored so it
works on school networks that block CDNs.

---

## Sound box rules

| Grapheme type | Box width | Box colour |
|---|---|---|
| Regular consonant | 1× | Light gray |
| Regular vowel (a, e, i, o, u) | 1× | Off-white |
| Consonant digraph (ch, sh, th, wh, ck, ng, nk, qu) | 2× | Light gray |
| Vowel team (ai, ee, oa, etc.) | 2× | Off-white |
| R-controlled vowel (ar, er, ir, or, ur) | 2× | Off-white |

---

## Sight Word Jar Generator (`sightwordjar.html`)

Layout, fonts (KG Red Hands in the jar, KG Primary Dots for tracing) and box
positions come from `sight word jar2.docx`; white space above and below is cropped.

1. **Target words** — two; each is traced on the right and hidden 3–6 times in the jar.
2. **Decoy words** — 2–5; repeated as needed so the jar looks full.
3. **Student names** — paste the class list. 20 boxes (3 in the lid, 17 in the body);
   short lists repeat names to fill, longer lists get one box each. First letters are capitalized.
4. **Generate Jar** — every click reshuffles positions, tilt and name sizes. Screenshot the white area.

`src/sightwordjar/jarMask.js` (where words may go) and `public/sightwordjar/jar.svg`
(traced from the template's jar picture) are generated — regenerate both if the jar art changes.

---

## Project structure

```
worksheetgenerator/
├── index.html              Landing page — links to each worksheet maker
├── cvc.html                CVC Worksheet Maker
├── sightwordjar.html       Sight Word Jar Generator (src/sightwordjar/, public/sightwordjar/)
├── styles/main.css         All styling
├── src/
│   ├── app.js              UI logic and worksheet renderer
│   ├── phonicsUtils.js     Grapheme splitter
│   └── data/
│       └── phonicsData.js  Generated — do not edit by hand
├── public/
│   ├── images/             Extracted clipart + writing lines graphic
│   └── fonts/              KG Primary Dots font
├── scripts/
│   └── extract_assets.py  One-time data extraction script
└── README.md
```

---

## GitHub Pages deployment

1. Push the entire `worksheetgenerator/` folder to a public GitHub repo
2. Enable Pages in repo Settings → Pages → Source: `main` branch, `/ (root)`
3. Visit the Pages URL — no build step needed

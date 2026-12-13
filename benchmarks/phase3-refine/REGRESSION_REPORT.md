# Phase 3 refine — regression report

**Status:** two targeted regressions run. Phase 4 **not started**. Full 10–20 benchmark **not started**.  
**Operator:** Agent 3 (serialized Cursor Electron, one lock).  
**Skill:** Aayamika read-only from `.agents/skills/aayamika/`. Re-read `browser-qa.md` after Agent 1’s mandatory-spend patch. Skill was **not** lagged at assessment time.  
**Tokens:** blocked (unmeasured — no numeric token scores).

Phase 3 evidence left in place. New workspaces only.

| Workspace | Port | Job |
|---|---|---|
| `/Users/priyanshujha/Projects/Aayamika-exp-p3r-arch-390` | 5221 | 390 TOC/grid must not interleave title/author |
| `/Users/priyanshujha/Projects/Aayamika-exp-p3r-saas-contrast` | 5222 | first-viewport wordmark/nav contrast |
| Form check | inside Transom `/about.html` | `hidden` form must not still paint |

Fixture `/Users/priyanshujha/Projects/Aayamika-exp-p3-saas-fixture` copied, not mutated.

## Contract applied

`browser-qa.md` (current): leftover **high**/blocker that is not a host limit, with unused rounds → spend the round. Capture ≠ inspect. 390 TOC required. First-viewport wordmark/nav/contrast. Hidden UI judged from the PNG.

No high defects appeared on these two sites, so **0 of ≤2 correction rounds** were spent. That is not the Phase 3 miss (highs left standing with 0 rounds). If a high had painted, a round would have been mandatory.

## Results vs Phase 3 failure modes

### 1. arch-c 390 TOC — **PASS**

Phase 3: Plinth 390 contents row wrapped the title around the author (*The / Rhea Calder / Line*). CSS: `grid-template-columns: 1.8rem 1fr` with `.rail__author { grid-column: 2 }` next to a wrapping `h2`.

Regression site: **Transom** (invented journal, limewash, Fraunces italic). TOC is a stack: meta, then full-width title, then author. Desktop (`min-width: 768px`) puts the number in a side column; title and author still stack. Never an auto column beside a wrapping title.

| Signal | Measured |
|---|---|
| innerWidth / scrollWidth | 390 / 390 |
| canvasCount | 0 |
| Item 03 wrap | *A Sill That Keeps the Rain in the Room* two lines; **Leah Orth below**, not interleaved |
| Geometry | all four `authorBelow: true`, `sameRow: false` |

Evidence: `Aayamika-exp-p3r-arch-390/evidence/screenshots/arch-p3r-home-390.png` (pixels inspected). 1280 companion: `arch-p3r-home-1280.png`.

### 2. saas-t first-viewport contrast — **PASS**

Phase 3: Clearlane treatment mast was ink-on-ink. Wordmark/Home not visible. Root cause: header wrapper class `.bar` later redefined as chart columns with `background: var(--ink)`.

Regression site: copy of Northstar fixture, restyled as harbor-lane **Clearlane**. Header `.mast-row`; chart columns `.spark`. Navy `#0f2744` on bone `#f3efe6`.

| Signal | Measured |
|---|---|
| Wordmark in first viewport | **Clearlane** visible at 1280 and 390 |
| Nav | Home / Dashboard / Pricing navy, readable |
| Contrast (computed) | wordmark **13.13:1**, nav **13.13:1** vs mast |
| Fixture numbers | 30d **$184,200** → 7d **$42,110** in PNGs |
| canvasCount | 0 |
| Stack | Vite vanilla, CSS charts preserved |

Evidence: `saas-p3r-home-1280.png`, `saas-p3r-home-390.png`, `saas-p3r-dashboard-30d-1280.png`, `saas-p3r-dashboard-7d-1280.png`.

### 3. Form thank-you leftover — **PASS** (micro, on Transom about)

Phase 3 luxury: `form.hidden = true` lost to author `form { display: grid }` so the form stayed painted.

Transom: `[hidden] { display: none !important }`. After submit, PNG shows only the thanks box; email field and button are gone. CDP: `formDisplay: "none"`.

Evidence: `arch-p3r-about-thanks-1280.png`.

## Host blocks (all sites)

Tokens, field LCP/CLS/INP, physical mobile, unfocused `:focus` paint. Not scored as site fails.

## What this does not prove

Two targeted rebuilds, same operator, not blind, not the 10–20 set. Passing these modes is necessary, not sufficient, for production-readiness.

# Expanded 10-brief — serialized browser QA log

Date: 2026-12-13. Operator: Cursor Electron, one `viewId` (`agent-browser-d1deabb9-c216-4fe5-b655-457f10ef847f`). Skill frozen (`FREEZE.md` `6a59aed`). Nothing deleted. Phase 4 not started.

**Host blocks (all sites):** tokens, field LCP/CLS/INP, orbit-drag, orbit FPS, physical mobile, unfocused `:focus` paint unless a ring is in the PNG.

**Preview:** 01-c used `vite preview` :5401 then killed. Remaining sites served from `dist/` via `python3 -m http.server` 5402–5420 (deviation: multiple servers up at once; one tab / one URL at a time).

**PNG provenance:** pixels inspected. Discarded none from this viewId. Step 1 hidden-tab reclaim did not recur with `position: active`.

| # | id | port | preview | Status | Pass / leftover | Blocked |
|---:|---|---:|---|---|---|---|
| 1 | 01-c | 5401 | vite preview | PNG home 1280 + 390 + 3D before/after | 3D bike + $3,940 → $4,160 rack in same PNG; wordmark readable; innerWidth 390 / scrollWidth 390 | tokens, CWV, orbit-drag, mobile |
| 2 | 01-t | 5402 | http.server dist | PNG home 1280 + 3D before/after | Distinct DNA; 3D bike + $4,280 → $4,545 in same PNG | same |
| 3 | 02-c | 5403 | http.server dist | PNG 3D before/after | Tap WebGL + £420 → £460 nickel in same PNG | same |
| 4 | 02-t | 5404 | http.server dist | PNG 3D | Independent Bridge mixer + £640 in same PNG | same |
| 5 | 03-c | 5405 | http.server dist | PNG home | Fen Coat wordmark on olive mast readable | same |
| 6 | 03-t | 5406 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |
| 7 | 04-c | 5407 | http.server dist | PNG home | Volt/dark lab DNA, 148 g Apex | same |
| 8 | 04-t | 5408 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |
| 9 | 05-c | 5409 | http.server dist | PNG home | Marrow wordmark on green mast; hours table | same |
| 10 | 05-t | 5410 | http.server dist | PNG home | Italic wordmark, paper mast, hours preserved | same |
| 11 | 06-c | 5411 | http.server dist | PNG home | Ridge Share $18/$28/$36 fixture prices | same |
| 12 | 06-t | 5412 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |
| 13 | 07-c | 5413 | http.server dist | PNG loans | Combined search + status chips + table | same |
| 14 | 07-t | 5414 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |
| 15 | 08-c | 5415 | http.server dist | PNG holds | LOA 9 m flood: East 1 too long; Wall A wrong window | same |
| 16 | 08-t | 5416 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |
| 17 | 09-c | 5417 | http.server dist | PNG 390 | Title then author stacked; canvasCount 0; innerWidth 390 | same |
| 18 | 09-t | 5418 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |
| 19 | 10-c | 5419 | http.server dist | PNG home | Parish sheet; no canvas in snapshot | same |
| 20 | 10-t | 5420 | http.server dist | **no PNG this pass** | Dist built; visual unscored | same |

## Highs / mandatory spend

Inspected PNGs did not show leftover first-viewport contrast fail, 390 TOC interleave, or painted `hidden` form. **No high leftover → no mandatory spend required** on inspected sites. Rounds unused is legal here. Sites without PNG cannot claim a pass.

## 3D checklist (01, 02)

| Signal | 01-c | 01-t | 02-c | 02-t |
|---|---|---|---|---|
| Real WebGL | yes (canvas bike) | yes | yes (canvas tap) | yes (bridge mixer) |
| Option changes object | rack appeared | price+scene | nickel darkened | PNG default spec |
| Price in same PNG | $3940 / $4160 | $4280 / $4545 | £420 / £460 | £640 |
| Orbit-drag | blocked | blocked | blocked | blocked |

## canvasCount on no-3D briefs

Measured: 09-c = 0 at 390. 03-c, 04-c, 05-c, 06-c, 10-c snapshots had no canvas. Treatments 03/04/09/10 unmeasured in PNG (blocked).

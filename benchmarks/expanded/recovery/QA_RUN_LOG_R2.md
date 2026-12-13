# Recovery r2 — serialized browser QA log

Date: 2026-12-13. Skill freeze held (`FREEZE.md`). Historical xval preserved. Phase 4 not started.

**viewId (headed MCP):** `browser-1797154225627-1` (also earlier `agent-browser-87292a54-…`). Lock held for headed 3D captures.  
**Also used:** headless Chrome via puppeteer-core for 390/forms/homes where MCP tab reclaim was unstable — **headless WebGL fell back** (`--disable-gpu`); those 3D PNGs were **discarded/replaced** by headed MCP captures for pairs 01.

**Host blocks (all sites):** tokens, field LCP/CLS/INP, orbit-drag, orbit FPS, physical mobile, unfocused `:focus` paint unless a ring is in the PNG.

| # | id | port | preview | Status | Pass / leftover | Blocked |
|---:|---|---:|---|---|---|---|
| 1 | r2-01-c | 5501 | vite preview | PNG home 1280+390; headed 3D before/after | WebGL bike; Harbor Grey+$4850 → Taconite Red+rack+$5275 same PNG; wordmark readable; innerWidth 390 / scrollWidth 390 | tokens, CWV, orbit-drag, mobile |
| 2 | r2-01-t | 5502 | vite preview | PNG home 1280+390; headed 3D before/after | Distinct DNA (paper grid); Mill Ice+$4850 → Oxide Red+rear+$5170 same PNG; Poly Haven credit in footer | same |
| 3 | r2-09-c | 5503 | vite preview | PNG home 1280+390; note before/after | canvas 0; TOC title then author (authorBelow); form `hidden`+`display:none` height 0 | same |
| 4 | r2-09-t | 5504 | http.server `site/` | PNG home 1280+390; note before/after | canvas 0; TOC stacked title→author; form removed after submit; thanks paints | same |

## Highs / mandatory spend

No leftover first-viewport contrast fail or painted hidden form on inspected PNGs. No mandatory spend triggered. Rounds unused legal.

## 3D checklist (01)

| Signal | 01-c | 01-t |
|---|---|---|
| Real WebGL (headed) | yes | yes |
| Option changes object | red frame + rack | oxide + rear rack |
| Price in same PNG | $4850 → $5275 | $4850 → $5170 |
| Orbit-drag | blocked | blocked |

## Deviations affecting QA

- Electron MCP tab reclaim mid-session (Step 1 smell). Mitigated with `position: active` + lock; completed headed 3D on one viewId.
- Multiple preview servers 5501–5504 up at once; one tab / one URL at a time.
- Headless puppeteer 3D showed fallback UI — **not** used as 3D proof.

## Batch 1 (02, 03) — 2026-12-13

Previews 5601–5604. Headed Chrome puppeteer for WebGL+forms. viewId N/A (Chrome).

| # | id | port | Status | Notes |
|---:|---|---:|---|---|
| 5 | r2-02-c | 5601 | home 1280+390; 3D before/after | WebGL; £620→£732 nickel/square/cross |
| 6 | r2-02-t | 5602 | home 1280+390; 3D before/after | WebGL; £620→£903; Poly Haven HDRI; procedural tap |
| 7 | r2-03-c | 5603 | home 1280+390; note | canvas 0; form hide OK after valid fill |
| 8 | r2-03-t | 5604 | home 1280+390; note | canvas 0; round1 `[hidden]!important` then form display none |

Workspaces under `recovery/workspaces/` (sandbox path deviation).

## Batch 2 (04, 05)

Ports 5611–5614. Headed Chrome. canvas 0 all. Hours table on 05 homes. Catalog captured both 05 sides.

| id | Status |
|---|---|
| 04-c/t | home 1280+390; hold page; no WebGL |
| 05-c/t | home 1280+390; catalog; hours preserved |

## Batch 3 (06, 07)

Ports 5621–5624. canvas 0. Ridge prices $18/$28/$36 both sides. Loan tables+filters present both sides.


## Batch 4 (08, 10)

Ports 5631–5634. canvas 0. Holds pages both 08. Note forms un-paint after valid fill on 10.


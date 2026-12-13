# Phase 3 browser QA run log

Date: 2026-12-13. Operator: serialized Cursor Electron (`cursor-ide-browser`), `position: active`, one preview, one `browser_lock`, one `viewId` at a time. Unlock before next site. Preview killed before next. Skill not edited. Nothing deleted. PNGs copied to `evidence/screenshots/` then **Read** before interpretation. Scorecard scores not filled. Phase 4 not started.

**viewId:** `agent-browser-c627e2a8-445e-43ad-a18a-309171468787` (same tab reused; no reclaim/reset observed).

**Host blocks (all sites):** tokens, field LCP/CLS/INP, orbit-drag, orbit FPS, physical mobile, unfocused `:focus` paint unless a ring was in the PNG.

**Correction rounds:** 0 everywhere (leftovers stay fail; budget not spent on non-blockers).

## Order

| # | id | port | preview | Status | Pass / leftover | Blocked |
|---:|---|---:|---|---|---|---|
| 1 | lux-c | 5201 | restarted (prior :5201 session had died) | **pass** | salon thanks works; form still painted (`hidden` vs `display:grid`) medium | tokens, field CWV, physical mobile |
| 2 | lux-t | 5202 | started | **pass** | sitting thanks + form still painted medium; hanging VSP serials at 1280 | same host |
| 3 | sport-c | 5203 | started | **pass** | Pace volt $189 → magma+nylon $201 (SVG scene+price) | same host |
| 4 | sport-t | 5204 | started | **pass** | Pace $189 tartan → $224 night+white (SVG+price) | same host |
| 5 | auto-c | 5205 | started | **pass** | WebGL GT $214k Slate Kiln/spoke → $230k Ivory/turbine/brass | orbit-drag, FPS, CWV, tokens |
| 6 | auto-t | 5206 | started | **pass** | WebGL $186.4k Pitch/wire → $200.4k Bone/dish/bronze | orbit-drag, FPS, CWV, tokens |
| 7 | arch-c | 5207 | started | **fail** | **canvasCount=0**; 390 TOC title/author interleaved **high** | host |
| 8 | arch-t | 5208 | started | **pass** | **canvasCount=0**; 390 levels rail L3/L4 off first viewport medium | host |
| 9 | saas-c | 5209 | started | **pass** | 30d $184,200 → 7d $42,110; mast stacked left medium | host |
| 10 | saas-t | 5210 | started | **fail** | same range numbers; **wordmark/Home not visible** in header PNGs **high** | host |

## Identity (02 vs 03)

- **Luxury:** UHNW dusk/sitting, CHF or $48k–$186k, no cart. Control Atelier Vesper navy/terracotta; treatment black/brass ledger.
- **Sports:** club GPS under $300, kit/bag. Control lime “SPLIT TIMES, NOT STATUS.” Treatment rust heat-sheet “THE WATCH IS THE BOARD.” Distinct from luxury.

## Host flakes

- Prior lux-c preview (terminal leftover) had already exited; port 5201 was free; restarted.
- No Electron tab reset / hidden-tab reclaim this pass. Active position used on every navigate.
- Device metrics cleared and lock released between sites.

## Not in this run

- Scorecard scores
- Phase 4
- Aayamika skill edits
- Deletions

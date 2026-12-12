# Phase 2 report — skill stabilization (not a 3–5 brief pilot)

Date: 2026-12-12. Reviewer is the implementing session. **This is not Phase 3. One skill run per slice is not general effectiveness.**

Phase 1 pair: `benchmarks/phase1/PHASE1_REPORT.md`. Control and treatment originals were not overwritten.

---

## 1. What changed in the skill repo

| Commit | What |
|---|---|
| `ae5bced` | 3D stack walk: greenfield → vanilla three.js, not R3F by default |
| `e5222c1` / `0b574af` | Registry miss → live search or procedural |
| `831335d` | Browser QA: serialize lock, inspect PNGs, Electron orbit/focus |
| `3e08525` | Perf/token measurement limits (`perf-tokens.md`) |
| `0e6ae35` | Shrunk `SKILL.md` |
| **`c754a6b`** (this session) | `skill-regression.md` greenfield row matched the walk (stop at vanilla three.js; React+R3F only if React already exists) |

No ranking, DB, MCP, or backend. No Phase 3 briefs.

---

## 2. Experiments (sites live **outside** this repo)

| | A no-3D | B redesign | C functional 3D |
|---|---|---|---|
| Path | `/Users/priyanshujha/Projects/Aayamika-exp-p2-no3d` | `/Users/priyanshujha/Projects/Aayamika-exp-p2-redesign` | `/Users/priyanshujha/Projects/Aayamika-exp-p2-3d` |
| Brief | Offcut furniture **essay journal**, no 3D | Copy of **control** Atelier Lane, restyle | Stile: **one** floor lamp |
| Skill | ON; **skipped** `three-d.md` | ON; existing stack wins | ON; walk → vanilla three.js |
| Run | `npm i && npm run preview` → `:5180` | same → `:5181` | same → `:5182` |

**Do not use** `/Users/priyanshujha/Projects/Aayamika-exp-control` or `…-treatment` except as the B copy source (control kept intact).

Browser QA: **one** `browser_lock` at a time. Phase 1 Electron limits still hold: filename ≠ pixels; canvas `browser_drag` refused; unfocused `:focus` blocked; do not invent tokens / INP / field CWV.

---

## 3. Before / after (bytes)

`npm run build` Vite gzip. Lab only.

| Site | JS raw | JS gzip | CSS gzip | Notes |
|---|---:|---:|---:|---|
| Phase 1 control (vanilla three) | 496.63 kB | 125.32 kB | 1.95 kB | `perf-tokens.md` |
| Phase 1 treatment (R3F) | 1029.42 kB | 286.94 kB | 2.88 kB | same file |
| **A Offcut** | 0.88 kB (about.js) | 0.50 kB | 1.42 kB | **no three.js** |
| **B redesign** | 496.95 kB | 125.40 kB | 1.88 kB | same stack as control |
| **C Stile** | 493.17 kB | 123.98 kB | 1.23 kB | vanilla three.js |

A proves the skip path: no WebGL bundle. B/C stay in the control-sized three.js band, not the R3F megabyte.

Tokens: **blocked** (no host counter). INP / orbit FPS / physical GPU / field LCP: **blocked**.

---

## 4. QA — verified vs blocked (pixels inspected)

### A — Offcut (`canvasCount=0`)

Verified: home issue-rail, essay, about; subscribe note; no `<canvas>` / no `THREE`; overflowX 0 at 390.

Blocked: keyboard-focus ring (unfocused Electron). Wide PNG cropped nav while `innerWidth=1920` — host letterbox, not overflow.

Correction 1: drop-cap selector (`p:first-of-type` hit byline). Reinspected `essay-1280-r1.png`.

### B — Atelier Lane redesign (copy of control)

Verified: indigo dye-house home; lot list (no CSS blobs); Lane Sofa WebGL; linen **$4,180** → moss velvet **$4,460** in `product-velvet-4460.png` (scene + price); “Look from left” camera change; Harbor **$2,240** with no sofa in pixels.

Blocked: `browser_drag` orbit (buttons used instead); focus ring; tokens/INP.

Honesty: first velvet-click PNG was still linen **$4,180** — discarded. A11y had already moved. Pixels win.

Correction 1: `autoRotate` off (it fought before/after). Three-seat chip still cramped (medium leftover).

### C — Stile lamp (greenfield)

Verified: real WebGL lamp (not CSS 3D); flax **$890** → terracotta **$1,050** → 150 cm **$1,160**; look-from-left; bag line item matches.

Registry: no floor-lamp SKU. Live Poly Haven lamps were industrial desk/pipe (wrong object / stock-demo). Procedural cylinders. `procedural-geometry` path.

Blocked: drag orbit, focus PNG, tokens/INP. Add-to-bag updated count; HTTP navigation to bag was completed manually in this host.

Corrections 2: camera framing on height change. Shade rim still kisses the top of the stage (`stile-150cm-r2.png`). Budget stopped.

---

## 5. Unresolved

1. Host still cannot prove orbit-**drag**, stylesheet `:focus` paint, INP, field CWV, or agent tokens.
2. Shared Electron tab set: serialize locks or contaminate captures (Phase 1).
3. Procedural furniture/lamps remain stand-ins, not scanned SKUs.
4. B Harbor: configurator nodes stay in the a11y tree while `hidden` (pixels OK).
5. C: 150 cm lamp still slightly clipped; bag click did not always navigate in Electron.
6. Skill regression checklist is static — not an automated test.

---

## 6. Scorecard (diagnostic, not a 10–20 bar)

| Slice | 3D routing | Identity ≠ template | Function | QA honesty | Bytes vs R3F |
|---|---|---|---|---|---|
| A no-3D | skip three-d / no canvas | Offcut folio | essays + form | pass / focus blocked | tiny |
| B redesign | existing three.js kept | indigo lots | sofa groups + price | velvet PNG inspected | ~125 kB gz |
| C 3D | vanilla three.js | limewash spec | 3 groups + bag | framing leftover | ~124 kB gz |

---

## 7. Readiness for Phase 3 (3–5 brief pilot)

**Yes, with gaps — start the small pilot; do not claim general effectiveness.**

Ready enough:

- Greenfield no-3D, redesign-with-existing-stack, and greenfield vanilla-3D all ran under the current skill.
- R3F is no longer the greenfield default (bytes match control, not treatment).
- Registry miss is documented and was used (procedural lamp).
- QA protocol names Electron holes instead of scoring the host.

Still required **in the Phase 3 protocol** (not more skill philosophy):

- Same model/tools/effort ceiling; serialize browser QA.
- Keep tokens / INP / drag-orbit / field CWV **blocked** unless a new tool produces them.
- Blind pairwise where practical; do not reuse these three sites as the control side.
- Include at least: no-3D, redesign, functional 3D, plus two more (same-industry vs different-industry as the set allows).

**Stop here. Do not run Phase 3 in this session.**

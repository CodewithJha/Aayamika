# Browser QA checklist — Phase 1 furniture pair

Contract: `docs/BROWSER_QA.md` and `.agents/skills/aayamika/references/browser-qa.md`. A build that passes static checks is not done. Serve the site over HTTP. Record the six capabilities **separately**.

Status values: `pass` | `fail` | `blocked` | `not-applicable`.  
Severity: `blocker` | `high` | `medium` | `low`.

**Capture ≠ inspect. Round cap ≠ pass.** Unresolved blocker/high never becomes `pass` because the round budget ended.

This file is self-contained for control agents (no skill loaded).

## Serialize (hard)

One browser lock, one `viewId`, one site at a time. `browser_tabs` list → lock → work → unlock. Do not assume parallel MCP is safe. Phase 1 ran 5173 and 5174 together; an accidental lock of the other tab is contamination — discard those captures.

## Evidence provenance (hard)

Filename is a claim. **Open the PNG** before trusting `interpretation.md` or a gate row.

Phase 1 control `evidence/screenshots/product-laptop-option-velvet.png` is **Natural linen, $4,180**, linen chip selected — not moss velvet. The interpreter note for that filename was wrong. Velvet proof: `product-laptop-option-after.png` (moss three-seat, steel, $5,200) and `product-laptop-reduced-motion-velvet.png` (moss two-seat, $4,460).

- Pixels win over the filename. Rename or annotate; do not rubber-stamp.
- Stale evidence: if the PNG predates the last change to that route/state, recapture.
- Before/after must show the claimed state in the scene **and** the price/summary in the same image.

## Viewports (Proposed defaults)

| Profile | CSS viewport |
|---|---:|
| Mobile | 390 × 844 |
| Tablet portrait | 768 × 1024 |
| Laptop | 1280 × 800 |
| Large desktop | 1440 × 900 |

A viewport preset does not emulate GPU capability. Label real-device hardware as unverified unless a physical device was used.

Cursor screenshots often sit in a ~1280-wide chrome while `innerWidth` matches emulation. Judge stacking/clipping, not PNG width.

## Six capabilities (do not collapse)

| # | Capability | Pass means | Fail / blocked means |
|---|---|---|---|
| 1 | **Browser execution** | A real browser loaded the delivered HTTP route | Tools missing → `blocked` (not a silent skip) |
| 2 | **Automated functional checks** | DOM, console, network, a11y, expected-state assertions ran | Host cannot automate → `blocked`; still do visual/manual checks |
| 3 | **Screenshot capture** | Named pixels saved for states/viewports | No images → visual interpretation `blocked` |
| 4 | **Visual interpretation** | A person or vision-capable model **judged those pixels** (not the filename) | Capture without judgment, or judgment that ignores the PNG → not inspected |
| 5 | **Interaction / animation** | Journeys, option changes, 3D state, reduced motion observed | Timing unverifiable → mark choreography `blocked`; still test state endpoints |
| 6 | **Performance + correction/reinspection** | Measurements recorded; fixes retested | Numbers without environment are incomplete; un-retested fixes stay open |

## Host limits — Cursor Electron (`cursor-ide-browser`)

Host limits, not site proofs. Do not burn a correction round on them.

| Action | What happens | Required result |
|---|---|---|
| Canvas orbit via `browser_drag` | Refused (not HTML5-draggable). CDP `Input.*` denied. | Fallbacks: on-page orbit/reset **buttons**; keyboard camera if documented; else **`blocked`** with the refusal quoted. Auto-rotate stills are not a drag pass unless two angles are visible and labeled incidental. |
| Keyboard `:focus` paint | Unfocused Electron webview often does not paint stylesheet `:focus`. Inline outline may still paint (`home-1280-focus-r2.png`). a11y `focused` ≠ a ring. | Visible-focus `blocked` unless the ring is in the **PNG**. Treatment round 2 did not prove stylesheet `:focus`. |
| Parallel sessions | Shared MCP browser; one lock. | Serialize. Pin `viewId`. |

Orbit FPS, physical mobile GPU, field CWV: `blocked` unless produced.

## Gates

Copy each row into `evidence/qa/` (markdown or JSON). Fields: `id, gate, route, viewport, status, severity, observed, expected, evidencePaths, environment, correctionRound, retestOf, notes`.

### A — Startup and loading

- [ ] Home, collection, product, bag load over HTTP to a meaningful ready state
- [ ] Critical text and controls appear **without** depending on the 3D scene
- [ ] Failed document/script/style/font/model/texture requests recorded
- [ ] Loading and error fallbacks exercised when practical

### B — Console and runtime

- [ ] Uncaught exceptions and rejected promises captured
- [ ] Hydration, WebGL shader/compile, context loss, decoder failures treated as findings
- [ ] Logs segmented per route so stale errors are not misattributed
- [ ] Ignored warnings have a written reason

### C — Responsive layout (every viewport)

- [ ] Header, nav, hero, sections, product options, canvas, footer, overlays inspected
- [ ] No horizontal overflow; no clipped critical text; no off-screen primary controls
- [ ] Touch targets practical on mobile; line lengths readable
- [ ] Layout transforms on small viewports rather than only shrinking desktop

### D — Interactions and accessibility

- [ ] Nav: home → collection → Lane Sofa → configure → add to bag → bag
- [ ] Keyboard order and visible focus through nav, options, add-to-bag — **PNG of the ring**, or `blocked`
- [ ] Options usable without hover-only disclosure
- [ ] Reduced motion: content complete; configuration understandable
- [ ] Canvas has accessible name; current configuration has a semantic text alternative
- [ ] Contrast of text/controls checked qualitatively (and measured if tools exist)

### E — Visual quality (interpretation, not capture)

- [ ] Composition, hierarchy, typography, materials, brand coherence judged from **opened PNGs**
- [ ] Furniture-maker identity vs generic AI landing patterns noted
- [ ] Alignment, spacing, font loading, image crops, cross-page consistency
- [ ] Interpreter named: `human` | `vision-model` | `blocked`
- [ ] Each cited filename’s pixels match the claimed state (see provenance)

### F — 3D (presence of `<canvas>` is not a pass)

- [ ] Canvas nonzero size in the intended layer
- [ ] Frame has meaningful non-background pixels
- [ ] Camera, lighting, materials, geometry appropriate to a sofa configurator
- [ ] **Option change alters scene state** (before/after screenshots + expected state; pixels match)
- [ ] Orbit/inspect: buttons or keyboard, else `blocked` — do not claim `browser_drag`
- [ ] Loading state on cold load
- [ ] No-WebGL or failed asset preserves product content
- [ ] Reduced motion stops/simplifies nonessential motion
- [ ] Mobile quality tier or fallback as intended
- [ ] No obvious context leak / duplicate loops on route changes if exercised

### G — Performance

Record lab values and environment. Do **not** claim field CWV from one local run.

- [ ] Transfer by type (JS/CSS/font/model/texture) if available — prefer `npm run build` gzip
- [ ] Loading milestones; LCP/CLS/INP **only if produced** (see below)
- [ ] Long tasks / main-thread blocking if available
- [ ] Frame stability during orbit + one option change (orbit FPS usually `blocked`)
- [ ] Idle / offscreen rendering notes if observable

**How LCP was produced in Phase 2 (lab only):** `browser_cdp` `Runtime.evaluate` + `PerformanceObserver.observe({type:'largest-contentful-paint', buffered:true})`. `getEntriesByType('largest-contentful-paint')` was empty. Event Timing / INP stayed empty after `browser_click` — INP remains `blocked`. Localhost LCP is not field p75.

Aspirational web targets (not pass/fail for this pair): LCP ≤ 2.5 s, CLS ≤ 0.1, INP ≤ 200 ms at field p75. No universal 60 FPS promise.

## Correction / reinspection

1. Record findings with severity and evidence.
2. Fix the smallest shared root cause.
3. Rerun the affected gate and one neighbor.
4. Update the same QA item (no duplicate rows).
5. Full matrix after blocking fixes.
6. Stop on pass, hard capability block, or effort ceiling (`protocol.md` §3).

Priority if time is short (`WORKFLOW.md` §13): runtime/content → a11y/interaction blockers → invisible/broken 3D → responsive → performance → polish.

## Capability fallbacks

| Missing / limited | Required result |
|---|---|
| No browser tools / browser install prohibited | Static checks only; request user-run evidence; full visual gate `blocked` |
| Screenshots unavailable | Functional checks may run; visual interpretation `blocked` |
| Capture works, no image-capable model | A person must inspect; **do not** infer quality from DOM metrics |
| Headless WebGL blank / software-only | Verify fallback; retry headed/representative GPU if available; 3D visual/performance `blocked` otherwise |
| No physical mobile device | Viewport/touch emulation; label hardware validation unverified |
| Motion/video capture unavailable | Exercise state endpoints; mark timing/choreography `blocked` |
| `browser_drag` refuses canvas | Orbit `blocked` unless a non-drag fallback was captured |
| Unfocused webview, no focus PNG | Keyboard-focus visual `blocked` |
| No host token counter | Tokens `blocked` — do not invent |

Delivery must list what was verified, by whom/what, and what was blocked.

## Evidence naming

```text
evidence/screenshots/{route}-{viewport}-{state}.png
# states: ready | option-before | option-after | reduced-motion | no-webgl-fallback
evidence/interpretation.md    # must reference those files explicitly; must match pixels
evidence/qa/{id}.md           # or one qa-results.md / qa-results.json
```

Do not embed raw traces in the scorecard. Paths only.

# Browser / visual QA

Required for **full delivery**. A passing build is not done.

Load this phase only when inspecting a running site. Visual audit mode may start here.

## Preconditions

Start the **actual** project over HTTP (`dev` or `preview`). Record URL, route, browser, OS, viewport, headed vs headless, and any GPU/WebGL limits.

Tool order: host browser → existing project Playwright/other suite → user-guided manual evidence. Do not add Playwright unless the user explicitly approves (policy is still open).

**Serialize QA.** One browser lock, one `viewId`, one site at a time. `browser_tabs` list first. Parallel MCP sessions share the same Electron tab set and will contaminate each other’s captures (Phase 1: accidental lock of the other port). Unlock when finished.

**Mechanical capture guard (required before claiming QA pass):** after screenshots and a per-capture JSON manifest exist, run `python3 scripts/verify_qa.py <manifest-or-qa-dir>` from this skill root. It fails blank/solid PNGs, cross-site duplicate hashes, `data:` / reset-tab / Vite error bodies, wrong ports, empty titles, zero-area canvases (unless `"no3d": true` for explicit 2D / no-3D briefs), empty `canvasNonEmptyPixels` / low `stageLumaStds` when present, and non-empty `consoleErrors` / `pageErrors`. Use `--self-check` to confirm the script itself. A green build plus unchecked PNGs is still not a pass.

### Canonical `_qa/manifest.json` shape

`verify_qa.py` accepts a JSON array or `{ "captures": [...] }`. Field names must match exactly (do not invent aliases):

```json
{
  "captures": [
    {
      "file": "desktop-hero.png",
      "site": "demo",
      "viewport": { "width": 1440, "height": 900 },
      "url": "http://127.0.0.1:5173/",
      "expectedPort": 5173,
      "title": "Demo Site",
      "expectedTitleContains": "Demo",
      "bodyTextSnippet": "Welcome to the demo",
      "expectCanvas": true,
      "canvasRect": { "width": 800, "height": 600 },
      "canvasNonEmptyPixels": 120000,
      "stageLumaStds": [
        { "name": "hero", "std": 28.4 },
        { "name": "feature-b", "std": 19.1 }
      ],
      "consoleErrors": [],
      "pageErrors": []
    }
  ]
}
```

**Explicit 2D / no-3D opt-out** (only when the brief said `"2D only"` / `"no 3D"`):

```json
{ "no3d": true, "expectCanvas": false, "canvasRect": null, "consoleErrors": [], "pageErrors": [] }
```

| Field | Role |
|---|---|
| `file` | PNG path relative to the manifest directory |
| `expectedPort` | Must match the port in `url` |
| `expectedTitleContains` | Substring that must appear in `title` |
| `bodyTextSnippet` | Page text sample — must not contain reset/Vite-error markers |
| `canvasRect` | Required non-zero width/height for 3D captures; `null` allowed only when `no3d` is true |
| `no3d` | Explicit 2D / no-3D opt-out (`true` only when the brief asked for no 3D) |
| `canvasNonEmptyPixels` | Optional int; when present with `expectCanvas` and not `no3d`, must be `> 0` |
| `stageLumaStds` | Optional list of `{name, std}` or floats; any stage with `std < 2.0` fails (blank/occluded `<View>`) |
| `consoleErrors` / `pageErrors` | Must be `[]` when present |

## Six separate capabilities

Do not collapse these into one “QA passed”:

1. Browser execution (real browser loaded the route)
2. Automated functional checks (if the host can)
3. Screenshot **capture**
4. Visual **interpretation** (model or human actually judged pixels)
5. Interaction / animation / 3D state-change inspection
6. Performance evidence + correction + **reinspection**

Capture ≠ inspect. A saved PNG is not a judged PNG. Headless/software WebGL is not representative-device performance. Round cap ≠ pass: leftover blocker/high stay `fail` or `blocked`. Unused rounds + leftover **fixable** highs = incomplete delivery, not a pass.

**Invalid evidence:** browser chrome/new-tab/reset pages, blank about:blank, wrong port/site, or captures taken while another session held the tab. Incomplete checks (skipped mobile, skipped interaction, capture without interpretation) are **not** a pass. Real headed desktop **and** mobile pixels are required for full delivery; fix overlaps, clipping, poor framing, weak heroes, and broken interactions before claiming done.

## Evidence provenance

Filename is a claim. **Inspect the PNG** before trusting `interpretation.md`, a gate row, or a scorecard pointer.

- If pixels contradict the name, the pixels win. Phase 1 control `product-laptop-option-velvet.png` is Natural linen at **$4,180**, not moss velvet. Velvet proof was other files. Do not rubber-stamp the filename.
- Stale evidence: if the PNG predates the last change to that route/state, recapture. Do not score leftover shots.
- Before/after pairs must show the claimed state in both the scene **and** the price/summary text in the same image (configurator option changes included).
- `hidden` / `aria-hidden` / `inert` is not a pass if the control still paints. Judge the PNG, not the attribute.
- Rename or annotate a lying file; never “fix” interpretation to match the name.

## Viewports (working defaults)

Use unless the project names others: `390×844`, `768×1024`, `1280×800`, `1440×900`. Emulation is not a GPU.

Cursor captures often sit in a ~1280-wide chrome while CSS `innerWidth` is 390/768/1280. Judge layout from stacking, clipping, and overflow — not PNG pixel width.

## Host limits — Cursor Electron (`cursor-ide-browser`)

These are **host** limits, not site proofs. Do not spend a correction round “fixing” them.

| Action | What happens | Required result |
|---|---|---|
| Canvas orbit via `browser_drag` | Refused: canvas is not HTML5-draggable. CDP `Input.*` is denied (focus-sensitive; can hit Cursor UI). | Fallbacks, in order: on-page orbit/reset **buttons**; keyboard camera if the site documents it; then **`blocked`** with the refusal quoted. Auto-rotate stills are not a drag pass unless two angles are visible **and** you say they are incidental. |
| Keyboard `:focus` paint | Unfocused Electron webview often does not paint stylesheet `:focus` / `:focus-visible`. An inline outline may still paint. a11y-tree `focused` is not a ring. | Visible-focus is `blocked` unless the ring is in the **PNG**. Do not claim pass from `activeElement` or computed style alone. |
| Parallel QA | One MCP browser; `browser_lock` is exclusive. | Serialize. Discard captures taken while holding another session’s tab. |

Orbit FPS, physical-device GPU, and field CWV stay `blocked` unless a tool actually produces them.

## Gates

**A Startup:** ready state; critical text/controls without depending on 3D; **wordmark and primary nav readable in the first viewport**; failed requests; loading/error fallbacks.

**B Console:** uncaught errors, hydration, shader/context-loss, decoder failures. Ignore a warning only with a reason.

**C Responsive:** overflow, clip, overlap, off-screen controls, touch targets; identity transforms rather than scales. At **390**, inspect TOC, grids, rails, and **header/topbar**: titles/authors must not interleave; columns and nav must stay readable. **Warning:** `overflow-x: hidden` on `html, body` masks `document.documentElement.scrollWidth` overflow — also verify header/topbar children with `el.getBoundingClientRect().right <= window.innerWidth` on 390px mobile.

**D Interaction / a11y:** key journeys, keyboard order, visible focus (see Electron table), reduced motion still complete, canvas has a name and semantic alternative. Contrast of text/nav/wordmark must hold. Dismissed UI must not still paint.

**E Visual:** compare to DNA/plan — composition, type, material, originality, **and locked business domain**. First viewport: contrast, wordmark, and primary nav visible without scrolling; hero must read as the brief’s product/domain (not a silent substitute). Pixel diffs detect change, not taste. Interpreter named: `human` | `vision-model` | `blocked`.

**Visual Critique checklist (add to Gate E interpretation):**
- **Layout & framing diversity check** — verify the site matches its declared Structural Archetype in `PLAN.md` / `design-plan.json` and did **NOT** collapse back into a generic top-bar + left-text/right-boxed-3D + 3-card-grid template.

**F 3D** (if in plan): canvas nonzero and in layer; non-background pixels; camera/light/material appropriate; planned interaction changes state; fallback works; reduced motion simplifies; no context leak on route change. `<canvas>` presence is not a pass. Before/after one defined interaction. Orbit: use the fallback table — do not invent a pass.

**G Performance:** bytes, model/texture size, long tasks, whether the loop stops when it can. Lab numbers are lab numbers — not field claims.

LCP / CLS / INP: record only if the tool produced them. On this host, `performance.getEntriesByType('largest-contentful-paint')` is often empty; `new PerformanceObserver(...).observe({type, buffered:true})` via `browser_cdp` `Runtime.evaluate` can yield **lab** LCP/layout-shift. Event Timing / INP stayed empty after `browser_click` (Phase 2) — keep INP `blocked` unless entries exist. Never treat localhost LCP as field p75.

## Correct

Priority: build/runtime and critical content → a11y/interaction blockers → invisible/broken 3D → first-viewport contrast/wordmark/nav → 390 TOC/grids → hidden-must-not-paint / same-PNG scene+price → performance → polish.

Fix root causes. Retest the affected gate plus one neighbor. Full matrix after blockers.

**Round budget:** ask the user, or use **3** as a working default. Budget stops work; it never flips remaining blocker/high to `pass`.

**Mandatory spend:** leftover `high`/`blocker` that is **not** a host limit, with unused rounds → spend the next round on that defect. Unused rounds + leftover highs = **protocol fail** / incomplete delivery, not a pass. Cap exhausted with leftover highs is still `fail`. Do not spend rounds on the Electron host-limit table.

Severity: `blocker` | `high` | `medium` | `low`.

Status: `pass` | `fail` | `blocked` | `not-applicable`.

## Persist

`.aayamika/qa-results.json` when findings must hand off. Per check: id, gate, route, viewport, status, severity, observed, expected, evidence paths, environment, correctionRound. Raw logs stay in `.aayamika/artifacts/`.

## Missing capability

| Gap | Result |
|---|---|
| No browser | Static checks; request user captures; visual gates `blocked` |
| Capture but no vision | Ask a human; do not infer quality from DOM |
| Headless WebGL blank | Verify fallback; retry headed; 3D visual/perf `blocked` otherwise |
| No motion capture | Mark choreography inspection `blocked` |
| `browser_drag` refuses canvas | Orbit `blocked` unless a non-drag fallback was captured |
| Unfocused webview, no focus PNG | Keyboard-focus visual `blocked` |
| No token / CWV API | Tokens and missing vitals `blocked` — do not invent numbers |

## Stop / deliver

Blocking gates `pass`, or capability `blocked`. Stop on budget exhaustion only **after** mandatory spend; leftover defects stay `fail`. Unused rounds + leftover highs is incomplete — do not stop. Handoff: scope, files/deps, DNA summary, attributions, gate table, limitations. Do not deploy unless asked.

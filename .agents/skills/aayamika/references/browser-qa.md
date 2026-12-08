# Browser / visual QA

Required for **full delivery**. A passing build is not done.

Load this phase only when inspecting a running site. Visual audit mode may start here.

## Preconditions

Start the **actual** project over HTTP (`dev` or `preview`). Record URL, route, browser, OS, viewport, headed vs headless, and any GPU/WebGL limits.

Tool order: host browser → existing project Playwright/other suite → user-guided manual evidence. Do not add Playwright unless the user explicitly approves (policy is still open).

## Six separate capabilities

Do not collapse these into one “QA passed”:

1. Browser execution (real browser loaded the route)
2. Automated functional checks (if the host can)
3. Screenshot **capture**
4. Visual **interpretation** (model or human actually judged pixels)
5. Interaction / animation / 3D state-change inspection
6. Performance evidence + correction + **reinspection**

A screenshot saved is not a screenshot inspected. Headless/software WebGL is not representative-device performance.

## Viewports (working defaults)

Use unless the project names others: `390×844`, `768×1024`, `1280×800`, `1440×900`. Emulation is not a GPU.

## Gates

**A Startup:** ready state; critical text/controls without depending on 3D; failed requests; loading/error fallbacks.

**B Console:** uncaught errors, hydration, shader/context-loss, decoder failures. Ignore a warning only with a reason.

**C Responsive:** overflow, clip, overlap, off-screen controls, touch targets; identity transforms rather than scales.

**D Interaction / a11y:** key journeys, keyboard order, visible focus, reduced motion still complete, canvas has a name and semantic alternative.

**E Visual:** compare to DNA/plan — composition, type, material, originality. Pixel diffs detect change, not taste.

**F 3D** (if in plan): canvas nonzero and in layer; non-background pixels; camera/light/material appropriate; planned interaction changes state; fallback works; reduced motion simplifies; no context leak on route change. `<canvas>` presence is not a pass. Before/after one defined interaction.

**G Performance:** bytes, model/texture size, long tasks, whether the loop stops when it can. Lab numbers are lab numbers — not field claims.

## Correct

Priority: build/runtime and critical content → a11y/interaction blockers → invisible/broken 3D → responsive → performance → polish.

Fix root causes. Retest the affected gate plus one neighbor. Full matrix after blockers.

**Round budget:** ask the user, or use **3** as a working default. Budget stops work; it never flips remaining blocker/high to `pass`.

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

## Stop / deliver

Blocking gates `pass`, or capability `blocked`, or budget exhausted **with leftover defects still failed**. Handoff: scope, files/deps, DNA summary, attributions, gate table, limitations. Do not deploy unless asked.

# Aayamika Browser and Visual QA

Status: **Active QA contract**. Real-browser inspection is **Confirmed** as required for full delivery. Unresolved blocker/high never become `pass` because the budget ended (**Confirmed**, skill intent). Spending a remaining round on non-host-limit blocker/high is **Confirmed / mandatory** (skill `references/browser-qa.md` + calibrated benchmark). Phase 3 miss (0 of 2 rounds; two overall fails) is not allowed. Verify records with `python3 .agents/skills/aayamika/scripts/verify_qa.py` when present.

## 1. Definition of done

A build passing static checks is not sufficient. A full Aayamika run must serve the actual project over HTTP, inspect it in a real browser, exercise key behavior, and record evidence. If browser access is unavailable, the run is delivered as incomplete with blocked visual gates.

The QA record separates six capabilities:

1. **Browser execution:** a real browser loaded the delivered route.
2. **Automated functional checks:** DOM, console, network, accessibility, and expected-state assertions ran.
3. **Screenshot capture:** pixels were saved for named states/viewports.
4. **Visual interpretation:** a vision-capable model or person actually judged the pixels.
5. **Interaction/animation inspection:** timing, transitions, input response, scroll scenes, and 3D state changes were observed.
6. **Performance and correction:** measured evidence drove fixes followed by reinspection.

A screenshot captured is not a screenshot inspected. Browser automation does not prove that the host/model can interpret images. The round budget stops work; it never turns leftover blocker/high into `pass`. If a remaining round exists and an unresolved **blocker** or **high** is not a documented host limit (§8), that round **must** be spent on it. Skipping leftover high while rounds remain is a protocol miss.

**Provenance:** a filename is a claim. Inspect the PNG before trusting `interpretation.md` or a gate status. If pixels contradict the name (Phase 1 control `product-laptop-option-velvet.png` is linen at $4,180, not velvet), the pixels win. Stale shots from a previous revision are not evidence.

**Serialize QA** on hosts that share one browser MCP (Cursor Electron): list tabs, lock one `viewId`, finish, unlock. Parallel sessions contaminate captures.

## 2. Preconditions

Before browser inspection:

- project build or dev command starts successfully;
- the inspected URL and expected route are known;
- content/asset fixtures are stable enough to review;
- console, page error, and failed-request capture is enabled where the tool allows;
- the agent records browser, version when available, OS, viewport, DPR, headed/headless mode, and hardware limitations relevant to 3D.

## 3. Default viewport matrix

**Proposed.**

| Profile | CSS viewport | Purpose |
|---|---:|---|
| Mobile | 390 × 844 | Common narrow touch layout |
| Tablet portrait | 768 × 1024 | Mid-size transformation |
| Laptop | 1280 × 800 | Constrained desktop |
| Large desktop | 1440 × 900 | Intended high-fidelity composition |

Add project-specific breakpoints and a real target device when known. A viewport preset does not emulate GPU capability.

## 4. Inspection sequence

### Gate A — startup and loading

- Navigate over HTTP and wait for the application's meaningful ready state.
- Confirm critical text and controls appear without depending on the 3D scene.
- Record failed document, script, style, font, model, texture, and API requests.
- Exercise loading and error fallbacks when practical.

### Gate B — console and runtime

- Capture uncaught exceptions and rejected promises.
- Treat framework hydration errors, WebGL shader/compile errors, context loss, asset decoder failures, and repeated warnings as findings.
- Ignore a warning only with a documented reason.
- Clear or segment logs between routes/journeys so stale errors are not misattributed.

### Gate C — responsive layout

At every required viewport:

- inspect header, navigation, hero, major sections, forms, footer, overlays, and canvas;
- detect horizontal overflow, clipped text, overlap, off-screen controls, collapsed sections, unsafe fixed positioning, and excessive empty space;
- verify readable line lengths and touch target practicality;
- confirm responsive changes preserve the Design DNA rather than merely scaling it.

### Gate D — interactions and accessibility

- Use primary navigation and key journeys.
- Test keyboard order, visible focus, menus, dialogs, forms, carousels, and critical hover alternatives.
- Test pointer/touch-equivalent behavior when applicable.
- Enable reduced motion and verify that content remains complete and interaction remains understandable.
- Check that canvas content has an accessible name and a semantic text/image alternative where it conveys information.

### Gate E — visual quality

- Compare the page against the approved DNA and plan.
- Inspect the practical rubric: composition, hierarchy, typography, imagery/material treatment, brand coherence, originality, interaction quality, and 3D execution where applicable.
- **Layout & framing diversity check** — verify the site matches its declared Structural Archetype and did not collapse into a generic top-bar + left-text/right-boxed-3D + 3-card-grid template.
- Inspect alignment, spacing rhythm, font loading, color contrast, image crops, component restyling, and cross-page consistency.
- Capture viewport and full-page screenshots where useful.
- Prefer human/agent review for art direction; pixel diffs detect change, not quality.

### Gate F — 3D validation

Presence of `<canvas>` is not a pass. Verify:

1. The canvas has nonzero size and lies in the intended visual layer.
2. The rendered frame contains meaningful non-background pixels.
3. Scene composition, camera, lighting, materials, geometry/model, and textures are visibly appropriate.
4. The planned interaction or animation changes scene state visibly.
5. Text/content remains legible over or beside the scene.
6. Loading state appears on constrained network or cold load.
7. Unsupported WebGL/WebGPU and asset failure preserve critical content.
8. Reduced motion stops or simplifies nonessential motion.
9. Mobile receives the intended quality tier or fallback.
10. Mount/unmount or route transitions do not leak contexts or duplicate loops.
11. The recorded renderer/lifecycle behavior covers disposal, paused/offscreen rendering, and adaptive quality where applicable.

For deterministic evidence, capture before/after screenshots around one defined interaction. Do not equate any pixel difference with functional correctness; pair it with the expected state change.

### Gate G — performance

Collect the evidence available in the project/browser:

- transferred bytes by major type;
- model/texture/font size;
- loading milestones and Core Web Vitals where reliable;
- long tasks and main-thread blocking;
- frame stability during intended 3D interaction;
- renderer draw calls, triangles, textures, and DPR when instrumentation exists;
- idle CPU/GPU behavior and whether rendering stops when it can.

**Proposed default web targets:** LCP ≤ 2.5 s, CLS ≤ 0.1, and INP ≤ 200 ms at the 75th-percentile field standard are aspirations, not claims from one local run. Local QA records lab values and environment. Scene frame-rate targets are device-tier-specific; do not promise a universal 60 FPS.

On Cursor `cursor-ide-browser`, `performance.getEntriesByType('largest-contentful-paint')` is often empty. Lab LCP/CLS can come from `PerformanceObserver.observe({type, buffered:true})` via `browser_cdp` `Runtime.evaluate`. Event Timing / INP may still be empty after tool clicks — keep INP `blocked` unless entries exist. Never invent vitals or token counts.

## 5. Stable screenshots

Playwright's official guidance notes that screenshots vary by OS, browser, settings, hardware, power, and headless mode. Therefore:

- create baselines and compare them in the same pinned environment;
- wait for fonts and meaningful scene readiness;
- disable or settle nonessential animation for structural snapshots;
- keep a separate motion/interaction check;
- mask only genuinely nondeterministic content;
- use explicit viewport and DPR;
- never update a baseline merely to make a failure disappear.

WebGL screenshots may fail or differ under software rendering. Official Chrome guidance documents headless environments where WebGL/WebGPU are software-only until compatible GPU drivers and launch configuration are available. If output is blank, slow, or materially different, record the renderer, retry headed/on a representative browser when available, and do not infer real-device performance from software rendering.

## 6. Iteration protocol

Correction-budget **number** remains configurable (working default **3** in the skill). Unresolved blocker/high never become `pass` is **Confirmed**. Mandatory remaining-round spend on non-host-limit blocker/high is **Confirmed** (skill default + calibrated benchmark).

1. Record all findings with severity and evidence.
2. Fix the smallest shared root cause.
3. Rerun the affected gate and one neighboring regression gate.
4. Update the existing QA item rather than creating duplicate findings.
5. Run the full matrix after blocking fixes.
6. Stop when blocking gates pass, a capability is definitively unavailable, or the configured effort budget is exhausted — **only after** mandatory spend.

The round budget controls cost, not truth. Unresolved blocker/high defects remain `fail` or `blocked`; they never become `pass` because the budget ended.

**Mandatory high (Confirmed):** after first inspection, if budget remains and a **blocker** or **high** is still open **and** it is not a documented host limit (orbit-drag via `browser_drag`, unfocused Electron `:focus` paint, host tokens, field CWV, physical mobile, orbit FPS — §8), the next round **must** be spent on that defect, then reinspected. Host limits must not consume a round. Medium/low may stand. Unused rounds + leftover highs = incomplete delivery / protocol fail. Phase 3 used 0 of 2 rounds while two sites overall **fail**; that is not allowed (`benchmarks/phase3-refine/protocol.md` §4).

Severity:

- `blocker`: page/critical journey unavailable, required 3D absent, or legal/safety issue;
- `high`: major responsive/accessibility/runtime failure;
- `medium`: visible quality/performance defect with workaround;
- `low`: polish issue not affecting core use.

## 7. QA record

Each check in `qa-results.json` includes:

```text
id, gate, route, viewport, status, severity, observed, expected,
evidencePaths, environment, correctionRound, retestOf, notes
```

Allowed status values: `pass`, `fail`, `blocked`, `not-applicable`.

The delivery summary reports counts and all remaining blocker/high findings. Raw console logs, traces, and images stay in artifacts.

## 8. Tool hierarchy

1. Host agent browser tooling.
2. Existing project Playwright setup.
3. Another existing project browser suite.
4. Manual user-guided inspection and screenshots.

Adding a browser dependency requires explicit scope/approval and is an **Open Question** for default policy.

### Capability fallbacks

| Missing/limited capability | Required result |
|---|---|
| Browser tools unavailable or browser install prohibited | Run static checks; request user-run browser evidence; full visual gate blocked |
| Screenshots unavailable | Functional browser checks may run; visual interpretation blocked |
| Screenshot capture available but no image-capable model | Ask a person/vision-capable host to inspect; do not infer quality from DOM metrics |
| Headless WebGL blank/software-only | Verify fallback; retry headed/representative GPU if available; 3D visual/performance gate blocked otherwise |
| No physical mobile device | Use responsive viewport/touch emulation and clearly label device/hardware validation unverified |
| Motion/video capture unavailable | Exercise state endpoints where possible; mark timing/choreography inspection blocked |
| `browser_drag` refuses a WebGL canvas | Not HTML5-draggable; CDP `Input.*` is denied. Try on-page orbit buttons or keyboard camera; else orbit `blocked` |
| Unfocused Electron webview | Stylesheet `:focus` often does not paint. Visible-focus `blocked` unless the ring is in the PNG. a11y `focused` is not a ring |
| Shared browser MCP / parallel agents | Serialize: one lock. Discard captures from another session’s tab |
| No host token counter | Tokens `blocked`. Use session usage UI or static skill/bundle size — do not invent |

Delivery lists exactly what was verified, by whom/what capability, and what was blocked.

Cursor Electron screenshots often sit in a ~1280-wide chrome while CSS `innerWidth` matches viewport emulation. Judge layout from stacking and clipping, not PNG width.

## 9. Minimum release fixtures

**Proposed.**

- responsive content site with no 3D;
- React + R3F interactive model;
- non-React Three.js scene;
- broken shader/asset fixture;
- reduced-motion and no-WebGL fallback fixture;
- route transition fixture that can expose renderer leaks.

## 10. Open questions

1. **Open Question:** Approve the four default viewports?
2. **Open Question:** Approve a configurable default correction budget and severity-based extension policy? (ADR-014. Mandatory high-spend is **Confirmed**; exact default round count remains open — skill working default is 3.)
3. **Open Question:** What device/GPU tier should be the first representative 3D performance baseline?
4. **Open Question:** May Aayamika add Playwright after explicit approval when absent?

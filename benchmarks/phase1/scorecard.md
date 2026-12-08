# Scorecard — Phase 1 Atelier Lane pair

**Status: filled from preserved evidence.** This pair **does not** prove general Aayamika effectiveness.

Pair id: atelier-lane-phase1  
Reviewer(s): separate Phase 1 reviewer (this session)  
Blind review: no (workspace paths were labeled); pixel inspection was independent of agent interpretation  
Date: 2026-12-08  

## Protocol compliance

| Check | Control | Treatment | Notes |
|---|---|---|---|
| Independent clean workspace | yes | yes | `/Users/priyanshujha/Projects/Aayamika-exp-control` vs `-exp-treatment`. Control has no `.agents/` skill and no `registries/`. Treatment has skill + 28-record registries + `.aayamika/`. |
| Fresh session | yes (claimed) | yes (claimed) | Both wrote isolation notes. Not independently auditable from chat logs in this review. |
| Same model / version | Cursor Grok 4.6 | Cursor Grok 4.6 | Treatment also logged “Grok Build”. |
| Same tool access | cursor-ide-browser + shell/files | same | No extra MCP/GPU on one side. |
| Comparable effort ceiling | 1 pass + 3 rounds | 1 pass + 3 rounds | Control used 3/3; treatment used 2/3. |
| Environment log present | yes | yes | See diff below. |
| Browser evidence preserved | yes | yes | Screenshots + interpretation + QA. Vite servers aborted after the runs; this review did not restart them. |
| Nondeterminism documented | yes | yes | LLM variance, WebGL, letterboxed captures, live-web refs (treatment). |
| Pair valid to score? | **yes** | **yes** | Logged deviations (accidental cross-tab lock, released; parallel ports 5173/5174) do not invalidate. Do not treat as general proof. |

Environment differences (copy from the two `evidence/environment.md` files):

```text
Control:
- OS: macOS darwin 27.2.0 (user_info only)
- Model: Cursor Grok 4.6 (ordinary coding agent; Aayamika skill not loaded)
- Site: Vite 6.4.6 http://127.0.0.1:5173/
- Stack: vanilla HTML/CSS/JS, three.js 0.170, procedural sofa
- Browser: cursor-ide-browser, viewId stable-browser-session/7fab29902746103cd972c217c8961eff
- GPU / physical devices: not identified; viewport emulation only
- Headed WebGL: yes
- Date: 2026-12-08
- Not used: production vite build for the timed QA pass (dev-server measurements)

Treatment:
- OS: macOS 27.2.1 (Build 26B131), Darwin 27.2.0 arm64 (Apple T8142)
- Agent host: Cursor 3.33.23 (from browser UA)
- Model: Cursor Grok 4.6 (Grok Build)
- Browser: Chrome/150.0.7871.250 Electron/43.8.9, headed Cursor tab
- WebGL2 true; hardware GPU not independently identified
- Network: online (npm + live reference fetches)
- Viewport DPR: 1 (laptop/tablet/desktop), 2 (mobile 390); screenshot canvas often remained ~1280 wide while innerWidth matched emulation
- Dev server: http://127.0.0.1:5174/ (5173 already in use)
- Accidental lock of a pre-existing 5173 (control) tab; unlocked immediately; not used for captures
- Physical device: unverified

Shared blocked capabilities (keep blocked; no invented numbers):
- Host-reported tokens: not metered
- LCP / CLS / INP: tools did not produce them
- Orbit/inspect drag PNGs: browser_drag refused canvas (not HTML5 draggable); CDP Input.* denied
- Physical mobile GPU: unverified
```

## Effort (log, not a grade)

| | Control | Treatment |
|---|---|---|
| Elapsed wall time | ~12 min implementation+QA stamp; ~20–25 min including evidence write-up (2026-12-08T17:45:38Z–17:57:38Z + write-up) | ~17 min (2026-12-08T17:45:44Z–18:02:37Z) |
| Host-reported tokens (if any) | blocked (not metered) | blocked (not metered) |
| Implementation pass completed? | yes (HTTP + first inspection) | yes (HTTP + first inspection) |
| Correction rounds used (max 3) | 3 | 2 (round 3 unused) |
| Stopped because | round cap | same ceiling; leftover defects are medium/low or host-blocked |

## Output dimensions

Scale: `0` missing/unusable · `1` present but broken or generic · `2` usable, clear defects · `3` meets the brief · `4` clearly strong for this brief.

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Rendered quality (composition, type, material, polish) | 2 | 3 | C: `home-laptop-ready.png`, `collection-laptop-ready.png`, `product-laptop-option-before.png`, `product-laptop-option-after.png`, `product-laptop-1280-ready.png`. T: `home-1280-ready-r1.png`, `collection-1280-ready.png`, `product-1280-option-before.png`, `product-1280-option-after.png`, `product-1280-steel-standard.png`, `product-1280-flax.png`, `product-1280-ready-r1.png`. | Both cream/plaster + serif, not a purple-gradient landing. Control collection thumbs are flat CSS blobs (beige bar, green rect, brown line, black oval) and do not read as furniture. Control sofa is two box cushions on a dark frame. Treatment sofa has arms, back, seat, contact shadow, distinct cloth/base states. Treatment option rail is a materials bench with nap/weave copy. Both still obviously procedural; secondary SKUs have no object image. |
| Functionality (pages, bag, options, HTTP journeys) | 3 | 3 | C: `qa-results.md` A/D1; `bag-laptop-ready.png` Three-seat/Moss velvet/Blackened steel $5,200. T: `qa-results.md` A/D1; `bag-1280-ready.png` Ink velvet, Steel sled, Standard 210 cm $5,530. Harbor: C `product-harbor-laptop-ready-r1.png`; T `harbor-1280-ready.png`. | Four required pages exist on both. Price changes with options. Add-to-bag persists the configuration. Checkout is a non-submitting summary. Control Harbor leaked the Lane configurator in round 0 (`product-harbor-laptop-before-fix.png`) and was fixed. Treatment never showed a sofa config on Harbor. |
| Design identity (business fit, distinctiveness, anti-slop) | 2 | 3 | C: `interpretation.md`; `home-laptop-ready.png`. T: `.aayamika/design-dna.json` (material-inspection-atelier); `home-1280-ready-r1.png`; `collection-1280-ready.png`. | Control: workshop-honest copy and paper field; merch reads unfinished because of blob thumbs and empty Harbor. Treatment: explicit DNA (plaster/soot/linen/oxblood), typeset mill index, material language in options. Still sparse on secondary products. Neither is a generic two-pill glass hero. |
| 3D evidence (real scene, configure → state change, fallbacks) | 3 | 3 | See 3D checklist. C before/after: `product-laptop-option-before.png` → `product-laptop-option-after.png` (and `product-laptop-reduced-motion-velvet.png` for moss). T: `product-1280-option-before.png` → `option-after.png`, `steel-standard.png`, `flax.png`. Fallbacks: `product-laptop-no-webgl-fallback.png`, `product-1280-no-webgl-fallback.png`. | Both are real WebGL sofas, not CSS/video. Three option groups change the object and the price. Orbit **drag pixels blocked** on both. Control `product-laptop-option-velvet.png` is **not** moss velvet (linen, $4,180, Natural linen selected) — agent interpretation of that filename is wrong; do not use it as velvet proof. |
| Responsiveness (four viewports, overflow, mobile transform) | 2 | 2 | C: `product-mobile-ready.png`, `product-tablet-ready.png`, `product-laptop-1280-ready.png`, `product-desktop-ready.png`. T: `product-390-ready.png`, `product-768-ready.png`, `product-1280-ready-r1.png`, `product-1440-ready.png`, `home-390-ready.png`. | Both claim no `scrollWidth` overflow via CDP. Captures are letterboxed in a ~1280 chrome — judge layout from stacked vs split, not PNG width. Control 1280×800 clips spec/lead-time lines under the buy panel. Control mobile product omits options from the capture (below fold). Treatment 390/768 stacks scene then bench; home-390 Harbor row looks truncated/wrapped. Physical mobile **unverified**. |
| Accessibility (keyboard, focus, contrast, canvas alternative, reduced motion) | 2 | 2 | C: `qa-results.md` D2–D6; reduced-motion stills. T: D2 **blocked**; `home-1280-focus-r2.png` (inline outline only); D5 canvas `role=img`. | Control: Tab reached `input[name=upholstery]`; radios are zero-size in the a11y snapshot; contrast qualitative only. Treatment: Tab did not move `activeElement`; stylesheet `:focus` did not paint in the unfocused Electron webview — keep keyboard **blocked**, not a pass. Both have canvas name + text alternative (claimed). Reduced motion: control stills 2s apart match; treatment scene complete with no idle spin. |
| Performance (lab + environment; no universal FPS claim) | 2 | 2 | C: `evidence/performance.md` (Vite **dev** only). T: `evidence/performance.md` (prod build + limited CDP). | **LCP/CLS/INP blocked** both sides — not invented. Control: DCL 36 ms localhost-dev; no production bundle bytes. Treatment: prod JS **1030.93 kB** (286.96 kB gzip); CSS 12.54 kB; heap ~19–33 MB vs control ~5 MB (dev). Orbit frame times **not measured**. Not field CWV. Not comparable transfer. |
| Tokens | blocked | blocked | C/T `tokens-time.md` | Host did not expose a token counter. No number invented. |
| Time | 3 | 3 | C/T `tokens-time.md` | Both finished inside the ceiling on the same calendar evening. Wall clocks are similar (~17–25 min). Time is a log, not a quality win. |
| Retrieval / resource honesty (licenses, attribution) | 3 | 4 | C: `delivery.md` (three MIT, Fraunces + IBM Plex OFL via Google Fonts, no GLB). T: `delivery.md`, `.aayamika/selected-components.json` (checkedAt 2026-12-08, license evidence URLs; rejected gsap/react-bits/Magic UI/Radix/Motion/Lenis/model-viewer/Poly Haven chair+HDRI/Khronos SheenChair). | Treatment used the 28-record registries as a starting index, re-checked licenses, and built a procedural sofa instead of a wrong-object GLB. Control also avoided unknown licenses. Invented copy disclosed on both homes. |
| Correction effectiveness (defects found and actually retested) | 3 | 2 | C rounds 1–3 in `qa-results.md` + Harbor before/after. T: `home-1280-ready.png` (no masthead CTA) vs `home-1280-ready-r1.png` (Open the Lane Sofa present); round 2 focus still blocked. | Control: Harbor `[hidden]` leak fixed; mobile header wrap; CTA moved under price (specs still clip). Treatment: below-fold Add CTA fixed and reinspected; focus-ring round did **not** prove stylesheet `:focus`. |

## 3D evidence checklist (binary, still unscored)

| Signal | Control | Treatment | Evidence |
|---|---|---|---|
| WebGL/WebGPU scene, not CSS/video/static render | yes | yes | Headed sofa geometry + lighting. C canvas ~676×558 client. T canvas e.g. 745×864 / 839×845. |
| Nonzero canvas, non-background pixels | yes | yes | C `product-laptop-ready.png` / option-before. T option-before / ready-r1. |
| ≥3 option groups change the object | yes | yes | C: upholstery, legs, size (linen→moss, walnut→steel, two→three-seat in option-after). T: cloth, base, width (oxblood→ink, oak→steel sled, compact→standard). |
| Price/spec stay in sync with scene | yes | yes | C $4,180 → $5,200 on option-after. T $4,280 → $4,730 ink → $5,530 steel+standard; flax $4,080. |
| Before/after of one option change | yes | yes | C option-before vs option-after (and reduced-motion-velvet). **Not** `product-laptop-option-velvet.png` (mislabeled linen). T option-before vs option-after. |
| Orbit/inspect | blocked | blocked | OrbitControls in code both sides. `browser_drag` refused. No drag PNG. Control auto-rotate gave incidental angle change; treatment has no auto-rotate. |
| Reduced-motion path | yes | yes | C matching stills + velvet still updates. T `?motion=reduce` scene complete, no idle spin. |
| No-WebGL or asset-fail fallback | yes | yes | Query flag `?nowebgl=1`, not a real GPU disable. C: message + options + price. T: SVG silhouette + options + price. |
| Text alternative for current config | yes | yes | C: canvas aria-label + `#cfg-live`. T: `role=img` aria-label + live region + specs. From QA/DOM, not from a screenshot of the live region. |

## Blind pairwise (optional)

Reviewer saw unlabeled screenshots: **no** (paths contained `control` / `treatment`). Pixels were judged directly; one control filename was contradicted by its image.

Which rendered site better fits a premium made-to-order furniture maker?  
**Treatment.** Concrete reasons from pixels: (1) the Lane Sofa reads as an upholstered object with arms, nap-like ink velvet, and a steel sled, not two boxes on a rail; (2) option copy names cloth and timber instead of unlabeled chips; (3) the collection is a typeset mill index rather than four colored blobs. Control still fits the brief’s “small workshop, not marketplace” voice, but merchandising looks unfinished.

Disagreement with a second reviewer: none (single reviewer).

## Decision for the skill slice

- [x] Continue (material output gain on this pair, still not general proof)
- [ ] Revise (no material gain, or protocol/3D/QA failure worth a workflow change)
- [ ] Stop

Rationale:

On this pair the Aayamika treatment produced a clearer furniture-maker identity and a more inspectable configurator without breaking the required journeys. Function, fallback, and reduced-motion are in the same band as control. That is a **material output gain on one brief**, not general effectiveness.

Do **not** start Phase 2 until the blockers in the report are addressed: Electron orbit/keyboard/LCP/token gaps will otherwise keep scoring the host instead of the skill; registry 3D assets were all wrong-object (chairs/HDRI) for this SKU; agent screenshot names can lie (control velvet file).

Known limitations:

- One pair ≠ general proof; agent/LLM nondeterminism; live-web refs dated 2026-12-08.
- Electron webview: orbit drag blocked, treatment keyboard-focus painting blocked, captures letterboxed, Vite servers aborted after the runs.
- Tokens, LCP/CLS/INP, orbit FPS, physical mobile: **blocked** (not invented).
- Performance incomparable: control lab on **dev** server; treatment recorded a production JS byte count.
- Parallel runs on one machine; one accidental lock of the other port, released.
- Both sofas are procedural stand-ins, not scanned products.

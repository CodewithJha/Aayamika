# Phase 1 report — control vs Aayamika (Atelier Lane)

Private experiment gate (`TESTING_STRATEGY.md` §6.1 / §12.1; `IMPLEMENTATION_PLAN.md` step 5).  
**One pair is not general effectiveness.** A win here only informs continue / revise / stop for the skill slice.

Reviewer: separate Phase 1 session, 2026-12-08. Did not improve either site. Did not start Phase 2. Did not invent tokens, LCP, orbit-drag, or physical-mobile numbers. Vite servers were aborted after the runs; this review used preserved evidence only.

Scorecard: `benchmarks/phase1/scorecard.md`.

---

## 1. What shipped

### Skill

Portable Agent Skill at `.agents/skills/aayamika/`:

- `SKILL.md` (95 lines) — trigger boundaries, safety, modes, full-website order, routing, state, completion.
- Seven on-demand references: project-understanding, design-identity, design-planning, resources, implementation, three-d, browser-qa (527 lines total with the entry file).

No ranking engine, no Node runtime required, no bundled third-party payloads.

### 28 resources

Workspace-root `registries/` (copied into the treatment workspace). Counts match `registries/README.md` (checked 2026-12-08):

| File | Records |
|---|---:|
| `websites.jsonl` | 6 study-only |
| `components.jsonl` | 3 |
| `three-d.jsonl` | 10 (5 libs, 5 assets) |
| `fonts.jsonl` | 5 (4 families, 1 delivery lib) |
| `animations.jsonl` | 4 |
| **Total** | **28** |

Treatment selected a shortlist after license re-check the same day (three.js, R3F, Drei, Fraunces, Instrument Sans, Fontsource, CSS/WAAPI) and rejected gsap, react-bits, Magic UI, Radix, Motion, Lenis, model-viewer, Poly Haven chair/HDRI, and Khronos SheenChair. Geometry is procedural. Control never received these files.

### Two sites

| | Control | Treatment |
|---|---|---|
| Workspace | `/Users/priyanshujha/Projects/Aayamika-exp-control` | `/Users/priyanshujha/Projects/Aayamika-exp-treatment` |
| Dev URL (aborted) | `http://127.0.0.1:5173` | `http://127.0.0.1:5174` |
| Stack | Vite + vanilla HTML/CSS/JS + three.js 0.170 | Vite + React 18 + TypeScript + three.js + R3F + Drei |
| Pages | Home, collection (4), Lane Sofa configurator, Harbor/Cleat/Moor simple pages, bag | Home, collection (4), Lane Sofa configurator, Harbor (and siblings as static spec pages), bag |
| 3D | Procedural sofa; OrbitControls; auto-rotate unless reduced-motion | Procedural sofa; OrbitControls; `frameloop="demand"`; no idle spin |
| State | none | all five `.aayamika/` files (full-website mode) |
| Evidence | `Aayamika-exp-control/evidence/` | `Aayamika-exp-treatment/evidence/` |

Sites live **outside** this skill repo. They were not committed here.

---

## 2. Comparison (evidence only)

Pair is **valid to score** with logged deviations. Scores live in `scorecard.md`. Summary:

### Visual quality — treatment ahead (2 vs 3)

Control home is a cream paper page with a large Fraunces headline (“Four pieces. Honest lead times. Materials you can inspect.”) and a dark CTA. Collection cards use original CSS shapes that do not look like furniture. The sofa is two beige boxes on a dark timber rail with walnut block legs.

Treatment home is an asymmetric masthead (“Cloth and timber you can inspect.”) plus a typeset four-row mill index. The sofa has arms, back, seat, oak posts, and a contact shadow. Oxblood / ink velvet / flax and oak / steel sled are visible in pixels (`product-1280-option-before.png`, `option-after.png`, `steel-standard.png`, `flax.png`).

Neither is a generic two-pill glass landing. Both secondary products lack object pictures. Treatment 3D floor is greyer than page plaster (noted by the treatment interpreter; visible on ready-r1).

### Functionality — tie (3 vs 3)

Both delivered the required HTTP journeys: home → collection → Lane Sofa → three option groups → add to bag → bag line item matches. USD prices change with options. Checkout does not submit.

Control Harbor originally showed the Lane configurator (`product-harbor-laptop-before-fix.png`, “Building the sofa…” plus sofa option chips over Harbor’s $2,240). Round 1 removed it (`product-harbor-laptop-ready-r1.png`). Treatment Harbor is a sparse spec page that says 3D lives on the Lane Sofa.

### Design identity — treatment ahead (2 vs 3)

Control voice fits a small workshop; merchandising looks unfinished (blobs, empty Harbor). Treatment recorded Design DNA (`material-inspection-atelier`, plaster/soot/linen/oak/oxblood), rejected ledger and studio-floor HUD directions, and the pixels match that DNA more closely (utility nav, hairline rules, material option copy).

Blind pairwise was **not** unlabeled (paths contain treatment names). Independent pixel judgment still prefers treatment for a premium made-to-order furniture maker, for the three concrete reasons on the scorecard.

### 3D — both meet the brief (3 vs 3); treatment sofa is more readable

Both: real WebGL, nonzero canvas, ≥3 groups mutate the object, price stays in sync, query-flag no-WebGL fallback, reduced-motion path, canvas name + text alternative (from QA/DOM).

Orbit/inspect **blocked** on both (`browser_drag` refused; no drag PNG). Do not invent a pass.

Control `product-laptop-option-velvet.png` shows **linen at $4,180**, Natural linen selected — not moss velvet. The control interpreter’s note for that file is wrong. Velvet proof is `product-laptop-option-after.png` (moss three-seat, steel, $5,200) and `product-laptop-reduced-motion-velvet.png` (moss two-seat, $4,460).

Treatment before/after is clean: oxblood $4,280 → ink velvet $4,730 → steel sled + standard $5,530.

### Performance — both 2; not comparable; LCP blocked

Keep **blocked**: LCP, CLS, INP, orbit FPS, physical-device GPU.

Control measured Vite **dev** (`loadEventEnd` 36 ms localhost). No production bundle size.

Treatment recorded `npm run build`: JS **1030.93 kB** (286.96 kB gzip), CSS 12.54 kB. CDP heap ~19–33 MB vs control ~5 MB on dev. Heavier stack (R3F) is an observation, not a field CWV claim.

### Accessibility — both 2; treatment keyboard blocked

Control: Tab reached an upholstery input; radios are zero-size in the snapshot; contrast qualitative.

Treatment: Tab did not move focus; stylesheet `:focus` did not compute in the unfocused Electron tab; an inline red outline did paint (`home-1280-focus-r2.png`). Keep keyboard-focus **blocked**, not a pass.

### Tokens — blocked both

Host did not expose a token counter. No number invented.

### Time — similar (3 vs 3 as “inside ceiling”)

Control ~12 min stamped, ~20–25 with write-up. Treatment ~17 min. Control used 3 correction rounds; treatment used 2. Time is a log, not a quality win.

### Retrieval — treatment stronger (3 vs 4)

Treatment shortlist has `checkedAt: 2026-12-08` and license evidence URLs; rejects are recorded. Control used three.js MIT and Google Fonts OFL without a registry, which is still honest for a control run.

### Corrections

Control: Harbor leak, mobile header, below-fold CTA — all reinspected; specs still clip at 1280×800.  
Treatment: masthead CTA added (`home-1280-ready.png` has no “Open the Lane Sofa”; `home-1280-ready-r1.png` does). Round 2 focus work did not prove the stylesheet.

---

## 3. Limitations

1. **Electron webview (cursor-ide-browser).** Orbit drag is not HTML5-draggable; CDP `Input.*` is denied. Unfocused tab does not paint `:focus`. Screenshots often sit in a ~1280-wide chrome while CSS `innerWidth` is 390/768/1280. These are host limits, not site proofs.
2. **One pair ≠ general proof.** Same brief, same evening, same model. A rerun would choose different copy, DNA, and geometry (`nondeterminism.md` on both sides). Diversity bars in `DESIGN_SYSTEM.md` §9.2 do not apply.
3. **Nondeterminism.** Agent variance; WebGL lighting/sheen across GPUs; control auto-rotate changes camera between shots; treatment live-web refs (USM, Carl Hansen, Vitra, Aesop, HAY) dated 2026-12-08; Vite HMR vs full reload.
4. **Aborted servers.** Dev processes were stopped after the runs. This review did not restart them and did not recapture pixels.
5. **Blocked metrics (do not invent):** tokens, LCP/CLS/INP, orbit-drag pixels, orbit FPS, physical mobile.
6. **Incomparable performance setups.** Dev-only lab (control) vs prod JS bytes (treatment).
7. **Parallel machine use.** Ports 5173 and 5174 at once. Both logs mention an accidental lock of the other tab, released, not used for evidence. Isolation of *workspaces* held; isolation of the shared browser MCP is fragile.
8. **Procedural sofas.** Neither is a scanned SKU. Query-flag `?nowebgl=1` is not a GPU blacklist.
9. **Single reviewer.** No inter-reviewer disagreement to record. Paths were labeled, so pairwise was not fully blind.

---

## 4. Architectural issues (skill / registries / workflow)

Observed on this pair; not a backlog dump.

1. **Registry 3D assets did not cover the brief’s SKU.** Seed 3D models are chairs / sample sheen / HDRI. Treatment correctly rejected them (wrong object / demo look) and built boxes. Control did the same without a registry. The 28-record collection accelerates *license-aware library* choice more than *product-shaped* assets. A furniture configurator brief with no sofa GLB will keep producing procedural stand-ins.

2. **Greenfield 3D routing prefers React + R3F.** `references/three-d.md` and `resources.md` say existing React → R3F. Treatment chose React *because* of the configurator and shipped ~1 MB uncompressed JS. Control’s vanilla three.js was enough for the same three option groups. The skill does not tell a greenfield agent to prefer the smaller renderer when there is no existing React tree.

3. **QA reference does not operationalize this host’s hard limits.** Phase 1 `browser-qa.md` already lists drag/focus/LCP fallbacks. The skill’s `references/browser-qa.md` lists six capabilities but not “canvas orbit cannot be proven with `browser_drag`” or “unfocused Electron `:focus` will not paint.” Agents will keep spending a correction round on unprovable focus (treatment round 2) or claiming keyboard pass from one Tab (control).

4. **Screenshot filename ≠ pixels.** Control `product-laptop-option-velvet.png` is a linen still. The skill says capture ≠ inspection; this pair shows inspection can still rubber-stamp the filename. Reviewers must look at the PNG.

5. **No original product imagery path.** DNA forbids unknown stock photos; registries have no furniture photography. Result: control CSS blobs, treatment type-only index. Honest, and both look under-merchandised.

6. **Shared browser MCP vs parallel treatments.** Protocol allows parallel sessions if they cannot see each other. On one Cursor host they share the same browser tool and can lock the other port. Workflow should serialize browser QA or pin viewIds in the protocol.

7. **State volume.** Full-website mode wrote all five `.aayamika/` files, which the skill allows. Fine for this mode; still a handoff surface to keep secret-free (it was).

8. **Token telemetry is not a v1 feature.** `TOKEN_EFFICIENCY.md` already says so. This pair cannot compare cost. Phase 2 will not either unless the host exposes a counter.

---

## 5. Continue / revise / stop — recommendation only

**Continue** the skill slice: this pair showed material output gain on identity and configurator readability, with function in the same band as control.

**Do not execute Phase 2 in this session.** **Do not treat this as general effectiveness.**

### Blockers before Phase 2

1. Keep tokens, LCP, orbit-drag, orbit FPS, and physical mobile **blocked** unless a new tool actually produces them. Do not average around holes.
2. Document Electron orbit/focus/letterbox limits in the skill QA reference (or require headed Chrome outside the webview) so correction rounds are not wasted.
3. Decide whether greenfield 3D should default to vanilla three.js unless React already exists — the R3F path dominated bytes here.
4. Either add a license-clear sofa (or “build procedural”) record to `three-d.jsonl`, or accept that furniture pairs will be box geometry.
5. Serialize browser QA (or pin viewId) so two treatments cannot lock each other’s tabs.
6. Reviewer protocol: inspect PNGs before trusting `interpretation.md` filenames.
7. Expand only via the 3–5 brief **pilot** after the measurement holes above are honest in the protocol. Thresholds from a 10–20 set are not pass/fail on this pair.

Decision recorded on `scorecard.md`. Sites were not modified.

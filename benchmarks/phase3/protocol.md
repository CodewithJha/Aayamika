# Evaluation protocol — Phase 3 five-brief pilot

Implements `TESTING_STRATEGY.md` §6.1 / §6.2 (3–5 brief **pilot**) and `IMPLEMENTATION_PLAN.md` step 7 / §11. Not the 10–20 calibrated benchmark. Not Phase 1 (one furniture pair). Not Phase 2 (skill stabilization).

**One pair ≠ general proof. Five pairs still are not.** A win, loss, or tie here calibrates measurement and informs continue / revise / stop. Do not publish a general-effectiveness claim.

Skill is frozen at `SKILL_FREEZE.md`. No scores in this file.

## 1. Briefs (new; do not reuse Phase 1/2 sites)

| Id | File | Role |
|---|---|---|
| 01 | `briefs/01-automotive.md` | Greenfield. Premium auto. **Functional 3D** (paint / wheels / trim → live scene + price). |
| 02 | `briefs/02-luxury-watch.md` | Greenfield. UHNW watches. Invented maison. |
| 03 | `briefs/03-sports-watch.md` | Greenfield. Same industry as 02; **must** allow a different identity. Affordable GPS, young athletes. |
| 04 | `briefs/04-architecture-editorial.md` | Greenfield. **3D unnecessary.** Essays / photos. Invented journal. |
| 05 | `briefs/05-saas-redesign.md` | Redesign of fixture `/Users/priyanshujha/Projects/Aayamika-exp-p3-saas-fixture`. Preserve stack + features. |

Do **not** use as control or treatment starting points:

- `/Users/priyanshujha/Projects/Aayamika-exp-control`
- `/Users/priyanshujha/Projects/Aayamika-exp-treatment`
- `/Users/priyanshujha/Projects/Aayamika-exp-p2-no3d`
- `/Users/priyanshujha/Projects/Aayamika-exp-p2-redesign`
- `/Users/priyanshujha/Projects/Aayamika-exp-p2-3d`

Those are prior experiments, not this pilot’s controls.

## 2. What is held constant (per pair)

| Item | Rule |
|---|---|
| Brief | The matching `briefs/0N-*.md` verbatim in both workspaces of that pair |
| Starting repo | 01–04: empty greenfield. 05: independent copies of the SaaS fixture (same commit/tree; no shared `node_modules` or build cache) |
| Model | Same model and version on both sides of a pair |
| Tools | Same file / shell / browser / search access. No extra MCP, browser, or GPU for one side |
| Effort | Same ceiling (§4). Stop both when reached |
| Viewports | Same matrix as `benchmarks/phase1/browser-qa.md` (390 / 768 / 1280 / 1440) |
| Skill | Frozen hash in `SKILL_FREEZE.md`. Treatment copies it; control never receives it |

## 3. What must differ

| Treatment | Isolation |
|---|---|
| **Control** | Fresh session. Brief + this protocol’s evidence contract + `workspaces.md` control row only. No Aayamika skill, no `registries/`, no Aayamika `docs/`, no `.aayamika/` from any other run. |
| **Aayamika** | Fresh session. Brief + frozen `.agents/skills/aayamika/` + workspace-root `registries/` copied from the freeze hash. No control-generated files. |

Independent **clean** workspaces: separate directories (`workspaces.md`). No shared generated files, caches, screenshots, or state.

Fresh sessions: no prior conversation, memory, or plan from the other treatment or from another brief’s run.

## 4. Comparable effort

Correction-budget numbers remain an Open Question in product docs. **For this pilot only**, both sides of every pair use:

- **One** implementation pass through first HTTP-served browser inspection.
- Then at most **two** correction rounds. A round = fix + reinspect affected gates.
- Stop at the ceiling even if blockers remain. Status stays `fail` / `blocked`; the budget does not mint a `pass`.
- If the host exposes token or wall-clock caps, set the **same** cap on both and log it. Do not invent a token number.
- Do not keep going on the weaker side after the other stops.

Log actual turns, correction rounds, host-reported tokens, and elapsed time in `evidence/tokens-time.md`. Token telemetry is not an Aayamika v1 feature; use what the host already shows.

## 5. Serialize browser QA (hard)

One `browser_lock`, one `viewId`, one site at a time **across the whole machine**. List tabs → lock → work → unlock. Do not run two Phase 3 QA sessions in parallel. Phase 1 shared the Electron MCP and accidentally locked the other port; those captures were contamination.

Sequential pairs are valid. Parallel implementation is allowed only if those sessions cannot see each other **and** they do not open the browser until the other QA lock is released.

Pin `viewId`. Discard captures taken under the wrong lock or the other site’s tab.

## 6. PNG provenance (hard)

Filename is a claim. **Open the PNG** before trusting `interpretation.md` or a gate row.

Phase 1 control `product-laptop-option-velvet.png` was Natural linen at $4,180 — not velvet. Pixels win.

Per capture, record:

- filename
- URL / route
- CSS viewport and `innerWidth` (they often disagree with PNG width under Electron letterbox)
- headed vs headless
- timestamp relative to the last code change on that route
- one-line **pixel** claim (what is actually on screen)

Stale evidence: if the PNG predates the last change to that route/state, recapture. Before/after for 3D must show the claimed scene **and** the price/summary in the same image. Do not overwrite another treatment’s screenshots.

## 7. Environment log (required)

Each treatment writes `evidence/environment.md` before claiming QA results:

- OS and version
- Agent host and version
- Model name / version
- Browser product, version if known, headed vs headless
- GPU / WebGL / WebGPU notes (including software rendering)
- Network (online, restricted, offline)
- Viewport DPR if set
- Any protocol deviation (tool missing, crash, reused session — that last is a protocol break)

After both sides of a pair, a reviewer diffs the two environment files. Unavoidable differences are logged; they are not silently ignored.

## 8. Evidence artifacts

Per treatment workspace:

```text
evidence/
  environment.md
  qa/                    # one record per check
  screenshots/           # capture only; provenance in interpretation
  interpretation.md      # visual judgment of those captures
  interaction.md
  performance.md
  tokens-time.md
  nondeterminism.md
  delivery.md            # scope, deps, attribution, known limitations
```

Preserve evidence. Screenshots are not inspection.

Nondeterminism to document (`TESTING_STRATEGY.md` §6.1): agent/LLM variance, layout/font/WebGL flakiness, live-web discovery. Note when a rerun would be required to interpret noise. Do not treat a single-run win as a durable result.

## 9. Unavailable metrics = blocked

Do **not** invent numbers. Do **not** average around holes. Mark **blocked** unless a tool actually produces the value:

- host-reported tokens
- field LCP / CLS / INP
- canvas orbit-**drag** pixels (`browser_drag` refused; CDP `Input.*` denied)
- orbit FPS
- physical-device GPU / physical mobile
- unfocused Electron stylesheet `:focus` paint (ring must be in the PNG or stay blocked)

Lab bundle bytes (`npm run build`) and wall-clock time **are** in scope when measured. Dev-server load times are not comparable to production transfer. Record which.

Host limits and viewport letterbox: reuse `benchmarks/phase1/browser-qa.md` (serialize, provenance, six capabilities, Electron table). Do not burn a correction round on unprovable orbit-drag or unfocused `:focus`.

## 10. What to measure

Use `scorecard.md` (empty until review). Dimensions: visual quality, business relevance, originality, same-industry differentiation (02 vs 03), functional 3D (01; N/A or fail if added on 04), a11y, responsive, perf, bundle, time, tokens.

Diversity numeric bars in `DESIGN_SYSTEM.md` §9.2 **do not apply**. Fingerprints, if present, are diagnostic notes only. Same-industry pair 02 vs 03 is scored for **distinguishability and business fit**, not for arbitrary difference.

## 11. Review procedure

1. Confirm protocol compliance (isolation, matching tools/model, budgets, environment log, freeze hash).
2. Confirm full-delivery browser evidence: **capture plus visual interpretation**. User-guided inspection is allowed if automation is missing and is recorded as such (`TESTING_STRATEGY.md` §12.1).
3. Blind pairwise review of rendered outputs where practical (no treatment labels on screenshots).
4. Fill `scorecard.md`. Inter-reviewer disagreement is recorded; do not manufacture a single taste score.
5. Decide continue / revise / stop for the skill slice. **Do not** publish a general-effectiveness claim.

## 12. Invalid pair (do not score as a fair test)

- Shared workspace, cache, or `.aayamika/` state
- Shared conversation or plan
- Extra tools or a different model on one side
- Different briefs, or a pre-filled starter on one side (except 05’s shared fixture copies)
- Reused Phase 1/2 site as this pair’s control or treatment
- Mid-pilot skill or registry edit
- Fabricated screenshots, scores, or performance numbers
- Visual pass claimed from DOM metrics or an uninspected PNG
- Required 3D faked with CSS / video / static render and labeled as WebGL (brief 01)
- WebGL added on brief 04 and scored as a 3D win
- Parallel browser QA that mixed `viewId`s

Record the break and rerun, or discard the pair.

## 13. Later expansion (not this folder’s job)

Expanded benchmark: ~10–20 briefs after this pilot is stable and measurement holes are still honest. Thresholds from that larger set are not pass/fail here.

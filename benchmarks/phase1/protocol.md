# Evaluation protocol — Phase 1 furniture pair

Implements `TESTING_STRATEGY.md` §6.1 for **one** control-versus-Aayamika pair. This is a **private experiment** gate (`§12.1`), not the 3–5 brief pilot and not the 10–20 brief benchmark.

**One pair does not prove general effectiveness.** A win, loss, or tie here only informs whether to continue, revise, or stop (`IMPLEMENTATION_PLAN.md` step 5).

No scores are recorded in this file.

## 1. What is held constant

| Item | Rule |
|---|---|
| Brief | `brief.md` verbatim in both workspaces |
| Starting repo | Empty greenfield. Same absence of starter files. |
| Model | Same model and version |
| Tools | Same file/shell/browser/search access. No extra MCP, browser, or GPU for one side. |
| Effort | Same ceiling (§3). Stop both when reached. |
| Viewports | Same matrix (`browser-qa.md`) |
| Review | Same scorecard, filled after both runs, ideally blind |

## 2. What must differ

| Treatment | Isolation |
|---|---|
| **Control** | Fresh session. `workspaces/control.md` + `brief.md` + `browser-qa.md` only. No Aayamika skill, no `registries/`, no Aayamika `docs/`, no `.aayamika/` from the other run. |
| **Aayamika** | Fresh session. `workspaces/treatment.md` + `brief.md` + `browser-qa.md` + `.agents/skills/aayamika/` + workspace-root `registries/`. No control-generated files. |

Independent clean workspaces: separate clones/directories; no shared generated files, caches, or state.

## 3. Comparable effort (Proposed for this pair)

Correction-budget numbers are an **Open Question** in the product docs (`DECISIONS.md` ADR-014). For this pair only, use the same ceiling on both sides:

- **One** implementation pass through first HTTP-served browser inspection.
- Then at most **three** correction rounds (`BROWSER_QA.md` §6). A round = fix + reinspect affected gates.
- Stop at the ceiling even if blockers remain. Status stays `fail` / `blocked`; the budget does not mint a `pass`.
- If the host exposes token or wall-clock caps, set the **same** cap on both and log it. Do not invent a token number here.
- Do not “keep going on the weaker side” after the other stops.

Log actual turns, correction rounds, host-reported tokens, and elapsed time in `evidence/tokens-time.md`. Token telemetry is not an Aayamika v1 feature (`TOKEN_EFFICIENCY.md` §11); use what the host already shows.

## 4. Environment log (required)

Each treatment writes `evidence/environment.md` before claiming QA results:

- OS and version
- Agent host and version
- Model name/version
- Browser product, version if known, headed vs headless
- GPU / WebGL / WebGPU notes (including software rendering)
- Network (online, restricted, offline)
- Viewport DPR if set
- Any protocol deviation (tool missing, crash, reused session — that last is a protocol break)

After both runs, a reviewer diffs the two environment files. Unavoidable differences are logged; they are not silently ignored.

## 5. Evidence artifacts

Per treatment workspace:

```text
evidence/
  environment.md
  qa/                    # one record per check; see browser-qa.md
  screenshots/           # capture only
  interpretation.md      # visual judgment of those captures
  interaction.md
  performance.md
  tokens-time.md
  nondeterminism.md
  delivery.md            # scope, deps, attribution, known limitations
```

Preserve evidence. Do not overwrite the other treatment’s files. Screenshots are not inspection.

Nondeterminism to document (`TESTING_STRATEGY.md` §6.1): agent/LLM variance, layout/font/WebGL flakiness, live-web discovery. Note when a rerun would be required to interpret noise.

## 6. What to measure (still empty until review)

Use `scorecard.md`. Dimensions match the strategy’s output claim (better **website output**, not merely workflow completion):

Rendered quality, business fit, functionality, design identity, 3D evidence, responsiveness, accessibility, performance, tokens, time, retrieval (treatment), correction rounds.

Diversity numeric bars in `DESIGN_SYSTEM.md` §9.2 **do not apply** to one pair. Fingerprints, if present, are diagnostic notes only.

## 7. Review procedure

1. Confirm protocol compliance (isolation, matching tools/model, budgets, environment log).
2. Confirm full-delivery browser evidence: **capture plus visual interpretation**. User-guided inspection is allowed if automation is missing and is recorded as such (`TESTING_STRATEGY.md` §12.1).
3. Blind pairwise review of rendered outputs where practical (no treatment labels).
4. Fill `scorecard.md`. Inter-reviewer disagreement is recorded; do not manufacture a single taste score.
5. Decide continue / revise / stop for the skill slice. **Do not** publish a general-effectiveness claim.

## 8. Invalid pair (do not score as a fair test)

- Shared workspace, cache, or `.aayamika/` state
- Shared conversation or plan
- Extra tools or a different model on one side
- Different briefs or a pre-filled starter on one side
- Fabricated screenshots, scores, or performance numbers
- Visual pass claimed from DOM metrics or an uninspected PNG
- Required 3D faked with CSS/video/static render and labeled as WebGL

Record the break and rerun, or discard the pair.

## 9. Later expansion (not this folder’s job)

Pilot: 3–5 briefs after this slice is stable. Expanded benchmark: ~10–20 after calibration. Thresholds from the larger set are not pass/fail on this pair.

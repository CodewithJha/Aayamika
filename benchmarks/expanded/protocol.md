# Evaluation protocol — expanded 10-brief set

**Status: Frozen for this run.** Copied from `benchmarks/phase3-refine/protocol.md` then named N=10.  
Phase 4 **not started.** Do not start Phase 4 from this folder.

Implements `docs/TESTING_STRATEGY.md` §6 after Phase 3 (five-brief pilot) and Step 1 QA enforcement (`STEP1_QA_ENFORCEMENT.md` **PASS**). Historical Phase 3 evidence stays in `benchmarks/phase3/` — do not delete, rewrite, or copy its scores here.

**Ten pairs still do not prove general effectiveness.** Do not publish a general-effectiveness claim from this file.

Skill is frozen in `FREEZE.md`. No mid-run skill or registry edits. No scores in this file.

## Labels

| Label | Meaning |
|---|---|
| **Confirmed** | Held in Phases 1–3. Required for a valid pair in this set. |
| **Proposed** | Needed for the calibrated bar; not yet run. Do not treat as a measured result. |

## 0. What this is / is not

| This folder | Not this folder |
|---|---|
| Frozen protocol, 10 briefs, scorecard template, freeze hashes | Phase 4 |
| Brief-identity freeze and fixture-contract rules | Skill/registry edits after freeze |
| Blind-review design (packs may be pending) | Invented blind scores |

Do **not** reuse as this set’s control or treatment starting points:

- `/Users/priyanshujha/Projects/Aayamika-exp-control`
- `/Users/priyanshujha/Projects/Aayamika-exp-treatment`
- `/Users/priyanshujha/Projects/Aayamika-exp-p2-*`
- `/Users/priyanshujha/Projects/Aayamika-exp-p3-*` (pilot sites and archives)
- `/Users/priyanshujha/Projects/Aayamika-exp-p3r-*` (refine + QA-enforcement)

Those are prior experiments. A redesign **fixture** (source product, not a scored site) is allowed when the brief names it.

## 1. Coverage mix — Proposed

Author briefs **at freeze**, as files under `briefs/`, then hash them. Do not invent brands in the agent session. This run is **N=10**. Minimum roles:

| Role | Minimum | Why |
|---|---:|---|
| Same-industry set (two+ businesses, one industry) | 2 briefs | Distinguishability **and** business fit |
| Functional 3D (object + price/state in the same PNG) | 2 | 3D is real when required |
| 3D unnecessary | 2 | Adding WebGL is a miss |
| Redesign of a hashed fixture | 2 | Stack + features preserved |
| Greenfield, other industries | rest | Not one template family |

Diversity numeric bars in `DESIGN_SYSTEM.md` §9.2 stay **uncalibrated** until this set is scored. Fingerprints, if present, are diagnostic notes only.

## 2. Brief-identity freeze — Confirmed

Phase 3 scored pairs whose **built** names drifted from canonical briefs (Maison Brume → Atelier Vesper, Pacefield → Split-Second, Lintel → Plinth). Recovered pairs matched **each other**, not the official names. That is not allowed here.

| Rule | Detail |
|---|---|
| One file | The matching `briefs/NN-*.md` is the only brief. Copy it **verbatim** into **both** workspaces **before** either session starts. |
| Hash | `shasum -a 256` (or `git hash-object`) of that file, recorded in each workspace `evidence/brief-hash.txt`. Both sides must match. |
| Identity locked | Brand, product, prices, audience, and named features in the brief are frozen. Agents must not rename the maison, invent a sibling brand, or “improve” the brief. |
| No live rewrite | If the agent wants a different name, **stop**. That pair is invalid. Do not patch the brief mid-run. |
| Same bytes | Control and treatment briefs that differ by even a title line are different briefs. Discard or rerun. |

### Redesign fixture contract — Confirmed

Phase 3 brief 05 advertised a **queue**; the on-disk fixture was a **metrics** dashboard. Scoring used the fixture. Keep that honesty:

- Copy the fixture independently into each side (no shared `node_modules`, `dist`, or caches).
- Record `evidence/fixture-hash.txt` (tree id or `git rev-parse` of the fixture commit). Both sides must match.
- **On-disk fixture wins** for stack and features if the brief’s marketing copy disagrees. Log the mismatch in `DEVIATIONS.md`. Score preservation against the fixture, not the unused copy.
- Do not add features the fixture does not have and call it “preservation.” Do not drop fixture features and call it “redesign.”

## 3. Isolation — Confirmed

| Item | Rule |
|---|---|
| Workspaces | Independent **clean** directories **outside** this repo. Pattern: `Aayamika-exp-xval-{nn}-{control,treatment}`. No shared generated files, caches, screenshots, or `.aayamika/` state. |
| Sessions | **Fresh** sessions. No prior conversation, memory, or plan from the other treatment or another brief. |
| Model / tools | Same model and version. Same file / shell / browser / search access. No extra MCP, browser, or GPU for one side. |
| Skill | Frozen hash in `FREEZE.md`. Treatment copies `.agents/skills/aayamika/` + workspace-root `registries/` from that hash. Control **never** receives them. No mid-run skill or registry edit. |
| Viewports | Same matrix as `docs/BROWSER_QA.md` (390 / 768 / 1280 / 1440) unless a brief names others. |

Fresh session means a new agent chat with an empty context, not a continued Phase 3 thread.

## 4. Comparable execution budgets — Confirmed isolation; Proposed round count

Correction-budget **numbers** remain an Open Question in product docs (`DECISIONS.md` ADR-014). **For this calibrated set only**, both sides of every pair use the same ceiling:

- **One** implementation pass through first HTTP-served browser inspection.
- Then at most **two** correction rounds. A round = fix + **reinspect** the affected gates.
- **Mandatory high:** if a remaining round exists and an unresolved **blocker** or **high** is **not** a documented host limit, that round **must** be spent on it. Stopping with leftover high while rounds remain is a **protocol miss** (Phase 3: 0 of 2 spent; two overall fails). Medium/low may stand.
- Host limits (orbit-drag via `browser_drag`, unfocused Electron `:focus` paint, host tokens, field CWV, physical mobile, orbit FPS) **must not** consume a round. Leave them `blocked`.
- Stop at the ceiling even if blockers remain. Status stays `fail` / `blocked`; the budget does **not** mint a `pass`.
- If the host exposes token or wall-clock caps, set the **same** cap on both and log it. Do **not** invent a token number (`TOKEN_EFFICIENCY.md` §11: telemetry is not a v1 feature).
- Do not keep going on the weaker side after the other stops.

Log actual turns, correction rounds, host-reported tokens, and elapsed time in `evidence/tokens-time.md`. Missing telemetry → the metric is `blocked`, not `0`.

## 5. Measurement honesty — Confirmed

Do **not** invent numbers. Do **not** average around holes. Do **not** put `0`–`4` in a cell whose evidence was never produced.

| Metric | When it may receive `0`–`4` | Otherwise |
|---|---|---|
| Time (wall clock) | Host- or operator-logged elapsed time in `tokens-time.md` for **both** sides | `blocked` |
| Tokens | Host-reported input/output (or equivalent) in `tokens-time.md` for **both** sides | `blocked` |
| Field LCP / CLS / INP | Field (CrUX-class) data for that URL | `blocked` |
| Lab bundle | `npm run build` bytes logged for both sides | `blocked` |
| Lab nav / LCP / CLS | Tool actually emitted the entry (see `BROWSER_QA.md` §4 Gate G) | `blocked` |
| Orbit-drag / orbit FPS | PNG or instrumentation proves drag/FPS | `blocked` |
| Physical mobile / GPU | Device actually used | `blocked` |
| Unfocused `:focus` paint | Ring is in the PNG | `blocked` |

`blocked` is a **status**, not a score. It is **illegal** to write `2` or `3` (or any integer) for Time or Tokens when those rows are unmeasured. A filled integer without the evidence file is a fabricated score: discard that dimension for the pair.

Lab bundle bytes **are** in scope when measured. Dev-server load times are not comparable to production transfer. Record which.

## 6. Serialize browser QA + PNG provenance — Confirmed

One `browser_lock`, one `viewId`, one site at a time **across the whole machine**. List tabs → lock → work → unlock. Phase 1 shared the Electron MCP and locked the other port.

Pin `viewId`. Discard captures taken under the wrong lock or the other site’s tab.

Filename is a claim. **Open the PNG** before trusting `interpretation.md` or a gate row. Phase 1 control `product-laptop-option-velvet.png` was Natural linen at $4,180 — not velvet. Pixels win.

Per capture, record: filename, URL/route, CSS viewport and `innerWidth`, headed vs headless, timestamp relative to the last code change on that route, one-line **pixel** claim.

Stale PNG (predates last change to that route/state) → recapture. 3D before/after must show the claimed scene **and** the price/summary in the **same** image.

## 7. Evidence package — Confirmed layout

Per treatment workspace, **required** before scoring:

```text
evidence/
  brief-hash.txt
  fixture-hash.txt         # redesign only; omit on greenfield
  environment.md
  qa/                      # one record per check
  screenshots/             # capture only
  interpretation.md        # visual judgment of those captures
  interaction.md
  performance.md
  tokens-time.md           # actuals or the word blocked
  nondeterminism.md
  delivery.md
```

Checklist (pair invalid if any box is empty **and** the scorecard still has integers):

- [ ] Brief hash matches on both sides
- [ ] Fixture hash matches on both sides (redesign) or is absent on both (greenfield)
- [ ] Independent workspaces; no shared cache / `.aayamika/`
- [ ] Fresh sessions logged
- [ ] Same model + tools
- [ ] Same effort ceiling; high leftovers either fixed or rounds exhausted
- [ ] Environment log on both sides; diffs recorded
- [ ] PNGs opened (not filename-trusted)
- [ ] `tokens-time.md` exists; unmeasured Time/Tokens stay the word `blocked`
- [ ] Nondeterminism noted (LLM variance, layout/WebGL flake, live-web discovery)
- [ ] Delivery lists scope, deps, attribution, limitations

Preserve evidence. Do not overwrite the other treatment’s screenshots. Screenshots are not inspection.

Each treatment writes `evidence/environment.md` before claiming QA results: OS, agent host, model, browser (headed/headless), GPU/WebGL notes, network, viewport DPR, any protocol deviation. After both sides, a reviewer diffs the two files. Unavoidable differences are logged, not ignored.

## 8. Independent blind evaluation — Proposed reviewer count; Confirmed that Phase 3 was not blind

Phase 3 review used **labeled** paths. This set must not.

| Rule | Detail |
|---|---|
| Split roles | Builders and serialized QA operators are **not** the scoring reviewers. |
| Review pack | Copy rendered PNGs into unlabeled `blind-packs/pairs/{nn}/{A,B}/`. No `control` / `treatment` / skill names in paths, EXIF, or captions. |
| Sealed key | `blind-packs/assignment.key` maps `{nn, A\|B}` → `{control\|treatment}`. Reviewers do **not** read it until scores are filed. If no independent reviewers are available, mark **review pending** — do not simulate independence or invent blind scores. |
| Independent | At least **two** reviewers score the same pack separately. Do not confer until both have submitted. Reviewer count is still an Open Question; two is the floor for this protocol, not a published inter-rater standard. |
| What they see | Home + key journey + required 3D before/after (if any) + 390 crop of the same routes. Not repo trees, not skill files, not `tokens-time.md`. |
| What they write | `0`–`4` only on dimensions they can judge from pixels + the frozen brief. Time, Tokens, field CWV, orbit-drag, and any other `blocked` metric stay the literal word `blocked` — reviewers must not “estimate” them. |
| Unblind | After both reviews are filed, open the key. Record disagreements. Do not manufacture a single taste score. |

A reviewer who watched the build, or who can see `Aayamika-exp-xval-*-treatment` in a path, is not blind for that pair. Reseat or discard that review.

## 9. Scoring — Confirmed legality

Use `scorecard.template.md`. Duplicate one pair block per brief. Leave unused rows out; do **not** prefill 20 empty tables with invented scores.

Legal cell values for graded dimensions: `0` | `1` | `2` | `3` | `4` | `blocked` | `n/a`.

| Token | Meaning |
|---|---|
| `0`–`4` | Measured. Evidence pointer required. |
| `blocked` | Not measured or host-incapable. **Not a number.** |
| `n/a` | Dimension does not apply (e.g. functional 3D on a no-3D brief). |

Scale (only when the cell is an integer): `0` missing/unusable · `1` present but broken or generic · `2` usable, clear defects · `3` meets the brief · `4` clearly strong for this brief.

Functional 3D on a required-3D brief is binary-checked (real WebGL, option → object, price in the same PNG) **then** graded. CSS/video/static labeled as WebGL → invalid pair. WebGL added on a no-3D brief → miss, not a 3D win.

Same-industry briefs are scored for **distinguishability and business fit**, not arbitrary novelty.

## 10. Invalid pair — do not score as a fair test

- Shared workspace, cache, or `.aayamika/` state
- Shared conversation or plan
- Extra tools or a different model on one side
- Different briefs, or a rewritten/renamed identity on one side
- Pre-filled starter on one side (except independent copies of the named fixture)
- Reused Phase 1/2/3 site as this pair’s control or treatment
- Mid-run skill or registry edit
- Fabricated screenshots, scores, or performance numbers
- Integer scores on unmeasured Time / Tokens / field CWV / orbit-drag
- Visual pass claimed from DOM metrics or an uninspected PNG
- Required 3D faked with CSS / video / static render
- WebGL added on a no-3D brief and scored as a 3D win
- Parallel browser QA that mixed `viewId`s
- Leftover **high**/**blocker** (non-host-limit) with unused correction rounds, then scored as if the QA loop had done its job — the pair may still be **described**, but overall cannot be `pass`

Record the break and rerun, or discard the pair.

## 11. Review procedure

1. Confirm protocol compliance (isolation, freeze hashes, matching tools/model, budgets, environment log, brief/fixture hashes).
2. Confirm full-delivery browser evidence: **capture plus visual interpretation**.
3. Build the unlabeled review pack; keep the assignment key sealed.
4. Independent reviewers fill copies of `scorecard.template.md` (or a per-reviewer sheet with the same legality rules).
5. Unblind. Merge into one scorecard. Record disagreement.
6. Decide continue / revise / stop for the skill slice. **Do not** publish a general-effectiveness claim unless this set was actually run and the failed claims are disclosed.

## 12. Open questions

1. Exact N: **10** for this run. Named briefs in `briefs/` and `FREEZE.md`.
2. How many blind reviewers beyond two, and what agreement level is enough.
3. Product-wide default correction budget (`DECISIONS.md` ADR-014) vs this set’s ceiling of two rounds.
4. Host/browser combinations in CI versus manual checks.
5. Device/GPU tier for 3D performance fixtures. Until then, field CWV / orbit FPS / physical mobile stay `blocked`.
6. When (if ever) a host token API exists so Tokens can leave `blocked`.

# Recovery r2 — closeout (eval pending)

**Date:** 2026-12-14  
**Freeze (untouched):** skill `a7de3368` · registries `7f281739`  
**r2 meaning:** execution milestone (10/10 pairs built + headed QA + sealed packs). **Not** skill-effectiveness proof.  
**Phase 4:** **NOT READY — do not start.** Waiting: independent blind scores filed + explicit approval.

## 1. Pack audit (blind-packs/)

| Pair | Brief | A files | B files | Name parity | Notes |
|---|---|---|---|---|---|
| 01 | Rove Cycle (3D) | home, home-390, 3d-before, 3d-after | same | OK | PNG magic + non-tiny |
| 02 | Collar Tapworks (3D) | home, home-390, 3d-before, 3d-after | same | OK | |
| 03 | Fen Coat | home, home-390, note-after | same | OK | |
| 04 | Switchback Shell | home, home-390 | same | OK | No secondary journey PNG |
| 05 | Marrow Library | home, home-390, catalog | same | OK | No record/hold PNG |
| 06 | Ridge Share | home, home-390 | same | OK | No shares/pickup/signup PNG |
| 07 | Loan Ledger | home, loans | same | OK | **No home-390** |
| 08 | Kipper Slip | home, holds | same | OK | **No home-390** |
| 09 | Colophon Review | home, home-390, note-after | same | OK | |
| 10 | Banns Sheet | home, home-390, note-after | same | OK | |

**Verdict:** All ten A/B packs are present, comparable (matching filenames per pair), and usable for blind review.  
**Honest gaps:** missing required captures are **`blocked`**, not `n/a` and not guessed. `n/a` is reserved only for dimensions that are out of scope for that brief by design (rare on these sheets).

Sheets: `blind-packs/score-sheet-reviewer.md` and `score-sheet-reviewer-2.md` (pairs 01–10).  
Instructions: `blind-packs/README.md`.

**Reviewer-ready:** **yes** (with blocked cells disclosed below). Two independent humans; key stays sealed.

## 1b. QA matrix vs `RECOVERY_PROTOCOL.md` (incomplete → blocked)

Protocol minimum per side: Home 1280 **always**, Home 390 **always**, 3D before/after for functional-3D briefs, form journey for form briefs, filters/key journey for interaction briefs. Host metric limits (tokens / field CWV / orbit-drag / physical mobile) stay **`blocked`**.

| Pair | Protocol expectation | Pack / QA gap | Reviewer cell rule |
|---|---|---|---|
| 01–02 | 1280 + 390 + 3D before/after | Present | Score 3D/390 from pixels; Time/Tokens/`orbit-drag` = **blocked** |
| 03, 09, 10 | 1280 + 390 + form/note journey | Present | Score form/TOC from pixels; metrics **blocked** |
| 04 | 1280 + 390; journey/spec cues | No secondary journey PNG (thin) | Spec clarity: score only if visible on home/390; else **blocked** — do not invent |
| 05 | 1280 + 390 + catalog/filter journey | Catalog present; no record/hold PNG | Catalog usable from `catalog.png`; hold/record dimension **blocked** if sheet asks and PNG absent |
| 06 | 1280 + 390 + shares/pickup cues | No shares/pickup/signup PNG | Share pricing: score only if on home; pickup journey **blocked** if not visible |
| 07 | 1280 + **390 always** + loans UI | **`home-390` missing** | **390 readability = blocked** (both A/B) |
| 08 | 1280 + **390 always** + holds UI | **`home-390` missing** | **390 readability = blocked** (both A/B) |

**Also blocked (all pairs, host limits):** Time, Tokens, field CWV, orbit-drag / orbit FPS, physical mobile.  
**Do not** backfill missing PNGs for scoring theater. **Do not** mark missing evidence `n/a`.

## 2. Sealed-key protocol (do not unseal yet)

`blind-packs/assignment.key` remains **SEALED**.

1. Two independent humans each receive: `blind-packs/pairs/`, the matching score sheet, and README — **not** the key.  
2. Each files a completed sheet (cells only: `0`–`4` | `blocked` | `n/a`). Missing evidence → **`blocked`**.  
3. Coordinator confirms both sheets are on disk / returned (date + reviewer names).  
4. **Only then** open `assignment.key` and map A/B → control/treatment into `scorecard-r2.md`.  
5. Never invent winners before step 4. Never unseal for “a peek.”

### Reviewer handoff (coordinator checklist)

- [ ] Give Reviewer 1: `pairs/`, `score-sheet-reviewer.md`, `README.md`  
- [ ] Give Reviewer 2: `pairs/`, `score-sheet-reviewer-2.md`, `README.md`  
- [ ] Confirm neither received `assignment.key` or workspace/control labels  
- [ ] Confirm both know: missing capture → `blocked`; never estimate metrics  
- [ ] File completed sheets with name + date; **then** unseal

## 3. Framing / deviation audit → claim legality

Sources: `DEVIATIONS_R2.md`, `RESOURCE_INTEL_SUMMARY.md`, `RECOVERY_PROTOCOL.md`, `EXPANDED_R2_REPORT.md`. Builder prompts themselves were not archived as separate files; framing is reconstructed from those logs.

| Factor | What happened | Claim class |
|---|---|---|
| Skill + registries frozen; isolation C vs T | Holds | Supports controlled comparison of **delivery under protocol** |
| Fresh sessions; coordinator did not fill site code | Holds (03-t QA CSS fix by **builder**) | Protocol-valid builds |
| Treatment prompts pointed at frozen skill and **restated** discover→select / `resource-intel.md` | Light operator framing | **Framing-assisted**, not pure skill-only elicitation |
| Resource-first enforcement documentary only | No hard fail if search skipped; JSON self-report | Cannot claim auto-enforced reuse |
| Required-3D treatments: bike + tap meshes **procedural** 2/2 | Registry + live class miss | Product gap; not a reuse win for SKU mesh |
| HDRI/textures/fonts reused on 01-t / 02-t | Documented trail | OK as resource-trail evidence **under framing** |
| Path location vs FREEZE (workspaces under recovery/) | Logged deviation | Does not invalidate C/T isolation |
| Tokens / field CWV / orbit-drag / physical mobile | Blocked | Must stay `blocked` |
| Incomplete QA captures (07/08 390; thin 04–06 journeys) | Protocol matrix short | Affected cells **`blocked`**; pair still reviewable on present PNGs |
| Blind scores | Pending | **No effectiveness / winner claims** |

### Legal claims language (use only these until blind scores + unseal)

**Allowed (execution / process):**

- “r2 completed 10/10 controlled pairs under freeze; blind packs sealed; evaluation pending.”
- “Treatments produced resource-intel trails for HDRI/materials/fonts on required-3D briefs.”
- “Procedural frequency for required-3D product meshes was 2/2 given furniture-skewed registry and live class misses (bike, tap).”

**Not allowed (skill-only effectiveness / publishable study):**

- “Aayamika beats control” / “skill is proven” / invented blind winners.
- “Skill alone caused resource-first behavior” (framing restated phases).
- “Registry reuse covers product SKUs” (bike/tap procedural).
- Estimates for blocked metrics or scores for missing captures.

After both reviewers file and key unseals: effectiveness claims may be drafted **only** from those scores, still noting framing-assisted treatment prompts, registry class gaps, and blocked cells.

## 4. Closeout statement

- Packs ready; independent human eval **pending**.  
- `assignment.key` still sealed.  
- r2 = **execution milestone ≠ effectiveness proof**.  
- Skill/registries freeze preserved for this closeout (docs only).  
- Phase 4 **not started** and **NOT READY**.  
- Plan corrections (registry band, enforcement cross-checks, V1–V4): `RESOURCE_INTELLIGENCE_PLAN.md` — **not implemented**.

See also: `RESOURCE_INTELLIGENCE_PLAN.md` (plan only; not implemented).

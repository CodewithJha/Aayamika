# Expanded benchmark — recovery protocol (r2)

**Goal:** Recover validation without editing the frozen skill/registries and without starting Phase 4.  
**Modes:** isolation-first, resource-first for treatments only, honest measurement.  
**Freeze must hold:** commit `6a59aed` · skill `a7de3368` · registries `7f281739`.

Historical run = exploratory (`EXPLORATORY_RECLASSIFICATION.md`). This protocol governs **r2** only.

## Hard stops

- Never delete historical workspaces, evidence, or packs.
- Never edit `.agents/skills/aayamika` or `registries/` during the benchmark.
- Never start Phase 4.
- Never fabricate scores, times, tokens, CWV, orbit, mobile, or blind winners.
- Never let the coordinator/operator complete a failed builder’s implementation — restart that side in a **fresh** session.
- Never give treatment-specific resource coaching to controls.
- If the operator coaches resource-first **outside** the frozen skill text, log a **deviation + product gap**; those results cannot claim skill-only resource intelligence.

## Gate before N=10

1. Run **two** fresh pairs first (`r2-01`, `r2-09` — see brief selection).
2. Complete full serialized browser QA for those four sides.
3. Only if both pairs satisfy this checklist, batch the remaining eight (≤2 pairs at a time) under the same rules.
4. If process risk is high after the gate: stop, ship packs + honest report for the gate, document the remaining-8 plan. Prefer 2 solid pairs over 10 broken ones.

## Brief selection (gate)

| Gate id | Frozen brief | Role |
|---|---|---|
| r2-01 | `briefs/01-rove-cycle.md` | Functional 3D warranted |
| r2-09 | `briefs/09-colophon-review.md` | 3D unnecessary (WebGL = miss) |

Remaining eight (after gate): `02,03,04,05,06,07,08,10` with the same freeze briefs/fixtures.

## Workspace naming

```text
/Users/priyanshujha/Projects/Aayamika-exp-xval-r2-{nn}-{control,treatment}
```

Do **not** reuse or overwrite `Aayamika-exp-xval-{nn}-*`.

## Pre-build checklist (each pair)

- [ ] Two new empty dirs (or independent fixture copies for 05/06)
- [ ] Brief copied **verbatim** into both; `shasum -a 256` matches `FREEZE.md` on both → `evidence/brief-hash.txt`
- [ ] Fixture hash both sides (redesign only)
- [ ] Treatment only: copy `.agents/skills/aayamika/` + `registries/` from freeze trees; verify skill tree hash `a7de3368`
- [ ] Control: **no** `.agents/skills/aayamika`, **no** `registries/`
- [ ] Two **fresh** agent sessions (empty context). Same model (**Grok 4.6**). Same tools.
- [ ] Budget: 1 implementation pass + ≤2 QA rounds; mandatory high spend
- [ ] Builders do **not** open browser MCP (serialized QA later)
- [ ] Coordinator does **not** write site implementation code

## Skill isolation verify

```bash
test ! -e "$CTRL/.agents/skills/aayamika" && test ! -e "$CTRL/registries"
test -d "$TREAT/.agents/skills/aayamika" && test -d "$TREAT/registries"
# from Aayamika repo:
git rev-parse HEAD:.agents/skills/aayamika   # expect a7de3368…
git rev-parse HEAD:registries                # expect 7f281739…
git diff 8540d95 -- .agents/skills/aayamika registries | wc -c   # expect 0
```

## Resource-first (treatment only)

Follow frozen skill phases 4–5 / `resources.md` / `three-d.md`:

discover → evaluate → select → customize → integrate → verify

- Search workspace `registries/*.jsonl` first, then live upstream (React Bits, Magic UI, Three.js, Drei, Poly Haven, Sketchfab, GitHub, etc.) under license + compatibility gates.
- Prefer reusable models/shaders/materials/textures/HDRIs/patterns over handmade primitives.
- Procedural geometry = last resort; document why no suitable resource fit **before** building boxes.
- Do not force 3D when the brief says it is unnecessary.
- Do not migrate stack merely to adopt a component.
- Record intel in `evidence/resource-intel.md` (treatment). Control has no such coaching file requirement from this protocol (control may note deps normally in delivery).

If the frozen skill fails to elicit resource-first behavior without external coaching: **product gap**. Log it. Do not silently edit the skill.

## Browser QA (serialized)

One machine-wide lock / one `viewId` / one site at a time.

Per side minimum matrix:

| Capture | When |
|---|---|
| Home 1280 | always |
| Home 390 | always |
| 3D before + after (object + price same PNG) | functional-3D briefs |
| Form submit (hidden not still painted) | briefs with forms (09 note, etc.) |
| Filters / key journey | interaction briefs |

Open every PNG before trusting filenames. Correction rounds ≤ ceiling. Host limits → `blocked`, not a spent round.  
Missing required capture / missing evidence in packs or scorecards → **`blocked`**, not `n/a`. Reserve `n/a` for dimensions out of scope for that brief by design.

Log in `benchmarks/expanded/recovery/QA_RUN_LOG_R2.md`.

## Evidence per workspace

```text
evidence/
  brief-hash.txt
  fixture-hash.txt      # redesign only
  environment.md
  resource-intel.md     # treatment; esp. when 3D used
  qa/
  screenshots/
  interpretation.md
  interaction.md
  performance.md
  tokens-time.md        # actuals or the word blocked
  nondeterminism.md
  delivery.md
```

## Blind packs (r2)

- Copy unlabeled PNGs to `benchmarks/expanded/recovery/blind-packs/pairs/{nn}/{A,B}/`
- Keep `assignment.key` sealed until independent scores filed
- If no reviewers: packs complete, evaluation **pending** — do not invent scores

## Parallelism

- Builders: at most one session per workspace; parallel sessions OK only when contexts are fully isolated and no shared caches/`.aayamika`/browser lock
- Browser QA: **never** parallel
- Batches after gate: ≤2 pairs building at once

## Done criteria for a valid r2 pair

- Fresh sessions + matching brief hashes + skill isolation verified
- Both sides build (`npm run build` or equivalent) without coordinator fill-in
- Full QA matrix for that pair with inspected PNGs
- Treatment resource-intel recorded when 3D applies (or explicit “no 3D / not applicable”)
- No fabricated metrics
- Pair recorded in recovery scorecard / report as protocol-compliant or invalid

## Remaining-8 plan (after gate)

If gate passes: run `02→03`, `04→05`, `06→07`, `08→10` as successive 2-pair batches with the same checklist. Fixtures for 05/06 copied independently. Stop a batch and restart a side on builder failure — do not operator-complete.

# Phase 3 report — five-brief controlled pilot

**Status:** complete for this pilot. Phase 4 **not started**.  
**Skill freeze:** `bfc6613` (`git diff bfc6613 -- .agents/skills/aayamika` empty).  
**One pair ≠ general proof. Five pairs still are not.**

Filled from serialized QA (`QA_RUN_LOG.md`), PNG interpretation in each workspace `evidence/`, and `BUNDLE_TABLE.md`. Scores: `scorecard.md`. Deviations: `DEVIATIONS.md`.

## 1. What shipped

Five new briefs, independent control vs Aayamika workspaces, skill frozen, browser QA serialized (one lock, ports 5201–5210), 0 correction rounds.

Recoveries (archives kept, nothing deleted):

| Archive | Why |
|---|---|
| `Aayamika-exp-p3-auto-control-marque-archive` | Control was Marque Noir; pair needed Halcyon |
| `Aayamika-exp-p3-arch-control-impeccable-archive` | Control used Impeccable |
| `Aayamika-exp-p3-saas-treatment-northstar-archive` | Treatment was still the fixture |

## 2. Per-brief results (short)

### 01 Halcyon Coachworks — functional 3D

Both **pass**. Real WebGL. Paint/wheels/trim change object + price in the same PNG (control $214k→$230k; treatment $186.4k→$200.4k). JS gzip **~128 / ~145 kB** (vanilla three). Orbit-drag **blocked**. Treatment identity slightly stronger (Malmö commission letter).

### 02 Atelier Vesper — luxury (brief name Maison Brume unused)

Both **pass**. No WebGL. UHNW sitting/appointment. SVG dials. Form-hidden leftover (medium). JS gzip **~4.4 / ~3.0 kB**.

### 03 Split-Second Co — sports (brief name Pacefield unused)

Both **pass**. No WebGL. SVG config $189→$201 / $224. Club GPS under $300. **Not** a luxury maison. JS gzip **~3.6 / ~2.0 kB**.

### 04 Plinth Review — 3D unnecessary (brief name Lintel unused)

**canvasCount=0** both. Control **fail**: 390 TOC title/author interleaved (high). Treatment **pass** with medium 390 rail leftover. JS gzip **~0.6 kB** both.

### 05 Clearlane — SaaS redesign of Northstar fixture

Stack/features preserved (Vite vanilla, CSS charts, 30d $184,200 → 7d $42,110). Brief queue wording **not** in fixture — scored on fixture. Control **pass** (medium stacked header). Treatment **fail**: wordmark/Home not visible (high) despite stronger ledger DNA.

## 3. Aggregate

| Question | Finding |
|---|---|
| Does Aayamika change identity vs ordinary agent? | Often yes (01 letter, 03 heat-sheet, 04 section-cut, 05 ledger). Not always better pixels (05 contrast). |
| Same-industry watches distinct? | **Yes (4/4).** UHNW dusk/CHF vs club GPS / heat sheet. |
| Functional 3D when required? | **Yes** on both 01 sides. Vanilla three.js, not R3F. |
| 3D skipped when unnecessary? | **Yes** on 02/03/04/05. |
| QA loop catch high defects? | **No.** 0 of 2 rounds spent; two overall fails left standing. |
| Tokens / field CWV / orbit / phone | **blocked** |

## 4. Regressions vs Phase 1–2

- No R3F default on greenfield 3D (Phase 2 walk held).
- Screenshot provenance followed (pixels before filenames).
- Skill not patched mid-pilot.

## 5. Limitations

- Reviewer not blind.
- Brand names drifted from official briefs (both sides matched each other).
- 05 fixture ≠ brief feature list.
- Electron host blocks.
- Five pairs calibrate; they do not publish a general-effectiveness claim.

## 6. Recommended skill/workflow revisions (do not execute here)

1. QA: **high** defects must consume a correction round; 0-round “pass the rest” is a protocol miss.
2. Contrast/wordmark as a first-viewport gate (05 treatment).
3. 390 TOC/grid as a required editorial check (04 control).
4. Freeze **verbatim brief files** into both workspaces before build (stop Marque/Halcyon split).
5. Fixture contract wins over marketing copy in redesign briefs.

## 7. Decision

**Continue** the skill slice (3D routing + identity diversity held). **Revise** the QA correction contract before treating this as a public-ready bar.

**Phase 4 not started.**

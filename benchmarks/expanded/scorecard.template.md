# Scorecard template — expanded 10-brief set

**Empty template.** Do not copy Phase 3 numbers into this file.  
Fill only after pairs exist. **Illegal** to put `0`–`4` on Time, Tokens, field CWV, orbit-drag, orbit FPS, or physical mobile when those rows are `blocked`.

Historical filled scorecard: `benchmarks/phase3/scorecard.md` (leave it).

Reviewer(s): _independent, unlabeled pack — not the builder_  
Blind review: **required** (`protocol.md` §8)  
Date:  
QA log:  
Deviations:  
Assignment key unsealed: no / yes (date)

## Scoring legality — Confirmed

A cell may contain **only** one of: `0` | `1` | `2` | `3` | `4` | `blocked` | `n/a`.

| Rule | 
|---|
| Unmeasured metrics **must** be the word `blocked`. Never `0`, `2`, `3`, or any other integer. |
| **Time** and **Tokens** start as `blocked` below. Replace with `0`–`4` **only** if `evidence/tokens-time.md` has host-reported numbers for **both** sides of that pair. |
| Field CWV, orbit-drag, orbit FPS, physical mobile, unfocused `:focus` stay `blocked` unless that evidence exists. |
| `n/a` is for dimensions the brief does not ask (functional 3D on a no-3D brief). It is not a hiding place for missing measurement. |
| An integer without an evidence pointer is invalid. Discard that dimension. |
| Do not average `blocked` with integers. Do not treat `blocked` as `2`. |

Scale (integers only): `0` missing/unusable · `1` present but broken or generic · `2` usable, clear defects · `3` meets the brief · `4` clearly strong for this brief.

## Protocol compliance (duplicate columns per pair)

| Check | NN id |
|---|---|
| Independent clean workspaces | |
| Fresh sessions | |
| Same model / version | |
| Same tool access | |
| Effort ceiling 1 pass + ≤2 QA rounds | |
| High/blocker (non-host-limit) spent remaining rounds? | |
| Skill freeze hash (treatment only) | |
| Brief hash match (both sides) | |
| Fixture hash match (redesign) / absent (greenfield) | |
| Identity matches frozen brief (no renamed brand) | |
| Browser QA serialized (one lock) | |
| PNG provenance (pixels inspected, not filenames) | |
| Environment log present | |
| Nondeterminism documented | |
| Prior experiment sites not reused as this pair’s start | |
| Blind pack unlabeled until scores filed | |
| Time/Tokens numeric only if `tokens-time.md` measured both | |
| Pair valid to score? | yes / no (if no: stop; do not fill integers) |

Environment differences (paste, do not invent):

```text

```

## Effort (log, not a grade)

Copy one row per side. **Wall time** and **Host tokens** are strings: a measured quantity, or the word `blocked`. They are not 0–4.

| Pair | Side | Wall time | Host tokens | Pass done? | QA rounds used (max 2) | High leftover with unused rounds? | Stopped because |
|---|---|---|---|---|---|---|---|
| NN | control | blocked | blocked | | | | |
| NN | treatment | blocked | blocked | | | | |

## Output dimensions — one block per pair (copy)

Delete unused dimension rows. Do **not** prefill integers. Time / Tokens remain `blocked` until measured.

### NN — _{brief id}_ _{role}_

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | | | | |
| Business relevance | | | | |
| Originality | | | | |
| Functional 3D | n/a or _integer_ | n/a or _integer_ | | CSS/video ≠ WebGL |
| Stack preserved (redesign) | n/a | n/a | | Fixture contract, not brief marketing copy |
| Features preserved (redesign) | n/a | n/a | | Fixture contract |
| Accessibility | | | | Unfocused `:focus` → blocked unless ring in PNG |
| Responsive | | | | |
| Performance (lab; no field CWV) | | | | Field vitals stay blocked |
| Bundle (`npm run build` bytes) | | | | |
| Time | blocked | blocked | `tokens-time.md` | **Illegal** to replace with 0–4 unless both sides measured |
| Tokens | blocked | blocked | `tokens-time.md` | **Illegal** to replace with 0–4 unless both sides measured |

3D checklist when the brief requires functional 3D (binary; orbit-drag stays `blocked` unless a PNG proves drag):

| Signal | Control | Treatment | Evidence |
|---|---|---|---|
| Real WebGL/WebGPU, not CSS/video | | | |
| Named option changes the object | | | |
| Price/spec in sync in the same PNG | | | |
| Orbit/inspect | blocked | blocked | |
| Reduced-motion path | | | |
| No-WebGL fallback | | | |

If the brief says 3D is unnecessary: `canvasCount` should be 0; adding a scene is a miss. Do not grade “Functional 3D” as a win.

## Same-industry differentiation

Score whether the two (or more) same-industry sites could be mistaken for one identity. Business-appropriate difference is the bar; arbitrary novelty is not.

| Comparison | Distinguishable? (`0`–`4` or `blocked`) | Business fit of each | Notes / PNG pointers |
|---|---|---|---|
| Control A vs control B | | | |
| Treatment A vs treatment B | | | |

A treatment that makes both look like one template fails this row even if each site is pretty.

## Blind pairwise

Filed **before** unblinding. Reviewers saw `A` / `B` only.

```text
Pair NN: preferred A | preferred B | tie | invalid
Reason (pixels + brief, not treatment names):
```

After unblind, map A/B using `review-pack/assignment.key`. Do not edit the reason text to favor a treatment.

## Decision for the skill slice

Fill **after** this set is actually run. Until then leave unchecked.

- [ ] Continue
- [ ] Revise
- [ ] Stop

Rationale:

_Five-brief Phase 3 is calibration only. Do not paste its continue/revise ticks here as if they were this set’s result._

Known limitations:

- Tokens / field CWV / orbit-drag / physical mobile: `blocked` on current Cursor Electron host unless a new API appears.
- Reviewer count and agreement threshold: Open Question.
- `DESIGN_SYSTEM.md` §9.2 numeric diversity bars: still uncalibrated until this set is scored.

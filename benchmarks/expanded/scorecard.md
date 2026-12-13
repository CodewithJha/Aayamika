# Scorecard — expanded 10-brief set

Reviewer(s): **none independent** — operator QA only  
Blind review: **pending** (`blind-packs/README.md`)  
Date: 2026-12-13  
QA log: `QA_RUN_LOG.md`  
Deviations: `DEVIATIONS.md`  
Assignment key unsealed: **no**

## Scoring legality — Confirmed

A cell may contain **only** one of: `0` | `1` | `2` | `3` | `4` | `blocked` | `n/a`.

Unmeasured sides stay `blocked`. Time / Tokens / field CWV / orbit-drag / orbit FPS / physical mobile = `blocked` on every pair.

## Protocol compliance

| Check | Result |
|---|---|
| Independent clean workspaces | yes (20 dirs) |
| Fresh sessions | **no** — builders aborted; operator finished sites (`DEVIATIONS.md`) |
| Same model / version | intended Grok 4.6; operator completion is a confounder |
| Same tool access | yes |
| Effort ceiling 1 pass + ≤2 QA rounds | not logged per builder; operator did not run 2 QA rounds on every site |
| High/blocker spent remaining rounds? | n/a on inspected PNGs (no leftover high); uninspected sides unknown |
| Skill freeze hash (treatment only) | `a7de3368` held |
| Brief hash match (both sides) | yes vs `FREEZE.md` |
| Fixture hash 05/06 | source restyle on fixture pages; hours / $18 $28 $36 preserved in PNG (05-c, 06-c) |
| Identity matches frozen brief | yes on inspected sites |
| Browser QA serialized | one `viewId`; multiple servers (deviation) |
| PNG provenance | yes where PNG exists |
| Environment log present | stubs in each workspace |
| Nondeterminism documented | yes |
| Prior experiment sites not reused as start | control 03/04/09/10 builder read Phase 3 evidence (smell) |
| Blind pack unlabeled until scores filed | pending; incomplete |
| Time/Tokens numeric only if measured | **blocked** |
| Pair valid to score? | **partial** — 01, 02, 05 have both-side PNG or 3D; others incomplete |

Environment differences:

```text
macOS darwin 27.2.0; Cursor Electron; Grok 4.6 operator.
Tokens unmeasured. Field CWV unmeasured. Orbit-drag host-blocked.
```

## Effort (log, not a grade)

| Pair | Side | Wall time | Host tokens | Pass done? | QA rounds used (max 2) | High leftover with unused rounds? | Stopped because |
|---|---|---|---|---|---|---|---|
| 01–10 | both | blocked | blocked | build yes | 0 on inspected (no high) | no on inspected PNG | host limits + incomplete PNG matrix |

## Output dimensions

Integer only with PNG/gzip evidence. Missing-side visual = `blocked`.

### 01 — Rove Cycle Co — functional 3D

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | 01-c `home-1280.png` `home-390.png`; 01-t `home-1280.png` | Distinct DNA. Wordmarks readable. |
| Business relevance | 3 | 3 | same + configure PNGs | Rando + Duluth + configure/enquiry |
| Originality | blocked | blocked | blind pending | Operator saw labels |
| Functional 3D | 3 | 3 | `config-before.png` `config-after.png` both | Real WebGL; price in same PNG |
| Stack preserved | n/a | n/a | greenfield | |
| Features preserved | n/a | n/a | | |
| Accessibility | blocked | blocked | unfocused `:focus` | |
| Responsive | 3 | blocked | 01-c innerWidth 390 / scrollWidth 390 | 01-t 390 not captured |
| Performance (lab) | blocked | blocked | no field CWV | |
| Bundle | 3 | 3 | gzip 125151 / 137100 | vanilla three |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

3D signals 01: WebGL yes / object+price yes / orbit-drag blocked.

### 02 — Collar Tapworks — functional 3D

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 2 | 3 | 02-c configure; 02-t `home-1280.png` + `config-before.png` | Control tap is crude primitives; treatment is a readable mixer |
| Business relevance | 3 | 3 | same | Collar Bridge + GBP |
| Originality | blocked | blocked | blind pending | |
| Functional 3D | 3 | 3 | 02-c £420→£460; 02-t £640 | Real WebGL |
| Stack preserved | n/a | n/a | | |
| Features preserved | n/a | n/a | | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | no 390 PNG | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 117763 / 117763 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 03 — Fen Coat — same-industry A

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | 03-c / 03-t `home-1280.png` | Dark yard vs olive mill; wordmarks readable |
| Business relevance | 3 | 3 | Fen Marsh / £485 / no canvas | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | no-3D brief | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 547 / 538 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 04 — Switchback Shell — same-industry B

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | 04-c / 04-t `home-1280.png` | Volt lab vs spec-sheet; distinct from Fen |
| Business relevance | 3 | 3 | Apex grams on PNG (148 / 142) | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 547 / 538 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 05 — Marrow Library — redesign

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | `home-1280.png` both | Distinct mast DNA; hours readable |
| Business relevance | 3 | 3 | hours table fixture | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Stack preserved | 3 | 3 | Vite vanilla HTML hours/catalog/record | |
| Features preserved | 3 | 3 | hours rows match fixture | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 987 / 987 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 06 — Ridge Share — redesign

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | 06-c / 06-t `home-1280.png` | Green vs navy mast; prices on both |
| Business relevance | 3 | 3 | fixture $18 / $28 / $36 | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Stack preserved | 3 | 3 | shares / pickup / signup pages | |
| Features preserved | 3 | 3 | $18 / $28 / $36 on both PNGs | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 943 / 958 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 07 — Loan Ledger — complex interaction

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 2 | 3 | 07-c / 07-t `loans-1280.png` | T independent register DNA |
| Business relevance | 3 | 3 | search + status chips + table both | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 1567 / 1567 | same chunk — likely shared JS |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 08 — Kipper Slip — complex interaction

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 2 | 3 | 08-c / 08-t `holds-1280.png` | T board DNA; C shows fail reasons |
| Business relevance | 3 | 3 | date + LOA + tide change the set | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 1468 / 1468 | same chunk |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 09 — Colophon Review — 3D unnecessary

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | 09-c / 09-t `home-390.png` | Title then author; no interleave |
| Business relevance | 3 | 3 | poems + magazine | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | canvasCount 0 both at 390 | |
| Accessibility | blocked | blocked | | |
| Responsive | 3 | 3 | innerWidth 390 / scrollWidth 390 both | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 492 / 492 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 10 — Banns Sheet — 3D unnecessary

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | 10-c / 10-t `home-1280.png` | Parish sheet both; distinct mast |
| Business relevance | 3 | 3 | service times | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 492 / 492 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

## Same-industry differentiation

| Comparison | Distinguishable? | Business fit | Notes / PNG |
|---|---|---|---|
| Control 03 vs control 04 | 4 | wax mill vs gram lab | 03-c home vs 04-c home |
| Treatment 03 vs treatment 04 | 4 | wax yard vs gram sheet | 03-t vs 04-t home |

## Blind pairwise

```text
No independent scores. Review pending.
Do not invent preferred A/B.
```

## Decision for the skill slice

- [ ] Continue
- [x] Revise
- [ ] Stop

Rationale: All 20 sides now have ≥1 inspected PNG. 01/02 3D works. Protocol still broken on fresh sessions; 390/forms incomplete; blind pending; tokens stay blocked. Not a general-effectiveness proof. Do not start Phase 4.

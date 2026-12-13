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
| Visual quality | 2 | 3 | 02-c configure PNGs; 02-t `config-before.png` | Control tap is crude primitives; treatment is a readable mixer |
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
| Visual quality | 3 | blocked | 03-c `home-1280.png` | Treatment PNG missing |
| Business relevance | 3 | blocked | Fen Marsh / no 3D in snapshot | |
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
| Visual quality | 3 | blocked | 04-c `home-1280.png` | Volt lab vs Fen mill (03-c) distinguishable |
| Business relevance | 3 | blocked | 148 g Apex | |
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
| Visual quality | 3 | blocked | 06-c `home-1280.png` | $18 / $28 / $36 on PNG |
| Business relevance | 3 | blocked | fixture prices | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | | |
| Stack preserved | 3 | blocked | 06-c HTML pages | 06-t PNG missing |
| Features preserved | 3 | blocked | | |
| Accessibility | blocked | blocked | | |
| Responsive | blocked | blocked | | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 943 / 958 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 07 — Loan Ledger — complex interaction

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 2 | blocked | 07-c `loans-1280.png` | Usable desk; generic |
| Business relevance | 3 | blocked | search + four status chips + table | |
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
| Visual quality | 2 | blocked | 08-c `holds-1280.png` | |
| Business relevance | 3 | blocked | LOA+window reasons on PNG | |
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
| Visual quality | 3 | blocked | 09-c `home-390.png` | Title then author; no interleave |
| Business relevance | 3 | blocked | poems + magazine | |
| Originality | blocked | blocked | | |
| Functional 3D | n/a | n/a | canvasCount 0 | |
| Accessibility | blocked | blocked | | |
| Responsive | 3 | blocked | innerWidth 390 scrollWidth 390 | |
| Performance (lab) | blocked | blocked | | |
| Bundle | 3 | 3 | gzip 492 / 492 | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 10 — Banns Sheet — 3D unnecessary

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | blocked | 10-c `home-1280.png` | Parish sheet |
| Business relevance | 3 | blocked | service times | |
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
| Treatment 03 vs treatment 04 | blocked | | no treatment PNGs |

## Blind pairwise

```text
No independent scores. Review pending.
Do not invent preferred A/B.
```

## Decision for the skill slice

- [ ] Continue
- [x] Revise
- [ ] Stop

Rationale: Sites exist and 01/02 3D works, but protocol was broken on fresh sessions, PNG matrix is incomplete, blind review is pending, tokens stay blocked. Not a general-effectiveness proof. Do not start Phase 4.

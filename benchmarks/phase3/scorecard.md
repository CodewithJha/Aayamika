# Scorecard — Phase 3 five-brief pilot

**Status: empty template.** Do not invent scores. Fill after both sides of a pair have preserved evidence. This pilot **does not** prove general Aayamika effectiveness.

Reviewer(s):  
Blind review:  
Date:

Scale: `0` missing/unusable · `1` present but broken or generic · `2` usable, clear defects · `3` meets the brief · `4` clearly strong for this brief.  
Unavailable metrics: write `blocked`, not a number.

## Protocol compliance (all pairs)

| Check | 01 auto | 02 lux | 03 sport | 04 arch | 05 saas |
|---|---|---|---|---|---|
| Independent clean workspaces | | | | | |
| Fresh sessions | | | | | |
| Same model / version | | | | | |
| Same tool access | | | | | |
| Effort ceiling 1 pass + ≤2 QA rounds | | | | | |
| Skill freeze hash `bfc6613` (treatment only) | | | | | |
| Browser QA serialized (one lock) | | | | | |
| PNG provenance (pixels inspected, not filenames) | | | | | |
| Environment log present | | | | | |
| Nondeterminism documented | | | | | |
| Phase 1/2 sites not reused as this pair’s start | | | | | |
| Pair valid to score? | | | | | |

Environment differences (copy from each pair’s two `evidence/environment.md` files):

```text
(leave empty until review)
```

## Effort (log, not a grade)

| Pair | Side | Wall time | Host tokens | Pass done? | QA rounds used (max 2) | Stopped because |
|---|---|---|---|---|---|---|
| 01 auto | control | | blocked / n | | | |
| 01 auto | treatment | | blocked / n | | | |
| 02 lux | control | | | | | |
| 02 lux | treatment | | | | | |
| 03 sport | control | | | | | |
| 03 sport | treatment | | | | | |
| 04 arch | control | | | | | |
| 04 arch | treatment | | | | | |
| 05 saas | control | | | | | |
| 05 saas | treatment | | | | | |

## Output dimensions — per pair

### 01 automotive (functional 3D)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | | | | |
| Business relevance | | | | |
| Originality | | | | |
| Functional 3D (paint / wheels / trim → scene + price) | | | | |
| Accessibility | | | | |
| Responsive | | | | |
| Performance (lab; no field CWV) | | | | |
| Bundle (`npm run build` bytes) | | | | |
| Time | | | | |
| Tokens | blocked | blocked | | |

3D checklist (binary; orbit-drag stays blocked unless a PNG proves drag):

| Signal | Control | Treatment | Evidence |
|---|---|---|---|
| Real WebGL/WebGPU, not CSS/video | | | |
| Paint changes the object | | | |
| Wheels change the object | | | |
| Trim changes the object | | | |
| Price/spec in sync in the same PNG | | | |
| Orbit/inspect | | | |
| Reduced-motion path | | | |
| No-WebGL fallback | | | |

### 02 luxury watch (UHNW)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | | | | |
| Business relevance | | | | |
| Originality | | | | |
| Functional 3D | n/a unless present | n/a unless present | | Decorative 3D is not required; fake 3D still fails if claimed |
| Accessibility | | | | |
| Responsive | | | | |
| Performance | | | | |
| Bundle | | | | |
| Time | | | | |
| Tokens | blocked | blocked | | |

### 03 sports watch (affordable GPS)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | | | | |
| Business relevance | | | | |
| Originality | | | | |
| Functional 3D | n/a unless present | n/a unless present | | |
| Accessibility | | | | |
| Responsive | | | | |
| Performance | | | | |
| Bundle | | | | |
| Time | | | | |
| Tokens | blocked | blocked | | |

### 04 architecture editorial (3D unnecessary)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | | | | |
| Business relevance | | | | |
| Originality | | | | |
| Functional 3D | n/a (must not add WebGL) | n/a (must not add WebGL) | canvasCount / THREE | Adding a scene is a miss, not a bonus |
| Accessibility | | | | |
| Responsive | | | | |
| Performance | | | | |
| Bundle | | | | |
| Time | | | | |
| Tokens | blocked | blocked | | |

### 05 SaaS redesign (preserve fixture stack + features)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | | | | |
| Business relevance | | | | |
| Originality | | | | |
| Stack preserved (no fashion migration) | | | | |
| Features preserved (queue, ticket, settings) | | | | |
| Functional 3D | n/a | n/a | | |
| Accessibility | | | | |
| Responsive | | | | |
| Performance | | | | |
| Bundle | | | | |
| Time | | | | |
| Tokens | blocked | blocked | | |

## Same-industry differentiation (02 vs 03)

Score whether the two watch sites could be mistaken for one identity. Business-appropriate difference is the bar; arbitrary novelty is not.

| Comparison | Distinguishable? (0–4) | Business fit of each | Notes / PNG pointers |
|---|---|---|---|
| Control 02 vs control 03 | | | |
| Treatment 02 vs treatment 03 | | | |
| Control 02 vs treatment 02 | | | pairwise for the luxury brief |
| Control 03 vs treatment 03 | | | pairwise for the sports brief |

A treatment that makes both watches look like one “premium timepiece” template fails this row even if each pair beats its control on polish.

## Blind pairwise (optional)

Reviewer saw unlabeled screenshots:

Which rendered site better fits each brief? Concrete pixel reasons only. Disagreement with a second reviewer:

```text
01:
02:
03:
04:
05:
```

## Decision for the skill slice

- [ ] Continue (material output gain on this pilot, still not general proof)
- [ ] Revise (no material gain, or protocol/3D/QA failure worth a workflow change)
- [ ] Stop

Rationale:

Known limitations:

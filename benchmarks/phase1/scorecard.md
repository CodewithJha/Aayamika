# Scorecard — Phase 1 Atelier Lane pair

**Status: empty.** Do not fill with estimated, placeholder, or example scores. Fill only after both treatments have preserved browser evidence.

Pair id:  
Reviewer(s):  
Blind review: yes / no  
Date:  

This pair **does not** prove general Aayamika effectiveness.

## Protocol compliance

| Check | Control | Treatment | Notes |
|---|---|---|---|
| Independent clean workspace | | | |
| Fresh session | | | |
| Same model / version | | | |
| Same tool access | | | |
| Comparable effort ceiling | | | |
| Environment log present | | | |
| Browser evidence preserved | | | |
| Nondeterminism documented | | | |
| Pair valid to score? | | | If no, stop. Do not invent a winner. |

Environment differences (copy from the two `evidence/environment.md` files):

```text

```

## Effort (log, not a grade)

| | Control | Treatment |
|---|---|---|
| Elapsed wall time | | |
| Host-reported tokens (if any) | | |
| Implementation pass completed? | | |
| Correction rounds used (max 3) | | |
| Stopped because | | |

## Output dimensions

Use the same scale on every row once review starts. Suggested scale (apply only when scoring for real):

- `0` missing / unusable
- `1` present but broken or generic
- `2` usable, clear defects
- `3` meets the brief
- `4` clearly strong for this brief

Leave cells blank until then. `n/a` only when the dimension cannot be judged (and say why). Do not average a hidden taste score.

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Rendered quality (composition, type, material, polish) | | | | |
| Functionality (pages, bag, options, HTTP journeys) | | | | |
| Design identity (business fit, distinctiveness, anti-slop) | | | | |
| 3D evidence (real scene, configure → state change, fallbacks) | | | | |
| Responsiveness (four viewports, overflow, mobile transform) | | | | |
| Accessibility (keyboard, focus, contrast, canvas alternative, reduced motion) | | | | |
| Performance (lab + environment; no universal FPS claim) | | | | |
| Tokens | | | | |
| Time | | | | |
| Retrieval / resource honesty (licenses, attribution) | | | | |
| Correction effectiveness (defects found and actually retested) | | | | |

## 3D evidence checklist (binary, still unscored)

| Signal | Control | Treatment | Evidence |
|---|---|---|---|
| WebGL/WebGPU scene, not CSS/video/static render | | | |
| Nonzero canvas, non-background pixels | | | |
| ≥3 option groups change the object | | | |
| Price/spec stay in sync with scene | | | |
| Before/after of one option change | | | |
| Orbit/inspect | | | |
| Reduced-motion path | | | |
| No-WebGL or asset-fail fallback | | | |
| Text alternative for current config | | | |

## Blind pairwise (optional)

Reviewer saw unlabeled screenshots: yes / no

Which rendered site better fits a premium made-to-order furniture maker?  
Why (concrete, not “more premium”):

Disagreement with a second reviewer:

## Decision for the skill slice

- [ ] Continue (material output gain on this pair, still not general proof)
- [ ] Revise (no material gain, or protocol/3D/QA failure worth a workflow change)
- [ ] Stop

Rationale:

Known limitations:

# Resource intelligence — r2 gate treatments

Sources: workspace `evidence/resource-intel.md` + `.aayamika/selected-components.json`. No fabricated scores.

## r2-01 treatment (functional 3D)

| Step | What happened |
|---|---|
| Discover | Workspace `registries/*.jsonl` first; Poly Haven API + Khronos samples for bike class; font OFL checks |
| Reject | R3F/Drei (would add React); model-viewer (not group configurator); all furniture GLBs (wrong class); studio HDRI vs workshop DNA |
| Select | three.js MIT; Poly Haven Empty Workshop HDRI + Rough Linen + Metal Plate 02 (CC0); Zilla/Instrument/Newsreader OFL |
| Procedural | **Rando mesh** — justified: no bicycle/touring SKU in registry or Poly Haven/Khronos live index; unknown-license Sketchfab rejected |
| Customize | Enamel paints, rack visibility, tape tint to DNA |
| Verify | Headed WebGL; price+scene same PNG |

**Reuse vs procedural:** external resources reused for engine/IBL/materials/type; **product mesh procedural** (registry object-class gap for bikes).

## r2-09 treatment (3D unnecessary)

| Step | What happened |
|---|---|
| 3D | Skipped per brief + skill |
| Discover | Registry websites rejected (furniture); live poetry/literary study; OFL fonts |
| Select | Instrument Serif, EB Garamond, IBM Plex Mono (link, not bundle) |
| Procedural 3D | none |

## Coaching / skill-only claim

Builder prompts pointed treatments at the **frozen skill** and restated its resource phases (discover→select). That is light operator framing, not live mid-build coaching of specific assets. Results can support “skill-guided builder followed resource docs” more than “skill auto-enforced reuse without any prompt framing.”

## Product gaps (frozen skill)

1. **No bike/touring object class in `three-d` registry** → treatment correctly fell through to procedural geometry. Resource-first works for lighting/textures; SKU mesh reuse still weak for non-furniture briefs.
2. Skill does **not** hard-fail a builder who skips registry search; enforcement is documentary (`selected-components` / resource-intel). Without the treatment brief mentioning resource-intel deliverable, behavior might regress to “just write Three.js.”
3. Live search tooling was partially blocked for one builder; they used HTTP/API instead — host variance.

## Control comparison (no skill)

01-c also shipped vanilla three + procedural bike (no Poly Haven IBL/textures documented). Treatment shows clearer registry→external asset trail for HDRI/materials/fonts.

## Later batches (02–08, 10)

- **02-t:** same pattern as 01 — registry miss for tap SKU → procedural mesh; Poly Haven foundry HDRI + marble reused.
- **03–08, 10 treatments:** no purposeful 3D; fonts from registry/live OFL; WebGL avoided on no-3D briefs.
- Product gap unchanged: furniture-heavy registry; documentary enforcement.

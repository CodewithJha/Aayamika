# Real 3D (on demand)

Load only when the brief or DNA includes 3D — or to decide that 3D should **not** be used. Skip on ordinary sites.

## When

Use real 3D for a product, explanatory, spatial, narrative, or brand role.

Do not add 3D as decoration, to look “premium,” or in every section.

## What “real” means

A WebGL/WebGPU scene with depth, camera, geometry, lighting/materials, and a lifecycle (create, render, pause, dispose).

**Not** real 3D (valid only if labeled): CSS perspective, static renders, video, decorative 2D.

`<canvas>` without a visible, appropriate scene fails.

## Role (pick one primary)

| Role | Pass signal |
|---|---|
| Product inspection | User action changes a meaningful view/state |
| Spatial navigation | Movement reveals or selects content |
| Data/object explanation | Scene communicates structure, not wallpaper |
| Narrative sequence | Camera/object beats match content and stay controllable |
| Brand artifact | Object is specific to this identity |
| Ambient world | Mood/place without hiding content; lightweight fallback |

“Decorative background” is not enough when the user asked for functional 3D.

## Stack (choose; not a default)

Walk **in order**. Stop at the first match. Criteria: brief role, host deps already present, complexity of the scene, bundle cost, maintainability (one renderer, no extra framework).

Greenfield default is **not** R3F. Do not add React in order to use R3F.

Phase 1 (Atelier Lane, 2026-12-08): vanilla three.js shipped the same three option groups as React + R3F + Drei; treatment production JS was **~1 MB** uncompressed (287 kB gzip). Pick the smaller stack unless React already exists.

| When | Stack | Do not |
|---|---|---|
| Brief does not need real 3D | CSS / SVG / image | Add a WebGL runtime |
| Vanilla HTML, license-clear GLB, role is orbit/AR inspect only | `<model-viewer>` | R3F; a custom scene graph for a viewer |
| Greenfield, non-React host, or a configurator with a handful of material/transform groups | Three.js + **existing** helpers/assets | Add React/R3F for the scene; invent meshes |
| React **already** in the project and the scene graph maps to React state | Three.js + R3F; Drei only for helpers you will use | Migrate a vanilla app to React to get R3F |
| A WebGL engine is already installed | Use it | A second WebGL runtime |
| User-authored Spline export | That export + current terms; label proprietary | Invent a scene URL |
| Registry + live search miss, wrong object, stock-demo look, or made-to-order SKU | **Revise the design plan** to a role/experience that has a reusable resource **in the same business domain** | Procedural boxes/extrude/lathe; new custom shaders; invent a license; force wrong-object or wrong-domain GLB (perfume ≠ wine) |

**Forbidden:** newly generated 3D components, procedural product meshes, from-scratch models, custom shader programs, or complex VFX authored for the brief. Customize existing resources only (materials, colors, scale, lighting, anim params, position, integration). Audit provenance of the actual asset — keyword match alone is not acceptance.

**Domain lock:** missing the exact product mesh is not permission to ship a different product category. Prefer an existing scroll-driven, atmospheric, material, or interactive experience that still supports the brief domain.

One renderer. Keep document content outside the canvas.

## Plan and build (minimum)

Every 3D element specifies:

- **resource provenance** (canonical URL, license evidence, what will be customized);
- scene composition (what is in frame, what is not);
- camera language (angle, motion, constraints);
- lighting (key/fill/rim or IBL — not default lights-as-design);
- materials and texture/source from **existing** assets or resource defaults;
- interaction (orbit, configure, scroll-linked, none) via existing helpers when needed;
- loading/compression;
- render scheduling, GPU disposal, no leaked contexts on route change;
- adaptive quality (DPR/LOD/demand render);
- mobile/low-power behavior;
- `prefers-reduced-motion` (stop or simplify nonessential motion; content remains);
- visible fallback when WebGL/assets fail (semantic HTML/image, not a blank hole).

## QA evidence

Visible non-background pixels; planned interaction or animation changes state; fallback and reduced-motion work; do not claim pass from headless software rendering. Reject delivery that shipped newly authored 3D geometry/shaders as “the product.”

## Failures

| Condition | Action |
|---|---|
| No WebGL on this host | Ship fallback; mark 3D visual/perf blocked; do not fake the scene |
| Performance over budget | Reduce complexity / quality tier; ask before dropping the role |
| Tempting stock demo | Restyle and compose for **this** DNA or do not use it |
| No matching resource | Search live, re-check license today, then **revise plan** — never proceduralize |

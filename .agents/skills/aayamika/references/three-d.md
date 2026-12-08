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

## Plan and build (minimum)

Every 3D element specifies:

- scene composition (what is in frame, what is not);
- camera language (angle, motion, constraints);
- lighting (key/fill/rim or IBL — not default lights-as-design);
- materials and texture/source or procedural geometry;
- interaction (orbit, configure, scroll-linked, none);
- loading/compression;
- render scheduling, GPU disposal, no leaked contexts on route change;
- adaptive quality (DPR/LOD/demand render);
- mobile/low-power behavior;
- `prefers-reduced-motion` (stop or simplify nonessential motion; content remains);
- visible fallback when WebGL/assets fail (semantic HTML/image, not a blank hole).

Prefer one renderer: existing React → Three.js + R3F (+ Drei helpers you actually use); otherwise Three.js. Do not add a second WebGL runtime. Spline only for a user-authored export with current terms.

Keep document content outside the canvas.

## QA evidence

Visible non-background pixels; planned interaction or animation changes state; fallback and reduced-motion work; do not claim pass from headless software rendering.

## Failures

| Condition | Action |
|---|---|
| No WebGL on this host | Ship fallback; mark 3D visual/perf blocked; do not fake the scene |
| Performance over budget | Reduce complexity / quality tier; ask before dropping the role |
| Tempting stock demo | Restyle and compose for **this** DNA or do not use it |

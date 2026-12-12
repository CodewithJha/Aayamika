# Skill routing regression (Phase 2)

Static checklist. No browser. No live site. Confirm `SKILL.md` routes; details live in the named file.

## 3D skip

Brief has no 3D.

- [ ] Do not load `references/three-d.md`.
- [ ] DNA 3D role is `none` (or omitted).
- [ ] No WebGL renderer, R3F, or canvas scene is added.

Router: `SKILL.md` Route. Identity/plan: `design-identity.md`, `design-planning.md`.

## Redesign

Existing site, valid profile/DNA.

- [ ] Reuse profile/DNA; rerun only what changed.
- [ ] Persist only files whose decisions changed.
- [ ] Do not write all five `.aayamika/` files by default.

Router: `SKILL.md` Mode.

## Greenfield 3D

New site, 3D in the brief, no React in the host.

- [ ] Read `references/three-d.md` before plan or build.
- [ ] Walk `three-d.md` stack **in order; stop at first match**. This case: greenfield / non-React / handful of option groups → Three.js directly.
- [ ] Do not add React in order to use R3F. (React + R3F only if React is already in the host — not this case.)

Router: `SKILL.md` Route. Implement: `implementation.md`. Decision: `three-d.md`.

## Registry miss

No JSONL record matches the needed asset/SKU (wrong object, empty coverage, or missing registries).

- [ ] Search live. Do not invent a registry record.
- [ ] “Build small” / procedural geometry is valid.
- [ ] Never fake 3D (CSS perspective, static render, or empty canvas labeled as WebGL).

Router: `SKILL.md` Route. Details: `resources.md`.

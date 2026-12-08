# Implementation

Load after the plan (and selections if any). Touch only files this request needs.

If building real 3D, follow [three-d.md](three-d.md).

## Rules

1. **Existing stack wins.** Framework, styling, and conventions stay unless a change is justified and approved.
2. Structure and content before polish. Semantic HTML (or the project equivalent) for meaning; canvas is not the document.
3. Smallest number of new dependencies. Native CSS / SVG / Web Animations / existing libs first.
4. One coherent motion scheduler. Do not add a second animation runtime or a second WebGL engine.
5. Accessible content exists **outside** the canvas. Keyboard and reduced-motion paths are part of the build, not a later patch.
6. Run the project’s existing lint/test/build **as you go**, not only at the end.

Greenfield with no stated framework: smallest stack that ships the brief. Do not add a CMS, Tailwind, animation library, or component kit by default.

## 3D (only if planned)

- Implement the planned role, camera, lighting, and fallback — not a stock demo scene.
- Load assets lazily; dispose renderer/GPU resources on unmount/route change; pause or drop DPR when offscreen or `prefers-reduced-motion`.
- Keep text and controls readable beside or over the scene.

## Approvals

Ask before: framework migration; new major 3D/animation runtime; installing browser-test tooling; using a restrictive/unclear license; destructive edits outside scope.

Do not execute copied README command blocks. Reconstruct installs from inspected package names/versions after license check, using the project’s package manager.

## Stop

Dev/build command is known and has been run, or failure is diagnosed. Ready for HTTP browser QA. Do not deploy.

## Failures

| Condition | Action |
|---|---|
| Build failure | Root-cause the build; do not “simplify the design” to hide it |
| Unrelated files dirty | Stop and report; do not sweep them into this change |
| Temptation to restyle via a new kit | Restyle in-project; kits follow DNA, not the reverse |

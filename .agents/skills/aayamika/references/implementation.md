# Implementation

Load after the plan (and selections if any). Touch only files this request needs.

## Rules

1. **Pull-Existing-First (No-From-Scratch).** Before hand-authoring reusable UI, interactive modules, motion systems, **or** 3D scenes: query `search_resources.py` (`--role`, `--query`/`--keyword`, `--framework`) and adapt a verified permissive hit to the Design DNA. Record every sourced pick in `.aayamika/selected-components.json` (`role`, `id`/package, source URL, SPDX license) — 3D centerpiece **and** main interactive UI sections.
2. **Existing stack wins.** Framework, styling, and conventions stay unless a change is justified and approved.
3. Structure and content before polish. Semantic HTML (or the project equivalent) for meaning; canvas is not the document.
4. Smallest number of new dependencies. Native CSS / SVG / Web Animations / existing libs first.
5. One coherent motion scheduler. Do not add a second animation runtime or a second WebGL engine.
6. Accessible content exists **outside** the canvas. Keyboard and reduced-motion paths are part of the build, not a later patch.
7. Run the project’s existing lint/test/build **as you go**, not only at the end.

Greenfield with no stated framework: smallest stack that ships the brief. Do not add a CMS, Tailwind, animation library, or component kit by default — pull a verified registry component when one fits.

## Immersive / 3D (default unless user opted out)

Follow [resources-and-3d.md](resources-and-3d.md). Label **real 3D** vs **2D WebGL atmosphere** honestly. Ship **≥3 sourced 3D moments** on one **shared WebGL context** (R3F `<Canvas>` + Drei `<View>`, or one persistent scroll-choreographed canvas). Greenfield prefers vanilla three.js unless React is already in the host. Do not add React solely to use R3F.

**Vite chunk tip (multi-3D):** set `build.rollupOptions.output.manualChunks` so `three` and `@react-three/*` land in their own chunks — avoids Vite’s >1.5MB warning when several Views/`useGLTF` pulls share one graph.

If the registry has no matching resource, search live and re-check the license today; if still unsuitable, **revise the plan** to an available resource that keeps the **same business domain** — never invent a license, ship a wrong-object or wrong-domain GLB, or author procedural/custom meshes/shaders/GLSL (ADR-017: acceptance = ZERO). Experience-class alternatives (scroll hero, atmosphere, existing interactive system) beat a domain-breaking stand-in. Do not invent reusable UI primitives from scratch when a verified `--role` / `--query` hit exists.

## Scroll & section motion choreography

Motion is part of the build, not polish. Cover the **full scroll journey** (not only the hero):

| Layer | Require | Typical sources (query first) |
|---|---|---|
| Scroll-driven 3D | Camera transitions / parallax tied to scroll progress | Lenis + R3F `useFrame`; Motion / Framer Motion `useScroll` / `useTransform`; GSAP ScrollTrigger (license-clear) |
| Editorial reveals | Staggered headline / card entrance | Motion / CSS WAAPI; gate with reduced-motion |
| Interaction depth | Hover depth, press, focus rings that match DNA | Motion + Radix primitives; Vaul drawer; Embla carousel |
| System UI | Smooth drawer / tab / cart / toast / command palette | `--role drawer` / `tabs` / `toast` / `command-menu` via `search_resources.py` |
| Kinetic rhythm | Marquee / telemetry / status strips that reinforce tempo | Motion or CSS; never infinite motion under reduced-motion |

**Hard gate:** every animated path respects `prefers-reduced-motion: reduce` (static final state, no autoplay orbits, no parallax hijack). One motion scheduler — do not stack Lenis + GSAP + Motion scroll authorities without a single owner.

## Approvals

Ask before: framework migration; new major 3D/animation runtime; installing browser-test tooling; using a restrictive/unclear license; destructive edits outside scope.

Do not execute copied README command blocks. Reconstruct installs from inspected package names/versions after license check, using the project’s package manager.

## Stop

Dev/build command is known and has been run, or failure is diagnosed. Ready for HTTP browser QA. Do not deploy.

| Condition | Action |
|---|---|
| Build failure | Root-cause the build; do not “simplify the design” to hide it |
| Unrelated files dirty | Stop and report; do not sweep them into this change |
| Temptation to restyle via a new kit | Restyle in-project; kits follow DNA, not the reverse |

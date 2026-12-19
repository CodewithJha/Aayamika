# Showcase browser QA — Phase 1 update 2026-12-19

Serialized headed checks (original 2026-12-15). ZERO new meshes/shaders verified via ripgrep on `showcases/0*/src`. Mechanical guard: `python3 .agents/skills/aayamika/scripts/verify_qa.py`.

| Site | Desktop | Mobile | Interaction |
|---|---|---|---|
| 01 Atelier Nocturne :5173 | `_qa/01-atelier-nocturne/desktop-hero.png` | `mobile-hero.png` | Diffuse blooms gold sillage (`desktop-after-diffuse.png`) |
| 02 Aether Transit :5174 | `_qa/02-aether-transit/desktop-hero.png` + sample/instrument (**stale** vs Phase 1 retune) | `mobile-hero.png` | Chapter nav 01→03; scroll beats |
| 03 Signal Form :5175 | **desktop hero/dish removed** (wrong-site + reset-tab) — re-capture required; `desktop-after-scroll.png` remains | `mobile-scrolled.png` | Scroll yaws dish; pointer chromatic |

## Remaining defects (honest)

1. **Aether:** First-viewport camera/lighting/nebula params retuned in Phase 1; existing PNGs are pre-retune — headed re-capture required before visual pass.
2. **Nocturne:** No perfume GLB without Sketchfab auth/brand risk — fluid sillage used. Orphan wine/HDRI/`poster` assets deleted from `public/`. `webgl-fluid` has no pause API beyond reduced-motion.
3. **Signal:** `desktop-hero.png` (Nocturne wine bottles) and `desktop-dish.png` (hidden-tab reset) deleted. Fresh desktop captures required.
4. **VM capture:** Live WebGL re-capture in this environment is `blocked` when Chromium lacks usable WebGL — queue headed Mac QA.

## Token usage

Not measurable for this host session (no reliable token meter exposed to the agent).

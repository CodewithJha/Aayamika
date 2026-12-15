# Showcase browser QA — 2026-12-15

Serialized headed checks. ZERO new meshes/shaders verified via ripgrep on `showcases/0*/src`.

| Site | Desktop | Mobile | Interaction |
|---|---|---|---|
| 01 Atelier Nocturne :5173 | `_qa/01-atelier-nocturne/desktop-hero.png` | `mobile-hero.png` | Diffuse blooms gold sillage (`desktop-after-diffuse.png`) |
| 02 Aether Transit :5174 | `_qa/02-aether-transit/desktop-hero.png` + sample/instrument | `mobile-hero.png` | Chapter nav 01→03; scroll beats |
| 03 Signal Form :5175 | `_qa/03-signal-form/desktop-hero.png` | `mobile-scrolled.png` | Scroll yaws dish; pointer chromatic |

## Remaining defects (honest)

1. **Aether:** Nebula beat can read soft/blurry at default camera; rock/instrument need quiet load after Vite HMR storms (builder noted texture errors during reload).
2. **Nocturne:** No perfume GLB without Sketchfab auth/brand risk — fluid sillage atmosphere used. Orphan wine/hurricane files under `public/models/` not loaded. `webgl-fluid` has no pause API.
3. **Signal:** Earlier concurrent-agent race briefly restored forbidden icosahedron+GLSL — cleared before commit. WebGL capture sometimes reclaims the automation tab.
4. **Race history:** Concurrent builders overwrote Nocturne earlier; this pass is single-owner fragrance rebuild (fluid sillage). Historical wine screenshots retained under `_qa/01-atelier-nocturne/`.

## Token usage

Not measurable for this host session (no reliable token meter exposed to the agent).

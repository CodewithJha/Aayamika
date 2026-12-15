# Showcase QA notes (2026-12-15)

Headed browser QA on `feat/resource-first-library`. Screenshots under each site folder. Zero newly authored meshes/shaders at commit time (`rg` clean for `IcosahedronGeometry` / `ShaderMaterial`).

## Previews

| Site | Path | URL |
|---|---|---|
| Atelier Nocturne | `showcases/01-atelier-nocturne` | http://127.0.0.1:5173/ |
| Aether Transit | `showcases/02-aether-transit` | http://localhost:5174/ |
| Signal Form | `showcases/03-signal-form` | http://127.0.0.1:5175/ |

```bash
cd showcases/01-atelier-nocturne && npm run dev -- --port 5173 --host
cd showcases/02-aether-transit && npm run dev -- --port 5174 --host   # currently binds localhost
cd showcases/03-signal-form && npm run dev -- --port 5175 --host
```

## Evidence

- **01:** `desktop-hero.png`, `desktop-after-diffuse.png` (Diffuse bloom), `mobile-hero.png` (390×844). Prior wine shots kept as historical: `desktop-bottles.png`, `desktop-after-turn.png`.
- **02:** `desktop-hero.png`, `desktop-sample.png` (#sample nav), `mobile-hero.png`
- **03:** `desktop-hero.png`, `desktop-after-scroll.png` (Work / scroll yaw), `mobile-hero.png`

## Provenance (item-level)

See each site’s `PROVENANCE.md`. Summary:

1. **Nocturne** — `webgl-fluid` 0.4.0 (PavelDoGreat MIT / Cloyd Lau MIT) + Lenis MIT as fragrance sillage. Wine bottles rejected as domain swap. No perfume GLB without auth/brand risk.
2. **Aether** — three-nebula MIT + Poly Haven `moon_rock_01` + `vintage_spacecraft_instrument` CC0 + three.js MIT + Lenis. Plan revision: no planet/rocket SKU → lunar sample + archival instrument + nebula particles.
3. **Signal** — Khronos IridescentDishWithOlives CC-BY-4.0 + postprocessing Zlib bloom/chroma + three.js + Lenis. Plan revision: dropped Faboolea icosahedron/custom GLSL (forbidden procedural path).

## Remaining defects (honest)

- **Aether** Vite may listen on `localhost` only (not `0.0.0.0`); use `http://localhost:5174/`.
- **Aether** hero nebula can read soft/blurry; rock/instrument dominate after chapter scroll, not always first viewport.
- **Nocturne** orphan wine + hurricane assets under `public/models/` (not loaded; kept — do not delete historical files).
- **Signal** dish README notes a non-Khronos mark; credits Wayfair/Chadwick; trademarks excluded by CC-BY text.
- **Signal** earlier agent sessions hit WebGL tab reclaim / fallback; re-verified dish renders in headed QA this pass.
- Concurrent early builders raced on Nocturne (empty `index.html` / hurricane reverts); resolved to wine bottles before commit.
- Aggregate multi-agent **token usage not measurable** here (no unified meter across Task children).

## Stop

No Phase 4 packaging. Frozen `benchmarks/expanded/` untouched.

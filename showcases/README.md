# Showcase validation (`feat/resource-first-library`)

Approved 2026-12-15. Exactly **three** immersive sites. Zero newly authored 3D components. No Phase 4 packaging. Frozen `benchmarks/expanded/` untouched.

## Sites

| # | Path | Brief | Preview |
|---|---|---|---|
| 01 | `showcases/01-atelier-nocturne/` | Luxury fragrance — glass bottle set | http://127.0.0.1:5173/ |
| 02 | `showcases/02-aether-transit/` | Space exploration — scroll narrative | http://127.0.0.1:5174/ (bind may be localhost-only) |
| 03 | `showcases/03-signal-form/` | Experimental studio — interactive dish | http://127.0.0.1:5175/ |

## Plan revisions (resource-first)

- **01:** No perfume SKU → Poly Haven `wine_bottles_01` (CC0) via `<model-viewer>` + Lenis. Khronos hurricane holder rejected (logo marks on glass).
- **02:** No planet/rocket SKU → `three-nebula` + Poly Haven `moon_rock_01` + `vintage_spacecraft_instrument` (CC0) + Lenis.
- **03:** Custom icosahedron/GLSL rejected → Khronos IridescentDishWithOlives (CC-BY-4.0) + `postprocessing` Bloom/ChromaticAberration + Lenis.

## Preview

```bash
cd showcases/01-atelier-nocturne && npm install && npm run dev -- --port 5173 --host
cd showcases/02-aether-transit && npm install && npm run dev -- --port 5174 --host
cd showcases/03-signal-form && npm install && npm run dev -- --port 5175 --host
```

Item-level provenance: each site’s `PROVENANCE.md`. Screenshots: `showcases/_qa/`.

# Showcase validation (feat/resource-first-library)

Approved 2026-12-15. Exactly **three** immersive sites. Zero newly authored 3D components. No Phase 4 packaging. Frozen `benchmarks/expanded/` untouched.

## Sites

| # | Path | Brief | Port | Preview |
|---|---|---|---|---|
| 01 | `showcases/01-atelier-nocturne/` | Luxury fragrance maison — interactive sillage | 5173 | http://127.0.0.1:5173/ |
| 02 | `showcases/02-aether-transit/` | Space exploration — cinematic narrative | 5174 | http://localhost:5174/ |
| 03 | `showcases/03-signal-form/` | Experimental studio — interactive dish | 5175 | http://127.0.0.1:5175/ |

## Plan revisions (resource-first)

- **01:** No perfume-bottle SKU without domain/license risk → `webgl-fluid` (PavelDoGreat MIT) as fragrance sillage + Lenis. Wine bottles rejected as domain swap.
- **02:** No planet/rocket SKU → lunar sample + archival spacecraft instrument (Poly Haven CC0) + `three-nebula` + Lenis.
- **03:** No custom shaders / procedural mesh → Khronos Iridescent Dish GLB + library `postprocessing` bloom/chroma + Lenis.

## Preview

```bash
cd showcases/01-atelier-nocturne && npm install && npm run dev -- --port 5173 --host
cd showcases/02-aether-transit && npm install && npm run dev -- --port 5174 --host
cd showcases/03-signal-form && npm install && npm run dev -- --port 5175 --host
```

Item-level provenance: each site’s `PROVENANCE.md`. QA screenshots: `showcases/_qa/`. Notes: `showcases/_qa/NOTES.md`.

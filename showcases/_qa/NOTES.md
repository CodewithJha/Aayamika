# Showcase QA notes (Phase 1 production-ready)

Headed browser QA originally captured 2026-12-15 on `feat/resource-first-library`. Phase 1 (2026-12-19) adds mechanical `verify_qa.py` guardrails and fixes known showcase defects. Zero newly authored meshes/shaders (`rg` clean for `IcosahedronGeometry` / `ShaderMaterial` / `BoxGeometry` / `SphereGeometry`).

## Previews

| Site | Path | URL |
|---|---|---|
| Atelier Nocturne | `showcases/01-atelier-nocturne` | http://127.0.0.1:5173/ |
| Aether Transit | `showcases/02-aether-transit` | http://127.0.0.1:5174/ |
| Signal Form | `showcases/03-signal-form` | http://127.0.0.1:5175/ |

```bash
cd showcases/01-atelier-nocturne && npm run dev
cd showcases/02-aether-transit && npm run dev   # binds 127.0.0.1:5174 (strictPort)
cd showcases/03-signal-form && npm run dev
```

## Evidence (current)

- **01:** `desktop-hero.png`, `desktop-after-diffuse.png` (Diffuse bloom), `mobile-hero.png` (390×844). Historical wine shots retained: `desktop-bottles.png`, `desktop-after-turn.png` (pre-fragrance rebuild; do not treat as current hero proof).
- **02:** `desktop-hero.png`, `desktop-sample.png` (#sample nav), `desktop-instrument.png`, `mobile-hero.png` — **stale relative to Phase 1 camera/lighting/nebula retune**; re-capture required on headed WebGL before claiming visual pass.
- **03:** Valid remaining: `desktop-after-scroll.png` (Work / scroll yaw), `mobile-hero.png`, `mobile-scrolled.png`.

### Removed (corrupted / wrong-site) — 03 Signal Form

| File | Why removed |
|---|---|
| `03-signal-form/desktop-hero.png` | Wrong-site capture: showed Atelier Nocturne wine bottles (domain/site contamination). Would fail `verify_qa.py` cross-capture duplicate/hash intent. |
| `03-signal-form/desktop-dish.png` | Hidden-tab reset / reclaim page (3840×2160 automation chrome), not Signal Form. |

Do **not** restore those files. Fresh headed desktop hero + dish captures are required before Signal Form desktop QA can pass.

## Mechanical guard

Before claiming QA pass:

```bash
python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check
python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa/<manifest-or-dir>
```

## Provenance (item-level)

See each site’s `PROVENANCE.md`. Summary:

1. **Nocturne** — `webgl-fluid` 0.4.0 (PavelDoGreat MIT / Cloyd Lau MIT) + Lenis MIT as fragrance sillage. Wine bottles rejected as domain swap; orphan wine/HDRI assets deleted from `public/`.
2. **Aether** — three-nebula MIT + Poly Haven `moon_rock_01` + `vintage_spacecraft_instrument` CC0 + three.js MIT + Lenis. First-viewport camera/lighting/nebula params retuned (no authored meshes/shaders).
3. **Signal** — Khronos IridescentDishWithOlives CC-BY-4.0 + postprocessing Zlib bloom/chroma + three.js + Lenis.

## Remaining defects (honest)

- **Live headed re-capture blocked in this VM** when WebGL/Chromium capture is unavailable — queue desktop + mobile PNGs + manifests on a headed Mac GPU, then run `verify_qa.py`.
- **Aether** prior hero screenshots may still read soft until re-captured after the Phase 1 framing retune.
- **Signal** missing desktop hero/dish evidence until re-capture (corrupted files deleted).
- **Nocturne** `webgl-fluid` has no pause API beyond reduced-motion `PAUSED`.
- Aggregate multi-agent token usage not measurable here.

## Stop

No Phase 4 packaging. Frozen `benchmarks/expanded/` untouched.

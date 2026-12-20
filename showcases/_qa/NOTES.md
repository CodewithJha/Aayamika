# Showcase QA notes — 2026-12-20 (v0.1.0 headed Mac GPU pass)

## Capture environment

- **Browser:** Headed Google Chrome on macOS (`deviceScaleFactor: 1`)
- **WebGL Renderer:** `ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)`
- **Manifest:** `showcases/_qa/manifest.json` (12 captures across 3 showcases)
- **Guard result:** `verify_qa.py showcases/_qa/manifest.json` → `QA GUARD PASS — 12 capture(s)`, 0 issues, 0 console errors.

## Changes in this QA pass

1. **01 Atelier Nocturne (:5173)**
   - Fresh headed captures: `desktop-hero.png`, `desktop-after-diffuse.png`, `mobile-hero.png`.
   - Removed stale pre-pivot wine-bottle captures (`desktop-bottles.png`, `desktop-after-turn.png`).
   - Added inline SVG favicon to `index.html` to eliminate `/favicon.ico` 404 console error.

2. **02 Aether Transit (:5174)**
   - Fresh headed captures post Phase 1 framing retune: `desktop-hero.png`, `desktop-sample.png`, `desktop-instrument.png`, `mobile-hero.png`.
   - Added inline SVG favicon to `index.html` to eliminate `/favicon.ico` 404 console error.

3. **03 Signal Form (:5175)**
   - Fresh headed captures replacing the deleted corrupted files: `desktop-hero.png`, `desktop-dish.png`, `desktop-after-scroll.png`, `mobile-hero.png`, `mobile-scrolled.png`.

## Mechanical guard

```bash
python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check
python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa/manifest.json
python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa
```

## Provenance (item-level)

See each site's `PROVENANCE.md`. Summary:

1. **Nocturne** — `webgl-fluid` 0.4.0 (PavelDoGreat MIT / Cloyd Lau MIT) + Lenis MIT as fragrance sillage. Orphan wine/HDRI assets deleted from `public/`.
2. **Aether** — three-nebula MIT + Poly Haven `moon_rock_01` + `vintage_spacecraft_instrument` CC0 + three.js MIT + Lenis. First-viewport camera/lighting/nebula params retuned (no authored meshes/shaders).
3. **Signal** — Khronos IridescentDishWithOlives CC-BY-4.0 + postprocessing Zlib bloom/chroma + three.js + Lenis.

## Remaining defects (honest)

- **Nocturne** `webgl-fluid` has no pause API beyond reduced-motion `PAUSED`.
- Aggregate multi-agent token usage not measurable here.


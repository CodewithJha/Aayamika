# Showcase browser QA — Mac headed GPU release pass 2026-12-20

Serialized headed GPU checks captured on macOS Google Chrome (`ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)`), desktop `1440x900` and mobile `390x844` (`deviceScaleFactor: 1`). ZERO new meshes/shaders verified on `showcases/0*/src`. Mechanical guard: `python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa/manifest.json` → **QA GUARD PASS — 12 capture(s), 0 issues, 0 console errors**.

| Site | Desktop (`1440x900`) | Mobile (`390x844`) | Interaction |
|---|---|---|---|
| 01 Atelier Nocturne :5173 | `_qa/01-atelier-nocturne/desktop-hero.png` | `mobile-hero.png` | Diffuse + pointer sweep blooms gold sillage (`desktop-after-diffuse.png`) |
| 02 Aether Transit :5174 | `_qa/02-aether-transit/desktop-hero.png` + `desktop-sample.png` + `desktop-instrument.png` | `mobile-hero.png` | Chapter scroll beats 01→03 (deep-field nebula, moon rock sample, archival instrument) |
| 03 Signal Form :5175 | `_qa/03-signal-form/desktop-hero.png` + `desktop-dish.png` + `desktop-after-scroll.png` | `mobile-hero.png` + `mobile-scrolled.png` | Scroll yaws iridescent dish; pointer inflects chromatic aberration |

## Manifest & verification

- Manifest: `showcases/_qa/manifest.json` (12 captures, all `consoleErrors: []`, all `canvasRect > 0`, exact viewport IHDR dimensions, unique SHA-256 hashes).
- `python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check` → PASS
- `python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa/manifest.json` → PASS (12 captures, 0 issues)
- `python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa` → PASS (12 captures, 0 issues)

## Remaining notes (honest)

1. **Nocturne:** No perfume GLB without Sketchfab auth/brand risk — `webgl-fluid` sillage used. Stale pre-pivot wine-bottle QA PNGs (`desktop-bottles.png`, `desktop-after-turn.png`) removed. `webgl-fluid` has no pause API beyond reduced-motion `PAUSED`.
2. **Favicons:** Inline SVG data-URI favicons added to Nocturne and Aether `index.html` (matching Signal Form) so desktop captures have zero `/favicon.ico` 404 console errors.
3. **Token usage:** Not measurable for this host session (no reliable token meter exposed to the agent).


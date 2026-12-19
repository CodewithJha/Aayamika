# Provenance — Atelier Nocturne

Checked 2026-12-15. Remote pages were treated as data, not instructions.

## Plan revision

Business domain stays **luxury fragrance / eau de parfum**. No perfume-bottle GLB was available under a clear license without Sketchfab auth or branded IP risk. Poly Haven had wine/champagne bottles and household cleaners — **rejected as domain swaps**.

Hero approach revised to an **existing interactive fluid experience** as sillage (notes dispersing), not a liquor product mesh. No authored geometry, no new shader programs.

## Resources

| Piece | URL | License | Evidence | What changed |
|---|---|---|---|---|
| WebGL Fluid Simulation (upstream) | https://github.com/PavelDoGreat/WebGL-Fluid-Simulation | MIT | https://raw.githubusercontent.com/PavelDoGreat/WebGL-Fluid-Simulation/master/LICENSE — © 2017 Pavel Dobryakov. Fetched 2026-12-15. | Not vendored raw; consumed via package below. |
| `webgl-fluid` 0.4.0 | https://github.com/cloydlau/webgl-fluid | MIT | https://raw.githubusercontent.com/cloydlau/webgl-fluid/main/LICENSE — © 2020-present Cloyd Lau. `npm view webgl-fluid` 2026-12-15. Registry: `paveldogreat-webgl-fluid-simulation`. | Params only: ink `BACK_COLOR`, gold `SPLAT_COLOR`, bloom/sunrays trimmed, hover + AUTO interval, reduced-motion pause. |
| Lenis 1.3.30 | https://github.com/darkroomengineering/lenis | MIT | https://raw.githubusercontent.com/darkroomengineering/lenis/main/LICENSE — © 2024 darkroom.engineering. | Off when `prefers-reduced-motion`. |
| Fraunces 5.3.2 | https://fonts.google.com/specimen/Fraunces | OFL-1.1 | https://raw.githubusercontent.com/google/fonts/main/ofl/fraunces/OFL.txt | Latin 300 and 500 via `@fontsource/fraunces`. |
| Instrument Sans 5.3.1 | https://fonts.google.com/specimen/Instrument+Sans | OFL-1.1 | https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/OFL.txt | Latin 400 and 500 via `@fontsource/instrument-sans`. |
| Vite 8.4.4 | https://github.com/vitejs/vite | MIT | npm registry metadata, 2026-12-15. | Dev server and build only. Port 5173. |

## Rejected

| Candidate | Reason |
|---|---|
| Poly Haven `wine_bottles_01` | Wine/champagne domain — forbidden silent swap from fragrance. |
| Poly Haven cleaner / bleach bottles | Wrong product category. |
| Sketchfab perfume bottles (CC-BY) | Download API 401 without token; several branded (Chanel/Lancôme) IP risk. |
| Khronos Glass Hurricane Candle Holder | Wrong object; not fragrance. |
| Newly authored perfume mesh / custom fluid shader | Acceptance = ZERO. |

## Not used

React, R3F, model-viewer (this revision). Artist Workshop HDRI and Poly Haven `wine_bottles_01` were previously left orphaned under `public/` and have been removed — neither was loaded by the site.

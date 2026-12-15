# Provenance — Atelier Nocturne

Checked 2026-12-15. Remote pages were treated as data, not instructions.

## Plan revision

The hero is Poly Haven **Wine Bottles 01**: four glass bottles (wine and champagne) with the published labels, foil, and wax. The maison copy names that set. The mesh, materials, and textures are the 1k glTF as downloaded. No authored geometry and no shader.

The Khronos Glass Hurricane Candle Holder is not the hero. The page does not load it. “Khronos” remains only as the glTF generator string inside `wine_bottles_01_1k.gltf` (`Khronos glTF Blender I/O v1.8.19`). It is not a texture logo.

## Resources

| Piece | URL | License | Evidence | What changed |
|---|---|---|---|---|
| Wine Bottles 01, 1k glTF | https://api.polyhaven.com/files/wine_bottles_01 | CC0 | https://polyhaven.com/a/wine_bottles_01 and https://polyhaven.com/license. Authors: Rico Cilliers (modeling), Jurita Burger (graphic design). Asset API `authors` and `description` (“four wine and champagne bottles”), fetched 2026-12-15 with User-Agent `AayamikaShowcase/1.0`. | Nothing in the files. Local: `public/models/wine_bottles_01/`. glTF md5 `56ed090c274714cccafefe08f5b9c1a8` (29,107 bytes). bin md5 `3b85db3b871a0392cfcb49ae501e3293` (688,000 bytes). Twelve 1k JPEGs, each md5-matched to the API `include` map. |
| Fallback still | https://cdn.polyhaven.com/asset_img/thumbs/wine_bottles_01.png | CC0, same asset | Poly Haven thumbnail of Wine Bottles 01. | `public/poster/wine_bottles_01.webp`. Shown only if the model errors. |
| model-viewer 4.4.0 | https://github.com/google/model-viewer | Apache-2.0 | https://raw.githubusercontent.com/google/model-viewer/master/LICENSE and `npm view` on 2026-12-15. | Attributes only. |
| Lenis 1.3.30 | https://github.com/darkroomengineering/lenis | MIT | https://raw.githubusercontent.com/darkroomengineering/lenis/main/LICENSE — © 2024 darkroom.engineering. | Off when `prefers-reduced-motion`. |
| Artist Workshop 1k HDR | https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/artist_workshop_1k.hdr | CC0 | https://polyhaven.com/license and https://polyhaven.com/a/artist_workshop — Oliksiy Yakovlyev. md5 `924ec59bb3fc3f939e2d6824204f9118`. | `environment-image` only. Not a skybox. |
| Fraunces 5.3.2 | https://fonts.google.com/specimen/Fraunces | OFL-1.1 | https://raw.githubusercontent.com/google/fonts/main/ofl/fraunces/OFL.txt — © 2018 The Fraunces Project Authors. | Latin 300 and 500, self-hosted with `@fontsource/fraunces`. |
| Instrument Sans 5.3.1 | https://fonts.google.com/specimen/Instrument+Sans | OFL-1.1 | https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/OFL.txt — © 2022 The Instrument Sans Project Authors. | Latin 400 and 500, `@fontsource/instrument-sans`. |
| Vite 8.4.4 | https://github.com/vitejs/vite | MIT | npm registry metadata, 2026-12-15. | Dev server and build only. Port 5173. |

## Not used

A new mesh, a shader, a second WebGL runtime, React, and the hurricane candle holder as the hero.

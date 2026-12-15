# Aether Transit

Dev server: `npm run dev` → http://127.0.0.1:5174/ (strict port 5174).  
Check: `npm run check`. Build: `npm run build`.

Fiction log. Measures in the page are story, not survey data.

## Resources

Checked 2026-12-15.

| Role | Work | License | Evidence |
|---|---|---|---|
| Particles | three-nebula 13.3.0 | MIT | npm package `license` field; https://github.com/creativelifeform/three-nebula |
| Renderer | three.js 0.187.0, GLTFLoader, RoomEnvironment | MIT | https://github.com/mrdoob/three.js |
| Scroll | Lenis 1.3.30 | MIT | https://github.com/darkroomengineering/lenis |
| Stone | Poly Haven `moon_rock_01` 1k glTF | CC0 | https://polyhaven.com/a/moon_rock_01 · https://polyhaven.com/license · authors Greg Zaal, Rico Cilliers, Jenelle van Heerden, Dario Barresi |
| Instrument | Poly Haven `vintage_spacecraft_instrument` 1k glTF | CC0 | https://polyhaven.com/a/vintage_spacecraft_instrument · Michał Wiśniewski |
| Titles | Cormorant Garamond 5.3.1 via Fontsource | OFL-1.1 | https://fonts.google.com/specimen/Cormorant+Garamond |
| Text | Newsreader 5.3.1 via Fontsource | OFL-1.1 | https://fonts.google.com/specimen/Newsreader |
| Telemetry | Fragment Mono 5.3.1 via Fontsource | OFL-1.1 | https://fonts.google.com/specimen/Fragment+Mono |

Models were downloaded with `User-Agent: AayamikaShowcase/1.0` from `https://api.polyhaven.com/files/<id>` (gltf 1k plus includes) into `public/models/moon_rock/` and `public/models/spacecraft_instrument/`.

Nebula particles use three-nebula’s `SpriteRenderer` and emitter classes. Only colors, rate, radius, and placement were set. No authored mesh or shader.

## Plan revision

No planet or rocket model. The three beats are the nebula, the lunar sample, and the archival instrument.

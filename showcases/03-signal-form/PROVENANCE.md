# Signal Form — provenance

Experimental studio site. One WebGL renderer (three.js). No React.

planRevision: Faboolea/icosahedron rejected. Hero is the published IridescentDishWithOlives GLB plus library BloomEffect and ChromaticAberrationEffect.

## Used

| Piece | Version / pin | License | Evidence (fetched 2026-12-15) | What changed |
|---|---|---|---|---|
| [Iridescent Dish with Olives](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/IridescentDishWithOlives) | glTF-Binary, 5,742,828 bytes | CC-BY-4.0. © 2020 Wayfair, LLC. Eric Chadwick | [LICENSE.md](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/IridescentDishWithOlives/LICENSE.md), [README.md](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/IridescentDishWithOlives/README.md) | Loaded as shipped. File: `public/models/IridescentDishWithOlives.glb`. Cover animation is not played. Embedded camera node is not the render camera. Scale, materials, and textures are the file's. |
| [three.js](https://github.com/mrdoob/three.js) | 0.187.0 | MIT | npm `license` field | Scene, camera, `GLTFLoader`, `RoomEnvironment` image-based light, one warm key, one chartreuse rim |
| [postprocessing](https://github.com/pmndrs/postprocessing) | 6.39.6 | **Zlib**, not MIT. Copyright © 2015 Raoul van Rüschen | `LICENSE.md` on main | `BloomEffect` and `ChromaticAberrationEffect` only |
| [Lenis](https://github.com/darkroomengineering/lenis) | 1.3.30 | MIT, Copyright (c) 2024 darkroom.engineering | `LICENSE` on main | Smooth wheel. Progress sets camera yaw and position around the dish |

## Integration

- Lenis progress yaws the loaded dish, `0 → 2π`. The camera stays put: yaw 0.55 rad, radius 1.28 wide / 1.62 under 800px, look-at on the dish.
- Pointer moves the library chromatic-aberration offset.
- `prefers-reduced-motion`: no Lenis, no pointer tracking, no animation frame loop. Scroll position still sets the camera. Copy stays in HTML.
- No WebGL2, a thrown boot, a failed GLB load, context loss, or `?nowebgl` hides the canvas and shows the note.

## Not used

- **Faboolea/shaders-on-scroll.** Dropped. An icosahedron plus a custom shader is newly authored procedural mesh work, even when the study used the same primitive. `src/shaders/` is gone.
- **The dish cover clip** (`glassCover rotation`). The file includes it. This page turns the view instead of playing that clip.
- **Drei / React / R3F.** Would add a second framework.
- **GSAP.** Not installed.

## Mark

The model README summary flags a non-Khronos mark. The CC-BY-4.0 text excludes logos and associated trademarks. The page credits Wayfair and Eric Chadwick. It does not claim the dish or any mark on it as Signal Form's.

## State

`.aayamika/` is local run state. Do not commit it.

#!/usr/bin/env python3
"""Hand-curated reusable SOURCE websites/collections (not per-asset). Pending until license fetch confirms."""
import json
from pathlib import Path

CHECKED = "2026-12-15"
OUT = Path(__file__).resolve().parent / "curated-reusable-pending.jsonl"

# Each entry is one SOURCE (library/collection/site), never individual SKUs.
SOURCES = [
    # Models / materials / HDRI
    ("poly-haven", "Poly Haven", "https://polyhaven.com", ["glb-models", "materials", "hdri", "environments"], "CC0-1.0", "https://polyhaven.com/license", "free", "api", ["cc0", "hdri", "gltf"]),
    ("ambientcg", "ambientCG", "https://ambientcg.com", ["materials", "glb-models"], "CC0-1.0", "https://docs.ambientcg.com/license/", "free", "download-asset", ["pbr", "cc0"]),
    ("kenney-assets", "Kenney Assets", "https://kenney.nl/assets", ["glb-models"], "CC0-1.0", "https://kenney.nl/donate", "free", "download-asset", ["lowpoly", "cc0"]),
    ("quaternius", "Quaternius", "https://quaternius.com", ["glb-models"], "LicenseRef-QAL-1.0", "https://quaternius.com/license.html", "free", "download-asset", ["stylized"]),
    ("khronos-gltf-sample-assets", "Khronos glTF Sample Assets", "https://github.com/KhronosGroup/glTF-Sample-Assets", ["glb-models"], "mixed-per-model", "https://github.com/KhronosGroup/glTF-Sample-Assets", "free", "git", ["gltf", "khronos"]),
    ("sketchfab-downloadable", "Sketchfab (downloadable filter)", "https://sketchfab.com/features/downloadable", ["glb-models"], "item-level", None, "freemium", "download-asset", ["marketplace"]),
    ("nasa-3d-resources", "NASA 3D Resources", "https://nasa3d.arc.nasa.gov", ["glb-models"], "US-gov-mixed", "https://www.nasa.gov/nasa-brand-center/images-and-media/", "free", "download-asset", ["aerospace"]),
    ("opengameart", "OpenGameArt", "https://opengameart.org", ["glb-models", "materials"], "item-level", "https://opengameart.org/content/faq", "free", "download-asset", ["cc-mixed"]),
    ("poly-pizza", "Poly Pizza", "https://poly.pizza", ["glb-models"], "unknown", None, "free", "download-asset", ["lowpoly"]),
    ("free3d", "Free3D", "https://free3d.com", ["glb-models"], "item-level", None, "freemium", "download-asset", ["marketplace"]),
    ("cgtrader-free", "CGTrader Free", "https://www.cgtrader.com/free-3d-models", ["glb-models"], "item-level", None, "freemium", "download-asset", ["marketplace"]),
    ("textures-com-free", "Textures.com (free tier)", "https://www.textures.com", ["materials"], "proprietary-free-tier", None, "freemium", "download-asset", ["pbr"]),
    ("hdriden-com", "HDRI Haven legacy note → Poly Haven", "https://polyhaven.com/hdris", ["hdri"], "CC0-1.0", "https://polyhaven.com/license", "free", "api", ["hdri"]),
    ("material-maker", "Material Maker", "https://www.materialmaker.org", ["materials"], "MIT", "https://github.com/RodZill4/material-maker", "free", "download-asset", ["pbr", "procedural-tools"]),
    ("sharetextures", "ShareTextures", "https://www.sharetextures.com", ["materials"], "CC0-ish-verify", None, "free", "download-asset", ["pbr"]),
    ("cc0textures-legacy", "CC0 Textures (legacy → ambientCG)", "https://ambientcg.com", ["materials"], "CC0-1.0", "https://docs.ambientcg.com/license/", "free", "download-asset", ["pbr"]),
    ("gltf-sample-models-archival", "Khronos glTF-Sample-Models (archival)", "https://github.com/KhronosGroup/glTF-Sample-Models", ["glb-models"], "mixed-per-model", "https://github.com/KhronosGroup/glTF-Sample-Models", "free", "git", ["gltf"]),
    ("babylon-assets", "Babylon.js Assets", "https://github.com/BabylonJS/Assets", "glb-models materials".split(), "Apache-2.0", "https://github.com/BabylonJS/Assets", "free", "git", ["babylon"]),
    ("pmndrs-market", "Poimandres market / demos index", "https://market.pmnd.rs", ["3d-ui", "glb-models"], "item-level", None, "freemium", "link", ["r3f"]),
    ("three-js-examples", "three.js examples (official)", "https://threejs.org/examples/", ["shaders", "webgl-component", "particles"], "MIT", "https://github.com/mrdoob/three.js/blob/dev/LICENSE", "free", "git", ["three"]),
    # Engines / viewers
    ("three-js", "Three.js", "https://threejs.org", ["engine", "webgl-component", "webgpu-component"], "MIT", "https://github.com/mrdoob/three.js/blob/dev/LICENSE", "free", "package", ["three"]),
    ("model-viewer", "Google <model-viewer>", "https://modelviewer.dev", ["3d-ui", "glb-models"], "Apache-2.0", "https://github.com/google/model-viewer/blob/master/LICENSE", "free", "package", ["web-component"]),
    ("babylon-js", "Babylon.js", "https://www.babylonjs.com", ["engine"], "Apache-2.0", "https://github.com/BabylonJS/Babylon.js/blob/master/license.md", "free", "package", ["babylon"]),
    ("playcanvas", "PlayCanvas Engine", "https://playcanvas.com", ["engine"], "MIT", "https://github.com/playcanvas/engine/blob/main/LICENSE", "free", "package", ["engine"]),
    ("aframe", "A-Frame", "https://aframe.io", ["engine", "immersive"], "MIT", "https://github.com/aframevr/aframe/blob/master/LICENSE", "free", "package", ["webxr"]),
    ("filament", "Filament", "https://google.github.io/filament/", ["engine"], "Apache-2.0", "https://github.com/google/filament/blob/main/LICENSE", "free", "package", ["pbr"]),
    ("cesiumjs", "CesiumJS", "https://cesium.com/cesiumjs/", ["engine", "immersive"], "Apache-2.0", "https://github.com/CesiumGS/cesium/blob/main/LICENSE.md", "free", "package", ["geospatial"]),
    ("ogc-deck-gl", "deck.gl", "https://deck.gl", ["webgl-component"], "MIT", "https://github.com/visgl/deck.gl/blob/master/LICENSE", "free", "package", ["data-viz"]),
    ("luma-gl", "luma.gl", "https://luma.gl", ["webgl-component", "webgpu-component"], "MIT", "https://github.com/visgl/luma.gl/blob/master/LICENSE", "free", "package", ["webgl"]),
    ("ogl", "OGL", "https://github.com/oframe/ogl", ["engine", "webgl-component"], "MIT", "https://github.com/oframe/ogl/blob/master/LICENSE", "free", "package", ["minimal"]),
    ("regl", "regl", "https://github.com/regl-project/regl", ["webgl-component"], "MIT", "https://github.com/regl-project/regl/blob/main/LICENSE", "free", "package", ["functional-webgl"]),
    ("copperlicht", "CopperLicht", "https://www.ambiera.com/copperlicht/", ["engine"], "unknown", None, "free", "link", ["engine"]),
    ("wonderland", "Wonderland Engine", "https://wonderlandengine.com", ["engine"], "proprietary-runtime", None, "freemium", "package", ["webxr"]),
    ("needle-engine", "Needle Engine", "https://needle.tools", ["engine", "3d-ui"], "proprietary-mixed", None, "freemium", "package", ["unity-web"]),
    ("spline-runtime", "Spline", "https://spline.design", ["3d-ui", "hero-background"], "proprietary", None, "freemium", "package", ["design-tool"]),
    ("theatre-js", "Theatre.js", "https://www.theatrejs.com", ["scroll-3d", "creative-vfx"], "Apache-2.0", "https://github.com/theatre-js/theatre", "free", "package", ["animation"]),
    ("r3f", "React Three Fiber", "https://r3f.docs.pmnd.rs", ["3d-ui"], "MIT", "https://github.com/pmndrs/react-three-fiber/blob/master/LICENSE", "free", "package", ["react"]),
    ("drei", "Drei", "https://github.com/pmndrs/drei", ["3d-ui"], "MIT", "https://github.com/pmndrs/drei/blob/master/LICENSE", "free", "package", ["r3f"]),
    ("three-stdlib", "three-stdlib", "https://github.com/pmndrs/three-stdlib", ["webgl-component"], "MIT", "https://github.com/pmndrs/three-stdlib/blob/main/LICENSE", "free", "package", ["three"]),
    ("postprocessing", "pmndrs postprocessing", "https://github.com/pmndrs/postprocessing", ["shaders", "creative-vfx"], "Zlib", "https://github.com/pmndrs/postprocessing/blob/main/LICENSE", "free", "package", ["fx"]),
    ("tresjs", "TresJS", "https://tresjs.org", ["3d-ui"], "MIT", "https://github.com/Tresjs/tres", "free", "package", ["vue"]),
    ("threlte", "Threlte", "https://threlte.xyz", ["3d-ui"], "MIT", "https://github.com/threlte/threlte", "free", "package", ["svelte"]),
    ("gltf-transform", "glTF-Transform", "https://gltf-transform.dev", ["glb-models"], "MIT", "https://github.com/donmccurdy/glTF-Transform/blob/main/LICENSE.md", "free", "package", ["pipeline"]),
    ("three-mesh-bvh", "three-mesh-bvh", "https://github.com/gkjohnson/three-mesh-bvh", ["webgl-component"], "MIT", "https://github.com/gkjohnson/three-mesh-bvh/blob/master/LICENSE", "free", "package", ["performance"]),
    ("three-quarks", "three.quarks", "https://github.com/Alchemist0823/three.quarks", ["particles"], "MIT", "https://github.com/Alchemist0823/three.quarks", "free", "package", ["particles"]),
    ("tsparticles", "tsParticles", "https://particles.js.org", ["particles"], "MIT", "https://github.com/tsparticles/tsparticles", "free", "package", ["particles"]),
    ("lygia", "LYGIA Shader Library", "https://lygia.xyz", ["shaders"], "LicenseRef-LYGIA", "https://github.com/patriciogonzalezvivo/lygia", "free", "git", ["glsl"]),
    ("glslify", "glslify", "https://github.com/glslify/glslify", ["shaders"], "MIT", "https://github.com/glslify/glslify", "free", "package", ["glsl"]),
    ("n8ao", "N8AO", "https://github.com/N8python/n8ao", ["shaders", "creative-vfx"], "unknown", None, "free", "package", ["ao"]),
    ("lenis", "Lenis", "https://github.com/darkroomengineering/lenis", ["scroll-3d"], "MIT", "https://github.com/darkroomengineering/lenis/blob/main/LICENSE", "free", "package", ["scroll"]),
    ("motion-dev", "Motion", "https://motion.dev", ["scroll-3d", "3d-ui"], "MIT", "https://github.com/motiondivision/motion", "free", "package", ["animation"]),
    ("gsap", "GSAP", "https://gsap.com", ["scroll-3d", "creative-vfx"], "LicenseRef-GSAP-Standard", "https://gsap.com/community/standard-license/", "freemium", "package", ["timeline"]),
    ("canvas-sketch", "canvas-sketch", "https://github.com/mattdesl/canvas-sketch", ["creative-coding"], "MIT", "https://github.com/mattdesl/canvas-sketch", "free", "package", ["generative"]),
    ("p5-js", "p5.js", "https://p5js.org", ["creative-coding"], "LGPL-2.1", "https://github.com/processing/p5.js", "free", "package", ["creative"]),
    ("hydra-synth", "Hydra", "https://hydra.ojack.xyz", ["shaders", "creative-coding"], "AGPL-3.0", "https://github.com/hydra-synth/hydra", "free", "package", ["livecoding"]),
    ("pts-js", "Pts.js", "https://ptsjs.org", ["creative-coding"], "Apache-2.0", "https://github.com/williamngan/pts", "free", "package", ["creative"]),
    ("openprocessing", "OpenProcessing", "https://openprocessing.org", ["creative-coding"], "item-level", None, "freemium", "link", ["sketches"]),
    ("shadertoy", "Shadertoy", "https://www.shadertoy.com", ["shaders"], "LicenseRef-Shadertoy-ToS", "https://www.shadertoy.com/terms", "free", "link", ["study-heavy"]),
    ("webgpufundamentals", "WebGPU Fundamentals", "https://webgpufundamentals.org", ["webgpu-component"], "unknown", None, "free", "link", ["docs"]),
    ("webgpufundamentals-samples", "WebGPU Samples", "https://webgpu.github.io/webgpu-samples/", ["webgpu-component"], "BSD-3-Clause", "https://github.com/webgpu/webgpu-samples", "free", "git", ["webgpu"]),
    ("khronos-webgl", "Khronos WebGL", "https://www.khronos.org/webgl/", ["webgl-component"], "mixed", None, "free", "link", ["standards"]),
    ("donmccurdy-three-gltf", "three-gltf-viewer", "https://gltf-viewer.donmccurdy.com", ["glb-models", "3d-ui"], "MIT", "https://github.com/donmccurdy/three-gltf-viewer", "free", "git", ["viewer"]),
    ("use-gesture", "use-gesture", "https://use-gesture.netlify.app", ["3d-ui"], "MIT", "https://github.com/pmndrs/use-gesture", "free", "package", ["interaction"]),
    ("react-spring", "react-spring", "https://react-spring.dev", ["3d-ui"], "MIT", "https://github.com/pmndrs/react-spring", "free", "package", ["animation"]),
    ("zustand", "zustand", "https://zustand.docs.pmnd.rs", ["3d-ui"], "MIT", "https://github.com/pmndrs/zustand", "free", "package", ["state"]),
    ("detect-gpu", "detect-gpu", "https://github.com/TimvanScherpenzeel/detect-gpu", ["webgl-component"], "MIT", "https://github.com/TimvanScherpenzeel/detect-gpu", "free", "package", ["perf"]),
    ("troika-three-text", "troika-three-text", "https://protectwise.github.io/troika/troika-three-text/", ["3d-ui"], "MPL-2.0", "https://github.com/protectwise/troika", "free", "package", ["text"]),
    ("lamina", "lamina", "https://github.com/pmndrs/lamina", ["materials", "3d-ui"], "MIT", "https://github.com/pmndrs/lamina", "free", "package", ["materials"]),
    ("cannon-es", "cannon-es", "https://github.com/pmndrs/cannon-es", ["webgl-component"], "MIT", "https://github.com/pmndrs/cannon-es", "free", "package", ["physics"]),
    ("rapier", "Rapier", "https://rapier.rs", ["webgl-component"], "Apache-2.0", "https://github.com/dimforge/rapier", "free", "package", ["physics"]),
    ("use-cannon", "use-cannon / @react-three/cannon", "https://github.com/pmndrs/use-cannon", ["3d-ui"], "MIT", "https://github.com/pmndrs/use-cannon", "free", "package", ["physics"]),
    ("react-three-next", "react-three-next", "https://github.com/pmndrs/react-three-next", ["3d-ui"], "MIT", "https://github.com/pmndrs/react-three-next", "free", "git", ["next"]),
    ("drei-vanilla", "drei-vanilla", "https://github.com/pmndrs/drei-vanilla", ["webgl-component"], "MIT", "https://github.com/pmndrs/drei-vanilla", "free", "package", ["vanilla"]),
    ("maath", "maath", "https://github.com/pmndrs/maath", ["webgl-component"], "MIT", "https://github.com/pmndrs/maath", "free", "package", ["math"]),
    ("meshline", "meshline", "https://github.com/pmndrs/meshline", ["webgl-component"], "MIT", "https://github.com/pmndrs/meshline", "free", "package", ["lines"]),
    ("react-three-flex", "react-three-flex", "https://github.com/pmndrs/react-three-flex", ["3d-ui"], "MIT", "https://github.com/pmndrs/react-three-flex", "free", "package", ["layout"]),
    ("gltfjsx", "gltfjsx", "https://github.com/pmndrs/gltfjsx", ["glb-models", "3d-ui"], "MIT", "https://github.com/pmndrs/gltfjsx", "free", "package", ["pipeline"]),
    ("three-custom-shader-material", "three-custom-shader-material", "https://github.com/FarazzShaikh/THREE-CustomShaderMaterial", ["shaders", "materials"], "MIT", "https://github.com/FarazzShaikh/THREE-CustomShaderMaterial", "free", "package", ["csm"]),
    ("vercel-react-three-fiber-next", "Vercel R3F templates (verify per template)", "https://vercel.com/templates/next.js", ["3d-ui"], "item-level", None, "free", "git", ["template"]),
    ("codrops", "Codrops (open-source demos only)", "https://tympanus.net/codrops/", ["scroll-3d", "creative-vfx", "hero-background"], "item-level", None, "free", "link", ["demos"]),
    ("active-theory", "Active Theory (study)", "https://activetheory.net", ["immersive"], "proprietary", None, "unknown", "link", ["study"]),
]


def main():
    rows = []
    for sid, name, url, cats, lic, lic_url, fop, install, kws in SOURCES:
        # curated list with license URL → still pending until fetch proves body; mark pending always here
        study = sid in ("active-theory", "shadertoy") or "study" in kws
        if sid == "active-theory":
            study = True
        rows.append(
            {
                "schemaVersion": 1,
                "id": sid,
                "verificationStatus": "pending",
                "studyOnly": study,
                "name": name,
                "canonicalUrl": url.rstrip("/"),
                "categories": cats if isinstance(cats, list) else [cats],
                "discoveryUrls": [url],
                "previewUrl": url,
                "sourceCodeUrl": url if "github.com" in url else None,
                "frameworks": ["unknown"],
                "license": lic,
                "licenseEvidenceUrl": lic_url,
                "freeOrPaid": fop,
                "installMethod": install,
                "keywords": kws,
                "checkedAt": CHECKED,
                "notes": "Curated seed source (collection/site/package). License string is claimed target — verify by fetch before promoting to verified.",
                "evidence": [],
            }
        )
    with OUT.open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(rows)} curated → {OUT}")


if __name__ == "__main__":
    main()

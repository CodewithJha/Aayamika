#!/usr/bin/env python3
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
pending = [json.loads(l) for l in (OUT / "pending.jsonl").read_text().splitlines() if l.strip()]
verified = [json.loads(l) for l in (OUT / "verified-reusable.jsonl").read_text().splitlines() if l.strip()]
seen = {r["canonicalUrl"].rstrip("/").lower() for r in pending + verified}

extra = [
    ("babylon-docs", "Babylon.js docs", "https://doc.babylonjs.com", ["engine"], "Apache-2.0", "https://github.com/BabylonJS/Babylon.js", "free", "link"),
    ("playcanvas-engine-docs", "PlayCanvas developer docs", "https://developer.playcanvas.com", ["engine"], "MIT", "https://github.com/playcanvas/engine", "free", "link"),
    ("aframe-docs", "A-Frame docs", "https://aframe.io/docs/", ["immersive", "engine"], "MIT", "https://github.com/aframevr/aframe", "free", "link"),
    ("modelviewer-docs", "model-viewer docs", "https://modelviewer.dev/docs/", ["3d-ui", "glb-models"], "Apache-2.0", "https://github.com/google/model-viewer", "free", "link"),
    ("filament-docs", "Filament documentation", "https://google.github.io/filament/Filament.html", ["engine", "materials"], "Apache-2.0", "https://github.com/google/filament", "free", "link"),
    ("khronos-gltf", "Khronos glTF overview", "https://www.khronos.org/gltf/", ["glb-models"], "mixed", None, "free", "link"),
    ("donmccurdy-blog", "Don McCurdy blog", "https://www.donmccurdy.com", ["glb-models"], "unknown", None, "free", "link"),
    ("mattdesl-blog", "Matt DesLauriers writing", "https://mattdesl.svbtle.com", ["creative-coding", "shaders"], "unknown", None, "free", "link"),
    ("jamieowen-glsl-blend", "glsl-blend", "https://github.com/jamieowen/glsl-blend", ["shaders"], "MIT", "https://github.com/jamieowen/glsl-blend", "free", "package"),
    ("ashima-webgl-noise", "webgl-noise", "https://github.com/ashima/webgl-noise", ["shaders"], "MIT", "https://github.com/ashima/webgl-noise", "free", "git"),
    ("lygia-github", "lygia github", "https://github.com/patriciogonzalezvivo/lygia", ["shaders"], "LicenseRef-LYGIA", "https://github.com/patriciogonzalezvivo/lygia", "free", "git"),
    ("three-nebula", "three-nebula", "https://github.com/creativelifeform/three-nebula", ["particles"], "MIT", "https://github.com/creativelifeform/three-nebula", "free", "package"),
    ("yuka-ai", "Yuka", "https://github.com/Mugen87/yuka", ["webgl-component"], "MIT", "https://github.com/Mugen87/yuka", "free", "package"),
    ("three-projected-material", "three-projected-material", "https://github.com/marcofugaro/three-projected-material", ["materials", "shaders"], "MIT", "https://github.com/marcofugaro/three-projected-material", "free", "package"),
    ("camera-controls", "camera-controls", "https://github.com/yomotsu/camera-controls", ["3d-ui", "webgl-component"], "MIT", "https://github.com/yomotsu/camera-controls", "free", "package"),
    ("three-viewport-gizmo", "three-viewport-gizmo", "https://github.com/Fennec-hub/three-viewport-gizmo", ["3d-ui"], "MIT", "https://github.com/Fennec-hub/three-viewport-gizmo", "free", "package"),
    ("zdog", "Zdog", "https://zzz.dog", ["webgl-component", "3d-ui"], "MIT", "https://github.com/metafizzy/zdog", "free", "package"),
    ("three-js-manual", "three.js manual", "https://threejs.org/manual/", ["webgl-component"], "MIT", "https://github.com/mrdoob/three.js/blob/dev/LICENSE", "free", "link"),
    ("webgl-fundamentals", "WebGL Fundamentals", "https://webglfundamentals.org", ["webgl-component"], "unknown", None, "free", "link"),
    ("thebookofshaders", "The Book of Shaders", "https://thebookofshaders.com", ["shaders"], "unknown", None, "free", "link"),
]

added = 0
for sid, name, url, cats, lic, lic_u, fop, install in extra:
    key = url.rstrip("/").lower()
    if key in seen:
        continue
    pending.append(
        {
            "schemaVersion": 1,
            "id": sid,
            "verificationStatus": "pending",
            "studyOnly": False,
            "name": name,
            "canonicalUrl": url.rstrip("/"),
            "categories": cats,
            "discoveryUrls": [url],
            "previewUrl": url,
            "sourceCodeUrl": url if "github.com" in url else None,
            "frameworks": ["unknown"],
            "license": lic,
            "licenseEvidenceUrl": lic_u,
            "freeOrPaid": fop,
            "installMethod": install,
            "keywords": cats[:2],
            "checkedAt": "2026-12-15",
            "notes": "Curated gap-fill source.",
            "evidence": [],
        }
    )
    seen.add(key)
    added += 1

comps = [
    {
        "schemaVersion": 1,
        "id": "drei-environment",
        "parentSourceId": "drei",
        "name": "Drei Environment",
        "canonicalUrl": "https://github.com/pmndrs/drei#environment",
        "categories": ["3d-ui", "environments"],
        "frameworks": ["react", "r3f"],
        "license": "MIT",
        "licenseEvidenceUrl": "https://github.com/pmndrs/drei/blob/master/LICENSE",
        "freeOrPaid": "free",
        "installMethod": "package",
        "keywords": ["ibl", "hdr"],
        "checkedAt": "2026-12-15",
        "verificationStatus": "pending",
        "notes": "Component-level index; re-verify parent LICENSE on use.",
    },
    {
        "schemaVersion": 1,
        "id": "drei-contact-shadows",
        "parentSourceId": "drei",
        "name": "Drei ContactShadows",
        "canonicalUrl": "https://github.com/pmndrs/drei#contactshadows",
        "categories": ["3d-ui"],
        "frameworks": ["react", "r3f"],
        "license": "MIT",
        "licenseEvidenceUrl": "https://github.com/pmndrs/drei/blob/master/LICENSE",
        "freeOrPaid": "free",
        "installMethod": "package",
        "keywords": ["shadows"],
        "checkedAt": "2026-12-15",
        "verificationStatus": "pending",
        "notes": "Component-level index.",
    },
    {
        "schemaVersion": 1,
        "id": "drei-presentation-controls",
        "parentSourceId": "drei",
        "name": "Drei PresentationControls",
        "canonicalUrl": "https://github.com/pmndrs/drei#presentationcontrols",
        "categories": ["3d-ui", "product-showcase"],
        "frameworks": ["react", "r3f"],
        "license": "MIT",
        "licenseEvidenceUrl": "https://github.com/pmndrs/drei/blob/master/LICENSE",
        "freeOrPaid": "free",
        "installMethod": "package",
        "keywords": ["orbit"],
        "checkedAt": "2026-12-15",
        "verificationStatus": "pending",
        "notes": "Component-level index.",
    },
    {
        "schemaVersion": 1,
        "id": "drei-scroll-controls",
        "parentSourceId": "drei",
        "name": "Drei ScrollControls",
        "canonicalUrl": "https://github.com/pmndrs/drei#scrollcontrols",
        "categories": ["scroll-3d", "3d-ui"],
        "frameworks": ["react", "r3f"],
        "license": "MIT",
        "licenseEvidenceUrl": "https://github.com/pmndrs/drei/blob/master/LICENSE",
        "freeOrPaid": "free",
        "installMethod": "package",
        "keywords": ["scroll"],
        "checkedAt": "2026-12-15",
        "verificationStatus": "pending",
        "notes": "Component-level index; one scroll authority rule applies.",
    },
    {
        "schemaVersion": 1,
        "id": "model-viewer-element",
        "parentSourceId": "model-viewer",
        "name": "<model-viewer> element",
        "canonicalUrl": "https://modelviewer.dev",
        "categories": ["3d-ui", "glb-models"],
        "frameworks": ["vanilla"],
        "license": "Apache-2.0",
        "licenseEvidenceUrl": "https://github.com/google/model-viewer/blob/master/LICENSE",
        "freeOrPaid": "free",
        "installMethod": "package",
        "keywords": ["viewer", "ar"],
        "checkedAt": "2026-12-15",
        "verificationStatus": "pending",
        "notes": "Web component viewer.",
    },
    {
        "schemaVersion": 1,
        "id": "camera-controls-lib",
        "parentSourceId": "camera-controls",
        "name": "camera-controls",
        "canonicalUrl": "https://github.com/yomotsu/camera-controls",
        "categories": ["3d-ui", "webgl-component"],
        "frameworks": ["three", "vanilla"],
        "license": "MIT",
        "licenseEvidenceUrl": "https://github.com/yomotsu/camera-controls",
        "freeOrPaid": "free",
        "installMethod": "package",
        "keywords": ["camera"],
        "checkedAt": "2026-12-15",
        "verificationStatus": "pending",
        "notes": "Orbit/dolly controls for three.js.",
    },
]

(OUT / "components.jsonl").write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in comps))
pending = sorted(pending, key=lambda x: x["id"])
(OUT / "pending.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in pending))
print(
    {
        "added": added,
        "pending": len(pending),
        "verified": len(verified),
        "reusable": len(pending) + len(verified),
        "components": len(comps),
    }
)

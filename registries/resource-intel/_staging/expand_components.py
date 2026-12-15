#!/usr/bin/env python3
"""Expand components.jsonl from verified parents' docs and export lists.

ponytail: this is a catalog extractor, not a hand-maintained component list.
three-stdlib is limited to viewer controls, common asset loaders, fat lines,
and XR entry points — the rest of three/examples is not indexed.
"""

from __future__ import annotations

import json
import re
import subprocess
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIED = ROOT / "verified-reusable.jsonl"
COMPONENTS = ROOT / "components.jsonl"
CHECKED = "2026-12-15"

EXTRA_KEYS = [
    "previewUrl",
    "sourceCodeUrl",
    "visualDescription",
    "useCases",
    "dependencies",
    "supportedCustomization",
    "componentRole",
]
ROW_KEYS = [
    "schemaVersion",
    "id",
    "parentSourceId",
    "name",
    "canonicalUrl",
    "categories",
    "frameworks",
    "license",
    "licenseEvidenceUrl",
    "freeOrPaid",
    "installMethod",
    "keywords",
    "checkedAt",
    "verificationStatus",
    "notes",
    *EXTRA_KEYS,
]

# Documented Drei pages that are dev/util hooks, not reusable scene pieces.
DREI_SKIP = {
    "docs/getting-started/introduction.mdx",
    "docs/controls/introduction.mdx",
    "docs/misc/example.mdx",
    "docs/misc/detect-gpu-use-detect-gpu.mdx",
    "docs/misc/fbo-use-fbo.mdx",
    "docs/misc/use-aspect.mdx",
    "docs/misc/use-camera.mdx",
    "docs/misc/use-context-bridge.mdx",
    "docs/misc/use-cursor.mdx",
    "docs/misc/use-depth-buffer.mdx",
    "docs/misc/use-intersect.mdx",
    "docs/misc/stats.mdx",
    "docs/misc/stats-gl.mdx",
    "docs/loaders/progress-use-progress.mdx",
    "docs/performances/preload.mdx",
}

# ponytail: common viewer loaders only. Niche three/examples loaders stay out.
STDLIB_LOADERS = {
    "GLTFLoader": "model-viewer",
    "FBXLoader": "model-viewer",
    "OBJLoader": "model-viewer",
    "MTLLoader": "loader",
    "STLLoader": "model-viewer",
    "PLYLoader": "model-viewer",
    "ColladaLoader": "model-viewer",
    "SVGLoader": "model-viewer",
    "VRMLoader": "model-viewer",
    "LDrawLoader": "model-viewer",
    "MMDLoader": "model-viewer",
    "3DMLoader": "model-viewer",
    "PCDLoader": "model-viewer",
    "DRACOLoader": "loader",
    "KTX2Loader": "loader",
    "RGBELoader": "loader",
    "EXRLoader": "loader",
    "HDRCubeTextureLoader": "loader",
}
STDLIB_CONTROL_SKIP = {"EventDispatcher.ts", "StandardControlsEventMap.ts"}
STDLIB_LINES = {
    "Line2.js": "line",
    "LineSegments2.js": "line",
    "LineMaterial.js": "shader",
    "Wireframe.js": "line",
}
STDLIB_WEBXR = {
    "ARButton.ts": "webxr",
    "VRButton.js": "webxr",
    "XRControllerModelFactory.ts": "webxr",
    "XREstimatedLight.js": "webxr",
    "OculusHandModel.ts": "webxr",
}
SUPERFRAME_SKIP = {
    ".gitignore",
    "template",
    "firebase",
    "log",
    "debug-cursor",
    "fps-counter",
    "broadcast",
}
SCROLL_RIG = {
    "src/components/GlobalCanvas.tsx": ("GlobalCanvas", "scroll-hero"),
    "src/components/ScrollScene.tsx": ("ScrollScene", "scroll-hero"),
    "src/components/ViewportScrollScene.tsx": ("ViewportScrollScene", "scroll-hero"),
    "src/components/UseCanvas.tsx": ("UseCanvas", "scroll-hero"),
    "src/components/R3FSmoothScrollbar.tsx": ("R3FSmoothScrollbar", "scroll"),
    "src/scrollbar/SmoothScrollbar.tsx": ("SmoothScrollbar", "scroll"),
    "src/hooks/useScrollRig.ts": ("useScrollRig", "scroll"),
    "src/hooks/useTracker.ts": ("useTracker", "scroll"),
}
RAPIER = {
    "packages/react-three-rapier/src/components/Physics.tsx": "Physics",
    "packages/react-three-rapier/src/components/RigidBody.tsx": "RigidBody",
    "packages/react-three-rapier/src/components/MeshCollider.tsx": "MeshCollider",
    "packages/react-three-rapier/src/components/InstancedRigidBodies.tsx": "InstancedRigidBodies",
}
THEATRE_PKGS = ("core", "studio", "r3f")
# Single-purpose verified libraries. One row each; not split into fake parts.
EXTRA_SINGLES = [
    ("locomotivemtl-locomotive-scroll", "scroll"),
    ("ayamflow-virtual-scroll", "scroll"),
    ("nateherkai-scroll-craft", "scroll"),
    ("drawcall-proton", "particles"),
    ("squarefeet-shaderparticleengine", "particles"),
    ("ronenness-partykals", "particles"),
    ("vaneenige-phenomenon", "particles"),
    ("vaneenige-three-phenomenon", "particles"),
    ("soulwire-webgl-gpu-particles", "particles"),
    ("mkkellogg-photons2", "particles"),
    ("mustache-dev-three-vfx", "particles"),
    ("tim-soft-react-particles-webgl", "particles"),
    ("pmndrs-ecctrl", "controls"),
    ("pmndrs-sky", "shader"),
    ("pmndrs-react-three-gpu-pathtracer", "shader"),
    ("image-3d", "helper"),
]
EXPANDED_KITS = {"c-frame-aframe-extras", "supermedium-superframe"}
ACRONYMS = {
    "gltf", "fbx", "ktx2", "hdr", "vr", "ar", "xr", "ui", "ssao", "smaa", "fxaa",
    "n8ao", "3d", "obj", "stl", "ply", "vrm", "mmd", "exr", "svg", "pcd", "draco",
    "ibl", "rgb", "r3f", "ao",
}
ROLE_CATS = {
    "controls": ["3d-ui"],
    "camera": ["3d-ui"],
    "staging": ["3d-ui", "environments"],
    "shader": ["shaders"],
    "shader-pass": ["shaders", "postprocessing"],
    "shader-layer": ["shaders", "materials"],
    "shape": ["3d-ui"],
    "loader": ["3d-ui"],
    "model-viewer": ["3d-ui", "glb-models"],
    "helper": ["3d-ui"],
    "performance": ["3d-ui"],
    "portal": ["3d-ui"],
    "modifier": ["3d-ui"],
    "particles": ["particles"],
    "scroll-hero": ["scroll-3d", "3d-ui"],
    "scroll": ["scroll-3d"],
    "animation": ["3d-ui"],
    "line": ["3d-ui"],
    "aframe-component": ["component-kit", "a-frame"],
    "webxr": ["3d-ui", "webxr"],
    "physics": ["3d-ui"],
    "3d-ui": ["3d-ui"],
}
STAGING_ENV = ("environment", "sky", "stage", "backdrop", "cloud", "lightformer")
STOP = {"use", "the", "and", "for", "with", "src", "docs", "from", "component", "mdx"}

_branches: dict[str, str] = {}
_errors: list[str] = []


def slug(value: str) -> str:
    text = value.replace("'", "")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return re.sub(r"-{2,}", "-", text)


def humanize(stem: str) -> str:
    parts = [p for p in stem.replace("_", "-").split("-") if p]
    out = []
    for part in parts:
        out.append(part.upper() if part.lower() in ACRONYMS else part.capitalize())
    return " ".join(out)


def keywords(*parts: str) -> list[str]:
    found: list[str] = []
    for part in parts:
        for tok in re.split(r"[^a-z0-9]+", part.lower()):
            if len(tok) < 3 or tok in STOP or tok in found:
                continue
            found.append(tok)
            if len(found) == 8:
                return found
    return found


def frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    data: dict[str, str] = {}
    if not match:
        return data
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def first_prose(text: str) -> str | None:
    body = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)
    lines: list[str] = []
    in_code = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not stripped:
            continue
        if stripped.startswith(("<", "#", "import ", "|", "---", "[", "!", "*")):
            continue
        lines.append(stripped)
        if stripped.endswith("."):
            break
        if len(" ".join(lines)) > 220:
            break
    prose = re.sub(r"\s+", " ", " ".join(lines)).strip()
    prose = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", prose)
    prose = re.sub(r"\]\([^)]*\)", "", prose)
    prose = re.sub(r"^[^\w`@]+", "", prose).strip()
    prose = re.sub(r"\s+", " ", prose)
    if prose.lower().startswith("or ") or len(prose.split()) < 3 or len(prose) < 12:
        return None
    return prose[:280]


def js_comment(text: str) -> str | None:
    match = re.search(r"/\*\*(.*?)\*/", text, re.S)
    if not match:
        return None
    lines = []
    for line in match.group(1).splitlines():
        line = re.sub(r"^\s*\*\s?", "", line).strip()
        if not line or line.startswith("@"):
            continue
        lines.append(line)
    prose = re.sub(r"\s+", " ", " ".join(lines)).strip()
    if len(prose) < 12:
        return None
    return prose[:280]


def props_from(text: str) -> str | None:
    # Props named on documented JSX tags. `>` inside `{...}` can truncate one tag,
    # so names are collected across the page.
    seen: list[str] = []
    for match in re.finditer(r"<([A-Z][A-Za-z0-9.]*)\b([^>]{0,900})>", text):
        if match.group(1) in {"Badge", "Grid", "Codesandbox", "Sandpack"}:
            continue
        for attr in re.findall(r"([A-Za-z][A-Za-z0-9]*)\s*=", match.group(2)):
            if attr in {"ref", "key"} or attr in seen:
                continue
            seen.append(attr)
            if len(seen) == 12:
                break
        if len(seen) == 12:
            break
    if not seen:
        return None
    return "props: " + ", ".join(seen)


def storybook_href(text: str) -> str | None:
    match = re.search(r'href="(https://drei\.pmnd\.rs/\?path=/story/[^"]+)"', text)
    return match.group(1) if match else None


def gh_json(path: str):
    raw = subprocess.check_output(["gh", "api", path], text=True)
    return json.loads(raw)


def branch(repo: str) -> str | None:
    if repo not in _branches:
        try:
            value = subprocess.check_output(
                ["gh", "api", f"repos/{repo}", "--jq", ".default_branch"], text=True
            ).strip()
        except subprocess.CalledProcessError:
            _errors.append(f"repo not found {repo}")
            value = ""
        _branches[repo] = value or None
    return _branches[repo]


def tree_paths(repo: str) -> list[str]:
    data = gh_json(f"repos/{repo}/git/trees/HEAD?recursive=1")
    if data.get("truncated"):
        _errors.append(f"truncated tree {repo}")
    return [item["path"] for item in data["tree"] if item["type"] == "blob"]


def raw_url(repo: str, path: str) -> str | None:
    ref = branch(repo)
    if not ref:
        return None
    return f"https://raw.githubusercontent.com/{repo}/{ref}/{path}"


def blob_url(repo: str, path: str) -> str:
    return f"https://github.com/{repo}/blob/{branch(repo)}/{path}"


def fetch(url: str, retries: int = 2) -> str:
    last: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "aayamika-catalog"})
            with urllib.request.urlopen(req, timeout=40) as response:
                return response.read().decode("utf-8", "replace")
        except Exception as exc:  # noqa: BLE001 — retry then record
            last = exc
            if isinstance(exc, urllib.error.HTTPError) and exc.code == 404:
                raise
    assert last is not None
    raise last


def fetch_opt(url: str | None) -> str | None:
    if not url:
        return None
    try:
        return fetch(url)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        _errors.append(f"{exc.code} {url}")
        return None
    except Exception as exc:  # noqa: BLE001
        _errors.append(f"{url} {exc}")
        return None


def fetch_many(urls: list[str]) -> dict[str, str | None]:
    found: dict[str, str | None] = {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        futures = {pool.submit(fetch_opt, url): url for url in urls}
        for future in as_completed(futures):
            url = futures[future]
            found[url] = future.result()
    return found


def load_pkg(repo: str, path: str = "package.json") -> dict | None:
    url = raw_url(repo, path)
    if not url:
        return None
    text = fetch_opt(url)
    if not text:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        _errors.append(f"bad package.json {repo}/{path}")
        return None


def deps_from_pkg(pkg: dict | None, extra: list[str] | None = None) -> list[str]:
    if not pkg or not pkg.get("name"):
        return list(extra or [])
    peers = list((pkg.get("peerDependencies") or {}).keys())
    deps = [pkg["name"], *peers]
    if extra:
        deps.extend(extra)
    out: list[str] = []
    for dep in deps:
        if dep.startswith("@types/") or dep in out:
            continue
        out.append(dep)
    return out


def repo_of(parent: dict) -> str | None:
    for url in (parent.get("sourceCodeUrl"), parent.get("canonicalUrl"), parent.get("licenseEvidenceUrl")):
        if not url:
            continue
        match = re.search(r"github\.com/([^/]+/[^/#]+)", url)
        if match:
            return match.group(1).removesuffix(".git")
    return None


def frameworks_for(parent: dict, override: list[str] | None = None) -> list[str]:
    if override:
        return override
    found = [item for item in parent.get("frameworks") or [] if item and item != "unknown"]
    if found:
        return found
    kws = {item.lower() for item in parent.get("keywords") or []}
    cats = set(parent.get("categories") or [])
    out: list[str] = []
    if "react" in kws or "r3f" in kws or "react-three-fiber" in kws:
        out.append("react")
    if "r3f" in kws or "react-three-fiber" in kws:
        out.append("r3f")
    if "three" in kws or "threejs" in kws or "three.js" in kws:
        out.append("three")
    if "a-frame" in cats or "aframe" in kws:
        out.append("a-frame")
    if "vanilla" in kws:
        out.append("vanilla")
    return out or ["unknown"]


def cats_for(role: str, path: str = "", parent: dict | None = None) -> list[str]:
    cats = list(ROLE_CATS.get(role, ["3d-ui"]))
    if role == "staging" and not any(token in path for token in STAGING_ENV):
        cats = ["3d-ui"]
    if parent:
        for cat in parent.get("categories") or []:
            if cat in {"a-frame", "wonderland", "webxr", "component-kit", "playcanvas"} and cat not in cats:
                cats.append(cat)
    return cats


def note(source: str, parent_id: str) -> str:
    return (
        f"Component-level index from {source}. "
        f"Parent `{parent_id}` is verified; this row was not body-rechecked."
    )


def make_row(
    parent: dict,
    *,
    id: str,
    name: str,
    canonical: str,
    role: str,
    source: str,
    categories: list[str] | None = None,
    frameworks: list[str] | None = None,
    preview: str | None = None,
    source_code: str | None = None,
    visual: str | None = None,
    uses: list[str] | None = None,
    deps: list[str] | None = None,
    custom: str | None = None,
    keywords_extra: list[str] | None = None,
) -> dict:
    row = {
        "schemaVersion": 1,
        "id": id,
        "parentSourceId": parent["id"],
        "name": name,
        "canonicalUrl": canonical,
        "categories": categories or cats_for(role),
        "frameworks": frameworks or frameworks_for(parent),
        "license": parent["license"],
        "licenseEvidenceUrl": parent["licenseEvidenceUrl"],
        "freeOrPaid": parent.get("freeOrPaid") or "free",
        "installMethod": parent.get("installMethod") or "package",
        "keywords": keywords(name, role, *(keywords_extra or [])),
        "checkedAt": CHECKED,
        "verificationStatus": "pending",
        "notes": note(source, parent["id"]),
        "componentRole": role,
    }
    if preview:
        row["previewUrl"] = preview
    if source_code:
        row["sourceCodeUrl"] = source_code
    if visual:
        row["visualDescription"] = re.sub(r"\s+", " ", visual).strip()[:280]
    row["useCases"] = uses or [role]
    if deps:
        row["dependencies"] = deps
    if custom:
        row["supportedCustomization"] = custom
    return {key: row[key] for key in ROW_KEYS if key in row}


def drei_role(path: str) -> str:
    if "scroll" in path:
        return "scroll-hero"
    if any(token in path for token in ("sparkles", "stars", "/points")):
        return "particles"
    if any(token in path for token in ("gltf", "fbx", "splat")):
        return "model-viewer"
    if "/shaders/" in path or "material" in path:
        return "shader"
    if any(token in path for token in ("use-animations", "sprite-animator", "trail")):
        return "animation"
    section = path.split("/")[1] if path.startswith("docs/") else ""
    return {
        "controls": "controls",
        "gizmos": "controls",
        "cameras": "camera",
        "staging": "staging",
        "shapes": "shape",
        "loaders": "loader",
        "abstractions": "helper",
        "performances": "performance",
        "portals": "portal",
        "modifiers": "modifier",
        "misc": "helper",
    }.get(section, "helper")


def section_uses(role: str, path: str) -> list[str]:
    section = path.split("/")[1] if "/" in path else ""
    uses = [role]
    if section and section not in uses and section not in {"src", "docs", "packages"}:
        uses.append(section)
    return uses


def index_drei(parent: dict) -> list[dict]:
    repo = "pmndrs/drei"
    paths = [p for p in tree_paths(repo) if p.startswith("docs/") and p.endswith(".mdx") and p not in DREI_SKIP]
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    urls = [raw_url(repo, path) for path in paths]
    bodies = fetch_many(urls)
    rows = []
    for path in paths:
        body = bodies.get(raw_url(repo, path))
        stem = Path(path).stem
        meta = frontmatter(body) if body else {}
        title = meta.get("title") or humanize(stem)
        role = drei_role(path)
        src = meta.get("sourcecode")
        rows.append(
            make_row(
                parent,
                id=f"drei-{slug(stem)}",
                name=f"Drei {title}",
                canonical=blob_url(repo, path),
                role=role,
                source=path,
                categories=cats_for(role, path),
                preview=storybook_href(body) if body else None,
                source_code=blob_url(repo, src) if src else None,
                visual=first_prose(body) if body else None,
                uses=section_uses(role, path),
                deps=deps,
                custom=props_from(body) if body else None,
            )
        )
    return rows


def index_rpp(parent: dict) -> list[dict]:
    repo = "pmndrs/react-postprocessing"
    paths = tree_paths(repo)
    docs = [
        p
        for p in paths
        if (
            p.startswith("docs/")
            and p.endswith(".mdx")
            and p != "docs/custom-effects.mdx"
            and Path(p).stem != "introduction"
        )
    ]
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    extra = []
    for path, name in (
        ("src/Selection.tsx", "Selection"),
        ("src/passes/N8AO.tsx", "N8AO"),
    ):
        if path in paths and not any(Path(doc).stem.replace("-", "") == name.lower() for doc in docs):
            extra.append((path, name))
    urls = [raw_url(repo, path) for path in docs] + [raw_url(repo, path) for path, _ in extra]
    bodies = fetch_many(urls)
    rows = []
    for path in docs:
        body = bodies.get(raw_url(repo, path))
        stem = Path(path).stem
        meta = frontmatter(body) if body else {}
        title = meta.get("title") or humanize(stem)
        rows.append(
            make_row(
                parent,
                id=f"pmndrs-react-postprocessing-{slug(stem)}",
                name=f"React Postprocessing {title}",
                canonical=blob_url(repo, path),
                role="shader-pass",
                source=path,
                preview=None,
                source_code=blob_url(repo, path),
                visual=first_prose(body) if body else None,
                uses=["shader-pass"],
                deps=deps,
                custom=props_from(body) if body else None,
            )
        )
    for path, name in extra:
        body = bodies.get(raw_url(repo, path))
        rows.append(
            make_row(
                parent,
                id=f"pmndrs-react-postprocessing-{slug(name)}",
                name=f"React Postprocessing {name}",
                canonical=blob_url(repo, path),
                role="shader-pass",
                source=path,
                source_code=blob_url(repo, path),
                visual=js_comment(body) if body else None,
                uses=["shader-pass"],
                deps=deps,
            )
        )
    return rows


def index_postprocessing(parent: dict) -> list[dict]:
    repo = "pmndrs/postprocessing"
    index = fetch_opt(raw_url(repo, "src/effects/index.js")) or ""
    ordered: list[str] = []
    for line in index.splitlines():
        match = re.search(r'export \* from "\./([A-Za-z0-9]+)\.js"', line)
        if not match:
            continue
        name = match.group(1)
        if name == "Effect" or name in ordered:
            continue
        ordered.append(name)
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    paths = [f"src/effects/{name}.js" for name in ordered]
    bodies = fetch_many([raw_url(repo, path) for path in paths])
    rows = []
    for name, path in zip(ordered, paths):
        body = bodies.get(raw_url(repo, path))
        if body is None:
            _errors.append(f"missing {path}")
            continue
        rows.append(
            make_row(
                parent,
                id=f"postprocessing-{slug(name)}",
                name=name,
                canonical=blob_url(repo, path),
                role="shader-pass",
                source=path,
                source_code=blob_url(repo, path),
                visual=js_comment(body),
                uses=["shader-pass"],
                deps=deps,
            )
        )
    return rows


def index_lamina(parent: dict) -> list[dict]:
    repo = "pmndrs/lamina"
    index = fetch_opt(raw_url(repo, "src/index.tsx")) or ""
    match = re.search(r"export\s+\{([^}]+)\}", index)
    names = []
    if match:
        for part in match.group(1).split(","):
            name = part.strip().split(" as ")[-1].strip()
            if name and name not in {"DebugLayerMaterial"} and name[0].isupper():
                names.append(name)
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    readme = fetch_opt(raw_url(repo, "README.md"))
    blurb = first_prose(readme) if readme else None
    rows = []
    for name in names:
        path = "src/index.tsx" if name == "LayerMaterial" else f"src/core/{name}.ts"
        visual = blurb
        if blurb and name != "LayerMaterial":
            visual = f"{name} layer. {blurb}"[:280]
        rows.append(
            make_row(
                parent,
                id=f"lamina-{slug(name)}",
                name=f"Lamina {name}",
                canonical=blob_url(repo, path),
                role="shader-layer",
                source=path,
                source_code=blob_url(repo, path),
                visual=visual,
                uses=["shader-layer"],
                deps=deps,
            )
        )
    return rows


def index_stdlib(parent: dict) -> list[dict]:
    repo = "pmndrs/three-stdlib"
    paths = set(tree_paths(repo))
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    picked: list[tuple[str, str, str]] = []
    for path in sorted(paths):
        if path.startswith("src/controls/") and path.endswith(".ts") and "/" not in path[len("src/controls/") :]:
            fname = Path(path).name
            if fname in STDLIB_CONTROL_SKIP or fname == "experimental":
                continue
            picked.append((path, Path(path).stem, "controls"))
        elif path.startswith("src/loaders/") and path.endswith(".js"):
            stem = Path(path).stem
            role = STDLIB_LOADERS.get(stem)
            if role:
                picked.append((path, stem, role))
        elif path.startswith("src/lines/") and Path(path).name in STDLIB_LINES:
            picked.append((path, Path(path).stem, STDLIB_LINES[Path(path).name]))
        elif path == "src/environments/RoomEnvironment.ts":
            picked.append((path, "RoomEnvironment", "staging"))
        elif path in {"src/interactive/HTMLMesh.js", "src/interactive/InteractiveGroup.js"}:
            picked.append((path, Path(path).stem, "helper"))
        elif path.startswith("src/webxr/") and Path(path).name in STDLIB_WEBXR:
            picked.append((path, Path(path).stem, STDLIB_WEBXR[Path(path).name]))
        elif path == "src/effects/OutlineEffect.js":
            picked.append((path, "OutlineEffect", "shader-pass"))
    rows = []
    for path, stem, role in picked:
        rows.append(
            make_row(
                parent,
                id=f"three-stdlib-{slug(stem)}",
                name=f"three-stdlib {humanize(stem)}",
                canonical=blob_url(repo, path),
                role=role,
                source=path,
                categories=cats_for(role, path),
                source_code=blob_url(repo, path),
                uses=section_uses(role, path),
                deps=deps,
            )
        )
    return rows


def index_aframe_extras(parent: dict) -> list[dict]:
    repo = "c-frame/aframe-extras"
    paths = [
        p
        for p in tree_paths(repo)
        if p.startswith("src/") and p.endswith(".js") and Path(p).name != "index.js"
    ]
    readme = fetch_opt(raw_url(repo, "README.md")) or ""
    section = ""
    if "## Deprecated Components" in readme:
        section = readme.split("## Deprecated Components", 1)[1]
        section = re.split(r"\n## ", section, maxsplit=1)[0]
    deprecated = set(re.findall(r"`([a-z0-9-]+)`", section))
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg, ["aframe"])
    rows = []
    for path in paths:
        stem = Path(path).stem
        if stem in deprecated:
            continue
        role = "aframe-component"
        if "control" in stem:
            role = "controls"
        elif stem.startswith("nav"):
            role = "controls"
        elif "model" in stem or stem in {"a-ocean", "a-tube", "a-grid"}:
            role = "model-viewer" if "model" in stem else "shape"
        rows.append(
            make_row(
                parent,
                id=f"c-frame-aframe-extras-{slug(stem)}",
                name=f"A-Frame Extras {stem}",
                canonical=blob_url(repo, path),
                role=role,
                source=path,
                categories=cats_for(role, parent=parent),
                source_code=blob_url(repo, path),
                uses=[role],
                deps=deps,
            )
        )
    return rows


def index_superframe(parent: dict) -> list[dict]:
    repo = "supermedium/superframe"
    listing = gh_json(f"repos/{repo}/contents/components")
    rows = []
    for item in listing:
        name = item["name"]
        if item.get("type") != "dir" or name in SUPERFRAME_SKIP:
            continue
        pkg = load_pkg(repo, f"components/{name}/package.json")
        deps = deps_from_pkg(pkg, ["aframe"])
        role = "aframe-component"
        if "control" in name or name in {"look-at", "thumb-controls"}:
            role = "controls"
        elif "shader" in name or name in {"sun-sky", "ring-shader"}:
            role = "shader"
        elif name in {"gltf-part", "text", "text-geometry", "mountain"}:
            role = "model-viewer" if name == "gltf-part" else "shape"
        elif "animation" in name:
            role = "animation"
        path = f"components/{name}"
        rows.append(
            make_row(
                parent,
                id=f"supermedium-superframe-{slug(name)}",
                name=f"superframe {name}",
                canonical=f"https://github.com/{repo}/tree/{branch(repo)}/{path}",
                role=role,
                source=path,
                categories=cats_for(role, parent=parent),
                source_code=f"https://github.com/{repo}/tree/{branch(repo)}/{path}",
                visual=(pkg or {}).get("description") or None,
                uses=[role],
                deps=deps,
            )
        )
    return rows


def index_scroll_rig(parent: dict) -> list[dict]:
    repo = "14islands/r3f-scroll-rig"
    paths = set(tree_paths(repo))
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    rows = []
    for path, (name, role) in SCROLL_RIG.items():
        if path not in paths:
            _errors.append(f"missing scroll-rig {path}")
            continue
        rows.append(
            make_row(
                parent,
                id=f"14islands-r3f-scroll-rig-{slug(name)}",
                name=f"r3f-scroll-rig {name}",
                canonical=blob_url(repo, path),
                role=role,
                source=path,
                source_code=blob_url(repo, path),
                uses=["scroll-3d"],
                deps=deps,
            )
        )
    return rows


def index_lenis(parent: dict) -> list[dict]:
    # Workspace package.json names are lenis-core/lenis-react stubs.
    # The published install is `lenis`, with react/vue/snap as subpath exports.
    repo = "darkroomengineering/lenis"
    specs = (
        ("core", "lenis", ["vanilla"]),
        ("react", "lenis/react", ["react"]),
        ("vue", "lenis/vue", ["vue"]),
        ("snap", "lenis/snap", ["vanilla"]),
    )
    rows = []
    for name, display, fw in specs:
        readme = fetch_opt(raw_url(repo, f"packages/{name}/README.md"))
        if not readme and name == "core":
            readme = fetch_opt(raw_url(repo, "README.md"))
        rows.append(
            make_row(
                parent,
                id=f"lenis-{name}",
                name=display,
                canonical=blob_url(repo, f"packages/{name}"),
                role="scroll",
                source=f"packages/{name}",
                frameworks=fw,
                source_code=blob_url(repo, f"packages/{name}/src"),
                visual=first_prose(readme) if readme else None,
                uses=["scroll"],
                deps=["lenis"],
                custom=f"import from '{display}'",
            )
        )
    return rows


def index_theatre(parent: dict) -> list[dict]:
    repo = "theatre-js/theatre"
    rows = []
    for name in THEATRE_PKGS:
        pkg = load_pkg(repo, f"packages/{name}/package.json")
        if not pkg:
            _errors.append(f"missing theatre {name}")
            continue
        fw = ["react", "r3f", "three"] if name == "r3f" else ["vanilla"]
        if name == "react":
            fw = ["react"]
        rows.append(
            make_row(
                parent,
                id=f"theatre-js-theatre-{slug(name)}",
                name=pkg.get("name") or f"theatre {name}",
                canonical=blob_url(repo, f"packages/{name}"),
                role="animation",
                source=f"packages/{name}",
                frameworks=fw,
                source_code=blob_url(repo, f"packages/{name}"),
                visual=(pkg.get("description") or None),
                uses=["animation"],
                deps=deps_from_pkg(pkg),
            )
        )
    return rows


def index_meshline(parent: dict) -> list[dict]:
    repo = "pmndrs/meshline"
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    readme = fetch_opt(raw_url(repo, "README.md"))
    blurb = first_prose(readme) if readme else None
    rows = []
    for name, role in (("MeshLineGeometry", "line"), ("MeshLineMaterial", "shader")):
        path = f"src/{name}.ts"
        visual = f"{name}. {blurb}"[:280] if blurb else None
        rows.append(
            make_row(
                parent,
                id=f"meshline-{slug(name)}",
                name=name,
                canonical=blob_url(repo, path),
                role=role,
                source=path,
                categories=cats_for(role),
                source_code=blob_url(repo, path),
                visual=visual,
                uses=[role],
                deps=deps,
            )
        )
    return rows


def index_rapier(parent: dict) -> list[dict]:
    repo = "pmndrs/react-three-rapier"
    paths = set(tree_paths(repo))
    pkg = load_pkg(repo, "packages/react-three-rapier/package.json") or load_pkg(repo)
    deps = deps_from_pkg(pkg)
    rows = []
    for path, name in RAPIER.items():
        if path not in paths:
            _errors.append(f"missing rapier {path}")
            continue
        rows.append(
            make_row(
                parent,
                id=f"pmndrs-react-three-rapier-{slug(name)}",
                name=f"Rapier {name}",
                canonical=blob_url(repo, path),
                role="physics",
                source=path,
                source_code=blob_url(repo, path),
                uses=["physics"],
                deps=deps,
            )
        )
    return rows


def index_pkg_pair(parent: dict, repo: str, packages: tuple[str, ...], role: str, id_prefix: str) -> list[dict]:
    rows = []
    for name in packages:
        pkg = load_pkg(repo, f"packages/{name}/package.json")
        if not pkg or pkg.get("private"):
            _errors.append(f"skip package {repo}/{name}")
            continue
        rows.append(
            make_row(
                parent,
                id=f"{id_prefix}-{slug(pkg.get('name') or name)}",
                name=pkg.get("name") or name,
                canonical=blob_url(repo, f"packages/{name}"),
                role=role,
                source=f"packages/{name}",
                source_code=blob_url(repo, f"packages/{name}"),
                visual=(pkg.get("description") or None),
                uses=[role],
                deps=deps_from_pkg(pkg),
            )
        )
    return rows


def behavior_custom(paths: list[str], prefix: str) -> str | None:
    names = []
    for path in paths:
        if not path.startswith(prefix) or not path.endswith(".ts"):
            continue
        stem = Path(path).stem
        if stem.lower() in {"index", "behavior", "constants", "types"}:
            continue
        names.append(stem)
    if not names:
        return None
    text = "behaviors: " + ", ".join(names)
    return text[:240]


def index_quarks(parent: dict) -> list[dict]:
    repo = "Alchemist0823/three.quarks"
    paths = tree_paths(repo)
    custom = behavior_custom(paths, "packages/quarks.core/src/behaviors/")
    rows = []
    for folder in ("three.quarks", "quarks.r3f"):
        pkg_path = f"packages/{folder}/package.json"
        pkg = load_pkg(repo, pkg_path)
        if not pkg or pkg.get("private"):
            # quarks.core is the implementation; three.quarks is the publish name
            continue
        role = "particles"
        rows.append(
            make_row(
                parent,
                id=f"three-quarks-{slug(pkg.get('name') or folder)}",
                name=pkg.get("name") or folder,
                canonical=blob_url(repo, f"packages/{folder}"),
                role=role,
                source=f"packages/{folder}",
                source_code=blob_url(repo, f"packages/{folder}"),
                visual=(pkg.get("description") or None),
                uses=["particles"],
                deps=deps_from_pkg(pkg),
                custom=custom,
            )
        )
    if not rows:
        pkg = load_pkg(repo, "packages/quarks.core/package.json")
        rows.append(
            make_row(
                parent,
                id="three-quarks-particle-system",
                name=parent["name"],
                canonical=parent["canonicalUrl"],
                role="particles",
                source="packages/quarks.core",
                source_code=parent.get("sourceCodeUrl"),
                visual=(pkg or {}).get("description"),
                uses=["particles"],
                deps=deps_from_pkg(pkg),
                custom=custom,
            )
        )
    return rows


def index_nebula(parent: dict) -> list[dict]:
    repo = repo_of(parent) or "creativelifeform/three-nebula"
    paths = tree_paths(repo)
    emitters = [
        Path(p).stem
        for p in paths
        if p.startswith("src/emitter/") and p.endswith(".ts") and Path(p).stem not in {"index", "constants", "types"}
    ]
    behaviours = [
        Path(p).stem
        for p in paths
        if p.startswith("src/behaviour/") and p.endswith(".ts") and Path(p).stem not in {"index", "constants", "types"}
    ]
    custom_bits = []
    if emitters:
        custom_bits.append("emitters: " + ", ".join(emitters))
    if behaviours:
        custom_bits.append("behaviours: " + ", ".join(behaviours[:18]))
    pkg = load_pkg(repo)
    readme = fetch_opt(raw_url(repo, "README.md"))
    return [
        make_row(
            parent,
            id="creativelifeform-three-nebula-system",
            name="three-nebula",
            canonical=parent["canonicalUrl"],
            role="particles",
            source="src/emitter + src/behaviour",
            source_code=parent.get("sourceCodeUrl") or blob_url(repo, "src"),
            visual=first_prose(readme) if readme else (pkg or {}).get("description"),
            uses=["particles"],
            deps=deps_from_pkg(pkg),
            custom="; ".join(custom_bits)[:240] or None,
        )
    ]


def index_wonderland(parent: dict) -> list[dict]:
    repo = "WonderlandEngine/components"
    listing = gh_json(f"repos/{repo}/contents/")
    pkg = load_pkg(repo)
    deps = deps_from_pkg(pkg)
    rows = []
    for item in listing:
        name = item["name"]
        if item.get("type") != "file":
            continue
        if not name.endswith((".ts", ".js")) or name in {"index.js"}:
            continue
        stem = Path(name).stem
        role = "webxr" if any(tok in stem for tok in ("hand", "vr", "teleport", "hit-test", "anchor", "finger")) else "controls"
        if stem in {"vrm", "image-texture", "video-texture", "trail"}:
            role = "model-viewer" if stem == "vrm" else "loader"
        if stem == "trail":
            role = "line"
        path = name
        rows.append(
            make_row(
                parent,
                id=f"wonderland-components-{slug(stem)}",
                name=f"Wonderland {stem}",
                canonical=blob_url(repo, path),
                role=role,
                source=path,
                categories=cats_for(role, parent=parent),
                frameworks=frameworks_for(parent, ["wonderland"]),
                source_code=blob_url(repo, path),
                uses=[role],
                deps=deps or None,
            )
        )
    return rows


def index_presets(parent: dict) -> list[dict]:
    repo = repo_of(parent) or "tsparticles/presets"
    ref = branch(repo)
    if not ref:
        return []
    listing = gh_json(f"repos/{repo}/contents/presets")
    rows = []
    for item in listing:
        name = item["name"]
        if item.get("type") != "dir" or name.startswith("."):
            continue
        # ponytail: confettiCannon/Explosions/Falling/Parade are variants of confetti.
        if name.startswith("confetti") and name != "confetti":
            continue
        pkg = load_pkg(repo, f"presets/{name}/package.json")
        if not pkg or not pkg.get("name"):
            continue
        rows.append(
            make_row(
                parent,
                id=f"tsparticles-presets-{slug(name)}",
                name=f"tsParticles preset {name}",
                canonical=f"https://github.com/{repo}/tree/{ref}/presets/{name}",
                role="particles",
                source=f"presets/{name}",
                source_code=f"https://github.com/{repo}/tree/{ref}/presets/{name}",
                visual=(pkg or {}).get("description") or None,
                uses=["particles"],
                deps=deps_from_pkg(pkg) or None,
            )
        )
    return rows


def aframe_role(parent: dict) -> str:
    blob = " ".join([parent["id"], parent.get("name") or "", " ".join(parent.get("keywords") or [])]).lower()
    if any(tok in blob for tok in ("particle", "audio-visual")):
        return "particles"
    if any(tok in blob for tok in ("shader", "outline", "effects")):
        return "shader"
    if any(tok in blob for tok in ("gltf", "model", "splat", "forcegraph", "globe")):
        return "model-viewer"
    if any(tok in blob for tok in ("control", "teleport", "locomotion", "hands", "keyboard", "drag", "blink")):
        return "controls"
    if "environment" in blob:
        return "staging"
    return "aframe-component"


def index_aframe_singles(parents: dict[str, dict]) -> list[dict]:
    rows = []
    for parent in parents.values():
        cats = parent.get("categories") or []
        if "component-kit" not in cats or parent["id"] in EXPANDED_KITS:
            continue
        if "a-frame" not in cats and "aframe" not in (parent.get("frameworks") or []):
            continue
        role = aframe_role(parent)
        repo = repo_of(parent)
        readme = fetch_opt(raw_url(repo, "README.md")) if repo else None
        visual = first_prose(readme) if readme else None
        rows.append(
            make_row(
                parent,
                id=f"{parent['id']}-component",
                name=parent.get("name") or parent["id"],
                canonical=parent["canonicalUrl"],
                role=role,
                source="verified component-kit repo",
                categories=cats_for(role, parent=parent),
                preview=parent.get("previewUrl"),
                source_code=parent.get("sourceCodeUrl"),
                visual=visual,
                uses=[role],
                deps=["aframe"],
            )
        )
    return rows


def index_singles(parents: dict[str, dict]) -> list[dict]:
    rows = []
    for pid, role in EXTRA_SINGLES:
        parent = parents.get(pid)
        if not parent:
            _errors.append(f"missing single parent {pid}")
            continue
        repo = repo_of(parent)
        readme = fetch_opt(raw_url(repo, "README.md")) if repo else None
        pkg = load_pkg(repo) if repo else None
        visual = first_prose(readme) if readme else (pkg or {}).get("description")
        rows.append(
            make_row(
                parent,
                id=f"{pid}-component",
                name=parent.get("name") or pid,
                canonical=parent["canonicalUrl"],
                role=role,
                source="verified parent repo",
                categories=cats_for(role, parent=parent),
                preview=parent.get("previewUrl"),
                source_code=parent.get("sourceCodeUrl"),
                visual=visual,
                uses=[role],
                deps=deps_from_pkg(pkg) or None,
            )
        )
    return rows


def github_repo_readme(parent: dict) -> str | None:
    repo = repo_of(parent)
    if not repo:
        return None
    text = fetch_opt(raw_url(repo, "README.md"))
    return first_prose(text) if text else None


def enrich_existing(rows: list[dict], parents: dict[str, dict]) -> None:
    by_id = {row["id"]: row for row in rows}
    # model-viewer and camera-controls are already seeded; add fields only.
    model = by_id.get("model-viewer-element")
    model_parent = parents.get("model-viewer")
    if model and model_parent:
        pkg = None
        for path in ("packages/model-viewer/package.json", "package.json"):
            repo = repo_of(model_parent)
            if repo:
                pkg = load_pkg(repo, path)
            if pkg:
                break
        extra = {
            "previewUrl": model_parent.get("previewUrl") or "https://modelviewer.dev",
            "sourceCodeUrl": "https://github.com/google/model-viewer",
            "visualDescription": github_repo_readme(model_parent),
            "useCases": ["model-viewer", "ar"],
            "dependencies": deps_from_pkg(pkg) or ["@google/model-viewer"],
            "componentRole": "model-viewer",
        }
        for key, value in extra.items():
            if value and key not in model:
                model[key] = value
    cam = by_id.get("camera-controls-lib")
    cam_parent = parents.get("yomotsu-camera-controls")
    if cam and cam_parent:
        repo = repo_of(cam_parent)
        pkg = load_pkg(repo) if repo else None
        extra = {
            "previewUrl": cam_parent.get("previewUrl"),
            "sourceCodeUrl": cam_parent.get("sourceCodeUrl"),
            "visualDescription": github_repo_readme(cam_parent),
            "useCases": ["controls"],
            "dependencies": deps_from_pkg(pkg) or None,
            "componentRole": "controls",
        }
        for key, value in extra.items():
            if value and key not in cam:
                cam[key] = value


def ordered_row(row: dict) -> dict:
    return {key: row[key] for key in ROW_KEYS if key in row and row[key] not in (None, "", [])}


def _self_check() -> None:
    sample = """---
title: Environment
sourcecode: src/core/Environment.tsx
---

<Badge href="https://drei.pmnd.rs/?path=/story/staging-environment--environment-story"></Badge>

Sets up a global cubemap, which affects the default scene.

```jsx
<Environment background={false} files={['px.png']} />
```
"""
    assert first_prose(sample).startswith("Sets up a global cubemap")
    assert props_from(sample) == "props: background, files"
    assert frontmatter(sample)["sourcecode"] == "src/core/Environment.tsx"
    assert storybook_href(sample).startswith("https://drei.pmnd.rs/")
    assert slug("Contact Shadows") == "contact-shadows"
    assert js_comment("/**\n * A bloom effect.\n * @param {number} n\n */") == "A bloom effect."
    assert humanize("gltf-loader") == "GLTF Loader"


def main() -> None:
    _self_check()
    parents = {}
    for line in VERIFIED.read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("verificationStatus") == "verified" and not row.get("studyOnly"):
            if row.get("license") and row["license"] not in {"unknown", "mixed"} and row.get("licenseEvidenceUrl"):
                parents[row["id"]] = row
    existing = [json.loads(line) for line in COMPONENTS.read_text().splitlines() if line.strip()]
    original = json.loads(json.dumps(existing))
    generated: list[dict] = []
    jobs = [
        ("drei", index_drei),
        ("pmndrs-react-postprocessing", index_rpp),
        ("postprocessing", index_postprocessing),
        ("lamina", index_lamina),
        ("three-stdlib", index_stdlib),
        ("c-frame-aframe-extras", index_aframe_extras),
        ("supermedium-superframe", index_superframe),
        ("14islands-r3f-scroll-rig", index_scroll_rig),
        ("lenis", index_lenis),
        ("theatre-js-theatre", index_theatre),
        ("meshline", index_meshline),
        ("pmndrs-react-three-rapier", index_rapier),
        ("three-quarks", index_quarks),
        ("creativelifeform-three-nebula", index_nebula),
        ("wonderland-components", index_wonderland),
        ("tsparticles-presets", index_presets),
    ]
    for pid, fn in jobs:
        parent = parents.get(pid)
        if not parent:
            raise SystemExit(f"verified parent missing: {pid}")
        batch = fn(parent)
        print(f"{pid}\t{len(batch)}", flush=True)
        generated.extend(batch)
    generated.extend(index_aframe_singles(parents))
    generated.extend(index_singles(parents))
    if parents.get("pmndrs-uikit"):
        generated.extend(index_pkg_pair(parents["pmndrs-uikit"], "pmndrs/uikit", ("uikit", "react"), "3d-ui", "pmndrs-uikit"))
    if parents.get("pmndrs-xr"):
        generated.extend(index_pkg_pair(parents["pmndrs-xr"], "pmndrs/xr", ("xr", "react"), "webxr", "pmndrs-xr"))

    by_new = {}
    dupes = []
    for row in generated:
        if row["id"] in by_new:
            dupes.append(row["id"])
            continue
        by_new[row["id"]] = row
    if dupes:
        raise SystemExit(f"duplicate generated ids: {sorted(set(dupes))[:10]}")

    existing_ids = {row["id"] for row in existing}
    added = []
    enriched = 0
    for row in existing:
        fresh = by_new.get(row["id"])
        if not fresh:
            continue
        before = json.dumps(row, sort_keys=True)
        for key in EXTRA_KEYS:
            value = fresh.get(key)
            if value in (None, "", []):
                continue
            row[key] = value
        if json.dumps(row, sort_keys=True) != before:
            enriched += 1
    for rid, row in by_new.items():
        if rid not in existing_ids:
            added.append(row)
    added.sort(key=lambda item: (item["parentSourceId"], item["id"]))
    enrich_existing(existing, parents)

    # Base fields of rows already on disk stay. Derived extras may refresh.
    protected = set(ROW_KEYS) - set(EXTRA_KEYS)
    for old, new in zip(original, existing):
        for key in protected:
            if old.get(key) != new.get(key):
                raise SystemExit(f"existing field changed: {old['id']} {key}")

    final = [ordered_row(row) for row in existing + added]
    seen = set()
    for row in final:
        if row["id"] in seen:
            raise SystemExit(f"duplicate id {row['id']}")
        seen.add(row["id"])
        parent = parents.get(row["parentSourceId"])
        if row["id"] == "camera-controls-lib":
            parent = parents.get("yomotsu-camera-controls")
        if not parent:
            raise SystemExit(f"no verified parent for {row['id']} ({row['parentSourceId']})")
        if row["license"] != parent["license"] or row["licenseEvidenceUrl"] != parent["licenseEvidenceUrl"]:
            if row["id"] != "camera-controls-lib":
                raise SystemExit(f"license drift {row['id']}")
        for key in ("schemaVersion", "id", "parentSourceId", "name", "canonicalUrl", "categories", "frameworks", "license", "licenseEvidenceUrl", "freeOrPaid", "installMethod", "keywords", "checkedAt", "verificationStatus", "notes"):
            if key not in row:
                raise SystemExit(f"missing {key} on {row['id']}")
        if row["verificationStatus"] != "pending":
            raise SystemExit(f"status {row['id']}")

    if len([r for r in final if r["parentSourceId"] == "drei" or r["id"].startswith("drei-")]) < 50:
        raise SystemExit("drei catalog too small")

    text = "\n".join(json.dumps(row, ensure_ascii=True) for row in final) + "\n"
    COMPONENTS.write_text(text)
    print(f"TOTAL {len(final)} added {len(added)} enriched {enriched} errors {len(_errors)}")
    if _errors:
        print("ERRORS")
        for err in _errors[:40]:
            print(err)


if __name__ == "__main__":
    main()

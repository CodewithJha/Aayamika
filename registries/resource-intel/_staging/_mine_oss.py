#!/usr/bin/env python3
"""Mine reusable OSS immersive/creative-coding sources. License status comes only from fetched evidence."""

import base64
import json
import math
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

UA = "AayamikaResearch/1.0"
CHECKED = "2026-12-15"
_STAGING = Path(__file__).resolve().parent
OUT = _STAGING / "oss-immersive-reusable.jsonl"
CACHE = "/tmp/aayamika-research-oss-cache.json"

PERMISSIVE = {
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "BSD-3-Clause-Clear",
    "BSD-1-Clause", "ISC", "0BSD", "Unlicense", "Zlib", "zlib-acknowledgement",
    "CC0-1.0", "MIT-0", "BSL-1.0", "NCSA", "PostgreSQL", "BlueOak-1.0.0",
    "WTFPL", "Artistic-2.0", "AFL-3.0", "MS-PL", "CC-BY-4.0",
}
WEAK_COPYLEFT = {
    "LGPL-2.1", "LGPL-2.1-only", "LGPL-2.1-or-later",
    "LGPL-3.0", "LGPL-3.0-only", "LGPL-3.0-or-later",
    "MPL-2.0", "EPL-2.0", "EUPL-1.2",
}
SHARE_ALIKE = {
    "CC-BY-SA-4.0",
}
COPYLEFT = {
    "GPL-2.0", "GPL-2.0-only", "GPL-2.0-or-later",
    "GPL-3.0", "GPL-3.0-only", "GPL-3.0-or-later",
    "AGPL-3.0", "AGPL-3.0-only", "AGPL-3.0-or-later",
}
_REUSABLE = frozenset({"permissive", "copyleft", "weak-copyleft", "share-alike"})
PKG_ALIASES = {
    "MIT": "MIT",
    "Apache-2.0": "Apache-2.0",
    "Apache 2.0": "Apache-2.0",
    "Apache-2": "Apache-2.0",
    "BSD-3-Clause": "BSD-3-Clause",
    "BSD-2-Clause": "BSD-2-Clause",
    "ISC": "ISC",
    "0BSD": "0BSD",
    "Unlicense": "Unlicense",
    "UNLICENSE": "Unlicense",
    "CC0-1.0": "CC0-1.0",
    "MPL-2.0": "MPL-2.0",
    "LGPL-2.1": "LGPL-2.1",
    "LGPL-2.1-only": "LGPL-2.1-only",
    "LGPL-3.0": "LGPL-3.0",
    "LGPL-3.0-only": "LGPL-3.0-only",
    "GPL-3.0": "GPL-3.0",
    "GPL-3.0-only": "GPL-3.0-only",
    "AGPL-3.0": "AGPL-3.0",
    "AGPL-3.0-only": "AGPL-3.0-only",
    "BSD-3-Clause-Clear": "BSD-3-Clause-Clear",
    "BlueOak-1.0.0": "BlueOak-1.0.0",
    "CC-BY-4.0": "CC-BY-4.0",
    "CC-BY-SA-4.0": "CC-BY-SA-4.0",
    "BSL-1.0": "BSL-1.0",
    "Zlib": "Zlib",
    "WTFPL": "WTFPL",
}

EXCLUDE_TOPICS = {
    "agent-skills", "claude", "claude-code", "llm", "chatgpt", "prompt-library",
    "prompt-engineering", "mcp-server", "cursor-rules", "nft", "solidity",
}
EXCLUDE_TEXT = re.compile(
    r"\b(claude|chatgpt|cursor rules?|agent skills?|prompt library|mcp server|"
    r"solidity|nft|blockchain|crypto token|malware|ransomware|leetcode)\b",
    re.I,
)
REL = re.compile(
    r"webgl|webgpu|three\.?js|react-three|\br3f\b|creative[\s-]?cod|shader|\bglsl\b|"
    r"p5\.?js|a-?frame|babylon|immersive|storytell|scrolly|configurat|"
    r"\bregl\b|hydra|pixi\.?js|playcanvas|webxr|webvr|model-viewer|"
    r"generative[\s-]?art|particle|canvas-sketch|pts\.js|postprocess|"
    r"\bgltf\b|fragment shader|vertex shader|\bsdf\b|mesh-bvh|pathtracer|"
    r"scrollama|\blenis\b|locomotive-scroll|\bbarba\b|"
    r"cesium|deck\.gl|luma\.gl|maplibre|marzipano|pannellum|photo-sphere|"
    r"openframeworks|ml5|raymarch|tweakpane|theatre\.js|"
    r"product (viewer|showcase|customizer)|showcase|webgl2|physically based|"
    r"\borbit\b|configurator|customizer|scrollytelling",
    re.I,
)
TOPIC_OK = {
    "creative-coding", "webgl", "webgl-experiment", "webgl2", "threejs", "three-js",
    "three", "react-three-fiber", "aframe", "a-frame", "babylonjs", "p5js", "p5",
    "webxr", "webvr", "webgpu", "glsl", "shaders", "shader", "generative-art",
    "scrollytelling", "immersive-storytelling", "product-configurator",
    "aframe-component", "regl", "hydra", "raymarching", "postprocessing",
    "model-viewer", "gltf", "particles", "storytelling", "pbr",
}
LANG_OK = {"JavaScript", "TypeScript", "HTML", "GLSL", "Vue", "CSS", "ShaderLab"}
TUTORIAL = re.compile(r"\b(tutorial|cheatsheet|cheat-sheet|bootcamp|homework|workshop solutions|course)\b", re.I)
DEMOISH = re.compile(r"\b(playground|demo|experiment|example|sketch)\b", re.I)
AWESOME_OK = re.compile(
    r"awesome.*(creative|webgl|three|aframe|babylon|p5|shader|webgpu|glsl|webxr|generative|regl|hydra)",
    re.I,
)

# (query, niche)
QUERIES = [
    ("topic:creative-coding language:JavaScript stars:>25", False),
    ("topic:creative-coding language:TypeScript stars:>12", False),
    ("topic:webgl language:JavaScript stars:>60", False),
    ("topic:webgl language:TypeScript stars:>30", False),
    ("topic:webgl-experiment", True),
    ("topic:threejs stars:>20", False),
    ("topic:three-js stars:>15", False),
    ("topic:react-three-fiber stars:>8", False),
    ("topic:aframe stars:>8", True),
    ("topic:a-frame stars:>6", True),
    ("topic:babylonjs stars:>12", False),
    ("topic:p5js stars:>12", False),
    ("topic:product-configurator", True),
    ("topic:webxr stars:>8", False),
    ("topic:webgpu language:JavaScript stars:>12", False),
    ("topic:webgpu language:TypeScript stars:>8", False),
    ("topic:glsl language:JavaScript stars:>15", False),
    ("topic:generative-art language:JavaScript stars:>25", False),
    ("topic:scrollytelling", True),
    ("topic:immersive-storytelling", True),
    ("topic:aframe-component stars:>2", True),
    ("canvas-sketch in:name,description stars:>5", True),
    ("hydra-synth OR ojack hydra in:name,description stars:>3", True),
    ("regl in:name,description stars:>12 language:JavaScript", True),
    ("awesome-creative-coding in:name", True),
    ("awesome-webgl in:name stars:>5", True),
    ("awesome-threejs OR awesome-three.js in:name stars:>10", True),
    ("product configurator three in:name,description stars:>2", True),
    ("org:pmndrs stars:>20", False),
    ("org:aframevr stars:>4", True),
    ("org:BabylonJS stars:>15", False),
    ("org:pixijs stars:>25", False),
    ("org:visgl stars:>25", False),
    ("org:processing stars:>15", False),
    ("org:playcanvas stars:>10", False),
    ("org:KhronosGroup glTF stars:>20", False),
    ("org:stackgl stars:>10", False),
    ("org:theatre-js", True),
    ("org:Hubs-Foundation", True),
    ("org:MozillaReality stars:>15", True),
    ("org:supermedium stars:>8", True),
    ("org:c-frame stars:>3", True),
    ("org:immersive-web stars:>8", True),
    ("user:dmnsgn stars:>20", False),
    ("user:mattdesl stars:>30", False),
    ("user:gkjohnson stars:>12", True),
    ("user:donmccurdy stars:>12", True),
    ("user:mrdoob stars:>60", False),
    ("topic:codesandbox stars:>5", True),
    ("model-viewer in:name stars:>20", False),
    ("lenis OR scrollama OR locomotive-scroll in:name stars:>20", False),
    ("org:darkroomengineering stars:>15", False),
    ("org:CesiumGS cesium stars:>40", False),
    ("org:maplibre maplibre-gl-js stars:>10", False),
    ("pts.js OR ptsjs in:name stars:>10", True),
    ("org:ml5js stars:>10", True),
    ("org:hydra-synth", True),
    ("org:regl-project stars:>5", True),
    ("topic:storytelling language:JavaScript stars:>20", True),
    ("starter three.js OR template three.js in:name,description stars:>8", True),
]

CORE_SEEDS = [
    "mrdoob/three.js", "pmndrs/react-three-fiber", "pmndrs/drei", "pmndrs/postprocessing",
    "pmndrs/react-postprocessing", "pmndrs/leva", "pmndrs/gltfjsx", "pmndrs/react-three-rapier",
    "pmndrs/react-xr", "pmndrs/xr", "pmndrs/uikit", "pmndrs/react-three-a11y",
    "pmndrs/detect-gpu", "pmndrs/maath", "pmndrs/lamina", "pmndrs/meshline",
    "pmndrs/react-three-offscreen", "pmndrs/csg", "pmndrs/ecctrl", "pmndrs/three-stdlib",
    "google/model-viewer", "google/marzipano", "aframevr/aframe", "aframevr/aframe-inspector",
    "networked-aframe/networked-aframe", "Hubs-Foundation/hubs", "mozilla/hubs",
    "MozillaReality/hubs", "BabylonJS/Babylon.js", "processing/p5.js",
    "processing/p5.js-web-editor", "pixijs/pixijs", "playcanvas/engine",
    "mattdesl/canvas-sketch", "mattdesl/canvas-sketch-util", "regl-project/regl",
    "ojack/hydra", "hydra-synth/hydra-synth", "williamngan/pts", "cocopon/tweakpane",
    "theatre-js/theatre", "darkroomengineering/lenis", "studio-freight/lenis",
    "barbajs/barba", "swup/swup", "russellgoldenberg/scrollama", "yomotsu/camera-controls",
    "protectwise/troika", "gkjohnson/three-mesh-bvh", "gkjohnson/three-gpu-pathtracer",
    "gkjohnson/three-bvh-csg", "donmccurdy/glTF-Transform", "donmccurdy/three-pathfinding",
    "vanruesc/postprocessing", "0beqz/realism-effects", "N8python/n8ao",
    "14islands/r3f-scroll-rig", "CesiumGS/cesium", "visgl/deck.gl", "visgl/luma.gl",
    "visgl/loaders.gl", "maplibre/maplibre-gl-js", "KhronosGroup/glTF-Sample-Assets",
    "KhronosGroup/glTF-Sample-Models", "supermedium/aframe-environment-component",
    "c-frame/aframe-extras", "donmccurdy/aframe-extras", "paperjs/paper.js",
    "ml5js/ml5-library", "greggman/twgl.js", "stackgl/glslify",
    "felixmariotto/three-mesh-ui", "utsuboco/r3f-perf", "mpetroff/pannellum",
    "photo-sphere-viewer/photo-sphere-viewer", "terkelg/awesome-creative-coding",
    "sjfricke/awesome-webgl", "locomotivemtl/locomotive-scroll", "darkroomengineering/hamo",
    "greensock/GSAP", "Greensock/GSAP", "wmurphyrd/aframe-super-hands-component",
    "c-frame/aframe-physics-system", "google/draco", "zeux/meshoptimizer",
    "patriciogonzalezvivo/thebookofshaders", "openframeworks/openFrameworks",
    "processing/processing", "pmndrs/react-three-next", "immersive-web/webxr-polyfill",
    "pmndrs/react-three-editor", "lo-th/uil", "pmndrs/timeline",
]


def token():
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


TOKEN = token()


def gh(url, timeout=40):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            headers = dict(r.headers)
            return r.status, json.loads(body.decode("utf-8")), headers
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace") if e.fp else ""
        headers = dict(e.headers) if e.headers else {}
        try:
            data = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            data = {"message": raw[:200]}
        return e.code, data, headers


def wait_search(headers):
    rem = headers.get("X-RateLimit-Remaining")
    reset = headers.get("X-RateLimit-Reset")
    if rem is not None and int(rem) <= 1 and reset:
        delay = max(0, int(reset) - time.time()) + 1.5
        print(f"search rate-limit sleep {delay:.0f}s", flush=True)
        time.sleep(min(delay, 75))
    else:
        time.sleep(2.1)


def search(query, page=1):
    q = query + " is:public"
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({
        "q": q, "sort": "stars", "order": "desc", "per_page": 50, "page": page,
    })
    for attempt in range(4):
        status, data, headers = gh(url)
        if status == 200:
            wait_search(headers)
            return data
        if status in (403, 429, 502, 503):
            reset = headers.get("X-RateLimit-Reset") or headers.get("Retry-After")
            delay = 10
            if reset and str(reset).isdigit() and int(reset) > 1_000_000_000:
                delay = max(2, int(reset) - time.time() + 1)
            elif reset and str(reset).isdigit():
                delay = int(reset) + 1
            print(f"search {status} retry {attempt} sleep {delay:.0f}", flush=True)
            time.sleep(min(delay, 75))
            continue
        print(f"search fail {status} {query[:80]} {data.get('message', '')[:120]}", flush=True)
        time.sleep(2)
        return {"items": [], "total_count": 0}
    return {"items": [], "total_count": 0}


def blob(text):
    return " ".join((text or "").split())


def relevant(item):
    topics = [t.lower() for t in (item.get("topics") or [])]
    name = item.get("name") or ""
    desc = item.get("description") or ""
    text = f"{name} {desc} {' '.join(topics)}"
    if item.get("fork"):
        return False
    if EXCLUDE_TOPICS.intersection(topics) or EXCLUDE_TEXT.search(text):
        return False
    if re.search(r"\b(mirror of|unofficial mirror)\b", desc, re.I):
        return False
    awesome = bool(AWESOME_OK.search(name))
    topic_hit = bool(TOPIC_OK.intersection(topics))
    rel_hit = bool(REL.search(text)) or awesome
    if not (topic_hit or rel_hit):
        return False
    lang = item.get("language")
    if lang and lang not in LANG_OK and not awesome:
        full = (item.get("full_name") or "").lower()
        if lang in ("Java", "C++") and any(s in full for s in ("processing/processing", "openframeworks/openframeworks")):
            pass
        elif lang == "C" and "meshoptimizer" in full:
            pass
        elif lang == "C++" and any(s in full for s in ("draco", "openframeworks")):
            pass
        else:
            return False
    if "codesandbox" in topics and not (rel_hit or TOPIC_OK.intersection(topics - {"codesandbox"})):
        return False
    return True


def normalize_item(item, query=None, seed=False):
    full = item["full_name"]
    return {
        "full_name": full,
        "name": item.get("name") or full.split("/")[-1],
        "html_url": item.get("html_url") or f"https://github.com/{full}",
        "description": item.get("description"),
        "stars": int(item.get("stargazers_count") or 0),
        "topics": item.get("topics") or [],
        "language": item.get("language"),
        "homepage": item.get("homepage") or "",
        "archived": bool(item.get("archived")),
        "fork": bool(item.get("fork")),
        "default_branch": item.get("default_branch") or "HEAD",
        "size": item.get("size") or 0,
        "queries": [query] if query else [],
        "seed": seed,
    }


def merge(into, item):
    key = item["full_name"].lower()
    if key in into:
        prev = into[key]
        for q in item["queries"]:
            if q and q not in prev["queries"]:
                prev["queries"].append(q)
        prev["seed"] = prev["seed"] or item["seed"]
        if item["stars"] > prev["stars"]:
            item["queries"] = prev["queries"]
            item["seed"] = prev["seed"]
            into[key] = item
        return
    into[key] = item


def fetch_repo(full):
    status, data, _ = gh(f"https://api.github.com/repos/{full}")
    if status != 200 or "full_name" not in data:
        return None
    return normalize_item(data, seed=True)


def decode_content(data):
    content = data.get("content")
    if not content or data.get("encoding") != "base64":
        return ""
    try:
        return base64.b64decode(content).decode("utf-8", "replace")
    except Exception:
        return ""


def spdx_class(spdx):
    if not spdx or spdx in ("NOASSERTION", "NONE"):
        return "unknown"
    if re.search(r"(^|-)NC(-|$)", spdx) or re.search(r"(^|-)ND(-|$)", spdx):
        return "nonfree"
    if spdx in ("SSPL-1.0", "BUSL-1.1", "Elastic-2.0"):
        return "nonfree"
    if spdx in PERMISSIVE:
        return "permissive"
    if spdx in WEAK_COPYLEFT:
        return "weak-copyleft"
    if spdx in SHARE_ALIKE:
        return "share-alike"
    if spdx in COPYLEFT:
        return "copyleft"
    return "unknown"


def classify_expr(raw):
    if not raw:
        return "unknown", None
    text = raw.strip()
    if text.upper() in ("UNLICENSED", "NONE", "NOASSERTION"):
        return "unknown", text
    aliased = PKG_ALIASES.get(text)
    if aliased:
        return spdx_class(aliased), aliased
    inner = text[1:-1].strip() if text.startswith("(") and text.endswith(")") else text
    parts = [p.strip() for p in re.split(r"\s+(?:OR|AND)\s+", inner) if p.strip() and p.strip() not in ("OR", "AND")]
    if len(parts) > 1:
        classes = []
        norms = []
        for p in parts:
            n = PKG_ALIASES.get(p, p)
            classes.append(spdx_class(n))
            norms.append(n)
        if "nonfree" in classes or "unknown" in classes:
            return ("nonfree" if "nonfree" in classes else "unknown"), text
        for kind in ("copyleft", "weak-copyleft", "share-alike"):
            if kind in classes:
                return kind, text
        return "permissive", text
    return spdx_class(text), text if spdx_class(text) != "unknown" else None


def fetch_license(full):
    status, data, headers = gh(f"https://api.github.com/repos/{full}/license")
    if status in (403, 429):
        time.sleep(8)
        status, data, headers = gh(f"https://api.github.com/repos/{full}/license")
    result = {"status": status, "via": None, "spdx": None, "klass": "unknown", "quote": "", "evidence": None, "path": None}
    if status == 200 and isinstance(data, dict) and data.get("path"):
        spdx = ((data.get("license") or {}).get("spdx_id"))
        text = decode_content(data)
        quote = blob(text)[:180]
        klass, norm = classify_expr(spdx)
        result.update({
            "via": "license-api",
            "spdx": norm if klass in _REUSABLE else spdx,
            "klass": klass,
            "quote": quote,
            "evidence": data.get("download_url") or data.get("html_url"),
            "html": data.get("html_url"),
            "path": data.get("path"),
            "declared_spdx": spdx,
        })
        return result
    # package.json fallback
    status2, data2, _ = gh(f"https://api.github.com/repos/{full}/contents/package.json")
    result["pkg_status"] = status2
    if status2 == 200 and isinstance(data2, dict):
        raw = decode_content(data2)
        try:
            pkg = json.loads(raw)
        except json.JSONDecodeError:
            pkg = {}
        lic = pkg.get("license")
        if isinstance(lic, dict):
            lic = lic.get("type")
        if isinstance(lic, list):
            result.update({"via": "package.json", "spdx": None, "klass": "unknown", "quote": blob(raw)[:120], "evidence": data2.get("html_url")})
            return result
        if isinstance(lic, str):
            klass, norm = classify_expr(lic.strip())
            result.update({
                "via": "package.json",
                "spdx": norm if norm else lic.strip(),
                "klass": klass,
                "quote": f"package.json license field: {lic.strip()}",
                "evidence": data2.get("download_url") or data2.get("html_url"),
                "html": data2.get("html_url"),
                "path": "package.json",
                "pkg_name": pkg.get("name"),
                "pkg_private": bool(pkg.get("private")),
            })
            return result
    result["via"] = "missing"
    return result


def fetch_pkg(full):
    status, data, _ = gh(f"https://api.github.com/repos/{full}/contents/package.json")
    if status != 200 or not isinstance(data, dict):
        return None
    raw = decode_content(data)
    try:
        pkg = json.loads(raw)
    except json.JSONDecodeError:
        return {"invalid": True}
    lic = pkg.get("license")
    if isinstance(lic, dict):
        lic = lic.get("type")
    return {
        "name": pkg.get("name"),
        "private": bool(pkg.get("private")),
        "license": lic if isinstance(lic, str) else None,
    }


def score_of(item):
    text = f"{item['name']} {item.get('description') or ''} {' '.join(item['topics'])}"
    s = math.log10(item["stars"] + 1) * 100
    if item["seed"]:
        s += 400
    if re.search(r"configurat|customizer", text, re.I):
        s += 70
    if re.search(r"storytell|scrolly|scrollama", text, re.I):
        s += 50
    if re.search(r"webxr|a-?frame|hubs", text, re.I):
        s += 30
    if "creative-coding" in [t.lower() for t in item["topics"]]:
        s += 25
    if item["archived"]:
        s -= 35
    if TUTORIAL.search(text):
        s -= 60
    return s


def categories_for(item):
    topics = {t.lower() for t in item["topics"]}
    text = f"{item['name']} {item.get('description') or ''} {' '.join(topics)}"
    cats = []

    def add(c, ok):
        if ok and c not in cats:
            cats.append(c)

    add("product-configurator", bool(re.search(r"configurat|customizer", text, re.I)) or "product-configurator" in topics)
    add("immersive-storytelling", bool(re.search(r"storytell|scrolly|scrollama|documentary", text, re.I)) or "scrollytelling" in topics or "immersive-storytelling" in topics)
    add("product-showcase", bool(re.search(r"showcase|model-viewer|product viewer", text, re.I)) or "model-viewer" in topics)
    add("webxr", bool(topics & {"webxr", "webvr", "aframe", "a-frame", "aframe-component"}) or bool(re.search(r"webxr|a-?frame|\bhubs\b", text, re.I)))
    add("creative-coding", bool(re.search(r"creative|generative|shader|glsl|p5|particle|hydra|regl|canvas-sketch|sketch", text, re.I)) or bool(topics & {"creative-coding", "generative-art", "glsl", "shaders", "p5js", "webgl-experiment"}))
    add("catalog", bool(AWESOME_OK.search(item["name"])))
    add("webgl-engine", bool(re.search(r"\b(engine|renderer)\b", text, re.I) and re.search(r"webgl|three|babylon|playcanvas|pixi|cesium", text, re.I)))
    if not cats:
        if topics & {"webgl", "threejs", "three-js", "babylonjs", "webgpu"}:
            cats.append("creative-coding")
        else:
            cats.append("immersive-web")
    return cats


def frameworks_for(item):
    topics = {t.lower() for t in item["topics"]}
    text = f"{item['name']} {item.get('description') or ''} {' '.join(topics)}".lower()
    out = []

    def add(name, ok):
        if ok and name not in out:
            out.append(name)

    add("three", "three" in text or bool(topics & {"threejs", "three-js", "three", "react-three-fiber"}))
    add("react", "react" in text or "react-three-fiber" in topics)
    add("aframe", bool(re.search(r"a-?frame", text)) or bool(topics & {"aframe", "a-frame"}))
    add("babylon", "babylon" in text or "babylonjs" in topics)
    add("p5", bool(re.search(r"p5\.?js|\bp5\b", text)) or bool(topics & {"p5js", "p5"}))
    add("pixi", "pixi" in text)
    add("playcanvas", "playcanvas" in text)
    add("regl", bool(re.search(r"\bregl\b", text)))
    add("hydra", "hydra" in text)
    add("webgpu", "webgpu" in text or "webgpu" in topics)
    add("webgl", "webgl" in text or "webgl" in topics or "webgl-experiment" in topics)
    add("webxr", "webxr" in text or "webvr" in text or bool(topics & {"webxr", "webvr"}))
    add("vue", bool(re.search(r"\bvue\b", text)))
    add("svelte", "svelte" in text)
    add("cesium", "cesium" in text)
    add("deck.gl", "deck.gl" in text or "luma.gl" in text)
    if not out and item.get("language"):
        out.append(item["language"].lower())
    return out[:8]


def make_id(full, used):
    base = re.sub(r"[^a-z0-9]+", "-", full.lower().replace(".", "-")).strip("-")[:72]
    i = base
    n = 2
    while i in used:
        i = f"{base}-{n}"
        n += 1
    used.add(i)
    return i


def build_record(item, lic, pkg, used):
    text = f"{item['name']} {item.get('description') or ''}"
    demoish = bool(DEMOISH.search(text))
    has_pkg = bool(pkg and pkg.get("name") and not pkg.get("private") and not pkg.get("invalid"))
    if demoish and not has_pkg and item["stars"] < 80 and not item["seed"]:
        return None
    if re.search(r"\bregl\b", text, re.I) and demoish and not has_pkg and "regl-project/regl" not in item["full_name"].lower():
        return None
    klass = lic.get("klass")
    spdx = lic.get("spdx")
    verified = klass in _REUSABLE and bool(lic.get("evidence")) and bool(lic.get("quote") or lic.get("declared_spdx"))
    if pkg and pkg.get("license") and lic.get("via") == "license-api" and klass in _REUSABLE:
        pkg_klass, pkg_norm = classify_expr(pkg["license"])
        if pkg_klass in _REUSABLE and pkg_norm and spdx and pkg_norm != spdx and pkg["license"] not in (spdx, lic.get("declared_spdx")):
            # disagreement: do not call it verified
            if pkg_klass != klass:
                verified = False
                klass = "unknown"
    status = "verified" if verified else "pending"
    license_id = spdx if verified else None
    if not verified and lic.get("declared_spdx") in ("NOASSERTION", "NONE"):
        license_id = None
    desc = blob(item.get("description") or "")[:280]
    bits = []
    if desc:
        bits.append(desc)
    bits.append(f"{item['stars']} GitHub stars on {CHECKED}.")
    if item["archived"]:
        bits.append("Repository archived at check time.")
    if klass in ("copyleft", "weak-copyleft", "share-alike") and verified:
        bits.append(f"{license_id} is copyleft/share-alike; integration must keep that license's obligations.")
    if klass == "weak-copyleft" and license_id and license_id.startswith("LGPL"):
        bits.append("LGPL: library use has its own notice and relink obligations.")
    if lic.get("via") == "package.json" and verified:
        bits.append("No LICENSE file from the GitHub license API; SPDX taken from the fetched package.json license field.")
    if not verified:
        if lic.get("status") == 404 and lic.get("pkg_status") == 404:
            bits.append("GitHub license API and package.json both returned 404.")
        elif lic.get("declared_spdx"):
            bits.append(f"Fetched license evidence did not yield a reusable OSI SPDX ({lic.get('declared_spdx')}).")
        elif lic.get("via") == "package.json" and lic.get("spdx"):
            bits.append(f"package.json license field {lic.get('spdx')!r} was not an accepted reusable SPDX.")
        else:
            bits.append("License evidence was not established.")
    if TUTORIAL.search(text):
        bits.append("Described as tutorial or course material.")
    homepage = item.get("homepage") or ""
    if homepage and not homepage.startswith("http"):
        homepage = ""
    if homepage.rstrip("/") == item["html_url"].rstrip("/"):
        homepage = ""
    install = "copy-source"
    if AWESOME_OK.search(item["name"]):
        install = "link"
    elif re.search(r"sample-assets|sample-models|asset library", text, re.I):
        install = "download-asset"
    elif has_pkg:
        install = "package"
    queries = []
    for q in item["queries"][:3]:
        if not q:
            continue
        queries.append("https://github.com/search?q=" + urllib.parse.quote(q + " is:public") + "&type=repositories")
    if not queries:
        queries.append(item["html_url"])
    evidence = []
    if lic.get("evidence"):
        claim = f"Fetched {CHECKED} via GitHub {lic.get('via')}."
        if lic.get("declared_spdx"):
            claim += f" SPDX {lic.get('declared_spdx')}."
        if lic.get("quote"):
            claim += f" Text: {lic['quote'][:160]}"
        evidence.append({"claim": claim, "url": lic.get("html") or lic.get("evidence")})
    else:
        evidence.append({
            "claim": f"License lookup on {CHECKED} did not return a reusable license file (HTTP {lic.get('status')}).",
            "url": f"https://api.github.com/repos/{item['full_name']}/license",
        })
    keywords = []
    for t in item["topics"]:
        if t.lower() in TOPIC_OK or REL.search(t):
            if t.lower() not in keywords:
                keywords.append(t.lower())
        if len(keywords) >= 10:
            break
    return {
        "schemaVersion": 1,
        "id": make_id(item["full_name"], used),
        "verificationStatus": status,
        "studyOnly": False,
        "name": item["name"],
        "canonicalUrl": item["html_url"],
        "categories": categories_for(item),
        "discoveryUrls": queries,
        "previewUrl": homepage or None,
        "sourceCodeUrl": item["html_url"],
        "frameworks": frameworks_for(item),
        "license": license_id,
        "licenseEvidenceUrl": lic.get("evidence") if verified else None,
        "freeOrPaid": "free" if verified else "unknown",
        "installMethod": install,
        "keywords": keywords,
        "checkedAt": CHECKED,
        "notes": " ".join(bits)[:700],
        "evidence": evidence,
        "_klass": klass if verified else "pending",
        "_score": score_of(item),
        "_owner": item["full_name"].split("/")[0].lower(),
        "_stars": item["stars"],
        "_seed": item["seed"],
    }


def select(records):
    verified = [r for r in records if r and r["verificationStatus"] == "verified"]
    pending = [r for r in records if r and r["verificationStatus"] == "pending"]
    permissive = sorted([r for r in verified if r["_klass"] == "permissive"], key=lambda r: (-r["_score"], -r["_stars"]))
    copyleft = sorted(
        [r for r in verified if r["_klass"] in ("copyleft", "weak-copyleft", "share-alike")],
        key=lambda r: (-r["_score"], -r["_stars"]),
    )
    picked = []
    counts = defaultdict(int)

    def take(pool, limit):
        for rec in pool:
            if len(picked) >= limit:
                return
            cap = 18 if rec["_owner"] in ("pmndrs", "mrdoob", "dmnsgn") else 8
            if counts[rec["_owner"]] >= cap and not rec["_seed"]:
                continue
            if any(p["canonicalUrl"].lower() == rec["canonicalUrl"].lower() for p in picked):
                continue
            picked.append(rec)
            counts[rec["_owner"]] += 1

    # seeds that verified, then fill
    take([r for r in permissive if r["_seed"]], 150)
    take([r for r in permissive if not r["_seed"]], 150)
    if len(picked) < 150:
        take(copyleft, 150)
    pending_sorted = sorted(pending, key=lambda r: (-r["_score"], -r["_stars"]))
    pending_pick = []
    pcounts = defaultdict(int)
    for rec in pending_sorted:
        if len(pending_pick) >= 25:
            break
        if rec["_stars"] < 40 and not rec["_seed"]:
            continue
        if pcounts[rec["_owner"]] >= 3:
            continue
        pending_pick.append(rec)
        pcounts[rec["_owner"]] += 1
    return picked, pending_pick, len(permissive), len(copyleft), len(pending)


def strip_private(rec):
    return {k: v for k, v in rec.items() if not k.startswith("_")}


def openprocessing_record(used):
    url = "https://openprocessing.org/"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.read(300_000).decode("utf-8", "replace")
            final = r.geturl()
            status = r.status
    except Exception as e:
        print("openprocessing fetch failed", type(e).__name__, flush=True)
        return None
    title = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
    if m:
        title = blob(re.sub("<[^>]+>", " ", m.group(1)))[:140]
    if status != 200 or not title or "openprocessing" not in (title + final).lower():
        print("openprocessing unexpected", status, title[:80], flush=True)
        return None
    # look for a license statement; do not invent one
    lic_m = re.search(r".{0,80}(creative commons|mit license|all rights reserved|cc-by).{0,80}", raw, re.I)
    quote = blob(lic_m.group(0))[:160] if lic_m else ""
    return {
        "schemaVersion": 1,
        "id": make_id("openprocessing-org", used),
        "verificationStatus": "pending",
        "studyOnly": False,
        "name": "OpenProcessing",
        "canonicalUrl": final,
        "categories": ["creative-coding"],
        "discoveryUrls": [url],
        "previewUrl": final,
        "sourceCodeUrl": None,
        "frameworks": ["p5"],
        "license": None,
        "licenseEvidenceUrl": None,
        "freeOrPaid": "unknown",
        "installMethod": "link",
        "keywords": ["p5", "creative-coding", "sketches"],
        "checkedAt": CHECKED,
        "notes": (
            f"Sketch community. Title fetched {CHECKED}: {title}. "
            "No single repository license covers the catalog. "
            "Do not reuse individual sketches unless that sketch's own license is fetched. "
            + (f"Page text sample: {quote}" if quote else "No catalog-wide license sentence found in the fetched HTML.")
        ),
        "evidence": [{"claim": f"Fetched homepage {CHECKED}. HTTP {status}. Title: {title}.", "url": final}],
    }


def main():
    found = {}
    for i, (q, niche) in enumerate(QUERIES, 1):
        data = search(q)
        items = data.get("items") or []
        kept = 0
        for it in items:
            stars = int(it.get("stargazers_count") or 0)
            if stars < (2 if niche else 12):
                continue
            if not relevant(it):
                continue
            merge(found, normalize_item(it, query=q, seed=False))
            kept += 1
        print(f"[{i}/{len(QUERIES)}] kept {kept}/{len(items)} total={data.get('total_count')} {q[:70]}", flush=True)

    print(f"unique after search: {len(found)}", flush=True)
    # seeds
    missing = []
    for full in CORE_SEEDS:
        if full.lower() in found:
            found[full.lower()]["seed"] = True
        else:
            missing.append(full)
    print(f"fetching {len(missing)} seed repos", flush=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_repo, full): full for full in missing}
        for fut in as_completed(futs):
            item = fut.result()
            if not item or item["fork"]:
                continue
            # core seeds skip the language filter but must still be public metadata
            item["seed"] = True
            if not relevant(item):
                # keep core engines even if the relevance regex misses, when the path is a known seed
                text = f"{item['name']} {item.get('description') or ''}"
                if EXCLUDE_TEXT.search(text):
                    continue
            merge(found, item)
    print(f"unique with seeds: {len(found)}", flush=True)

    ranked = sorted(found.values(), key=score_of, reverse=True)
    # verify a wide pool
    pool = ranked[:420]
    print(f"license-checking {len(pool)}", flush=True)
    licenses = {}
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_license, it["full_name"]): it["full_name"] for it in pool}
        done = 0
        for fut in as_completed(futs):
            full = futs[fut]
            licenses[full] = fut.result()
            done += 1
            if done % 40 == 0:
                print(f"licensed {done}/{len(pool)}", flush=True)

    # package.json for likely keepers
    likely = []
    for it in pool:
        lic = licenses.get(it["full_name"]) or {"klass": "unknown"}
        if lic.get("klass") in _REUSABLE or it["seed"]:
            likely.append(it)
    pkgs = {}
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_pkg, it["full_name"]): it["full_name"] for it in likely}
        for fut in as_completed(futs):
            pkgs[futs[fut]] = fut.result()

    used = set()
    built = []
    for it in pool:
        lic = licenses.get(it["full_name"]) or {"klass": "unknown", "status": None}
        rec = build_record(it, lic, pkgs.get(it["full_name"]), used)
        if rec:
            built.append(rec)
    picked, pending_pick, n_perm, n_copy, n_pend = select(built)
    op = openprocessing_record(used)
    rows = [strip_private(r) for r in picked]
    rows += [strip_private(r) for r in pending_pick]
    if op:
        rows.append(op)
    # final dedupe
    seen = set()
    final = []
    for row in rows:
        key = row["canonicalUrl"].rstrip("/").lower()
        if key in seen:
            continue
        seen.add(key)
        assert row["studyOnly"] is False
        final.append(row)
    with OUT.open("w", encoding="utf-8") as f:
        for row in final:
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    v = sum(1 for r in final if r["verificationStatus"] == "verified")
    p = sum(1 for r in final if r["verificationStatus"] == "pending")
    print(json.dumps({
        "written": len(final),
        "verified": v,
        "pending": p,
        "permissive_pool": n_perm,
        "copyleft_pool": n_copy,
        "pending_pool": n_pend,
        "out": str(OUT),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

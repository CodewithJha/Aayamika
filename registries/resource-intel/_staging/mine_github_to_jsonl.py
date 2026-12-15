#!/usr/bin/env python3
"""Convert harvested GitHub search JSON into pending/verified source JSONL. No fabricated licenses."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

CHECKED = "2026-12-15"
OUT_DIR = Path(__file__).resolve().parent

LICENSE_MAP = {
    "mit": "MIT",
    "apache-2.0": "Apache-2.0",
    "bsd-2-clause": "BSD-2-Clause",
    "bsd-3-clause": "BSD-3-Clause",
    "isc": "ISC",
    "mpl-2.0": "MPL-2.0",
    "lgpl-2.1": "LGPL-2.1",
    "lgpl-3.0": "LGPL-3.0",
    "gpl-2.0": "GPL-2.0",
    "gpl-3.0": "GPL-3.0",
    "agpl-3.0": "AGPL-3.0",
    "unlicense": "Unlicense",
    "cc0-1.0": "CC0-1.0",
    "cc-by-4.0": "CC-BY-4.0",
    "zlib": "Zlib",
    "0bsd": "0BSD",
    "bsl-1.0": "BSL-1.0",
}


def slugify(full_name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", full_name.lower()).strip("-")[:80]


def categorize(full_name: str, desc: str, source_file: str) -> list[str]:
    text = f"{full_name} {desc} {source_file}".lower()
    cats: list[str] = []
    rules = [
        ("hdri", ["hdri", "ibl", "environment-map"]),
        ("materials", ["pbr", "material", "texture", "ambientcg"]),
        ("glb-models", ["gltf", "glb", "model"]),
        ("shaders", ["shader", "glsl", "wgsl"]),
        ("particles", ["particle", "quarks", "tsparticles"]),
        ("scroll-3d", ["scroll"]),
        ("webgpu-component", ["webgpu"]),
        ("webgl-component", ["webgl"]),
        ("3d-ui", ["r3f", "drei", "tres", "threlte", "fiber", "aframe"]),
        ("immersive", ["webxr", "xr", "vr", "ar", "immersive"]),
        ("engine", ["babylon", "playcanvas", "filament", "engine"]),
        ("creative-coding", ["creative-coding", "generative"]),
        ("configurator", ["configurator"]),
    ]
    for cat, keys in rules:
        if any(k in text for k in keys):
            cats.append(cat)
    if not cats:
        cats.append("oss-3d")
    # de-dupe preserve order
    seen = set()
    out = []
    for c in cats:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def frameworks_of(text: str) -> list[str]:
    t = text.lower()
    fw = []
    for name, keys in [
        ("react", ["react", "r3f", "drei"]),
        ("three", ["three", "r3f", "drei"]),
        ("vue", ["vue", "tres"]),
        ("svelte", ["svelte", "threlte"]),
        ("vanilla", ["vanilla", "web component"]),
        ("babylon", ["babylon"]),
        ("aframe", ["aframe"]),
        ("webgpu", ["webgpu"]),
        ("gltf", ["gltf", "glb"]),
    ]:
        if any(k in t for k in keys):
            fw.append(name)
    return fw or ["unknown"]


def main(paths: list[str]) -> None:
    by_url: dict[str, dict] = {}
    for path in paths:
        p = Path(path)
        if not p.exists():
            continue
        try:
            rows = json.loads(p.read_text())
        except Exception as e:
            print(f"skip {p}: {e}", file=sys.stderr)
            continue
        if not isinstance(rows, list):
            continue
        for row in rows:
            url = (row.get("url") or "").rstrip("/")
            if not url.startswith("https://github.com/"):
                continue
            full = row.get("fullName") or url.replace("https://github.com/", "")
            lic = row.get("license") or {}
            key = (lic.get("key") if isinstance(lic, dict) else None) or ""
            spdx = LICENSE_MAP.get(key)
            # GitHub API license detection is a hint only → pending until LICENSE body fetched
            status = "pending"
            license_name = spdx or ("unknown" if key in ("", "other", "none") else f"LicenseRef-GitHub-{key}")
            evidence_url = None
            if spdx and lic.get("url"):
                # point at SPDX license metadata from GitHub; still pending for project LICENSE body
                evidence_url = f"https://github.com/{full}"
            desc = row.get("description") or ""
            rec = {
                "schemaVersion": 1,
                "id": slugify(full),
                "verificationStatus": status,
                "studyOnly": False,
                "name": full.split("/")[-1],
                "canonicalUrl": url,
                "categories": categorize(full, desc, p.name),
                "discoveryUrls": [url],
                "previewUrl": url,
                "sourceCodeUrl": url,
                "frameworks": frameworks_of(f"{full} {desc}"),
                "license": license_name,
                "licenseEvidenceUrl": evidence_url,
                "freeOrPaid": "free",
                "installMethod": "git",
                "keywords": [k for k in [full.split("/")[0], p.stem] if k],
                "checkedAt": CHECKED,
                "notes": f"Discovered via GitHub search harvest ({p.name}). Stars={row.get('stargazersCount')}. License from GitHub API key={key or 'none'} — treat as pending until project LICENSE fetched.",
                "evidence": [],
                "githubLicenseKey": key or None,
                "stargazersCount": row.get("stargazersCount"),
            }
            prev = by_url.get(url)
            if prev:
                # merge categories/keywords
                cats = list(dict.fromkeys(prev["categories"] + rec["categories"]))
                prev["categories"] = cats
                prev["keywords"] = list(dict.fromkeys(prev["keywords"] + rec["keywords"]))
                if (rec.get("stargazersCount") or 0) > (prev.get("stargazersCount") or 0):
                    prev["stargazersCount"] = rec["stargazersCount"]
            else:
                by_url[url] = rec

    out_path = OUT_DIR / "github-harvest-pending.jsonl"
    with out_path.open("w") as f:
        for rec in sorted(by_url.values(), key=lambda r: (-(r.get("stargazersCount") or 0), r["id"])):
            # drop helper fields not in contract? keep stargazers as optional metadata
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"wrote {len(by_url)} unique sources → {out_path}")


if __name__ == "__main__":
    main(sys.argv[1:] or list(Path("/tmp/aayamika-mine").glob("*.json")))

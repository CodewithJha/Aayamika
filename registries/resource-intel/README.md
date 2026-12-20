# Resource intelligence library

Status: **active on `master` (v0.2.0)**. Frozen Phase-1 seed (`registries/*.jsonl`) and `benchmarks/expanded/` seals remain historical evidence — do not rewrite freeze packs from here.

## Direction

Aayamika discovers → fetches → **customizes** → integrates **existing** 3D/web resources. It does **not** generate 3D components. **Newly generated 3D components: acceptance = ZERO.** Procedural meshes/shaders from scratch are **forbidden**; redesign the plan instead.

Study-only design references are **separate** from reusable sources and do **not** count toward the reusable-source target.

## Files

| File | Meaning |
|---|---|
| `verified-reusable.jsonl` | Install-candidate sources with fetched SPDX/license evidence |
| `study-only.jsonl` | Inspiration; excluded from reusable total |
| `pending.jsonl` | Discovered; license/fit not fully body-verified — **not install-safe** |
| `rejected.jsonl` | Weak signal / reuse-forbidden |
| `components.jsonl` | Individual reusable components indexed from verified parents |

Firecrawl/Exa may be used to **build/maintain** these files. They are **not** mandatory at skill runtime. Prefer local metadata + filters via `search_resources.py`.

## Record fields (sources)

`schemaVersion`, `id`, `verificationStatus` (`verified` \| `pending` \| `rejected`), `studyOnly` (bool), `name`, `canonicalUrl`, `categories[]`, `discoveryUrls[]`, `previewUrl`, `sourceCodeUrl`, `frameworks[]`, `license`, `licenseEvidenceUrl`, `freeOrPaid` (`free` \| `paid` \| `freemium` \| `unknown`), `installMethod`, `keywords[]`, `checkedAt` (ISO date), `notes`, `evidence[]` (optional claims).

Do not fabricate verification. Unknown license → leave `pending` or move to `rejected`.

## Progressive retrieval (runtime)

Requirements → shortlist with `.agents/skills/aayamika/scripts/search_resources.py` (category, keyword/`--query`, role, framework, license; default 8; deterministic relevance order; `--role` prefers item-level components; multi-word queries use token-overlap + layman synonyms) → inspect finalists → select → fetch → customize → integrate → verify. Resolution: `$AAYAMIKA_REGISTRY` if set, else walk-up from the script for `registries/resource-intel` (skill-vendored copy OK) — not the shell cwd. If it cannot see a registry, filter the JSONL by hand and do not load whole catalogs into chat. See skill `references/resources-and-3d.md`.

## Counting rules

- Count unique **sources** (canonical host/repo/collection), not every asset page.
- Inspiration-only → `study-only.jsonl` only.
- Deduplicate by normalized `canonicalUrl`.
- Never pad toward a quota.

## Snapshot (2026-12-20, `master` / v0.2.0)

| File | Count | Notes |
|---|---:|---|
| `verified-reusable.jsonl` | **1006** | Includes prior GitHub license API SPDX promotions; frameworks backfilled only from explicit id/name/url/notes/tags signals |
| `pending.jsonl` | **598** | Not install-safe; id collisions fixed (`spline-design` vs `spline-runtime`) |
| **Reusable sources (verified+pending)** | **1604** | Do not pad toward a quota |
| `study-only.jsonl` | 127 | Inspiration; excluded from reusable total |
| `rejected.jsonl` | 20 | Weak signal / reuse-forbidden |
| `components.jsonl` | **418** | Catalog-extracted from verified parents (Drei, postprocessing, A-Frame kits, etc.) |

### Category coverage (rough, multi-label, verified)

Strong: immersive, webgl-component, shaders, 3d-ui, creative-coding, glb-models, engines, webgpu.  
Present but thinner: scroll-3d (~37), particles (~32), creative-vfx, hero-background.  
Component index: 3d-ui, shaders/shader-pass, component-kit, postprocessing, a-frame, particles, scroll roles.  
Noise: `immersive` still over-tagged on some GitHub harvest rows — soft signal until cleaned.

### Limitations (honest)

- Pending ≠ verified ≠ install-safe.
- Component rows inherit parent license evidence; they stay `pending` until item-level re-check on use.
- License promotion used GitHub `/license` API only; non-GitHub pending (CDN catalogs, design tools) largely remain pending.
- 94 GitHub 404s + 65 no-SPDX during promotion batch left as pending (not invented).
- Product-class SKU libraries (bike/tap) still scarce.
- Showcase validation (exactly 3 immersive sites, zero new 3D components) is **executed** under `showcases/` (headed GPU QA manifest + `verify_qa.py`). Stop mass harvesting. Preserve frozen `benchmarks/expanded/` evidence.

### Showcase validation (executed)

Sites: `showcases/01-atelier-nocturne`, `02-aether-transit`, `03-signal-form`. Acceptance for newly generated 3D components = **ZERO**; procedural forbidden; redesign on miss. Item-level provenance in each `PROVENANCE.md`. Eval scores remain pending — invent none.

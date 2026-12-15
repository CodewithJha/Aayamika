# Resource intelligence library

Status: **active on `feat/resource-first-library`**. Master’s frozen Phase-1 seed (`registries/*.jsonl`) and `benchmarks/expanded/` seals remain historical evidence — do not rewrite freeze packs from here.

## Direction

Aayamika discovers → fetches → **customizes** → integrates **existing** 3D/web resources. It does **not** generate 3D components. **Newly generated 3D components: acceptance = ZERO.** Procedural meshes/shaders from scratch are **forbidden**; redesign the plan instead.

Study-only design references are **separate** from reusable sources and do **not** count toward the reusable-source target.

## Files

| File | Meaning |
|---|---|
| `verified-reusable.jsonl` | License-evidence fetched; suitable as an implementation source (repo, collection, kit, engine, asset library). One **source** per line — not every page/SKU inside it. |
| `study-only.jsonl` | Inspiration / composition references. Proprietary OK. Never install as product DNA. |
| `pending.jsonl` | Discovered candidates; license or fit not yet verified. |
| `rejected.jsonl` | Explicitly rejected (license, ToS, duplicate, not reusable, dead). |
| `components.jsonl` | Optional individual reusable components when indexed separately from a parent source. |

Firecrawl/Exa may be used to **build/maintain** these files. They are **not** mandatory at skill runtime. Prefer local metadata + filters.

## Record fields (sources)

`schemaVersion`, `id`, `verificationStatus` (`verified` \| `pending` \| `rejected`), `studyOnly` (bool), `name`, `canonicalUrl`, `categories[]`, `discoveryUrls[]`, `previewUrl`, `sourceCodeUrl`, `frameworks[]`, `license`, `licenseEvidenceUrl`, `freeOrPaid` (`free` \| `paid` \| `freemium` \| `unknown`), `installMethod`, `keywords[]`, `checkedAt` (ISO date), `notes`, `evidence[]` (optional claims).

Do not fabricate verification. Unknown license → leave `pending` or move to `rejected`.

## Progressive retrieval (runtime)

Requirements → category/compat filter on local JSONL → shortlist → inspect finalists → select → fetch → customize → integrate → verify. See skill `references/resources.md`.

## Counting rules

- Count unique **sources** (canonical host/repo/collection), not every asset page.
- Inspiration-only → `study-only.jsonl` only.
- Deduplicate by normalized `canonicalUrl`.
- Never pad toward a quota.

## Snapshot (2026-12-15, branch `feat/resource-first-library`)

| File | Count | Notes |
|---|---:|---|
| `verified-reusable.jsonl` | **256** | SPDX/license evidence fetched (mostly GitHub license API + Poly Haven / ambientCG / GSAP pages) |
| `pending.jsonl` | **750** | Discovered; license/fit not fully body-verified |
| **Reusable sources (verified+pending)** | **1006** | Target ≈1000 unique useful sources — **not** all verified |
| `study-only.jsonl` | 26 | Inspiration; excluded from reusable total |
| `rejected.jsonl` | 18 | Weak signal / low-stars+unknown |
| `components.jsonl` | 6 | Individual reusable components (seed; grow later) |

### Category coverage (rough, multi-label)

Strong: webgl/webgpu components, engines, glb/gltf repos, shaders, 3d-ui/R3F ecosystem, creative-coding.  
Thin / gap: scroll-driven 3D kits, particle systems, product-class SKU libraries (bike/tap still scarce), deep materials beyond Poly Haven/ambientCG bookmarks, framework-indep hero kits.  
Noise: `immersive` over-tagged on some GitHub harvest rows (topic heuristics) — treat as soft signal until cleaned.

### Limitations (honest)

- GitHub search rate limits blocked a second harvest wave; further growth needs staggered API use or awesome-list deep parses.
- Most of the 1006 are **pending**, not verified. Do not treat pending as install-safe.
- Individual component indexing is a **seed of 6**, not comprehensive.
- Firecrawl/Exa were not required for this batch; maintenance may use them later without making them runtime deps.
- Showcase validation (2–3 immersive sites, zero new 3D components) is **SPEC ONLY — not executed**.

### Later validation spec (do not run yet)

After approval: pick 2–3 high-quality immersive 3D site briefs; acceptance for newly generated 3D components = **ZERO**; procedural forbidden; redesign on miss. Eval scores remain pending — invent none.

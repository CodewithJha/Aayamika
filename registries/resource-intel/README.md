# Resource intelligence library

Status: **active on `feat/resource-first-library`**. Master’s frozen Phase-1 seed (`registries/*.jsonl`) and `benchmarks/expanded/` seals remain historical evidence — do not rewrite freeze packs from here.

## Direction

Aayamika discovers → fetches → **customizes** → integrates **existing** 3D/web resources. It does **not** generate 3D components. **Newly generated 3D components: acceptance = ZERO.** Procedural meshes/shaders from scratch are **forbidden**; redesign the plan instead.

Study-only design references are **separate** from reusable sources and do **not** count toward the reusable-source target.

## Files

| File | Meaning |
|---|---|
| `verified-reusable.jsonl` | **693** | SPDX/license evidence fetched; shaders/VFX/scroll + OSS immersive refreshes |
| `study-only.jsonl` | 127 | Inspiration; excluded from reusable total |
| `pending.jsonl` | **906** | Discovered; license/fit not fully body-verified (Lygia Prosperity + GSAP Standard stay pending) |
| `rejected.jsonl` | 20 | Weak signal / reuse-forbidden (e.g. Book of Shaders all-rights-reserved) |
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
| `verified-reusable.jsonl` | **693** | SPDX/license evidence fetched; shaders/VFX/scroll + OSS immersive refreshes |
| `pending.jsonl` | **906** | Discovered; license/fit not fully body-verified (Lygia Prosperity + GSAP Standard stay pending) |
| **Reusable sources (verified+pending)** | **1599** | Above ≈1000 target; still not all verified — do not pad further for vanity |
| `study-only.jsonl` | 127 | Inspiration; excluded from reusable total |
| `rejected.jsonl` | 20 | Weak signal / reuse-forbidden (e.g. Book of Shaders all-rights-reserved) |
| `components.jsonl` | 6 | Individual reusable components (seed; grow later) |

### Category coverage (rough, multi-label)

Strong: webgl/webgpu components, engines, glb/gltf repos, shaders, 3d-ui/R3F ecosystem, creative-coding.  
Thin / gap: scroll-driven 3D kits, particle systems, product-class SKU libraries (bike/tap still scarce), framework-indep hero kits. Materials/HDRI/model *sources* grew via models-materials batch (many still pending).  
Noise: `immersive` over-tagged on some GitHub harvest rows (topic heuristics) — treat as soft signal until cleaned.

### Limitations (honest)

- GitHub search rate limits blocked a second harvest wave; further growth needs staggered API use or awesome-list deep parses.
- Most of the 1006 are **pending**, not verified. Do not treat pending as install-safe.
- Individual component indexing is a **seed of 6**, not comprehensive.
- Firecrawl/Exa were not required for this batch; maintenance may use them later without making them runtime deps.
- Showcase validation (2–3 immersive sites, zero new 3D components) is **SPEC ONLY — not executed**.

### Later validation spec (do not run yet)

After approval: pick 2–3 high-quality immersive 3D site briefs; acceptance for newly generated 3D components = **ZERO**; procedural forbidden; redesign on miss. Eval scores remain pending — invent none.

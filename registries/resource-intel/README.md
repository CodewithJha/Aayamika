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

# Resource registries

Status: **curated metadata only**. These files are evidence indexes (links + license notes), not vendored source, models, fonts, or components.

Aayamika does **not** bundle third-party payloads. Default delivery is **link, do not copy into this repository**. A target website may install or self-host a resource only after the implementing agent re-checks the current upstream license.

**Product direction (resource-first):** discover → customize → integrate existing resources. **Newly generated 3D components: acceptance = ZERO.** Procedural meshes/custom shaders from scratch are **forbidden** — revise the design plan instead. See `resource-intel/README.md`.

## Two layers

| Layer | Path | Role |
|---|---|---|
| Phase-1 seed (historical) | `*.jsonl` here | Small furniture/configurator experiment seed; still usable |
| Resource intelligence | `resource-intel/` | Growing source library (verified / pending / rejected / study-only) |

Master freeze seals under `benchmarks/expanded/` are historical; do not rewrite them from this branch.

## This is not the ceiling

**Agents may search beyond** these files on current official sources whenever coverage is weak. Remote results are session candidates until license, stack, and visual fit are verified. Do not treat absence as a prohibition, and do not treat presence as legal approval.

### Gap path (object / component miss)

When the needed class is missing from local indexes:

1. Search live official sources (Poly Haven, Khronos samples, engine docs, `resource-intel/`).
2. Fetch the candidate page **today**; keep license + evidence URL. Unknown license → reject. Do not invent licenses.
3. If still unsuitable (wrong object, stock-demo look, made-to-order SKU, license fail): **change the design plan** to an available alternative. Do **not** author procedural geometry or new 3D components.

`polyhaven-sofa-02` is a sofa-class CC0 stand-in, not a branded SKU. Reject it for a unique product silhouette. The seed row `procedural-geometry` is **deprecated for new work** (historical Phase-1 path only).

## Files

| File | Family |
|---|---|
| `websites.jsonl` | Study-only composition / configurator references (Phase-1 seed) |
| `components.jsonl` | Copy-source or package UI primitives |
| `three-d.jsonl` | Runtimes, helpers, glTF tools, HDRIs, models |
| `fonts.jsonl` | Per-family fonts plus one self-host helper |
| `animations.jsonl` | Motion libraries and the built-in Web Animations API |
| `resource-intel/` | Large source library — see its README |

## Record contract (Phase-1 seed)

One JSON object per line. Common fields: `schemaVersion`, `id`, `registry`, `type` (`website-reference` \| `component` \| `3d-asset` \| `font` \| `animation` \| `lib`), `name`, `canonicalUrl`, `license`, `licenseEvidenceUrl`, `checkedAt`, `commercialUse`, `redistribution`, `attribution`, `frameworks`, `whyPhase1`, `evidence`.

`checkedAt` is the date the cited official page was fetched. Re-verify before install.

## License and attribution

- Registry metadata is not legal advice (`RISKS.md` R-03).
- SPDX ids are used when the official text matches. Custom / source-available licenses are named, not labeled OSS.
- Website records are **study only**: never copy layout, copy, brand marks, or proprietary 3D.
- Poly Haven **assets** are CC0; the Poly Haven **website** and **API** have separate terms (API use requires a unique User-Agent and visible Poly Haven credit even though downloaded assets remain CC0).
- OFL fonts may be embedded in a product; they must not be sold as fonts, and modified versions must not use reserved names.
- Aayamika itself still uses `redistribution: link-not-bundle` even when upstream would allow vendoring.

## Counts

Phase-1 seed (checked 2026-12-12): **30** records — see prior snapshot. Resource-intel counts live in `resource-intel/` (do not pad; report verified vs pending honestly).

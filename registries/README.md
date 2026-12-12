# Phase 1 resource collection

Status: **curated metadata only**. These files are evidence indexes (links + license notes), not vendored source, models, fonts, or components.

Aayamika does **not** bundle third-party payloads. Default delivery is **link, do not copy into this repository**. A target website may install or self-host a resource only after the implementing agent re-checks the current upstream license.

## This is not the ceiling

This collection accelerates discovery for the first furniture / 3D-configurator experiment. **Agents may search beyond it** on current official sources whenever coverage is weak. Remote results are session candidates until license, stack, and visual fit are verified. Do not treat absence from these files as a prohibition, and do not treat presence as legal approval.

### Gap path (Phase 1 sofa miss)

Phase 1 seed had chairs / sheen-chair / HDRI — no sofa SKU — so both sites built boxes. When the object class is missing:

1. Search live official sources (Poly Haven, Khronos samples, engine docs).
2. Fetch the candidate page **today**; keep license + evidence URL. Unknown license → reject. Do not invent licenses.
3. If still unsuitable (wrong object, stock-demo look, made-to-order SKU): use `procedural-geometry` in the chosen engine.

`polyhaven-sofa-02` is a sofa-class CC0 stand-in, not a branded SKU. Reject it for a unique product silhouette.

## Files

| File | Family |
|---|---|
| `websites.jsonl` | Study-only composition / configurator references |
| `components.jsonl` | Copy-source or package UI primitives |
| `three-d.jsonl` | Runtimes, helpers, glTF tools, HDRIs, models |
| `fonts.jsonl` | Per-family fonts plus one self-host helper |
| `animations.jsonl` | Motion libraries and the built-in Web Animations API |

No `design-systems.jsonl` in this slice: no furniture-relevant public system was both license-clear and necessary for the experiment.

## Record contract

One JSON object per line. Common fields: `schemaVersion`, `id`, `registry`, `type` (`website-reference` \| `component` \| `3d-asset` \| `font` \| `animation` \| `lib`), `name`, `canonicalUrl`, `license`, `licenseEvidenceUrl`, `checkedAt`, `commercialUse`, `redistribution`, `attribution`, `frameworks`, `whyPhase1`, `evidence`.

`checkedAt` is the date the cited official page was fetched. Re-verify before install.

## License and attribution

- Registry metadata is not legal advice (`RISKS.md` R-03).
- SPDX ids are used when the official text matches. Custom / source-available licenses are named, not labeled OSS.
- Website records are **study only**: never copy layout, copy, brand marks, or proprietary 3D.
- Poly Haven **assets** are CC0; the Poly Haven **website** and **API** have separate terms (API use requires a unique User-Agent and visible Poly Haven credit even though downloaded assets remain CC0).
- OFL fonts may be embedded in a product; they must not be sold as fonts, and modified versions must not use reserved names.
- Aayamika itself still uses `redistribution: link-not-bundle` even when upstream would allow vendoring.

## Counts (this snapshot, checked 2026-12-12)

30 records, no unverified licenses:

| Family file | Records |
|---|---:|
| `websites.jsonl` | 6 study-only |
| `components.jsonl` | 3 |
| `three-d.jsonl` | 12 (5 libs, 7 assets) |
| `fonts.jsonl` | 5 (4 families, 1 delivery lib) |
| `animations.jsonl` | 4 |

By `type`: website-reference 6, component 3, lib 6, 3d-asset 7, font 4, animation 4.

Added 2026-12-12 after Phase 1 gap: `polyhaven-sofa-02` (CC0, live check), `procedural-geometry` (in-engine; no third-party mesh license).

`gsap` and `react-bits` are `status: watch` (custom / Commons Clause). Website records are proprietary study-only.

Seed size is 15–30 by design; grow only when an experiment exposes a retrieval gap. Do not balloon past this band.

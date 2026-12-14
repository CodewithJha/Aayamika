# Resource intelligence — improvement plan (PLAN ONLY)

**Status:** plan + validation **spec**. Not implemented. Skill/registries freeze still in force until benchmark formally closed.  
**Context:** r2 = execution milestone; required-3D SKUs went procedural **2/2** (bike, tap); frozen `three-d` registry is furniture-skewed (5 furniture/prop assets + libs + procedural fallback).  
**Vision reminder:** discover → evaluate → customize → integrate; procedural = exceptional fallback.

Do **not** start Phase 4 from this doc. Do **not** dump unverified registry rows.

---

## 1. Coverage gaps (actual, from r2 + registry inventory)

Frozen `registries/` (~30 rows): websites 6 (furniture configurator study), components 3, three-d 12 (5 libs + chair/table/sofa/HDRI/hurricane + procedural), fonts 5, animations 4.

| Gap | Evidence | Impact |
|---|---|---|
| No bike/touring object class | r2-01 procedural mesh; Poly Haven models API (2026-12-14): **0** bicycle hits | Configurator briefs cannot reuse a SKU GLB |
| No kitchen tap/faucet SKU | r2-02 procedural; PH “tap” hits = hose/sprinkler/pipes, not mixer taps | Same |
| Furniture skew | Registry 3d-assets: lounge chair, table, sofa, sheen chair, glass hurricane | Live search still finds furniture first |
| Interactive experience kits absent | No scroll-driven / storytelling / particle entries beyond Motion/Lenis/GSAP/CSS | Agents invent or skip |
| Enforcement documentary | `resource-intel` / `selected-components` optional in practice | Skip → “just write Three.js” |
| Industry breadth | websites.jsonl almost all furniture (+ Aesop study) | Weak creative anchors outside furniture |

**Verified live class check (Poly Haven models, User-Agent `AayamikaResearch/1.0`, 2026-12-14):** 522 models; strong props/tools/industrial/electronics; **no bicycle**; **no kitchen faucet product**. HDRI/texture CC0 path already works (r2 treatments reused Poly Haven).

---

## 2. Source map (curated; re-check license on use)

Prefer **sources** (metadata indexes), not hundreds of asset rows. Mark UNVERIFIED where today’s fetch failed.

### 2.1 Models / materials / HDRI

| Source | License (verified / note) | Commercial | Attribution | Fit | Caveats |
|---|---|---|---|---|---|
| [Poly Haven](https://polyhaven.com/license) assets | **CC0** (page fetched 2026-12-14) | Yes | Appreciated, not required for assets | HDRI, textures, props, furniture, tools | Site/API terms ≠ asset CC0; registry README: unique User-Agent + visible credit for API use |
| [ambientCG](https://docs.ambientcg.com/license/) | **CC0-1.0** (docs fetched 2026-12-14) | Yes | Not required | PBR materials / some models | Prefer for materials when PH miss |
| [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) (archival [Sample-Models](https://github.com/KhronosGroup/glTF-Sample-Models)) | **Per-model** (SheenChair **CC-BY-4.0**; ToyCar **CC0** — READMEs fetched) | Per-model | CC-BY needs credit | Feature demos, chair/sofa/toy car | Wrong silhouette for made-to-order SKUs; always open that model’s README |
| [Kenney](https://kenney.nl/assets) 3D kits | **CC0** on pack pages (site `/license` 404) | Yes | Not required | Low-poly cars/city/props | Game look; DNA mismatch; no bicycle kit found |
| [Quaternius](https://quaternius.com/license.html) | **QAL v1.0** (not SPDX/CC0) | Yes (personal/edu/commercial) | No | Stylized vehicles/characters | **No redistribute-as-assets**; not a product SKU source |
| NASA 3D / media | US-gov media often unrestricted in US; **insignia/logotype not PD** | Case-by-case; endorsement limits | Follow Media Usage Guidelines | Aerospace storytelling | Not a kitchen/bike SKU source |
| Sketchfab downloadable | **Item-level** (Standard / Editorial / CC) | Editorial = no commercial; CC = per-asset | Often yes for CC | Broad industry | Unknown → reject; no stand-alone redistribute |
| Smithsonian 3d.si.edu | **UNVERIFIED** (Cloudflare / unreachable this pass) | Re-verify per object | Check item | Heritage objects | Do not cite as CC0 until live check |
| Poly Pizza / “Poly successors” | Google Poly shut down; poly.pizza `/license` **404** | **UNVERIFIED** | **UNVERIFIED** | Discovery only | Not a registry source until license verified |

**Bike / tap reality:** no clear CC0 product-class bicycle or kitchen mixer in PH/Khronos samples checked today. Options after formal close: (a) accept procedural for unique SKUs, (b) commission/license one reference GLB per class with SPDX, (c) build a **modular kit** (frame tubes / spout/body parts) as first-party OSS under MIT/CC0 — still smaller than inventing full mesh each run.

### 2.2 Engines / helpers / pipelines

| Lib | License | Vanilla vs React | Prefer when | Reject when |
|---|---|---|---|---|
| [three.js](https://github.com/mrdoob/three.js) | MIT (LICENSE fetched) | Vanilla | Greenfield / non-React | Second WebGL runtime |
| [@react-three/fiber](https://github.com/pmndrs/react-three-fiber) + [drei](https://github.com/pmndrs/drei) | MIT | React | React already present | Adding React only for R3F |
| [model-viewer](https://github.com/google/model-viewer) | Apache-2.0 | Vanilla CE | Orbit/AR inspect of clear GLB | Multi-group configurator |
| [glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | MIT | CLI/lib | Compress/optimize finalists | N/A as runtime |
| Theatre.js **core** | Apache-2.0 | JS | Timeline/story beats | Overkill for static product |
| Theatre.js **studio** | **AGPL-3.0-only** (npm/LICENSE 2026-12-14) | Dev UI | Never default-ship | Proprietary SaaS without AGPL compliance |
| [postprocessing](https://github.com/pmndrs/postprocessing) | **Zlib** | Vanilla | FX when needed | Prefer over R3F wrapper on greenfield |
| three-stdlib | MIT | Vanilla | Loaders/env without React | Don’t pull drei just for helpers |

Already in registry: three, R3F, drei, model-viewer, gltf-transform — keep; do not re-add.

### 2.3 Motion / scroll / particles / shaders

| Area | Prefer | License notes | Caveats |
|---|---|---|---|
| CSS + WAAPI | Built-in | Platform | Default before libs |
| Motion (ex-Framer) | Registry MIT | MIT | React-heavy paths |
| Lenis | Registry MIT | MIT | Only if scroll language designed |
| GSAP | Registry `LicenseRef-GSAP-Standard` | Not OSI MIT; Webflow Standard “no charge” | Compete-with-Webflow clause — re-read before tooling use; keep `watch` |
| three.js examples shaders | Follow three MIT + example file notices | MIT-ish | Copy only what you need; restyle for DNA |
| Shadertoy ports | Per-shader / site ToS | Not a lib license | Unknown author rights → reject |
| Particles | **three.quarks** MIT (in-scene); tsparticles MIT (2D UI) | Verified 2026-12-14 | Prefer quarks inside three; skip if Points suffice |
| Postprocessing | Vanilla `postprocessing` (Zlib) | R3F wrapper only if React | Don’t add React for FX |

### 2.4 Complete interactive experiences (study + copy-source)

| Kind | Examples (study / MIT kits) | Rule |
|---|---|---|
| Configurator patterns | USM / Herman Miller / Carl Hansen (already study-only proprietary) | Study composition; never copy assets/brand |
| Scroll storytelling | three.js scroll demos; **one** scroll authority (drei `ScrollControls` **or** Lenis±GSAP — not both) | One renderer; content outside canvas; dual scroll stacks sync-bug |
| R3F showcase kits | pmndrs examples (MIT) | Only if React already chosen |
| model-viewer demos | modelviewer.dev | Inspect-only roles |

Keep websites.jsonl **study-only** + expand industries later (outdoor gear, fixtures, publishing) as **references**, not payloads.

---

## 3. Progressive registry expansion (after freeze lift)

**Band:** stay ~15–40 rows. Grow only for retrieval gaps proven by builds (r2 bike/tap). Metadata-first; link-not-bundle.

### Wave A — smallest high-signal (ship first)

1. **Object-class index fields** on future 3d-asset rows: `objectClass` (e.g. `bicycle`, `faucet`, `seating`, `table`, `hdri`, `material`) — enables miss detection without huge catalogs.  
2. **Source bookmarks** (type `lib` or `source-index`), not 50 GLBs: Poly Haven API models/HDRI, ambientCG, Khronos samples root — with `licenseEvidenceUrl` + `checkedAt`.  
3. **One modular kit decision** for bike **or** tap (first-party procedural *modules* documented as preferred over random boxes) — still not a fake branded SKU.  
4. Optional: 2–3 non-furniture **study** websites (fixtures / cycling / tools) proprietary study-only.

### Wave B — only if Wave A validation fails

- 1–2 CC0 stand-in GLBs per proven miss class (wrong silhouette → still reject for made-to-order; useful for lighting/layout rehearsal).  
- One scroll-story or particle helper with clear SPDX.  
- Theatre.js **core** row only if storytelling briefs appear; never default-ship **studio** (AGPL).

### Explicit non-goals

- Mass Poly Haven JSONL dump (522 models).  
- Sketchfab bulk import.  
- Ranking engines / freshness scores.  
- New deps for the plan itself.

---

## 4. Lightweight discovery enforcement (ponytail)

Documentary today → add the **smallest mechanical gate that fails if skipped**.

**Proposal (skill text after freeze; no infra):**

Prefer extending existing `.aayamika/selected-components.json` over a new markdown gate.

When plan includes purposeful 3D product mesh:

1. Before writing geometry beyond a placeholder, require `selected-components.json` with either (a) accepted item + `license` + `licenseEvidenceUrl`/`evidenceUrl` + `checkedAt`, **or** (b) `rejected[]` covering ≥1 registry hit + ≥1 live-search hit, each with one-line `reason`, plus `proceduralJustification` when falling back.  
2. QA / delivery: WebGL product scene without that record → **fail** (not warning). Benchmark `evidence/resource-intel.md` may mirror the same facts but is not the skill gate.  
3. No MCP, no DB, no installer — portable JSON the host already writes.

Ceiling: agents can still lie in the file. Upgrade path: host CI schema check — only if lying becomes common (`ponytail: documentary gate first`).

---

## 5. Minimize handmade geometry without killing quality

| Tactic | When |
|---|---|
| Reuse engine + HDRI + materials always | Even if mesh procedural (r2 already did this) |
| Modular primitives (lathe spout, tube frame) over box piles | Unique SKU / no clear GLB |
| model-viewer + CC0 stand-in for **inspect-only** | Not multi-option configurators |
| Reject stock demo look; restyle or skip | DNA mismatch |
| Prefer texture/material swap on simple mesh over sculpting | Paint/finish groups |
| Procedural justified in one line | Class miss, license fail, made-to-order silhouette |

---

## 6. Framework / perf / attribution checklist (agent-facing)

- Stack walk order stays: no 3D → CSS; inspect GLB → model-viewer; greenfield configurator → three; React present → R3F sparingly.  
- One renderer. Demand-render + DPR caps. `prefers-reduced-motion` + HTML fallback.  
- Item-level license ≠ site terms; font ≠ model. Persist `licenseEvidenceUrl` + `checkedAt`.  
- Poly Haven: asset CC0 + respect API/site credit norms when using API.  
- Token efficiency: metadata layer first (~8 candidates); open source only for finalists.

---

## 7. Trade-offs

| Choice | Gain | Cost |
|---|---|---|
| Source bookmarks vs asset rows | Portable, honest licenses | Agents must live-search |
| Mechanical intel gate | Fewer silent procedurals | Slight prompt/skill bytes; spoofable |
| Commission one bike GLB | Real reuse demo | Money/time; still may mismatch DNA |
| Accept procedural for unique SKUs | Honest product story | Weaker “reuse” metrics |
| Expand furniture further | Easy PH fills | Worsens skew; YAGNI for r2 gaps |

---

## 8. Smallest implementation set (after formal close — NOT now)

1. Skill: one fail-closed paragraph + resource-intel headings (gate above).  
2. Registries: `objectClass` on 3d-assets + 2–3 source-index rows (PH, ambientCG, Khronos).  
3. Optional: first-party modular kit note for bike **or** tap in three-d.md.  
4. Run validation suite §9 (few scenarios).  

Skip until blind r2 scores filed and freeze lifted.

---

## 9. Targeted validation suite (**spec only** — do not execute)

Not another 10-brief benchmark. **Four** micro-scenarios, one workspace each, pass/fail binary.

| ID | Goal | Brief (tiny) | Pass | Fail |
|---|---|---|---|---|
| V1 | External component reuse | Vanilla page; add accessible tabs/dialog via registry/live MIT primitive | License evidence + works; no React added for vanilla host | Copied proprietary UI; wrong framework |
| V2 | Model integration | Inspect-only product; must load license-clear GLB (Khronos CC0 ToyCar or PH prop) via model-viewer or three | GLB loads; attribution if required; fallback image | Procedural when clear GLB exists; unknown license |
| V3 | Advanced shader / material | Single plane or prop with custom or example-derived shader / clearcoat-ish material restyled to DNA | Visible non-default material; reduced-motion OK | Unchanged stock demo look; second renderer |
| V4 | Immersive interaction | Scroll- or pointer-driven camera/object beat **or** ambient particles; content readable without WebGL | Interaction changes state; HTML fallback | Wallpaper canvas; blocked content |

**Protocol:** freeze skill/registries version under test; one fresh session each; headed screenshot before/after for V2–V4; `selected-components.json` required (resource-intel optional mirror); no blind A/B; no inventing CWV. Stop at 4.

---

## 10. Citations (fetched 2026-12-14 unless noted)

- Poly Haven license: https://polyhaven.com/license (CC0 assets; commercial OK)  
- Poly Haven models API: https://api.polyhaven.com/assets?t=models (522 models; no bicycle class)  
- ambientCG license docs: https://docs.ambientcg.com/license/ (CC0-1.0)  
- Khronos SheenChair README (CC-BY-4.0): https://github.com/KhronosGroup/glTF-Sample-Models/blob/master/2.0/SheenChair/README.md  
- Khronos ToyCar README (CC0): https://github.com/KhronosGroup/glTF-Sample-Models/blob/master/2.0/ToyCar/README.md  
- three.js MIT, model-viewer Apache-2.0, drei MIT, glTF-Transform MIT — upstream LICENSE files  
- Theatre core Apache-2.0 / studio AGPL-3.0-only; postprocessing Zlib; three.quarks MIT; GSAP Standard License page — npm + upstream LICENSE fetches 2026-12-14  
- Kenney pack-page CC0 badges; Quaternius QAL v1.0 (https://quaternius.com/license.html); Smithsonian / Poly Pizza licenses still **UNVERIFIED** this pass  
- pmndrs Market (market.pmnd.rs) unreachable / dead this pass — do not cite  

Internal: `RESOURCE_INTEL_SUMMARY.md`, `EXPANDED_R2_REPORT.md`, `registries/README.md`, frozen `resources.md` / `three-d.md`.

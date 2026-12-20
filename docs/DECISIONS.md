# Aayamika Architecture Decision Records

Status values: **Confirmed**, **Proposed**, **Open Question**. Proposed ADRs become Confirmed only after maintainer approval or implementation acceptance.

## Confirmed foundation

- Project name: **Aayamika**.
- Native portable Agent Skill; local-first; no mandatory backend or MCP core.
- No unnecessary multi-agent orchestration.
- Existing project stack takes precedence.
- Purposeful real 3D where it serves the brief; no forced 3D.
- Early creative research → Design DNA → implementation-resource selection.
- Real-browser verification for full delivery.
- Metadata-first resource retrieval.
- Documentation and product validation before infrastructure/implementation scale.

## ADR-001 — Product form is an Agent Skill

Status: **Confirmed**

Decision: Aayamika is one primary Agent Skill with modular instructions, local scripts, schemas, and registries.

Alternatives: template generator, component library, MCP server, hosted design agent.

Reason: the product is a reusable reasoning/workflow capability executed by existing coding agents. Other forms either narrow the outcome or duplicate the host.

Consequences: portability and clear progressive disclosure; host capabilities vary and require adapters/tests.

## ADR-002 — Local-first, no backend in v1

Status: **Confirmed**

Decision: Aayamika is local-first and has no mandatory server, account, cloud state, or always-running process.

Alternatives: hosted workflow API; local daemon.

Reason: files, agent tools, and project commands satisfy the complete workflow without operations overhead.

Consequences: offline-capable core and simple distribution; live discovery depends on host/user network capabilities.

> ponytail: add a service only when a specific shared-state or freshness requirement cannot be met by signed release files.

## ADR-003 — Flat JSONL registries

Status: **Proposed**

Decision: use versioned JSONL registries and compact JSON state.

Alternatives: SQLite, PostgreSQL, document DB, YAML catalogs.

Reason: the initial 15–30 entries are tiny, and even evidence-led growth remains diffable, streamable, and parseable with standard libraries.

Consequences: simple contributions; complex joins and transactions are intentionally absent.

## ADR-004 — No vector retrieval

Status: **Proposed** (runtime narrowed by ADR-017)

Decision: use hard filters and token-overlap matching (multi-word layman queries + synonym expansions; `--role` stays exact). Runtime shortlist order is lightweight deterministic relevance in `search_resources.py` (exact role, item-level components when `--role` is set, verified status, lexical fit) — **not** a weighted product ranker. Experimental weighted scoring / diversity reranking stay deferred.

Alternatives: local embeddings; hosted vector database; learned ranker; full weighted scoring engine.

Reason: key dimensions are structured and explainability matters. No labeled benchmark demonstrates a semantic-search gap. ADR-017 keeps the skill portable without a ranking service.

Consequences: deterministic shortlists; synonyms/taxonomy need curation; do not treat experimental weights in older docs as active runtime.

## ADR-005 — Creative research, then Design DNA, then implementation discovery

Status: **Confirmed**

Decision: study creative references before Design DNA; approve/record project-specific DNA and plan before selecting implementation resources.

Alternatives: browse components first; select a template/theme; copy one reference composition.

Reason: component-first design causes demo-driven identity and visual convergence.

Consequences: stronger coherence and diversity; attractive demos do not dictate identity. Focused modes may reuse valid existing DNA.

## ADR-006 — Seven workflow engines

Status: **Confirmed**

Decision: organize instructions around Project Understanding, Design Identity, Design Planning, Resource Discovery, Component Selection, Implementation, and Browser/Visual QA.

Alternatives: one monolithic prompt; separate installable skills for each phase.

Reason: the seven phases have distinct inputs/outputs but form one user outcome. References provide modularity without invocation complexity.

Consequences: clear state boundaries; primary skill must route references precisely.

## ADR-007 — Existing stack wins

Status: **Confirmed**

Decision: use existing framework, language, styling, and dependencies unless a change is justified and approved.

Alternatives: standardize all output on React/Next/Tailwind/R3F.

Reason: migrations add risk and violate agent usefulness in real repositories.

Consequences: engine guidance must cover framework-neutral choices; resource ranking weighs compatibility heavily.

## ADR-008 — Metadata first, source on demand

Status: **Confirmed**

Decision: search compact metadata, inspect detailed records for a shortlist, and read/download source only for finalists.

Alternatives: index all source; preload full catalogs; download candidates automatically.

Reason: reduces tokens, network use, license exposure, and prompt injection risk.

Consequences: records need high-quality summaries/evidence; discovery may require an extra verification step.

## ADR-009 — Browser QA is a delivery gate

Status: **Confirmed**

Decision: full delivery requires a running browser inspection with responsive, interaction, console, 3D, and performance evidence.

Alternatives: static checks only; recommend QA as follow-up.

Reason: visual and WebGL failures are not reliably visible from source.

Consequences: hosts without browser capability produce partial delivery or require user-assisted evidence.

## ADR-010 — File-based multi-agent handoff

Status: **Proposed**

Decision: use only mode-required local state and one active writer; a full run may use five files, while focused work may use fewer or none. No Aayamika orchestrator.

Alternatives: task server, event bus, multi-agent scheduler, database locks.

Reason: host agents already coordinate their own tasks. Stable state contracts enable continuation with minimal machinery.

Consequences: concurrent writers are unsupported; version control provides isolation.

## ADR-011 — Node standard-library scripts

Status: **Proposed**

Decision: future deterministic utilities may be `.mjs` scripts using Node.js standard-library APIs first; scripts are optional and core activation requires no Node.

Alternatives: Python, TypeScript build, shell scripts, compiled binary.

Reason: target work is web development; Node is commonly present and JSON-native. `.mjs` avoids a build step.

Consequences: script users need a supported Node version. Node 20 is EOL; Node 22 versus 24 floor remains open.

## ADR-012 — Third-party content is linked, not bundled

Status: **Proposed**

Decision: v1 registries store metadata and evidence URLs, not third-party source, fonts, models, textures, or screenshots.

Alternatives: vendored asset pack; mirrored component catalog.

Reason: avoids redistribution, update, size, and provenance burdens.

Consequences: network may be needed at selection/import time; sources can disappear.

## ADR-013 — Apache-2.0 recommended

Status: **Open Question**

Decision proposal: license Aayamika-authored repository material under Apache-2.0.

Alternatives: MIT; separate CC-BY for documentation/metadata; dual license.

Reason: permissive adoption plus explicit patent grant and contribution clarity. MIT is shorter and simpler; multi-license treatment is more precise for content but adds overhead.

Consequences: Apache NOTICE/license preservation obligations; third-party material remains separately licensed.

Approval required before public release.

## ADR-014 — Bounded correction loop

Status: **Proposed**

Decision: use a configurable correction budget, then deliver remaining blockers and evidence.

Alternatives: iterate until subjective perfection; one pass; time-based loop.

Reason: prevents unbounded agent work while allowing meaningful correction; the budget must not convert unresolved critical defects into a pass.

Consequences: difficult defects may remain failed/blocked; user can explicitly authorize more rounds.

## ADR-015 — Agent-specific adapters contain no workflow fork

Status: **Proposed**

Decision: adapters document install paths, invocation, capabilities, and tested versions only.

Alternatives: separate tailored skill per host.

Reason: duplicated workflow content drifts and undermines agent agnosticism.

Consequences: portable core cannot exploit every host extension by default; optional metadata may augment presentation only.

## ADR-016 — Validate value before infrastructure

Status: **Confirmed**

Decision: first build one minimal end-to-end vertical slice and compare it with the same ordinary coding agent before advanced scoring, fingerprint utilities, extensive schemas, large registries, or broad cross-agent integrations.

Reason: the product must prove better rendered websites before optimizing support systems.

Consequences: initial collection is roughly 15–30 reviewed entries; infrastructure is added only after measured friction.

## ADR-017 — Resource-first 3D (no generative 3D components)

Status: **Confirmed** (direction correction, 2026-12-15 branch `feat/resource-first-library`)

Decision: Aayamika is a resource-first skill for exceptional creative/immersive **3D websites**, not a 3D component generator. Agents **discover → fetch → customize → integrate** existing resources. **Acceptance for newly generated 3D components = ZERO.** Procedural meshes, from-scratch models, custom shaders, and complex authored VFX are **forbidden**; on miss, **revise the design plan**.

Alternatives: keep procedural fallback (Phase-1/r2 path); ship a component factory; require Firecrawl/Exa at runtime.

Reason: r2 showed SKU briefs falling through to procedural meshes; the product vision is reuse + craft customization, not mesh invention. Runtime must stay portable — local JSONL metadata + deterministic filters; Firecrawl/Exa are build/maintain tools only.

Consequences: skill refs and registries supersede procedural-fallback wording for new work; frozen benchmarks (`benchmarks/expanded/` and related seals) remain historical evidence — do not rewrite or delete. Showcase validation (exactly 3 immersive sites, zero new 3D components) is **executed** under `showcases/` (headed GPU QA + `verify_qa.py`). Stop mass harvesting. Eval scores stay pending — do not invent effectiveness claims.

## ADR-018 — Anti-layout-repetition & structural archetype diversity

Status: **Confirmed** (v0.3.0)

Decision: Agents must select a **Structural Archetype** plus **Navigation Paradigm**, **3D Framing Mode**, and **Below-the-Fold Rhythm** from the matrix in `.agents/skills/aayamika/references/plan-and-dna.md` and declare those axes in the plan **before** writing code. Palette/type diversity alone is insufficient. The generic sticky top-bar + left-text/right-boxed-3D split-hero + 3-equal-card grid is a **hard fail** when reused as the default across unrelated briefs. Drei `<View>` framing must follow the archetype (borderless full-bleed, floating over type, sticky scrollytelling, flush grid cell, HUD workbench) — not always a rounded card box.

Alternatives: palette-only diversity; leave composition to agent taste; ban split layouts entirely.

Reason: a 7-site blind stress-test showed clean palette/type variation but near-total structural monoculture on the same SaaS landing template.

Consequences: skill Phase 1–3 and Gate E visual critique enforce archetype match; same-structure reuse across unrelated briefs fails delivery.

## Decision approval queue

1. **Open Question:** Approve ADR-013 license.
2. **Open Question:** Approve Node.js 22 compatibility floor with planned deprecation, or Node.js 24 floor, for ADR-011.
3. **Open Question:** Approve the default correction budget and severity-based extension policy for ADR-014.
4. **Open Question:** Approve state commit/ignore default for ADR-010.
5. **Open Question:** Approve v1 release-host list for ADR-015.

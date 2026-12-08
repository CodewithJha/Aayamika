# Aayamika Product Requirements Document

Status: **Proposed**, except items marked **Confirmed**.

## 1. Problem

**Confirmed.** Coding agents can produce usable websites quickly, but outputs often converge on safe type pairings, centered heroes, rounded cards, predictable gradients, generic motion, and decorative effects. Existing skills already demonstrate strong anti-slop guidance, browser checks, design-system capture, and curated design data. Aayamika is justified only if controlled tests show that its business-led Design DNA, research/resource separation, purposeful 3D, and correction loop improve actual website outputs beyond an ordinary coding agent.

For 3D work, agents also confuse presence with success: a canvas may exist while the scene is invisible, noninteractive, inaccessible, too heavy, or broken on mobile.

## 2. Product outcome

**Confirmed.** Aayamika gives a coding agent a repeatable, evidence-backed process that turns a business brief and repository into a distinctive, implemented, browser-verified website while preserving user control and project compatibility.

## 3. Primary use cases

### UC1 — Greenfield distinctive site

A founder asks an agent to create a launch site with functional 3D. Aayamika infers requirements, proposes divergent directions, records one Design DNA, chooses a compatible stack, implements, and verifies the result.

### UC2 — Existing-site redesign

A developer asks for a stronger visual identity. Aayamika inventories routes, components, tokens, dependencies, and constraints; it preserves the framework and functional behavior while changing the presentation deliberately.

### UC3 — 3D enhancement

A team asks for a product viewer, explorable scene, data object, configurator, or narrative 3D sequence. Aayamika chooses the smallest rendering approach that satisfies the role and verifies loading, interaction, fallback, and performance.

### UC4 — Resource-guided implementation

An agent needs a font, animation pattern, shader, model, or component. Aayamika searches curated metadata, optionally discovers current upstream candidates, verifies license and compatibility, and records the selection before importing code or assets.

### UC5 — Cross-agent continuation

One agent plans and another implements or audits. Both use the same compact state files and canonical skill instructions; no remote coordinator is required.

## 4. Functional requirements

| ID | Requirement | Priority | Status |
|---|---|---:|---|
| FR-01 | Detect project framework, languages, package manager, routes, styling, build/test commands, existing design system, and browser tooling | Must | Confirmed |
| FR-02 | Identify business goal, audience, required pages, content readiness, brand constraints, accessibility needs, and 3D purpose | Must | Confirmed |
| FR-03 | Research multiple creative references, then present meaningfully different directions for greenfield or broad redesign work | Must | Proposed |
| FR-04 | Produce and validate one Design DNA before implementation | Must | Confirmed |
| FR-05 | Produce a complete page/section/content/interaction/asset plan | Must | Confirmed |
| FR-06 | Search the small curated collection and beyond it when coverage is weak; include individual assets as well as libraries | Must | Confirmed |
| FR-07 | Keep creative-reference research separate from later implementation-resource discovery | Must | Confirmed |
| FR-08 | Apply hard safety/license/compatibility gates; ranking weights remain experimental aids | Must | Confirmed |
| FR-09 | Record selected resources with alternatives, evidence, dependency impact, and attribution duties | Must | Confirmed |
| FR-10 | Implement in the existing stack unless a change is justified and approved | Must | Confirmed |
| FR-11 | Use real visible 3D when requested and provide a loading, reduced-motion, and unsupported-device strategy | Must | Confirmed |
| FR-12 | Start the project and inspect it in a real browser at required viewports | Must | Confirmed |
| FR-13 | Check console/page errors, network failures, interactions, overflow, responsive layout, visible 3D, and basic performance | Must | Confirmed |
| FR-14 | Run correction loops with a finite round budget and record outcomes | Must | Confirmed |
| FR-15 | Deliver a QA summary, known limitations, attribution list, and material change summary | Must | Confirmed |
| FR-16 | Degrade gracefully when search, browser automation, or optional scripts are unavailable | Must | Proposed |
| FR-17 | Permit explicit phase handoff through the minimum local state needed for the active mode | Should | Proposed |
| FR-18 | Validate records/state structurally; full JSON Schema 2020-12 compliance requires a conforming validator | Should | Proposed |
| FR-19 | Use fingerprints as diagnostic signals while evaluating rendered-output diversity with people | Should | Proposed |
| FR-20 | Support dry-run discovery and planning without project modification | Should | Proposed |

## 5. Non-functional requirements

| ID | Requirement | Acceptance signal |
|---|---|---|
| NFR-01 Portability | Core instructions use the open Agent Skills subset; host extensions stay in adapters | Canonical fixture works across the release matrix |
| NFR-02 Token efficiency | Progressive disclosure and concise state are mandatory | Only current-phase references are loaded; no registry bulk dump |
| NFR-03 Safety | Scripts do not run untrusted downloads or hidden remote code | Security tests and documented approval gates pass |
| NFR-04 Maintainability | Workflow logic has one canonical source | Adapter diff contains paths/metadata only |
| NFR-05 Performance | Skill adds no runtime service; generated sites receive project-specific budgets | Browser QA reports measured results and deviations |
| NFR-06 Accessibility | Semantic structure, keyboard access, contrast, reduced motion, and 3D alternatives are checked | No blocking accessibility gate remains |
| NFR-07 Reproducibility | State captures decisions, versions, URLs, dates, and QA environment | Another agent can resume from state |
| NFR-08 License traceability | Selected external resources have evidence and obligations | Selection record has no unknown license |
| NFR-09 Failure clarity | Missing capabilities and blockers are reported, not silently skipped | Delivery names incomplete checks |
| NFR-10 Privacy | No Aayamika telemetry or upload is required | Local workflow completes offline except explicit discovery/download |

## 6. Acceptance criteria

### 6.1 Project understanding

- A compact profile, inline or persisted when useful, identifies framework, commands, routes, styling, existing 3D/animation/browser dependencies, constraints, and unknowns.
- The agent cites repository evidence for conclusions.
- Framework migration is absent unless the user approved it.

### 6.2 Design

- Broad design work considers multiple directions; the four-axis difference check is an experimental prompt, not a quality proof.
- The selected DNA connects business goals and audience to composition, typography, content, imagery, interaction, motion, and any 3D.
- The chosen direction includes a named role for 3D and a no-3D rationale when 3D is not useful.
- The design avoids the prohibited anti-slop patterns or documents a deliberate exception.

### 6.3 Discovery and selection

- Discovery begins with metadata and reads source/code only for a shortlist.
- Every selected item has a canonical URL, source type, checked date, license identifier or exact terms link, compatibility, dependencies, performance notes, and attribution requirement.
- Unknown, noncommercial, or no-license resources are rejected for commercial-capable recommendations unless the user explicitly accepts the restriction.
- The selection rejects visually unsuitable resources even when technically compatible and records custom-build versus adaptation reasoning when material.

### 6.4 Implementation

- Existing project commands still run.
- Newly added dependencies are minimal, justified, compatible, and recorded.
- Requested 3D is visibly rendered and connected to content, product function, or storytelling; CSS perspective, static imagery, and decorative animation are labeled accurately.
- Scene composition, camera, lighting/materials, asset provenance, lifecycle/disposal, adaptive quality, mobile/low-power, reduced-motion, and unsupported-WebGL behavior are addressed proportionately.

### 6.5 Browser QA

- Required viewport screenshots are captured **and visually interpreted**; capture alone is not inspection.
- Key user journeys are exercised.
- No uncaught runtime error or failed critical request remains.
- No horizontal overflow or obscured critical control remains.
- 3D visibility and interaction checks pass.
- Performance results include environment and do not claim hardware-independent guarantees.
- QA records browser execution, automated checks, screenshot capture, visual interpretation, interaction/motion, performance, correction, and reinspection separately as pass, fail, blocked, or not-applicable.

### 6.6 Delivery

- The final summary lists material files changed, dependencies, resource attribution, QA evidence, known limitations, and follow-up work.
- Failed or blocked gates are never represented as passed.

## 7. Out-of-scope acceptance

**Confirmed.** A v1 run is still valid without a hosted registry, semantic vector search, an Aayamika API, an MCP server, automatic deployment, or pixel-identical rendering across environments.

## 8. Open questions

1. **Open Question:** What 3–5 brief pilot is sufficient before expanding to the proposed 10–20-brief benchmark?
2. **Open Question:** Which four viewport/device profiles are release defaults?
3. **Open Question:** Should automatic dependency installation be allowed after approval, or should Aayamika only recommend commands?
4. **Open Question:** Is a manual-browser fallback sufficient for release compatibility when an agent lacks browser automation?

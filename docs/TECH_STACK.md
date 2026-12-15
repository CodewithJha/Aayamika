# Aayamika Technology Stack

Status: **Proposed recommendations**. The target website's existing stack remains authoritative.

## 1. First-release stack

| Concern | Recommendation | Why |
|---|---|---|
| Skill format | Open Agent Skills `SKILL.md` + Markdown references | Portable, progressive, readable, no runtime |
| State | Compact JSON files | Native to agents and Node.js; schema-validatable; no parser dependency |
| Registry | JSON Lines (`.jsonl`) | One reviewable record per line; append/change friendly; streamable |
| Contracts | Versioned examples + named structural checks initially | Avoid claiming standards compliance without a conforming validator |
| Local scripts | Optional `.mjs`, standard library first | Useful acceleration, never an activation requirement |
| Local search | Manual/flat-file filters first; scoring only if the pilot needs it | Transparent and sufficient for the initial 15–30 records |
| Browser QA | Host browser capability first; existing Playwright second | Avoids imposing a dependency while retaining real-browser checks |
| Versioning | Semantic Versioning + schema versions | Clear compatibility boundary |
| Distribution | Git repository/skill directory; copy or symlink adapters | Works without a package registry or service |

**Proposed answer:** the first version has **no backend**.

## 2. Node.js support evidence

Research checked **2026-12-08** against [Node.js releases](https://nodejs.org/en/about/previous-releases) and the [Release Working Group schedule](https://github.com/nodejs/Release).

- Node.js 20 reached EOL on 2026-04-30 and must not be a new minimum.
- Node.js 22 is Maintenance LTS until 2027-04-30.
- Node.js 24 is Maintenance LTS until 2028-04-30.
- Node.js 26 is Active LTS until 2027-10-20 and supported until 2029-04-30.
- Upstream says production use should stay on Active or Maintenance LTS.

**Proposed, pending approval:** optional scripts support Node.js 22/24/26 initially, with 22 as the compatibility floor and a documented move to 24 before Node 22 EOL. The core skill has no Node requirement. Node 24 as the floor is a simpler alternative if maintainers prefer a longer support runway over broader compatibility.

## 3. Why no database

At the initial scale of 15–30 reviewed entries, direct file reads are sufficient. Even later small catalogs are easier to inspect, review, diff, fork, and distribute as files.

A database would add migration code, backup semantics, platform installation, corruption recovery, and a second representation for contributions. None improves the core design workflow today.

**Upgrade trigger:** add SQLite only if measured local query latency exceeds the agreed interactive budget, records grow well beyond the planned scale, or maintainers need transactional bulk updates. Prefer SQLite FTS before a server.

> ponytail: JSONL is the database until measurements prove it is not.

## 4. Why no vector database

Registry fields are structured: resource kind, framework, visual tags, purpose, license, dependency count, performance, responsive support, and accessibility. Filtering plus lightweight deterministic relevance order (`search_resources.py`) are explainable; experimental weighted product scoring stays deferred (ADR-004/017). Embeddings would add model/provider variation, index rebuilds, opaque ranking, and distribution size.

**Upgrade trigger:** evaluate local embeddings only after a labeled retrieval benchmark shows lexical retrieval repeatedly misses semantically relevant resources. A hosted vector database remains unjustified unless a hosted registry is separately approved.

## 5. Why no API server

The canonical registry ships with the skill and optional live discovery uses the agent's existing web tools. A server would create uptime, authentication, rate limiting, privacy, hosting, moderation, and version-skew obligations.

**Upgrade trigger:** consider a read-only signed snapshot endpoint only when registry updates must reach users between releases and ordinary repository releases are demonstrably too slow. Static release assets should precede an API.

## 6. Why no MCP server

Agent Skills already provide instructions, resources, and scripts. Host agents already expose file, shell, search, and browser capabilities. Wrapping local registry search in MCP would add process management and client configuration without adding a unique capability.

**Upgrade trigger:** an MCP integration may be a separate future adapter if users need remote organization-owned catalogs or authenticated design systems. It must not replace the portable skill.

## 7. Target website technology policy

**Confirmed.** Analyze before changing. Use this decision order:

1. Existing project capability.
2. Browser-native CSS, SVG, Canvas, Web Animations, or WebGL.
3. Already-installed dependency.
4. Small compatible dependency with explicit justification.
5. Framework change only after user approval.

### 7.1 3D choices

| Context | Preferred choice | Trade-offs |
|---|---|---|
| Existing React project with scene complexity | Three.js + React Three Fiber; Drei only for used helpers | Strong composition and ecosystem; must match React/R3F major versions |
| Existing non-React or minimal project | Three.js directly | Framework-neutral and full control; more lifecycle code |
| Small shader/background effect | Native WebGL or a small existing renderer such as OGL, if already present | Lower footprint; less ecosystem and tooling |
| User-authored Spline scene | Spline viewer/runtime using the exact exported scene | Fast authoring; proprietary editor/export workflow and attribution/terms must be verified |
| Static 3D-like decoration | CSS/SVG only when real 3D was not requested | Cheap and accessible; does not satisfy a real-3D requirement |

**Proposed.** Prefer glTF/GLB for runtime model delivery. Compress geometry/textures only after visual inspection and retain attribution beside source metadata.

Selection of a renderer is only one decision. A real 3D plan also covers scene composition, lighting/materials, camera, acquisition of **existing** models/textures/helpers (ADR-017 forbids newly authored procedural product meshes/shaders), interaction, lazy loading/compression, renderer teardown and GPU disposal, adaptive DPR/LOD or demand rendering, low-power/mobile behavior, reduced motion, and visible fallbacks. On resource miss, revise the plan. Do not add 3D where static imagery, CSS, SVG, or ordinary animation communicates the idea better.

### 7.2 Animation choices

| Need | First choice | Escalation |
|---|---|---|
| Hover/focus/simple reveal | CSS/Web Animations | Motion when state/gesture orchestration benefits |
| React layout/gesture motion | Existing Motion dependency or Motion | GSAP for complex timeline/scroll/SVG requirements |
| Framework-neutral sequenced timeline | GSAP after license review | Custom RAF only for specialized rendering loops |
| Smooth scrolling | Native scrolling | Lenis only for a clear experience need; preserve reduced motion and nested scrolling |
| 3D animation | Renderer loop integrated with one scheduler | Avoid multiple independent RAF loops |

GSAP is free for ordinary commercial website use under its current standard license but is not OSI open source and restricts competing visual animation builders. Motion and Lenis are MIT-licensed. Verify terms at selection time; registry metadata is not legal advice.

### 7.3 Fonts

**Proposed.** Prefer open-source families with explicit per-family license evidence. Self-host only the needed weights/subsets when privacy, offline use, or predictable versioning matters. Variable fonts can reduce family file count but must be measured, not assumed smaller.

### 7.4 Greenfield default

**Proposed.** If the user has no framework requirement:

- Start with the smallest stack that supports the site.
- Use semantic HTML/CSS/JavaScript for content-first sites.
- Use Vite + React + TypeScript when component state, React-specific resources, or R3F materially reduce work.
- Add Three.js/R3F only when the approved 3D plan requires it.
- Do not add a CMS, server framework, Tailwind, animation library, or component system by default.

## 8. Browser QA tooling

1. Use the coding host's browser automation when available.
2. Reuse an existing Playwright installation and project conventions.
3. Ask before adding Playwright if automated QA is required and absent.
4. Otherwise guide manual browser checks and mark automation-dependent gates blocked.

Visual baselines are environment-specific. Pin browser/OS/container for regression tests; an ad hoc local screenshot is evidence, not a universal golden image. Browser execution, screenshot capture, and visual interpretation are separate capabilities. A host that can automate or capture but cannot pass images to a vision-capable model requires human inspection.

## 9. Validation contract

Node's standard library can parse JSON and enforce custom required fields, enums, dates, and URL schemes. It does **not** provide a JSON Schema 2020-12 validator. Therefore:

- **Proposed:** call initial checks “structural validation.”
- **Open Question:** adopt a conforming schema dependency only if interoperability or contributor tooling needs full JSON Schema semantics.

## 10. Alternatives rejected for v1

| Alternative | Reason deferred |
|---|---|
| PostgreSQL/hosted DB | No shared transactional workload |
| Elasticsearch/Meilisearch | Registry scale and query shape do not justify a service |
| Pinecone/Weaviate/embedding pipeline | No proven semantic retrieval failure |
| Next.js service for registry | Static files and releases solve distribution |
| Python + package dependencies | Adds a second ecosystem and install burden for web-focused users |
| TypeScript scripts | Requires a build/runtime dependency; `.mjs` is sufficient |
| Bundled Chromium | Large, platform-specific, and duplicates host/browser tooling |
| Vendored third-party component source | Creates license, update, and redistribution burden |

## 11. Open questions

1. **Open Question:** Approve Node.js 22 compatibility floor with a planned 24-floor transition, or use Node.js 24 immediately?
2. **Open Question:** Should Playwright be an optional development dependency of Aayamika's own test suite while remaining optional for users?
3. **Open Question:** Should greenfield non-React sites be a v1 compatibility fixture?
4. **Open Question:** Is Apache-2.0 approved for Aayamika-authored content?

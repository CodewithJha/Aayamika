# Aayamika Project Specification

Status: **Proposed foundation**  
Decision vocabulary: **Confirmed** = fixed by the product brief; **Proposed** = recommended and reversible; **Open Question** = requires maintainer approval.

## 1. Product definition

**Confirmed.** Aayamika is an open-source, agent-agnostic **Agent Skill** that guides coding agents to research, design, implement, inspect, and refine distinctive high-quality websites, including meaningful 3D when it serves the brief. It is not a template generator, component library, hosted service, model, or MCP server.

The skill operates inside a user's existing coding-agent session. It reads the project, produces a project-specific design direction, discovers and evaluates resources, changes the project using compatible technologies, and verifies the result in a real browser.

### Product promise

Given the same industry twice, Aayamika should be capable of producing two coherent websites whose visual identities, compositions, typography, 3D roles, and motion languages are materially different—not merely recolored variants.

When 3D is requested, the delivered page must contain visible, functional, browser-rendered 3D that serves a defined product or narrative role. A gradient, static render, faux perspective, or unused canvas does not satisfy this requirement.

## 2. Users and contexts

**Confirmed.**

- Developers using Claude Code, Codex, Cursor, OpenCode, or another Agent Skills-compatible coding agent.
- Designers and founders collaborating with a coding agent on greenfield sites.
- Teams improving an existing site without replacing its framework or design system unnecessarily.
- Open-source contributors maintaining resource metadata, compatibility notes, and QA fixtures.

## 3. Goals

**Confirmed.**

1. Understand the business, audience, content, constraints, and existing repository before proposing a design.
2. Generate a documented Design DNA that creates coherent visual identity and deliberate variation.
3. Research design references before committing to a direction, using them as influences rather than layouts to copy.
4. Turn business objectives, audience, content, and brand constraints into a coherent Design DNA and site plan.
5. Discover implementation resources only after the direction is selected.
6. Evaluate candidates for visual fit, licensing, dependency cost, performance, responsiveness, accessibility, and maintenance.
7. Preserve the existing framework and conventions unless a change is justified and approved.
8. Implement using technologies compatible with the target project.
9. Inspect the running result in a real browser and iterate until blocking acceptance gates pass or are explicitly reported blocked.
10. Keep context economical through progressive disclosure and only the state the current mode needs.
11. Remain portable: no specific model vendor, MCP server, database, hosted service, or Node.js runtime is required for the core instructions.

## 4. Non-goals

**Confirmed.**

- Generating a library of interchangeable page templates.
- Shipping a runtime UI or 3D component package.
- Training or fine-tuning a model.
- Running an always-on backend, crawler, vector database, orchestration service, or telemetry service.
- Replacing Figma, Blender, Spline, or general-purpose browser automation.
- Guaranteeing legal compliance; Aayamika records evidence and flags uncertainty but is not legal advice.
- Guaranteeing identical visuals across GPUs, browsers, and operating systems.
- Automatically publishing, deploying, purchasing assets, or accepting licenses without user approval.
- Bundling third-party components or assets merely because they are linked in a registry.

## 5. Core requirements

### 5.1 Required lifecycle

**Confirmed.** Every **full website delivery** follows these stages:

1. Requirements and business understanding.
2. Repository and technology analysis.
3. Early creative reference research.
4. Multiple visual-direction proposals and Design DNA selection.
5. Complete site plan.
6. Implementation-resource discovery and selection.
7. Compatible implementation.
8. Real-browser execution, visual interpretation, interaction inspection, and correction.
9. Delivery with QA, attribution, and blocked-check disclosure.

**Confirmed.** Focused modes—existing redesign, 3D enhancement, visual audit, and planning-only—reuse valid existing decisions and run only applicable stages. Small tasks do not create five state files or perform full-site research.

### 5.2 Architectural constraints

**Confirmed.**

- One primary skill with modular references and optional local scripts, schemas, and curated registries.
- Agent Skills filesystem conventions are the canonical packaging model.
- Free and open-source resources are preferred.
- Registry quality and verified metadata take precedence over item count.
- Existing project analysis precedes dependency or framework changes.
- Selected resources are verified at their upstream source before use.
- Browser QA is part of the workflow, not an optional final suggestion.

**Proposed.** The first release is local-only and dependency-light. The initial vertical slice uses a hand-reviewed collection of roughly 15–30 references/resources and can be followed manually. Optional scripts may later accelerate validation or search; they must not be required to activate the skill. Browser control uses the host agent's browser capability or existing project tooling. There is no Aayamika runtime service.

> ponytail: direct reads are sufficient for the initial 15–30 entries; consider scripted search or SQLite only after measured retrieval friction.

## 6. Success measures

**Proposed.**

| Area | Initial measure |
|---|---|
| Workflow completion | A vertical-slice fixture reaches browser-corrected delivery with only mode-required state and a QA summary |
| Project preservation | No framework migration or dependency addition occurs without recorded justification |
| 3D validity | Requested 3D is visible, interactive or functionally animated, and has a fallback |
| QA | No uncaught page errors, broken key interactions, horizontal overflow, or missing critical content at required viewports |
| Resource safety | Every selected external item has source URL, checked date, license evidence, and dependency notes |
| Diversity | Blind reviewers find materially different rendered outputs; fingerprint data is diagnostic only |
| Portability | Core fixture passes on each claimed host without changing canonical workflow content |
| Token economy | The primary `SKILL.md` remains under the Agent Skills recommendation and only phase-relevant references are loaded |

## 7. Operating principles

**Proposed.**

- **Evidence before aesthetics:** claims about libraries, licenses, and browser behavior point to current upstream evidence.
- **Research before direction; direction before components:** references inform Design DNA without being copied; implementation resources then serve the selected direction.
- **Metadata before source:** rank summaries first; inspect or download code only for shortlisted candidates.
- **One rendering strategy:** avoid multiple competing WebGL runtimes or animation loops unless necessary.
- **Visible fallbacks:** preserve meaning when WebGL, motion, or high-end GPU capability is unavailable.
- **User-controlled writes:** the agent explains high-impact changes and follows the host's approval model.
- **Bounded effort, not false passes:** a configurable round budget may stop work, but unresolved blocker/high defects remain failed or blocked.

## 8. Open-source distribution

**Proposed.**

- Canonical distribution is a portable skill directory plus repository documentation.
- Installers or agent-specific adapters copy or link the same canonical files; they must not fork workflow logic.
- The first release links to third-party assets and components instead of redistributing them.
- Releases use semantic versioning. Registry-only corrections may be patch releases; schema or workflow compatibility changes require minor or major releases as described in `AGENT_COMPATIBILITY.md`.
- Contributions require source evidence, license evidence, a checked date, and registry validation.
- Security-sensitive scripts must be inspectable, use allowlisted domains where practical, avoid shell interpolation, verify downloads when hashes exist, and never execute downloaded code automatically.

## 9. License recommendation

**Proposed.** Use Apache-2.0 for Aayamika-authored skill instructions, scripts, schemas, registries, tests, and documentation in the first release. It is permissive and adds an explicit patent grant, but requires preserving license and NOTICE material. MIT is a simpler alternative with no explicit patent grant. Third-party resources retain their own licenses and are not relicensed by Aayamika.

**Open Question.** Maintainers must approve Apache-2.0 versus MIT before the first public release.

## 10. Product boundaries requiring approval

**Open Questions.**

1. Should optional scripts support Node.js 22 (Maintenance LTS until 2027-04-30) or set Node.js 24 as the floor? Node.js 20 is EOL and is not a candidate.
2. Which agents are release-blocking for v1: Claude Code, Codex, Cursor, and OpenCode, or a smaller initial set?
3. May the skill install a missing browser-testing dependency after explicit approval, or must it always fall back to manual QA?
4. Should Aayamika support non-React greenfield implementations as a v1 release gate or only preserve them when encountered?
5. Is Apache-2.0 the approved project license?

# Aayamika Roadmap

Status: **Proposed phases**. Dates are intentionally omitted until maintainers approve scope and capacity.

## Guiding priority

Prove the local Agent Skill workflow end to end before scaling catalogs or adding integrations. A smaller verified registry and a working correction loop are more valuable than 1,000 unverified links.

## Phase 0 — Foundation documentation

Priority: P0  
Dependencies: none

Deliverables:

- product specification and PRD;
- architecture and technology decisions;
- Design DNA and registry contracts;
- browser QA, token, compatibility, testing, risk, and research documentation;
- implementation plan without execution.

Completion:

- all required documents exist;
- decisions are labeled;
- unresolved approvals are consolidated;
- no implementation modules or dependencies are added.

## Phase 1 — Minimal vertical-slice experiment

Priority: P0  
Dependencies: documentation approval sufficient to run a **private** experiment (not public-release approvals)

Deliverables:

- smallest portable Agent Skill/routing instructions;
- project understanding and early creative-reference research;
- business-led Design DNA and a complete small-site plan;
- a hand-reviewed 15–30-item resource/reference collection;
- one website implemented in its existing/appropriate stack;
- real-browser visual inspection and correction (manual interpretation allowed);
- control-versus-Aayamika pair under `TESTING_STRATEGY.md` §6.1.

Completion:

- one pair is compared; material gain continues the work, absence revises or stops — this is not general-effectiveness proof;
- browser evidence distinguishes capture from visual interpretation;
- requested 3D is functional, or no-3D is justified;
- only mode-required state exists; all five state files, Node validators, outbound license, and host matrix are not required;
- no advanced scoring, fingerprint utility, extensive schema, large catalog, or cross-agent integration was required first.

## Phase 2 — Stabilize the proven workflow

Priority: P0  
Dependencies: Phase 1 evidence

Deliverables:

- trim/refine skill routing and phase references from observed friction;
- lightweight **mode-required** state for full creation, redesign, 3D enhancement, visual audit, and planning-only (focused modes do not write all five files);
- explicit safety, license, attribution, and third-party-code gates during the run;
- deterministic checks only where repeated manual failure justifies them (optional automation, not a private-experiment gate);
- additional greenfield/redesign/no-3D vertical slices.

Completion:

- repeat runs preserve project/user changes and resume without repeated analysis;
- missing browser/image/WebGL capabilities are reported accurately;
- the small collection retrieves useful resources or documented live search fills gaps.

## Phase 3 — Calibrate output benchmark

Priority: P0  
Dependencies: stable Phase 2 workflow

Deliverables:

- 3–5 brief pilot comparing the same agent with and without Aayamika under `TESTING_STRATEGY.md` §6.1;
- blind pairwise rendered-output review where practical;
- greenfield, redesign, same-industry, different-industry, functional-3D, and unnecessary-3D cases as the small set allows;
- measurements for output quality, business fit, diversity (diagnostic counts only), function, 3D, responsive/a11y/performance, tokens, time, retrieval, and corrections.

Completion:

- candidate success thresholds for a later 10–20-brief set are calibrated from evidence;
- DNA fingerprints remain diagnostic rather than originality proof or a small-n pass/fail bar;
- the product claim is narrowed or stopped if output gains are not material.

## Phase 4 — Cursor-first public-capable release candidate

Priority: P0  
Dependencies: positive pilot evidence **and** publication/policy approvals (`IMPLEMENTATION_PLAN.md` §0–1)

This is the first **public-release** bar, not a second private experiment. Private Phase 1/3 work does not wait on this list.

Deliverables:

- canonical open-standard skill;
- only references/state contracts/utilities demonstrated useful;
- official install notes and fixture tests for **Cursor** (other hosts are Phase 5);
- expanded 10–20 brief benchmark after workflow stability, using calibrated diversity/output criteria;
- security/license/NOTICE review;
- pinned-environment browser QA fixtures (critical defects never marked pass).

Completion:

- Cursor advertised capabilities are experimentally verified and dated;
- no Node requirement for core activation;
- no unresolved critical browser, security, license, or undisclosed benchmark claim.

## Phase 5 — Additional hosts and public distribution

Priority: P1  
Dependencies: Phase 4 Cursor-first candidate is stable

Does not repeat Phase 4 security/browser/license work unless those artifacts changed. Adds portability and the distribution matrix.

Deliverables:

- verified adapters for additional approved release hosts;
- invocation and resume fixtures on those hosts;
- contributor and registry-maintenance workflow;
- public distribution of the release candidate.

Completion:

- release matrix for advertised hosts passes;
- canonical workflow content is not duplicated in adapters;
- NOTICE/license review still current;
- install/uninstall instructions are reversible.

## Phase 6 — Registry growth and maintenance

Priority: P1  
Dependencies: stable schema and contribution review

Deliverables:

- grow in reviewed batches: 100 → 250 → 500 → 1000 maximum target;
- stale/link/license review reports;
- coverage analysis by stack, purpose, visual language, script, and 3D role;
- contributor review templates.

Completion:

- quality sampling remains above the agreed threshold;
- stale records are visible and reviewed;
- retrieval benchmarks improve or remain stable;
- growth stops when marginal records reduce quality.

## Phase 7 — Evidence-led optional enhancements

Priority: P2  
Dependencies: measured need

Candidates:

- signed static registry snapshots between releases;
- additional agent adapters;
- more language/script coverage;
- optional SQLite FTS if file search fails measured budgets;
- optional authenticated organization registry adapter;
- additional browser/device tiers.

Explicitly not pre-approved:

- hosted API, vector database, MCP server, crawler fleet, user accounts, telemetry, learned ranker, or automatic deployment.

Each requires an ADR with measured evidence and an owner.

## Milestone map

| Milestone | Includes | User-visible value |
|---|---|---|
| M0 Documented | Phase 0 | Reviewable product foundation |
| M1 Prove the loop | Phase 1 | One browser-corrected vertical slice and control comparison |
| M2 Stabilize | Phase 2 | Repeatable, safe, lightweight modes |
| M3 Validate value | Phase 3 | Pilot evidence of better rendered websites |
| M4 Release on Cursor | Phase 4 | Public-capable Cursor candidate with security and browser QA |
| M5 Expand portability | Phase 5 | Additional hosts and public distribution |
| M6 Curate by need | Phase 6 | Evidence-led registry coverage |

## Open questions

1. **Open Question:** Which agents define M5?
2. **Open Question:** Is non-React Three.js a Phase 4 release gate?
3. **Open Question:** Which 15–30 records are sufficient for the first experiment, and what measured gap justifies growth?
4. **Open Question:** Who owns license and staleness review after release?

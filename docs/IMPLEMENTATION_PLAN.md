# Aayamika Implementation Plan

Status: **Proposed plan — DO NOT EXECUTE from this documentation task.**

This plan is local-first and product-validation-first. It is documentation only and is not authorization to implement.

## Authoritative implementation sequence

1. **Approve a private experiment:** confirm permission to implement one small fixture and use current Cursor/browser capabilities. Public license, broad host matrix, Node floor, ranking weights, and large-schema choices are not prerequisites.
2. **Build the smallest portable skill slice:** minimal routing instructions only; no optional utility unless the run cannot proceed without it.
3. **Run one end-to-end website:** understand project/business → research creative references → create Design DNA → plan → use ~15–30 curated/live-discovered resources → implement → inspect in a real browser → visually interpret → correct → reinspect. Persist only mode-required state; do not create all five state files unless the full-website mode needs them.
4. **Run the control:** independent clean workspace, fresh agent session, matching model/tool access, comparable effort budget, no Aayamika. Log environment differences, preserve browser evidence, and document nondeterminism per `TESTING_STRATEGY.md` §6.1.
5. **Decide whether to continue:** compare that pair on rendered output, business fit, function, 3D where applicable, responsiveness, accessibility, performance, tokens, time, retrieval, and corrections. One pair does not prove general effectiveness; stop or revise if this experiment shows no material value.
6. **Stabilize only observed needs:** add focused references, lightweight (mode-required) state, deterministic checks, or retrieval aids only where the slice exposed repeated failure.
7. **Pilot and calibrate:** 3–5 controlled briefs spanning greenfield/redesign/3D/no-3D under the same protocol; treat diversity numbers as diagnostics. Expand toward 10–20 and calibrated acceptance only after stability.
8. **Harden for public release, then expand portability:** security/license review and Cursor fixtures are public-release obligations, not private-experiment prerequisites; then approved hosts and evidence-led registry growth.

Advanced scoring, fingerprint utilities, comprehensive schemas, large catalogs, hosted services, and broad integrations are not prerequisites.

## Candidate backlog and approval gates

The numbered items below are pulled into the authoritative sequence only when its evidence gate calls for them. Their listed dependencies describe technical ordering, not permission or a requirement to build all items.

## 0. Publication and policy approvals

Dependencies: documentation review

Tasks:

1. Approve project license before public distribution.
2. Approve Node.js floor only if optional scripts prove useful.
3. Approve release-blocking agents after Cursor validation.
4. Approve `.aayamika/` commit/ignore policy before persisting sensitive/generated state.
5. Approve browser dependency and correction-budget policies if host capabilities are insufficient.
6. Approve scoring weights only if gate + human shortlist retrieval proves inadequate.

Completion:

- each item is recorded as Confirmed in `DECISIONS.md`;
- contradictory docs are updated;
- implementation scope is explicitly authorized.

## 1. Establish repository governance before public release

Dependencies: positive vertical-slice evidence and publication decision

Tasks:

- initialize version control if not already done;
- add approved `LICENSE`, `NOTICE` policy, contribution guide, code of conduct if desired, security policy, and README;
- document conventional commits, semantic versioning, review expectations, and third-party evidence requirements;
- define release and schema version sources.

Completion:

- license scanner recognizes the approved outbound license;
- contribution checklist includes registry evidence;
- no third-party content is bundled.

## 2. Create the minimal canonical skill entry

Dependencies: private experiment approval; governance only before publication

Tasks:

- author portable `SKILL.md`;
- include trigger boundaries, concise phase routing, safety rules, and completion gate;
- exclude host-specific fields and optional tool assumptions;
- add a static format/size check.

Completion:

- validates against the open Agent Skills specification;
- directory/name/description constraints pass;
- file is under 500 lines and agreed token budget;
- positive/negative trigger review passes manually.

## 3. Add only references proven necessary

Dependencies: friction observed in the vertical slice

Tasks:

- add a focused reference only when keeping the material in `SKILL.md` would be repetitive or too large;
- add licensing and delivery references only if engine docs would otherwise duplicate them;
- include explicit inputs, outputs, stop conditions, and failure paths;
- cross-link from `SKILL.md` without duplicating long content.

Completion:

- every engine can be followed independently from its declared inputs;
- no requirement exists only in an adapter;
- documentation self-review finds no placeholders or contradictory gates.

## 4. Define lightweight contracts and examples if needed

Dependencies: handoff/validation failures observed across repeated slices

Tasks:

- define only mode-required state/resource contracts;
- define enums, required fields, versions, max lengths, URI/date formats, and extension policy;
- create one reviewed example per state and registry family.

Completion:

- valid examples pass;
- malformed, oversized, secret-bearing, and unknown-license fixtures fail as intended;
- structural compatibility policy is documented; no JSON Schema 2020-12 compliance is claimed without a conforming validator.

## 5. Implement an optional minimal structural validator

Dependencies: repeated contract errors justify automation and a Node floor is approved

Tasks:

- write one Node `.mjs` validation entry point using standard library first;
- validate JSON/JSONL syntax, required fields, enums, dates, duplicate IDs, URL schemes, and cross-file references;
- produce concise human and machine-readable output;
- add `node:test` checks.

Completion:

- works on macOS, Linux, and Windows for the approved Node version;
- no runtime package dependency;
- malicious path/URL fixtures fail safely;
- exit codes and error locations are deterministic.

## 6. Implement local registry search only if direct retrieval fails

Dependencies: labeled retrieval evidence from the small collection

Tasks:

- parse compact query/filter input;
- apply hard gates;
- calculate weighted scores and freshness penalties;
- diversity-rerank candidates;
- output summaries and evidence pointers;
- add golden query fixtures.

Completion:

- all scoring dimensions are explainable;
- unknown license cannot rank;
- default queries complete within the approved local latency budget on 1,000 synthetic records;
- golden tests assert acceptable top sets.

## 7. Implement Design DNA comparison only as a diagnostic

Dependencies: rendered-output pilot shows unexplained convergence

Tasks:

- validate fingerprint vocabulary;
- compute categorical overlap;
- report repeated tuples and source concentration;
- add five same-industry fixture directions.

Completion:

- fingerprint diagnostics from `DESIGN_SYSTEM.md` are reproducible; numeric bars are not pass/fail on the 3–5-brief pilot;
- output explains failed axes;
- no embeddings or learned model are required.

## 8. Seed the first reviewed collection

Dependencies: vertical-slice needs; no search/scoring utility required

Tasks:

- begin with roughly 15–30 records sufficient for the first experiment;
- prioritize official Agent Skills-compatible resources, Three.js/R3F/Drei, open 3D assets, fonts, animation, and high-quality study references;
- verify every license and checked date;
- avoid redistributing third-party payloads.

Completion:

- all records validate;
- coverage report shows resource/stack/license/3D-role distribution;
- manual sample review finds no unsupported claim;
- golden retrieval passes.

## 9. Build additional fixtures after the first slice

Dependencies: positive first-slice evidence

Tasks:

- create plain web, React, existing-design-system, and constrained-mobile fixtures;
- run Project Understanding, Design Identity, Planning, Discovery, and Selection;
- review state compactness and resumption.

Completion:

- each fixture produces only mode-required state (not all five files by default);
- framework preservation is visible;
- directions are reviewed for business fit; fingerprint counts are diagnostic until the calibrated benchmark;
- no project implementation occurs in planning-only mode.

## 10. Add browser QA fixtures from observed failure modes

Dependencies: first real browser correction loop

Tasks:

- choose host browser and optional Playwright policy;
- create responsive, console-error, asset-failure, no-WebGL, reduced-motion, interaction, and context-leak fixtures;
- define artifact paths and QA state output;
- pin the visual-regression environment.

Completion:

- each deliberate defect is detected;
- stable states compare consistently in the pinned environment;
- WebGL/headless limitations are reported;
- blocked capability is not marked pass.

## 11. Run the controlled pilot

Dependencies: stable vertical slice and control procedure in `TESTING_STRATEGY.md` §6.1

Tasks:

- for each of 3–5 briefs (greenfield, redesign, functional 3D, unnecessary-3D), run control and Aayamika in independent clean workspaces and fresh sessions with matching model/tools and comparable budgets;
- log environment differences, preserve browser evidence, and document nondeterminism; do not treat one pair as general proof;
- verify dependency reasoning, loading/fallback, responsive behavior, accessibility, and performance evidence;
- use blind pairwise rendered-output review where practical and record configurable correction rounds.

Completion:

- requested 3D is visible and functional, or no-3D is justified;
- browser evidence exists (manual interpretation allowed; automation not required for this pilot);
- no unrelated framework migration occurs;
- delivery lists attribution and known limitations;
- diversity metrics are logged as diagnostics, not used as numeric pass/fail.

## 12. Verify agent adapters after Cursor

Dependencies: positive pilot evidence and approved release-host list

Tasks:

- author minimal installation/invocation docs for each approved host;
- run discovery, explicit invocation, phase loading, scripts, state, resume, and browser behavior;
- record host version/date and limitations;
- add optional UI metadata only where it does not affect correctness.

Completion:

- release matrix passes;
- canonical workflow files are identical across installations;
- missing capabilities degrade as documented.

## 13. Security and licensing review

Dependencies: positive pilot evidence; required before **public** release, not before the private experiment

Tasks:

- review scripts, remote-content handling, package guidance, path safety, archives/downloads if any, secrets, and registry licenses;
- generate NOTICE/attribution artifacts as required;
- verify no third-party content was accidentally vendored.

Completion:

- no unresolved high-severity issue;
- license/NOTICE checks pass;
- risk register is updated with residual limitations.

## 14. Public release candidate

Dependencies: Steps 1 and 13 (publication policy, security/license); Cursor verification; calibrated claims or disclosed failures

Tasks:

- run **public** release gates in `TESTING_STRATEGY.md` §12.2 (not the private-experiment gate);
- freeze schemas and registry snapshot;
- write changelog, install/uninstall/upgrade notes, and support matrix;
- tag a prerelease for maintainer testing.

Completion:

- static, unit, integration, browser, compatibility, security, and license gates pass;
- diversity/benchmark claims use calibrated criteria or are disclosed as unproven;
- all public-release-blocking open questions are resolved;
- rollback/uninstall is documented.

Private-experiment completion does not require this step.

## 15. Grow registry only from measured gaps

Dependencies: stable release candidate

Tasks:

- add small reviewed batches sized to a documented retrieval gap;
- run coverage, retrieval, freshness, and quality sampling;
- recruit explicit maintainers for license/registry areas;
- stop at the quality ceiling, not the numerical target.

Completion per batch:

- schema and retrieval tests pass;
- stale/duplicate/license issues are resolved;
- benchmark quality does not regress;
- records remain maintainable within the review cadence.

## Dependency summary

```mermaid
flowchart LR
    A[Private experiment approval] --> S[Minimal skill]
    S --> V[One end-to-end vertical slice]
    V --> C[Same-agent control]
    C --> D{Material output gain?}
    D -->|No| R[Revise or stop]
    D -->|Yes| ST[Stabilize observed needs]
    ST --> P[3–5 brief pilot]
    P --> H[Public-release security and Cursor hardening]
    H --> RC[Public release candidate]
    RC --> SCALE[Evidence-led hosts and registry growth]
```

## Explicit non-tasks

- Do not build a backend, database, vector index, MCP server, crawler, account system, telemetry, deployment pipeline, or model.
- Do not create empty directories/files for future phases.
- Do not bundle third-party components/assets as seed content.
- Do not publish until license and release-host approvals exist.

## Open approval checklist

- [ ] Project license
- [ ] Node.js minimum, only if optional scripts are retained
- [ ] v1 agent matrix after Cursor validation
- [ ] state commit policy
- [ ] default viewport matrix
- [ ] browser dependency policy
- [ ] correction-budget policy
- [ ] ranking weights, only if pilot retrieval needs scoring
- [ ] initial 15–30-item collection and growth trigger
- [ ] registry/license maintenance owners

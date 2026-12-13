# Aayamika Testing Strategy

Status: **Proposed** overall testing strategy. Isolation, identical frozen briefs, fixture-contract scoring, and measurement honesty (unavailable = `blocked`, never a number) are **Confirmed** by Phases 1–3. The 10–20-brief acceptance bar is **Proposed** (protocol in `benchmarks/phase3-refine/`; **not executed**). Phase 4 is not started.

## 1. Testing goals

Tests must prove that Aayamika:

- activates for the right work and avoids unrelated tasks;
- preserves project constraints;
- produces valid, resumable state;
- retrieves useful, legal, compatible resources;
- generates materially varied design directions;
- implements functional 3D when requested;
- detects browser defects and corrects them;
- behaves consistently across supported agents.

The primary claim is better **website output**, not merely completion of a workflow or production of valid state.

## 2. Test pyramid

### 2.1 Deterministic engineering tests

Fast, deterministic checks for:

- `SKILL.md` frontmatter and size;
- JSON/JSONL syntax and named structural contracts; full JSON Schema compliance only if a conforming validator is adopted;
- every JSONL record;
- IDs, aliases, required evidence, dates, URLs, and enumerations;
- hard gates and any experimentally retained ranking parameters;
- DNA fingerprint overlap as a diagnostic;
- QA status aggregation;
- safe path/URL handling in scripts.

Use the smallest available mechanism. Optional Node scripts may use `node:test`; the skill workflow itself remains usable without Node.

### 2.2 Integration tests

Run engine slices against fixtures:

- detect framework, package manager, commands, routes, and existing dependencies;
- write and resume state;
- retrieve expected candidates from a small registry fixture;
- reject unknown or incompatible licenses;
- plan and select a 3D strategy compatible with each fixture;
- preserve unrelated files and existing conventions;
- report missing capabilities accurately.

### 2.3 End-to-end workflow tests

Representative projects:

1. plain HTML/CSS/JS site;
2. Vite + React site;
3. React site with R3F;
4. non-React Three.js site;
5. existing design-system site;
6. deliberately broken responsive/console/WebGL fixture.

Each workflow starts from a fixed brief and ends with state plus QA evidence. Human review remains required for visual quality and business fit.

## 3. Skill trigger tests

**Proposed.** Maintain positive and negative prompt sets.

Positive:

- build/redesign a distinctive website;
- add functional web 3D;
- develop Design DNA and implement it;
- visually inspect and iterate a site.

Negative:

- backend API work;
- generic 3D modeling outside a website;
- one-line CSS bug;
- find a single package version;
- deploy an already-finished app only.

Measure correct activation across supported hosts. Descriptions may be adjusted without changing workflow content.

## 4. Registry tests

Blocking:

- schema valid;
- unique ID;
- official upstream/source URL;
- valid checked date;
- license evidence present;
- commercial-use and redistribution values explicit;
- no secrets or local paths;
- no prohibited vendored payload.

Advisory:

- stale evidence;
- unreachable URL;
- weak accessibility/performance notes;
- possible duplicate;
- inactive maintenance.

Link failures do not automatically delete records because upstream outages and redirects require review.

## 5. Ranking tests

Golden queries include:

- React product viewer, OSS-only, low dependency cost;
- non-React ambient 3D with mobile fallback;
- editorial serif font with OFL and Devanagari support;
- reduced-motion-safe React animation;
- CC0 HDRI under a size budget;
- no-WebGL content-first direction.

Tests assert hard exclusions and acceptable top sets rather than brittle exact total ordering. Score explanations must identify active weights and penalties.

## 6. Controlled output benchmark

Compare the **same coding agent without Aayamika versus with Aayamika**. The protocol is repeatable; one successful pair does not prove general effectiveness. **Five pairs still do not.**

### 6.1 Control-versus-Aayamika protocol

**Confirmed** (Phases 1–3). For each brief, run both treatments with:

- **Identical frozen briefs** — copy the same `briefs/NN-*.md` bytes into both workspaces **before** either session. Hash both copies. Brand, product, and named features stay frozen. A renamed maison is a different brief: invalid pair (`benchmarks/phase3-refine/protocol.md` §2). Phase 3 recovered drifted names that matched each other; that is not allowed on the calibrated set.
- **Independent clean workspaces** (separate clones/worktrees; no shared generated files, caches, or `.aayamika/` state).
- **Fresh agent sessions** (no prior conversation, memory, or plan from the other treatment or another brief).
- **Matching model and tool access** (same model/version, same browser/search/shell/file tools; do not give one side extra capabilities).
- **Comparable effort budgets** (same time/token/correction-round ceiling; stop both when the budget is reached). If a remaining round exists and an unresolved **blocker** or **high** is not a documented host limit, that round **must** be spent on it. The budget never mints a `pass`.
- **Fixture feature contract on redesigns** — independent copies of the named fixture; record fixture hashes. **On-disk fixture wins** for stack and features if the brief’s marketing copy disagrees. Score preservation against the fixture. Phase 3 brief 05 queue copy vs metrics fixture: scored on the fixture.
- **Logged environment differences** (OS, browser, headed/headless, GPU/WebGL, network, host version, any unavoidable deviation).
- **Preserved browser evidence** (screenshots, QA records, and visual-interpretation notes kept per treatment; capture is not inspection).
- **Documented nondeterminism** (agent/LLM variance, layout/font/WebGL flakiness, live-web discovery). Do not treat a single-run win as a durable result; note when a rerun would be required to interpret noise.

Hold the brief and starting repository constant. Record every deviation from the protocol.

### 6.2 Sample sizes and claims

**Pilot (done, calibration only).** A 3–5 brief pilot stabilizes the workflow and calibrates measurement. Phase 3 ran five pairs (2026-12-13): `benchmarks/phase3/`. It does **not** accept a general-effectiveness claim. Leave that evidence in place.

**Calibrated bar (Proposed, not executed).** After stability, expand toward roughly 10–20 briefs covering multiple businesses in one industry, different industries, greenfield work, redesigns, functional 3D, and cases where 3D is unnecessary. Protocol and empty scorecard: `benchmarks/phase3-refine/`. Thresholds for that larger set are acceptance criteria **only after it is run**. Do not treat Phase 3 scores as that bar. Do not run it from this documentation task.

Measure visual quality, business relevance, design diversity, functional correctness, 3D quality, responsiveness, accessibility, performance, tokens, elapsed time, retrieval effectiveness, and correction rounds.

**Measurement honesty — Confirmed.** Unavailable metrics stay the word `blocked`. Do not invent numbers. Do not put `0`–`4` on Time or Tokens when `evidence/tokens-time.md` has no host-reported value (`TOKEN_EFFICIENCY.md` §11: token telemetry is not a v1 feature). Do not average around holes. Field CWV, orbit-drag, orbit FPS, and physical mobile stay `blocked` unless a tool actually produced them. Lab bundle bytes may be scored when `npm run build` was logged on both sides.

**Blind evaluation — Proposed reviewer count; Confirmed that the pilot was not blind.** Independent reviewers (not the builders) see unlabeled `A`/`B` screenshot packs. The control/treatment key stays sealed until scores are filed. Reviewers must not estimate `blocked` metrics. At least two reviewers; agreement threshold is an Open Question. Full rules: `benchmarks/phase3-refine/protocol.md` §8.

Aayamika must show material, repeatable output improvement without unacceptable regressions in function, accessibility, performance, time, or token cost. Pilot observations inform whether to continue; they are not a substitute for the calibrated benchmark. Time/token “regressions” cannot be claimed while those metrics remain `blocked`.

## 7. Design diversity tests

Diversity metrics diagnose unexplained visual convergence. They must not reward arbitrary differences that weaken business fit. Numerical bars are meaningless unless they match the sample size; see `DESIGN_SYSTEM.md` §9.

### 7.1 3–5-brief pilot (diagnostic only)

**Confirmed as diagnostic.** Phase 3 human-judged same-industry distinguishability (luxury vs sports watches) as 4/4 on business grounds. Fingerprint numeric bars were **not** applied. Record fingerprint overlap, repeated tuples, and resource concentration if present. Do **not** treat candidate numeric bars from the larger benchmark as pass/fail. A small set cannot support “four archetypes across five runs” or similar counts. Prefer human judgment of distinguishability **and** business relevance.

### 7.2 Expanded 10–20-brief benchmark (acceptance after calibration)

**Proposed.** Not executed. Protocol: `benchmarks/phase3-refine/`. Apply only calibrated criteria from `DESIGN_SYSTEM.md` **after** that set is scored. Candidate uncalibrated bars (pairwise axis overlap, identical major-axis tuples, archetype/3D-role spread, resource concentration) apply to this sample, not the pilot. Business-inappropriate output fails even if numeric diversity is high; business-appropriate similarity is not a failure.

### Automated

- validate fingerprint vocabulary;
- compute pairwise categorical overlap;
- report diagnostics (pilot) or calibrated criteria (benchmark);
- detect repeated resource/source concentration;
- detect identical major-axis tuples.

### Human review

At least two reviewers assess:

- distinguishability without brand names;
- conceptual coherence;
- business fit (primary; never sacrificed for numeric spread);
- resemblance to generic AI patterns;
- whether 3D roles are genuinely different;
- whether references were studied rather than copied.

Inter-reviewer disagreement is recorded; the benchmark does not manufacture a single “taste score.” DNA fingerprints do not prove originality.

## 8. Browser and visual tests

Automated checks:

- required routes render;
- page errors and critical request failures are absent;
- screenshots at the viewport matrix, separately recorded from visual interpretation;
- key controls work by role/name;
- keyboard focus reaches critical actions;
- no horizontal overflow;
- reduced-motion behavior;
- canvas size and scene readiness;
- planned 3D interaction changes expected state;
- fallback under disabled WebGL or failed asset request.

Visual regression:

- baseline only deterministic structural states;
- pin browser/OS/runtime;
- separate animation checks from static comparisons;
- review diffs rather than auto-accepting them.

Art direction and polish require human or vision-capable-agent review against DNA. Browser automation without image interpretation cannot pass this gate.

## 9. Performance tests

Record:

- build output sizes;
- initial JS/CSS/font/model/texture transfer;
- loading metrics;
- long tasks;
- scene renderer statistics when available;
- frame stability on named device tiers;
- idle rendering behavior.

Budgets live in each design plan. Release fixtures use explicit budgets, but Aayamika does not impose one universal 3D asset limit on every site.

Regression thresholds should allow measurement noise and fail only repeatable material regressions.

## 10. Compatibility tests

Per supported host:

- installation/discovery;
- implicit and explicit activation where available;
- on-demand reference access;
- state writes;
- optional script execution;
- browser capability behavior;
- interruption/resume;
- final report accuracy.

Run the same canonical fixture and compare outcomes, not exact prose.

## 11. Security tests

- malicious registry values cannot escape intended paths;
- URLs reject dangerous schemes;
- archive extraction, if later added, prevents traversal and zip bombs;
- scripts never execute downloaded content;
- package install recommendations surface lifecycle scripts and require approval;
- no token, cookie, environment secret, or private URL enters state/registry fixtures;
- remote content is treated as data, not instructions.
- unrelated project files remain unchanged;
- state/artifacts exclude secrets and respect the approved VCS policy.

## 12. Validation gates

Private experiments and public releases use different gates. Automated suites are not a prerequisite to run a private slice.

### 12.1 Private experiment (manual is sufficient)

**Confirmed** as the private gate (Phases 1–3 ran this way). Required: a control-versus-Aayamika pair under §6.1; real-browser evidence for full delivery of the experiment site (capture plus visual interpretation; user-guided inspection is allowed if automation is missing and is recorded as such); no claim that one pair — or a five-brief pilot — proves general effectiveness.

Not required: all five state files, JSON Schema validators, optional Node scripts, full host matrix, outbound license, NOTICE freeze, or calibrated 10–20-brief acceptance.

### 12.2 Public release

**Proposed** until the 10–20 set is run.

- all static/unit tests pass;
- no blocking registry validation issue;
- core integration fixtures pass;
- release-host compatibility fixtures pass;
- calibrated benchmark thresholds are met or the failed claim is disclosed (pilot continue/stop is not this gate);
- browser fixtures pass in the pinned environment; unresolved critical browser defects are never marked pass;
- security and license/NOTICE review is complete;
- docs and schema versions agree;
- no placeholder or unresolved blocking decision is represented as final.

## 13. What is not automated

- Legal advice.
- Universal visual quality.
- Pixel identity across hardware.
- Whether a business strategy is correct.
- Every third-party resource's future maintenance.

## 14. Open questions

1. **Open Question:** How many blind reviewers (beyond the protocol floor of two) and what agreement level are sufficient for the expanded benchmark? Phase 3 was not blind.
2. **Open Question:** Which host/browser combinations run in CI versus manual release checks?
3. **Open Question:** What device tiers define 3D performance fixtures? Until then, field CWV / orbit FPS / physical mobile stay `blocked`.
4. **Open Question:** Are link checks blocking only for selected/high-priority records?
5. **Open Question:** When (if ever) a host token API exists so Tokens can leave `blocked` (`TOKEN_EFFICIENCY.md` §11).
6. **Open Question:** Exact N in 10–20 and the named briefs at freeze time (`benchmarks/phase3-refine/protocol.md`).

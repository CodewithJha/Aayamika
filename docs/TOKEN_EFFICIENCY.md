# Aayamika Token Efficiency

Status: **Proposed progressive-disclosure design** based on the open Agent Skills model.

## 1. Context budget principle

Only information needed for the current decision enters the agent context. Files may be numerous on disk; their contents should not be loaded together.

The three tiers are:

1. **Discovery metadata:** skill name and description.
2. **Active workflow:** primary `SKILL.md` plus the current engine reference.
3. **Evidence on demand:** relevant state slices, shortlisted registry records, upstream docs, and source files.

## 2. Primary skill target

**Proposed.**

- `SKILL.md` targets under 500 lines and approximately 5,000 tokens, matching the open specification's recommendation. This is measured in representative hosts, not guaranteed across tokenizers.
- It contains phase routing, mandatory gates, state names, safety rules, and completion criteria.
- Detailed design, licensing, scoring, browser, and host notes live in focused references.
- A fact has one canonical home; the primary skill links rather than repeats.
- Examples are minimal and only clarify contracts or common failure modes.

## 3. Phase loading map

| Phase | Read | Do not preload |
|---|---|---|
| Project understanding | `SKILL.md`, project-understanding reference, relevant project files | Registries, browser QA details |
| Design identity | Profile, design-identity reference | Component source, all website records |
| Planning | Profile, DNA, planning reference | Browser traces, unrelated engine docs |
| Discovery | Plan summary, discovery reference, search output | Entire JSONL files in chat |
| Selection | Shortlisted records, selection/licensing references | Rejected longlists and full catalogs |
| Implementation | Plan sections, selected records, implementation reference, touched source | Unrelated routes or registry families |
| QA | Plan gates, QA reference, running page evidence | Design alternatives and long discovery notes |
| Delivery | Compact state summaries and final QA | Raw traces unless explaining a blocker |

## 4. State by workflow mode

State files are concise JSON and contain decisions, evidence, and resumable status—not conversation transcripts. All five are available contracts, not mandatory output for every task.

| Mode | Typical persistent state |
|---|---|
| Full website creation | Profile, DNA, plan, selections, QA |
| Existing redesign | Reuse/refresh profile and DNA; persist changed plan, selections, QA |
| 3D enhancement | Focused plan, selected assets/runtime, QA; profile facts inline if small |
| Visual audit | QA/findings only |
| Planning-only | Profile/DNA/plan as needed; no selections or QA |
| Small scoped task | None unless handoff/resume value justifies it |

### `project-profile.json`

- stack and versions;
- relevant paths and commands;
- existing design/3D/animation/browser capabilities;
- pages/routes;
- business and audience facts;
- constraints and open questions;
- evidence file paths.

### `design-dna.json`

- selected direction;
- fingerprint and core tokens;
- composition, type, color, 3D, motion, content, responsive, and accessibility rules;
- rejected direction summaries;
- exceptions and evidence.

### `design-plan.json`

- page/section map;
- component and content responsibilities;
- 3D scenes and fallbacks;
- responsive behavior;
- implementation order;
- acceptance gates and budgets.

### `selected-components.json`

- chosen resources and intended role;
- exact source/version/check date;
- scores, gate evidence, and rejected alternatives;
- dependencies, licenses, attribution, and modifications.

### `qa-results.json`

- environment and viewport matrix;
- checks as pass/fail/blocked/not-applicable;
- concise evidence paths;
- defects, correction round, and retest status;
- known limitations.

## 5. Compactness rules

**Proposed.**

- IDs replace repeated names.
- URLs appear once per selected resource.
- Evidence uses repository-relative paths or canonical URLs.
- Enumerated vocabularies replace free prose where expressive enough.
- Summaries are capped by schema guidance; raw logs stay in artifacts.
- State history relies on version control rather than an ever-growing in-file changelog.
- Timestamps are used only for freshness, execution, or provenance.
- Do not duplicate source code in state.

## 6. Registry retrieval

The local search script reads JSONL outside the model context and outputs:

- query interpretation;
- active hard filters;
- top candidates with ID, one-line rationale, score, license, framework, and risk;
- record line/file references for follow-up.

The agent requests full details only for the shortlist. Source inspection is the final layer.

For the initial 15–30 records—and likely much larger flat-file collections—this avoids both a large prompt and a separate index service.

## 7. Repository inspection

Use a funnel:

1. list relevant manifests/configurations;
2. search for framework and dependency indicators;
3. read entry points and representative components;
4. follow imports only along affected paths;
5. summarize evidence into the profile.

Do not recursively read the repository into context.

## 8. Browser evidence

Screenshots, traces, and logs remain artifacts. `qa-results.json` stores:

- artifact path;
- viewport and browser;
- observed condition;
- gate result;
- short failure reason.

Only failed evidence is loaded during a correction round.

## 9. Creation, invalidation, and resume

- Create state only after a conclusion is stable and future handoff value exceeds its maintenance cost.
- Update only the affected fields and preserve user edits.
- Record relevant source paths/revision or hashes; invalidate a conclusion when those inputs change, its evidence becomes stale, or the user changes scope/brand direction.
- Never store secrets, credentials, private URLs, raw private content, or unnecessary business detail.
- Propose `.gitignore`/commit treatment before writing generated state or artifacts; privacy-sensitive state should default to ignored until approved.

On resume:

1. Read the primary skill metadata and requested phase.
2. Read prerequisite state summaries.
3. Compare recorded relevant paths/revision with current project.
4. Load the earliest invalid engine reference.
5. Continue; do not replay completed research without a freshness or invalidation reason.

## 10. Host differences

Some agents expose only skill metadata initially; others list nearby files or apply context caps. Aayamika must not rely on automatic loading of references, scripts, or assets. `SKILL.md` explicitly tells the agent which file to read next.

Host-specific metadata may improve invocation but cannot contain essential workflow instructions.

## 11. Measurable checks

**Proposed.**

- Primary skill remains under 500 lines.
- A standard run never loads all registry files into model context.
- No engine reference is required before its phase.
- Persisted state remains concise; 20 KB per file is a measurable target, not a reason to split tiny state into more files.
- Search results default to 8 candidates and selection shortlist to 3–5.
- Raw QA logs and screenshots are referenced, not embedded.

> ponytail: token telemetry is not collected in v1; use static size checks and representative-run audits before building instrumentation.

## 12. Open questions

- **Open Question:** Approve 20 KB as the normal per-state target?
- **Open Question:** Approve default discovery and shortlist sizes of 8 and 3–5?
- **Open Question:** Should generated state default to ignored until the user approves committing it?

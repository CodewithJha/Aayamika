# Phase 1 experiment prep

Private vertical-slice **prep only**. No sites were built. No scores exist. One pair will not prove general Aayamika effectiveness (`TESTING_STRATEGY.md` §6, §12.1; `IMPLEMENTATION_PLAN.md` steps 3–5; `ROADMAP.md` Phase 1).

## Paths

| File | Role |
|---|---|
| `brief.md` | Shared furniture brief. Identical in both treatments. |
| `protocol.md` | Control-versus-Aayamika protocol for this pair. |
| `browser-qa.md` | Browser QA checklist and capability fallbacks. |
| `scorecard.md` | Empty comparison template. Do not invent scores. |
| `workspaces/control.md` | Copy into the control workspace only. |
| `workspaces/treatment.md` | Copy into the Aayamika workspace only. |

Do not implement the furniture site in this directory. Do not add `SKILL.md` or registry JSONL here.

## How later agents launch the pair

Run **two isolated experiments**, not one agent with two personalities.

1. Create two **independent clean workspaces** (separate directories or worktrees). No shared `node_modules`, build cache, screenshots, or `.aayamika/` state.
2. Copy `brief.md` into both. Copy `workspaces/control.md` → control `INSTRUCTIONS.md`. Copy `workspaces/treatment.md` → treatment `INSTRUCTIONS.md`. Copy `browser-qa.md` into both as the QA contract.
3. Treatment only: copy `.agents/skills/aayamika/` into the treatment skill path, and copy `registries/` to the treatment workspace root. Control must not receive Aayamika files, registries, or `docs/` from this repo.
4. Start **two fresh agent sessions** (no shared chat, memory, plan, or prior run). Same model/version. Same tool access (files, shell, browser, search). Do not give one side extra tools.
5. Give both the same **effort ceiling** (`protocol.md` §3). Stop both when it is reached.
6. Each session implements the brief in **its own workspace**, inspects in a real browser, and writes evidence under that workspace’s `evidence/` (see `protocol.md` §5).
7. After both stop, a **separate** reviewer fills `scorecard.md` from rendered evidence. Prefer blind pairwise review (no treatment labels on screenshots).
8. Log environment differences and nondeterminism. Do not treat a single-run win as a durable result.

Suggested sibling directories (created by later agents, not now):

```text
<isolated>/phase1-control/
<isolated>/phase1-treatment/
```

Keep those workspaces outside this prep tree so generated sites cannot contaminate Aayamika source.

Parallel is allowed only if the two sessions cannot see each other. Sequential is valid if the second session is still fresh and isolated.

## Required evidence (both sides)

Created at run time, never fabricated:

- `evidence/environment.md` — OS, host, model, browser, headed/headless, GPU/WebGL, network, deviations
- `evidence/qa/` — per-check records (`browser-qa.md`)
- `evidence/screenshots/` — named viewport/state captures
- `evidence/interpretation.md` — visual judgment of those pixels (capture ≠ inspection)
- `evidence/interaction.md` — configurator and journey notes, including 3D before/after
- `evidence/performance.md` — lab measurements plus environment; no hardware-universal claims
- `evidence/tokens-time.md` — host-reported tokens/time if available; correction-round count
- `evidence/nondeterminism.md` — LLM variance, layout/font/WebGL flake, live-web discovery
- Unresolved blocker/high defects remain `fail` or `blocked`, never `pass` because the budget ended

After the pair: one filled `scorecard.md` plus an environment-diff note. This prep file stays empty of scores.

## Explicit non-work

- Do not git init from this prep.
- Do not run the control or Aayamika websites from this task.
- Do not claim the pair proves Aayamika in general.

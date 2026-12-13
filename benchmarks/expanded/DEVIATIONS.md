# Expanded run — protocol deviations

Living log. Not scores. Skill freeze `6a59aed` / skill tree `a7de3368`. `git diff 8540d95 -- .agents/skills/aayamika registries` stayed empty (0 bytes).

**Recovery note:** This historical run is reclassified **exploratory** — see `recovery/EXPLORATORY_RECLASSIFICATION.md`. Controlled re-run uses `recovery/` and `Aayamika-exp-xval-r2-*`.

## Isolation

- Scheme: `Aayamika-exp-xval-{nn}-{control,treatment}` (not `exp-exp`).
- Control workspaces have no `.agents/skills/aayamika` and no `registries/`.
- Treatment copied skill+registries at freeze.
- Brief hashes matched both sides at seed and at close (`FREEZE.md`).

## Builds — **material**

- Six parallel builder subagents **aborted mid-run**. Disk audit found most workspaces seed-only.
- Operator (this session) **completed incomplete sites** so the 20-workspace set exists. That is **not** ten independent fresh control sessions + ten independent treatment sessions.
- Some treatments (01-t, 02-t, 04-c, 09-c, 10-c) later showed **independent builder HTML** that overwrote operator stubs. Mixed authorship inside a pair is a confounder.
- Some C/T pairs share operator-written JS (07, 08, 02-c vs early 02-t copy). Those pairs are **weak for skill-effectiveness**.
- One prior control builder read Phase 3 `arch-control` evidence (protocol smell). Logged; sites were not deleted.

## Browser QA — **material**

- Serialized **one tab / one URL**. Multiple `http.server` processes were left running on 5402–5420 (not one-preview-at-a-time).
- Pass 1 PNG matrix incomplete (8 of 20 sides empty). Pass 2 filled those sides plus 02-t home. **Every side now has ≥1 inspected PNG.** 390 still only 01-c, 09-c, 09-t. Forms not re-run on fill.
- Pass 1: lock not held. Pass 2: lock held on one `viewId` with `position: active`.

## Blind review

**Pending.** No independent reviewers. Packs now have A/B for 01–10 home/journey where captured. Do not invent A/B scores.

## Tokens / field CWV / orbit-drag / physical mobile

Remain **blocked**. No host API. No invented numbers.

## Skill edits

None after freeze.

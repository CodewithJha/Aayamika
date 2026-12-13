# Expanded run — protocol deviations

Living log. Not scores. Skill freeze `6a59aed` / skill tree `a7de3368`. `git diff 8540d95 -- .agents/skills/aayamika registries` stayed empty (0 bytes).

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
- PNG matrix is **incomplete**: 8 of 20 sides have no screenshot this pass (03-t, 04-t, 06-t, 07-t, 08-t, 09-t, 10-t, and sparse 02 homes). Visual integers are **blocked** for those sides.
- Electron lock was **not** held for the whole 20-site pass (screenshots taken unlocked after hidden-tab lessons from Step 1). `position: active` used.

## Blind review

**Pending.** No independent reviewers. Incomplete packs. Do not invent A/B scores.

## Tokens / field CWV / orbit-drag / physical mobile

Remain **blocked**. No host API. No invented numbers.

## Skill edits

None after freeze.

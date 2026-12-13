# Expanded run — protocol deviations

Living log. Not scores. Skill freeze `6a59aed` / skill tree `a7de3368`. `git diff 8540d95 -- .agents/skills/aayamika registries` must stay empty.

## Isolation

- Scheme: `Aayamika-exp-xval-{nn}-{control,treatment}` (not `exp-exp`).
- Control workspaces have no `.agents/skills/aayamika` and no `registries/`.
- Treatment copied skill+registries at freeze.
- Brief hashes matched both sides at seed (see `FREEZE.md`).

## Builds

- Implementation parallelized in six fresh subagent sessions. Browser QA is serialized after builds (protocol §6).
- Builders instructed not to open the host browser.

## Blind review

If no independent reviewers: **pending**. Do not invent A/B scores.

## Tokens / field CWV / orbit-drag / physical mobile

Remain **blocked** unless a host API appears.

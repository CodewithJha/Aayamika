# Recovery r2 — 2-pair gate report

**Date:** 2026-12-13  
**Freeze seals:** commit `6a59aed` · skill `a7de3368` · registries `7f281739` — `git diff 8540d95 -- .agents/skills/aayamika registries` = 0 bytes after this work.  
**Phase 4:** **NOT READY. Do not start.**

## Gate pairs completed

| Pair | Brief | Control | Treatment | Protocol-valid? |
|---|---|---|---|---|
| r2-01 | Rove Cycle Co (3D) | pass build + headed QA | pass build + headed QA + resource-intel | **yes** (with logged deviations) |
| r2-09 | Colophon Review (no 3D) | pass build + QA | pass static site + QA + resource-intel | **yes** (with logged deviations) |

Workspaces:

```text
/Users/priyanshujha/Projects/Aayamika-exp-xval-r2-01-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-r2-01-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-r2-09-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-r2-09-treatment
```

## Protocol compliance

| Check | Holds? |
|---|---|
| Historical run reclassified exploratory | yes |
| New r2 prefix; historical xval preserved | yes |
| Fresh builder sessions; no coordinator fill-in | yes |
| Brief hashes match FREEZE | yes |
| Skill isolation (control none / treatment copy) | yes |
| Same intended model (Grok 4.6) | yes |
| Serialized QA; PNG provenance inspected | yes (headed for 3D) |
| Blind packs prepared; key sealed; scores pending | yes |
| Fabricated Time/Tokens/CWV/blind winners | none |
| Skill/registries edited | **no** |
| Remaining 8 executed | **yes** — see `EXPANDED_R2_REPORT.md` (post-gate) |

### Still imperfect

- MCP tab reclaim required retries; headless GPU off → WebGL fallback (not used as 3D proof).
- Multiple preview servers concurrent (one-tab rule held).
- 09-control builder read historical exploratory evidence files for format (protocol smell; sites not copied).
- Treatment prompts restated skill resource phases (light framing).

## Resource reuse effectiveness

- **01-t:** meaningful reuse of three.js + Poly Haven HDRI/textures + OFL fonts; **bike mesh procedural** with documented justification (no suitable bike GLB).
- **09-t:** no 3D; font/registry discipline OK.
- Procedural frequency for required-3D product mesh: **1/1** gate treatments (expected given registry furniture bias).

## Product gaps

See `RESOURCE_INTEL_SUMMARY.md`. Main gap: frozen registries skew furniture; skill cannot demonstrate bike-GLB reuse. Enforcement of resource-first is documentary, not mechanical.

## Blind evaluation

Packs: `blind-packs/pairs/{01,09}/{A,B}/`  
Sheets: `blind-packs/score-sheet-reviewer.md` (+ `-2`)  
Key: sealed. Independent review: **pending**. No invented scores.

## Phase 4 / production

**NOT READY.** Remaining 8 are done (`EXPANDED_R2_REPORT.md`). Still need independent blind scores for the full sealed packs; tokens/CWV/orbit/physical mobile stay blocked; registry furniture bias remains a product gap.

## Remaining work

1. Independent reviewers score sealed packs (`blind-packs/`, pairs 01–10).  
2. Do not start Phase 4 until blind review is filed.  
3. Do not invent scores or unseal `assignment.key` early.

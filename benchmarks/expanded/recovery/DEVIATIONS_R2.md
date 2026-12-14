# Recovery r2 — protocol deviations

Living log. Skill freeze must stay: `6a59aed` / `a7de3368` / `7f281739`.

## Isolation

- Scheme: `Aayamika-exp-xval-r2-{nn}-{control,treatment}`
- Historical `Aayamika-exp-xval-{nn}-*` preserved; not reused as start
- Control: no skill, no registries (verified at seed + close)
- Treatment: skill+registries copied at freeze trees
- Brief hashes match `FREEZE.md` for 01 and 09
- **Host sandbox (batch1+):** this agent session cannot write sibling `/Users/priyanshujha/Projects/Aayamika-exp-xval-r2-*` (elevated-perm approval fails). New pairs seed under `benchmarks/expanded/recovery/workspaces/Aayamika-exp-xval-r2-*` (gitignored). Gate pairs 01/09 remain in external Projects paths. Isolation between C/T still holds; path location differs from FREEZE pattern — logged.

## Builds

- Four fresh Grok 4.6 Task sessions completed sites. Coordinator did **not** write site implementations.
- **Smell:** r2-09-control builder read historical `Aayamika-exp-xval-09-control` / `10-control` evidence markdown for file-format reference (not site code). Logged; pair still built independently.

## Resource coaching

- Treatment prompts pointed at frozen skill and restated discover→select deliverable for `resource-intel.md`. No live asset picking by coordinator. Logged as light framing (see `RESOURCE_INTEL_SUMMARY.md`).

## Browser QA

- Electron MCP tab reclaim mid-lock (known host issue). Recovered with `position: active`.
- Multiple servers 5501–5504; one tab at a time.
- Headless Chrome (`--disable-gpu`) produced WebGL fallback PNGs — **replaced** by headed MCP 3D captures for scoring evidence.

## Blind review

Packs filled for all ten pairs. Evaluation **pending**. Key sealed. No invented scores.  
Missing required captures (07/08 `home-390`; thin journey PNGs on 04–06) → reviewer cells **`blocked`**, not `n/a` (see `R2_CLOSEOUT.md` §1b).

## Tokens / field CWV / orbit-drag / physical mobile

**blocked**.

## Incomplete QA matrix (protocol)

`RECOVERY_PROTOCOL.md` requires Home 390 always. Pairs 07 and 08 shipped blind packs without `home-390.png`. Interaction/journey captures thin on 04–06. Do not backfill for scoring; leave affected cells blocked.

## Batch 1–2 notes

- Workspaces under `benchmarks/expanded/recovery/workspaces/` (gitignored) because session cannot write sibling Projects paths.
- 03-t: QA round1 mandatory high — painted hidden form; builder fixed `[hidden]{display:none!important}`.
- 05 fixture-hash: both sides match each other and source tree via content+path SHA256 (FREEZE combined hash method differs; pair match holds).

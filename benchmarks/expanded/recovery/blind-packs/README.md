# Blind packs — recovery r2

Unlabeled A/B PNGs for **two** independent human reviewers.

**Status:** packs ready (pairs 01–10). Independent evaluation **pending**.  
**Key:** `assignment.key` is **SEALED** — do not open until both reviewers file.  
**Do not** invent scores. Operator notes elsewhere are not blind grades.

r2 is an execution milestone, not skill-effectiveness proof. See `../R2_CLOSEOUT.md`.

## What each reviewer gets

1. This folder’s `pairs/{01–10}/{A,B}/*.png`  
2. One score sheet: `score-sheet-reviewer.md` **or** `score-sheet-reviewer-2.md` (identical blanks; pick one per person)  
3. This README  

They do **not** get `assignment.key`, workspace paths, or control/treatment labels.

## How to score

- Open only the PNGs for that pair’s A and B. Compare pixels to the brief line on the sheet.  
- Cells: `0` | `1` | `2` | `3` | `4` | `blocked` | `n/a` only.  
- Time / Tokens / field CWV / orbit-drag / physical mobile = **`blocked`** — never estimate.  
- If a capture is missing (e.g. no home-390 on 07/08), use `n/a` for that dimension — do not invent.  
- Optional “preferred side” is taste only; it is not a protocol winner until the key unseals.  
- Write short notes from pixels only (no stack guesses).

## Known evidence gaps (honest)

| Pairs | Gap |
|---|---|
| 07, 08 | No `home-390.png` |
| 04, 06 | Home + 390 only (no secondary journey PNG) |
| 05 | Catalog present; no record/hold PNG |

## Unseal protocol (coordinator)

1. Both reviewers return completed sheets (name + date filled).  
2. Confirm sheets are filed.  
3. **Then** open `assignment.key` and map A/B → control/treatment in `../scorecard-r2.md`.  
4. Never unseal early. Never fabricate winners.

## Pack layout

```text
pairs/{nn}/{A,B}/
  home.png | home-390.png | …journey captures…
assignment.key          # SEALED
score-sheet-reviewer.md
score-sheet-reviewer-2.md
```

# Historical expanded run — reclassified as exploratory

**Date:** 2026-12-13  
**Freeze:** `6a59aed` · skill tree `a7de3368` · registries `7f281739`  
**Prior PNG fill commit:** `4e13f1f` (20/20 ≥1 PNG) — preserved; not valid controlled evidence.

## Verdict

The historical `Aayamika-exp-xval-{01..10}-{control,treatment}` run is **exploratory only**. It is **not** a valid controlled effectiveness study for the frozen Aayamika skill.

Do **not** use it for:

- skill-effectiveness claims
- blind-winner claims
- production / Phase 4 readiness
- calibrated scorecard integers that imply fair C vs T isolation

## Why independence is broken

| Failure | Evidence |
|---|---|
| Builders aborted mid-run | `DEVIATIONS.md` — six parallel builders aborted; many workspaces were seed-only until operator fill |
| Operator completed implementations | Same operator session finished incomplete sites so the 20-set existed |
| Mixed authorship | Independent builder HTML later overwrote some operator stubs; some C/T pairs share operator-written JS |
| Fresh-session isolation failed | Not ten independent control sessions + ten independent treatment sessions |
| Protocol smells | At least one prior control builder read Phase 3 evidence |
| Blind review never filed | Packs partial/pending; no independent scores |
| QA matrix incomplete for protocol bar | 390 sparse; forms not fully re-run; Time/Tokens/CWV/orbit/mobile blocked |

PNG coverage after pass 2 (`4e13f1f`) proves sites render somewhere. It does **not** restore session independence or skill-only authorship.

## What is preserved

All historical workspaces, evidence folders, screenshots, and `benchmarks/expanded/` artifacts remain on disk. **Nothing deleted.**

| Pattern | Status |
|---|---|
| `Aayamika-exp-xval-{01..10}-{control,treatment}` | Preserved exploratory archive |
| `Aayamika-exp-xval-fixture-{05,06}-*` | Preserved fixtures (not scored sites) |
| `benchmarks/expanded/blind-packs/` (historical) | Preserved; review still pending; not unblinded as a controlled result |

## Recovery naming

Valid recovery pairs use a **new** prefix so historical folders are never overwritten:

```text
Aayamika-exp-xval-r2-{nn}-{control,treatment}
```

See `RECOVERY_PROTOCOL.md`.

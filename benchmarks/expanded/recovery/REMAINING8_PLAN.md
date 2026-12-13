# Remaining eight pairs — plan (after gate)

**Do not execute until** both gate pairs (`r2-01`, `r2-09`) satisfy `RECOVERY_PROTOCOL.md` (fresh sessions, hashes, isolation, full QA matrix, no coordinator fill-in).

## Batch order

| Batch | Pairs | Notes |
|---:|---|---|
| 1 | 02 Collar Tapworks, 03 Fen Coat | 02 = functional 3D; 03 = outerwear A (no forced 3D) |
| 2 | 04 Switchback Shell, 05 Marrow Library | 04 = outerwear B; 05 = redesign fixture Civic Stacks |
| 3 | 06 Ridge Share, 07 Loan Ledger | 06 = redesign fixture Box Farm; 07 = filters |
| 4 | 08 Kipper Slip, 10 Banns Sheet | 08 = holds board; 10 = 3D unnecessary |

Max **two pairs** (four sessions) building at once. Browser QA always serialized after each batch’s builds.

## Per pair

1. Seed `Aayamika-exp-xval-r2-{nn}-{control,treatment}` (never overwrite historical xval).
2. Verbatim brief + hash vs `FREEZE.md`.
3. 05/06: independent fixture copy + `fixture-hash.txt`.
4. Treatment skill+registries only; control none.
5. Fresh Grok 4.6 sessions; no browser during build.
6. Restart failed sides in new sessions — no operator completion.
7. Serialized QA matrix; then blind-pack PNG copy.

## Stop conditions

- Builder abort / mixed authorship risk → restart that side; do not fill in.
- Freeze seal broken → halt entire recovery.
- Time/token/process risk → finish gate report honestly; leave this plan unexecuted.

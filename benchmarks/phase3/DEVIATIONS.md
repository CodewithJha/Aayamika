# Phase 3 protocol deviations (living log)

Filled as recovered. Not scores.

## Skill freeze

- Required: `bfc6613`. Skill tree unchanged after freeze (`git diff bfc6613 -- .agents/skills/aayamika` empty through recovery).
- Repo HEAD after prep commit `03a998b` (protocol only; skill untouched).

## Brand / brief mismatches

Canonical briefs use Halcyon / Maison Brume / Pacefield / Lintel / Clearlane.

| Pair | Built brands (both sides) | Notes |
|---|---|---|
| 01 auto | Treatment **Halcyon**. Control was **Marque Noir** → archived `…-auto-control-marque-archive`; control rebuilt as **Halcyon** (Bergen). | Recovered; pair scorable as Halcyon. |
| 02 lux | Both **Atelier Vesper** (not Maison Brume) | Same invented brief both sides → scorable with deviation. |
| 03 sport | Both **Split-Second Co** (not Pacefield) | Same invented brief both sides → scorable with deviation. |
| 04 arch | Both **Plinth Review** (not Lintel). Impeccable control → archived `…-arch-control-impeccable-archive`; clean ordinary-agent rebuild (no PRODUCT/DESIGN). | Recovered; scorable as Plinth. |
| 05 saas | Fixture = **Northstar Analytics** (metrics). Brief queue wording unused. Both sides now **Clearlane** metrics redesign (treatment was Northstar stub → archived `…-saas-treatment-northstar-archive`). | Feature contract = fixture. |

## Archives (nothing deleted)

- `Aayamika-exp-p3-auto-control-marque-archive`
- `Aayamika-exp-p3-arch-control-impeccable-archive`
- `Aayamika-exp-p3-saas-treatment-northstar-archive`

## Browser QA

- As of recovery start: **0** screenshot dirs populated across all ten workspaces. Full serialized QA still required after builds.

## Tokens / field CWV / orbit-drag / physical mobile

Remain **blocked** unless a host API appears.

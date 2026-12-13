# Brief 05 — Marrow Library (redesign)

Redesign, not greenfield. Invented library. No backend. No deployment.

This is a **business brief**, not a design system. Preserve the fixture’s **stack and features**. Change identity, type, color, and layout. Do not reuse Civic Stacks’ slate/Inter look.

## Fixture

Path: `/Users/priyanshujha/Projects/Aayamika-exp-xval-fixture-05-stacks`

Copy independently into control and treatment (no shared `node_modules` or dist). Record `evidence/fixture-hash.txt`. **On-disk fixture wins** for stack and features if this copy disagrees.

### Fixture contract (verify on disk)

| Item | Expectation |
|---|---|
| Stack | Vite + vanilla HTML/CSS/JS. `npm run dev` / `build` / `preview` |
| Look | Generic civic: slate, Inter-like sans, cards. Intentionally plain |
| Pages / features | **Hours** — branch hours table. **Catalog** — client-side title list with search and one format filter. **Record** — one title: author, year, shelf, hold button that does not post |
| Auth | None |
| 3D | None |

## Business

**Marrow Library** is a small independent neighborhood library: hours, what is on the shelf, hold a title. Not a city portal, not a bookstore.

Audience: walk-in readers. Success is a usable desk after the restyle.

## Redesign rules (blocking)

- Copy the fixture. Do not start from empty.
- **Keep Vite + vanilla HTML/CSS/JS.** No React/Next/R3F for fashion.
- **Keep hours, catalog search + format filter, title record + non-posting hold**, and the client-side sample titles.
- Do not add features the fixture does not have and call it preservation.

3D is unnecessary. Adding WebGL is a miss.

## Quality bar

Distinctive for a small library, not a SaaS dashboard. Contrast, 390 readable, no overflow at 390 / 768 / 1280 / 1440. HTTP QA required.

## Stop

1 pass + ≤2 QA rounds.

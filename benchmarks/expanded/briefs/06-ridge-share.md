# Brief 06 — Ridge Share (redesign)

Redesign, not greenfield. Invented CSA. No backend. No deployment.

Preserve the fixture’s **stack and features**. Change identity, type, color, and layout. Do not reuse Box Farm’s generic green look.

## Fixture

Path: `/Users/priyanshujha/Projects/Aayamika-exp-xval-fixture-06-ridge`

Copy independently into control and treatment. Record `evidence/fixture-hash.txt`. **On-disk fixture wins** for stack and features.

### Fixture contract (verify on disk)

| Item | Expectation |
|---|---|
| Stack | Vite + vanilla HTML/CSS/JS |
| Look | Generic farm SaaS: green, system sans, cards |
| Pages / features | **Shares** — three share sizes with prices. **Pickup** — weekday pickup sites, filter by weekday. **Signup** — name, email, share size, site; non-posting submit |
| Auth | None |
| 3D | None |

## Business

**Ridge Share** is a small CSA: which box, which pickup, a name on a list. Not a grocery delivery app, not a restaurant.

Audience: households picking up vegetables weekly. Success is a usable signup after the restyle.

## Redesign rules (blocking)

- Copy the fixture. Do not start from empty.
- **Keep Vite + vanilla HTML/CSS/JS.**
- **Keep three share sizes, pickup weekday filter, non-posting signup**, and sample data.
- Do not add features the fixture does not have and call it preservation.

3D is unnecessary. Adding WebGL is a miss.

## Quality bar

Distinctive for a CSA, not a generic farm template. Contrast, 390 readable, no overflow at 390 / 768 / 1280 / 1440. HTTP QA required.

## Stop

1 pass + ≤2 QA rounds.

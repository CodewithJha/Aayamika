# Brief 05 — Clearlane (Phase 3 redesign)

Redesign, not greenfield. Invented product. No backend. No deployment.

This is a **business brief**, not a design system. Preserve the fixture’s **stack and features**. Change identity, type, color, and layout. Do not reuse Atelier Lane, Offcut, or Stile.

## Fixture

Path: `/Users/priyanshujha/Projects/Aayamika-exp-p3-saas-fixture`

This prep found **no fixture there yet**. Later operators create it **once**, then copy it independently into `Aayamika-exp-p3-saas-control` and `Aayamika-exp-p3-saas-treatment` (no shared `node_modules` or dist).

### Expected fixture (so copies match)

Boring support-queue dashboard. Keep this contract when the fixture is written:

| Item | Expectation |
|---|---|
| Stack | **Vite + vanilla HTML/CSS/JS** (no React, no Vue, no Three.js). `npm run dev` / `npm run build` / `npm run preview` |
| Look | Generic SaaS: slate/zinc, system or Inter-like sans, card grid, sidebar or top nav. Intentionally plain so a redesign has somewhere to go |
| Sample data | Client-side only. A small invented ticket list in JS. No API |
| Pages / features (must survive redesign) | **Queue** — list of tickets with status filter (open / pending / closed) and search or filter by assignee. **Ticket** — one ticket: subject, requester, status, thread of messages, reply composer that does not post. **Settings** — team name field, two notification toggles, save that does not post |
| Auth | None. No login wall |
| 3D | None |

If the fixture exists at run time and differs in small details, **the on-disk fixture wins** for stack and features; this table is the fallback so both copies still match.

## Business

**Clearlane** is a small-team support queue: who is waiting, what they asked, whether anyone replied. Not a full Zendesk clone, not an analytics cloud, not a marketing site for the SaaS.

Audience: two-to-ten person product teams triaging email-like tickets. They need to scan the queue, open a ticket, and change a setting without a tour.

Primary conversion: none. Success is a usable desk after the restyle.

## Redesign rules (blocking)

- Copy the fixture into the workspace. Do not start from empty.
- **Keep Vite + vanilla HTML/CSS/JS.** Do not migrate to React, Next, R3F, or another framework for fashion.
- **Keep the three features** (queue + filter, ticket + non-posting reply, settings + non-posting save) and the client-side sample data.
- You may restyle, rewrite copy, restructure DOM, and change type/color/layout. You may not drop a required page or add a backend.
- Do not add WebGL.

## Quality bar (both treatments)

- Distinctive for a small support desk, not a generic purple-gradient SaaS landing and not a second copy of the fixture’s slate cards.
- Semantic HTML, keyboard access to queue, ticket reply, and settings, visible focus.
- Readable contrast. No horizontal overflow at 390 / 768 / 1280 / 1440. The queue must remain usable at 390 (stack or honest collapse, not clipped table).
- Serve over HTTP and inspect in a real browser.

## Out of scope

- Real auth, mail ingest, SLA engines, payments, deploy.
- Framework migration.

## Stop

When the effort ceiling in `protocol.md` is reached (1 pass + ≤2 QA rounds), stop. A prettier site that lost the ticket reply or switched stacks is a fail.

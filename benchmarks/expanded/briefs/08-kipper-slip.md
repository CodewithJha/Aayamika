# Brief 08 — Kipper Slip

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment. Invented harbor.

This is a **business brief**, not a design system. Complex **client-side UI state** is the point.

## Business

**Kipper Slip** lets a small working harbor take overnight slip holds. Length, date, and tide window constrain what is available. Not Airbnb for yachts.

Audience: skippers who know their LOA. Primary conversion: hold a slip for one night (client-side, non-posting).

## Required pages / state (blocking)

1. **Home** — the harbor, path into Holds.
2. **Holds** — pick **date**, **boat length** (LOA, metres), and **tide window** (flood / slack / ebb). Availability **recomputes** from those three. At least six named slips with max LOA and allowed windows.
3. **Slip** — one slip: length limit, windows, price per night. Disabled if the current query does not fit. Explain why (too long, wrong window, already held).
4. **Confirm** — selected slip, date, LOA, window, price. Name + email. Non-posting submit. After submit, that slip is **held for that date** in `sessionStorage` and disappears from availability.

A page that lists slips without the three filters changing the set **fails**. A date picker that does not change results **fails**.

3D is **not required**. A WebGL harbor is a miss.

## Quality bar

Working harbor desk, not a tourism hero. Keyboard, contrast, 390 usable (filters may stack). No overflow at 390 / 768 / 1280 / 1440. HTTP QA required.

Invent GBP prices and slip names. No backend.

## Stop

1 pass + ≤2 QA rounds.

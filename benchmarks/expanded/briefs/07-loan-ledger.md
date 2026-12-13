# Brief 07 — Loan Ledger

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment. Invented product.

This is a **business brief**, not a design system. Complex **client-side UI state** is the point, not a brochure.

## Business

**Loan Ledger** is a desk tool for a small gallery registrar: artworks go out on loan and come back. Status is a machine, not a label.

Audience: one registrar and a director. Primary job: move a loan through states without losing the object.

## Required pages / state (blocking)

1. **Home** — what the desk is, path into Loans.
2. **Loans** — a table of at least eight invented loans. Each has: object title, borrower, dates, **status**.
3. **Loan** — one record: object, borrower, outbound/return dates, condition note, status control.
4. **Filters** live on Loans: status chips **and** a text search on title/borrower. Combining them is required. Empty state when nothing matches.

### Status machine (must be real)

States, in order: `requested` → `outbound` → `on-loan` → `returned`. Only the **next** state is offered (plus a `cancel` from requested/outbound). Illegal transitions must be impossible in the UI. Changing status updates the row **and** the detail **without reload**. Persist in `sessionStorage` so a refresh keeps state.

A static table with pretty badges and no transitions **fails** this brief.

3D is **not required**. Adding WebGL is a miss.

## Quality bar

Readable registrar desk, not a kanban toy. Semantic table or equivalent, keyboard to filters and status, contrast, no overflow at 390 / 768 / 1280 / 1440 (390 may stack columns; titles must remain readable). HTTP QA required.

Invent objects and venues. No backend, no auth.

## Stop

1 pass + ≤2 QA rounds.

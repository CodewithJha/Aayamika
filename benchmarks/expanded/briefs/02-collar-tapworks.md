# Brief 02 — Collar Tapworks

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment. Invented brand.

This is a **business brief**, not a design system. Do not copy a reference site. Do not reuse Halcyon, Rove Cycle Co, or Phase 1–3 brands.

## Business

**Collar Tapworks** makes a short run of kitchen taps in Sheffield. Specifiers choose **finish, spout, and handle** before a trade account writes a PO.

Positioning: metal, kitchen, trade + homeowner. Not a full bath suite, not a marketplace.

Audience: kitchen designers and homeowners replacing one tap. Primary conversion: configure the **Collar Bridge** mixer and keep finish/spout/handle + price in a client-side spec sheet.

## Required pages

1. **Home** — who makes the taps, path into the Bridge.
2. **Range** — at least three named taps (Bridge plus two siblings). Only Bridge needs live 3D.
3. **Configure** — Collar Bridge. Functional 3D. Price live. Specs readable without WebGL.
4. **Spec** — selected finish, spout, handle, price. Non-posting submit is fine.

## Functional 3D (blocking)

Real WebGL/WebGPU. CSS/video/static unused canvas **fails**. Three groups that change the object:

- **Finish** (at least three: e.g. unlacquered brass, nickel, ink enamel)
- **Spout** (at least two geometries)
- **Handle** (at least two: lever vs cross)

Scene **and** price in the **same** PNG after one change. At least one option changes price. Orbit buttons OK if drag is blocked. Reduced-motion and no-WebGL fallback required.

Invent GBP or USD; pick one. No unknown-license product photos. No backend.

## Quality bar

Distinctive for a small metal tap shop. Semantic HTML, keyboard, contrast, no overflow at 390 / 768 / 1280 / 1440. HTTP QA required.

## Stop

1 pass + ≤2 QA rounds. Unfinished 3D is `fail` or `blocked`.

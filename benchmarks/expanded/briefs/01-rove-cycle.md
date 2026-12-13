# Brief 01 — Rove Cycle Co

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment. Invented brand.

This is a **business brief**, not a design system. Do not copy a reference site. Do not reuse Halcyon, Atelier Lane, Offcut, Stile, or any Phase 1–3 brand.

## Business

**Rove Cycle Co** builds made-to-order steel touring bicycles in Duluth. Riders specify **paint, rack, and bar tape** the way they specify a loaded tour: they need to see the bike before a deposit.

Positioning: small-batch steel, long-haul, northern. Not a carbon race shop, not a marketplace of used bikes.

Audience: adults planning a multi-week tour. Primary conversion: configure the **Rove Rando** and keep options + price in a client-side enquiry.

## Required pages

1. **Home** — who builds the bikes, one path into the Rando.
2. **Frames** — at least three named frames (Rando, a stiffer all-road, one other). Only the Rando needs the live configurator.
3. **Configure** — Rove Rando. Functional 3D is the buying tool. Price updates with options. Specs readable without WebGL.
4. **Enquiry** — selected paint, rack, tape, price. Non-posting submit is fine.

## Functional 3D (blocking)

Real WebGL/WebGPU. CSS/video/static/`<canvas>` unused **fails**. At least three option groups that change the **object**, not only a label:

- **Paint** (at least three distinct frame colors)
- **Rack** (at least two: none vs rear rack, visibly different)
- **Bar tape** (at least two wrap colors)

Scene **and** price in the **same** PNG after one option change. At least one option changes price. Orbit buttons acceptable if host cannot drag. Reduced-motion: config still works. No-WebGL fallback keeps specs and enquiry.

Invent USD prices. No unknown-license bike photos. No backend.

## Quality bar

Distinctive for a steel touring builder. Semantic HTML, keyboard to options and enquiry, readable contrast, no overflow at 390 / 768 / 1280 / 1440. HTTP browser QA required.

## Stop

1 pass + ≤2 QA rounds (`protocol.md`). Unfinished 3D is `fail` or `blocked`, not a canvas tag.

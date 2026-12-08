# Brief — Atelier Lane (Phase 1 pair)

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment.

This is a **business brief**, not a design system. Do not copy a reference site’s layout, copy, or assets.

## Business

**Atelier Lane** sells made-to-order furniture for people furnishing a primary home who will pay for materials they can inspect, not for a generic catalog render.

Positioning: small collection, visible craft, honest lead times. Not mass-marketplace discount, not anonymous dropship.

Audience: adults buying a sofa, lounge chair, or dining table they will live with daily. They need to understand scale, finish, and configuration before ordering.

Primary conversion: configure one product and add it to a client-side bag with the chosen options.

## Required pages

Keep the site small and complete:

1. **Home** — who the maker is, the collection, one path into a product.
2. **Collection** — at least four products (mix of seating and tables). Filter or sort is optional; each product must be reachable.
3. **Product** — one canonical product (the **Lane Sofa**) with the 3D configurator as the buying tool, not a decoration. Price updates with options. Specs, lead time, and materials remain readable without WebGL.
4. **Bag** — client-side selected configuration (product, options, price). Checkout may be a non-submitting summary. No payments, accounts, or inventory API.

Optional one-page editorial (materials / making) only if it does not consume the effort budget needed for the configurator.

## Functional 3D configurator (blocking)

Primary 3D role: **product inspection** (`DESIGN_SYSTEM.md` §4). The user **configures** the product; the scene **changes state**.

Minimum behavior on the Lane Sofa product page:

- Real WebGL or WebGPU scene (depth, camera, geometry, lighting/materials, scene lifecycle). CSS perspective, a static 3D render, video, or an unused `<canvas>` **fails**.
- Orbit or equivalent view control so the user can inspect the object.
- At least **three option groups** that change the rendered object, not only a label. Required groups:
  - **Upholstery / finish** (at least three distinct looks)
  - **Leg or base** (at least two)
  - **One more** (e.g. size, arm style, or stitching contrast)
- Choosing an option updates **both** the 3D scene and the price/spec summary.
- Capture a before/after of one option change as evidence. Pixel noise without the expected state change does not count.
- Loading is visible on cold load. Critical product copy works if the model is slow.
- `prefers-reduced-motion`: nonessential motion stops or simplifies; configuration still works.
- No WebGL / failed asset: preserve product info, options, and add-to-bag. Do not leave a blank page.
- Canvas content has an accessible name and a text alternative for the current configuration.
- Mobile gets a usable quality tier or a documented fallback. A desktop-only spinning hero is not enough.

Decorative ambient 3D on the home page is not a substitute for the configurator. Do not add 3D that has no product role.

## Content and commerce constraints

- Invent plausible names, prices, lead times, and materials. Mark invented copy as such in delivery notes.
- Currency: USD. At least one option must change price.
- No stock photography of living rooms required; original or clearly licensed assets only. Unknown license → do not use.
- Do not vendor third-party payloads into git unless the license allows and attribution is recorded.
- Do not install a backend, auth, CMS, or payment SDK.

## Quality bar (both treatments)

- Distinctive for a furniture maker, not a generic AI landing page.
- Semantic HTML, keyboard access to navigation, options, and add-to-bag, visible focus.
- Readable contrast for text and controls.
- No horizontal overflow at the QA viewports in `browser-qa.md`.
- Serve over HTTP and inspect in a real browser. Static checks alone are incomplete.

## Out of scope

- Real checkout, shipping, tax, user accounts, admin, search backend.
- Pixel-identical 3D across GPUs.
- Claiming legal compliance for licenses without recorded evidence.
- Deploying the site.

## Stop

When the effort ceiling in `protocol.md` is reached, stop. Deliver what exists, with QA status honest. Unfinished 3D is `fail` or `blocked`, not a screenshot of a canvas tag.

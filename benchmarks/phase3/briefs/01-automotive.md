# Brief 01 — Halcyon Coachworks (Phase 3)

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment. Invented brand.

This is a **business brief**, not a design system. Do not copy a reference site’s layout, copy, or assets. Do not reuse Atelier Lane, Offcut, or Stile.

## Business

**Halcyon Coachworks** commissions a limited-run grand tourer for people who specify a car the way they specify a boat: paint, wheels, and cabin metal they can see before a deposit.

Positioning: coachbuilt, low volume, northern-European restraint. Not a volume OEM configurator, not a supercar meme page, not a marketplace of listings.

Audience: adults who will pay for a touring coupe they will live with for a decade. They need to judge color, wheel stance, and brightwork before they enquire.

Primary conversion: configure the **Halcyon GT** and keep that configuration (options + price) in a client-side enquiry sheet.

## Required pages

1. **Home** — who the coachbuilder is, one path into the GT.
2. **Range** — at least three named variants or sibling models (touring, a more severe spec, and one other). Each must be reachable. Only the GT needs the live configurator.
3. **Configure** — the Halcyon GT. Functional 3D is the buying tool, not a decoration. Price updates with options. Specs remain readable without WebGL.
4. **Enquiry** — client-side selected configuration (paint, wheels, trim, price). Submit may be a non-posting summary. No payments, accounts, or inventory API.

## Functional 3D configurator (blocking)

Primary 3D role: **product inspection**. The user **configures** the car; the scene **changes state**.

Minimum on the GT page:

- Real WebGL or WebGPU scene (depth, camera, geometry, lighting/materials, scene lifecycle). CSS perspective, a static 3D render, video, or an unused `<canvas>` **fails**.
- Orbit or equivalent view control so the user can inspect the object. If the host cannot prove drag, on-page view buttons are acceptable; do not claim a drag pass without a PNG.
- At least **three option groups** that change the rendered object, not only a label:
  - **Paint** (at least three distinct body colors)
  - **Wheels** (at least two distinct wheel designs)
  - **Trim** (at least two distinct cabin / brightwork looks)
- Choosing an option updates **both** the 3D scene and the price/spec summary. At least one option must change price.
- Capture a before/after of one option change as evidence. Pixel noise without the expected state change does not count. Scene and price in the **same** PNG.
- Loading is visible on cold load. Critical copy works if the model is slow.
- `prefers-reduced-motion`: nonessential motion stops or simplifies; configuration still works.
- No WebGL / failed asset: preserve product info, options, and enquiry. Do not leave a blank page.
- Canvas content has an accessible name and a text alternative for the current configuration.
- Mobile gets a usable quality tier or a documented fallback. A desktop-only spinning hero is not enough.

Decorative ambient 3D on the home page is not a substitute. Do not add 3D that has no product role. A scanned GLB is not required; procedural geometry is honest if it reads as a car, not a box labeled “GT”.

## Content and commerce constraints

- Invent plausible names, prices (USD), lead times, and materials. Mark invented copy in delivery notes.
- No unknown-license photography of real cars. Original or clearly licensed assets only.
- Do not vendor third-party payloads into git unless the license allows and attribution is recorded.
- Do not install a backend, auth, CMS, or payment SDK.

## Quality bar (both treatments)

- Distinctive for a coachbuilder, not a generic AI landing page or a Tesla clone.
- Semantic HTML, keyboard access to navigation, options, and enquiry, visible focus.
- Readable contrast. No horizontal overflow at 390 / 768 / 1280 / 1440.
- Serve over HTTP and inspect in a real browser. Static checks alone are incomplete.

## Out of scope

- Real checkout, financing, dealer locator, user accounts, admin.
- Pixel-identical 3D across GPUs.
- Deploying the site.

## Stop

When the effort ceiling in `protocol.md` is reached (1 pass + ≤2 QA rounds), stop. Unfinished 3D is `fail` or `blocked`, not a screenshot of a canvas tag.

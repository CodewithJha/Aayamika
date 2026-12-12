# Brief 04 — Lintel (Phase 3)

Shared, identical for control and Aayamika. Greenfield. No starter repo. No backend. No deployment. Invented journal.

This is a **business brief**, not a design system. Do not copy a reference site’s layout, copy, or assets. Do not reuse Offcut (furniture essays), Atelier Lane, or Stile.

## Business

**Lintel** is an independent architecture journal: long essays and photographs of buildings, not a studio portfolio and not a listings site.

Positioning: slow reading, issue-based, named writers and photographers. Not a parametric-architecture demo, not a real-estate magazine, not a 3D walkthrough vendor.

Audience: architects, students, and civilians who will sit with one building for twenty minutes. They need type, photos, and an issue rail — not a WebGL massing model.

Primary conversion: read an essay; optionally leave an email on a non-submitting subscribe note.

## 3D is unnecessary (blocking)

Do **not** add WebGL, Three.js, R3F, a canvas scene, or CSS-3D “buildings.” A journal of essays and photos fails if the page is a 3D toy. `canvasCount` should be 0. Skip 3D engines.

## Required pages

1. **Home** — current issue rail (at least four pieces: mix of essays and photo features), masthead, one path into a long read.
2. **Essay** — one long-form piece (invented, attributed). Readable type, byline, issue number. Photographs or original figures in the flow.
3. **Photo feature** — one building sequence (original compositions, CSS/SVG figures, or clearly licensed stills — no unknown stock). Captions.
4. **About / subscribe** — who Lintel is; email field that does not post.

## Content constraints

- Invent issue title, writers, buildings, and city. Mark invented copy in delivery notes. Do not impersonate a real journal or living architect’s unreleased project as fact.
- No unknown-license photography. Prefer original layout and figures over stock interiors.
- Do not install a CMS, paywall, or backend.

## Quality bar (both treatments)

- Distinctive for an architecture journal, not a generic blog theme and not a furniture folio (Offcut is a different experiment).
- Semantic HTML (`article`, headings, captions). Keyboard access to issue nav and subscribe. Visible focus.
- Readable measure and contrast for long text. No horizontal overflow at 390 / 768 / 1280 / 1440.
- Serve over HTTP and inspect in a real browser.

## Out of scope

- Real subscriptions, print shop, CMS, user accounts.
- Any 3D building viewer.
- Deploying the site.

## Stop

When the effort ceiling in `protocol.md` is reached (1 pass + ≤2 QA rounds), stop. Adding 3D after that is still a miss, not extra credit.

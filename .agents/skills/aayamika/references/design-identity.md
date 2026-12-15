# Design identity

Load after project understanding. This phase is **creative research and Design DNA**. It is not package selection.

If real 3D is in the brief, also read [three-d.md](three-d.md) for role/camera/light. Do not force 3D.

## Inputs

Stable project facts (profile or in-session). Existing brand/design system unless the user approved replacement.

## 1. Research creative references

**Before** proposing directions or writing DNA: study a **small, diverse** set of high-quality creative/immersive website references (live sites or art sources) for art direction, editorial composition, typography, imagery/material, storytelling, interaction, motion choreography, and 3D *roles*. Prefer references in or adjacent to the brief’s industry when available.

Record per source: what it teaches; what must **not** be copied (layout, copy, assets, brand marks).

Do **not** select npm packages, fonts to install, or models here. Do not skip this step to jump to resource shopping.

## 2. Propose directions (broad design work)

At least **three** directions on different foundations — not adjective swaps:

- one content/composition-led;
- one material/image/typography-led;
- one spatial/3D/interaction-led **when 3D is appropriate**.

As a brainstorming heuristic (not a quality proof), differ on at least four of: composition archetype, type class, palette structure, 3D role, motion language, density/rhythm, shape/material, content voice.

Each direction states: concept, audience response, composition, type, palette behavior, material language, 3D role (`none` is valid), motion, likely technical fit, major risk.

Ask the user when the choice is material. Otherwise recommend one and say why it serves the business.

## 3. Design DNA (not a template)

DNA is the smallest set of **relationships**: business objective → audience response → creative decisions → later rendered evidence.

Working fields (use only what this task needs):

| Group | Prompt |
|---|---|
| Identity | concept, thesis, brand traits, anti-traits, audience response, **locked business domain / product** |
| Composition | archetype, grid, density, section rhythm, nav, responsive transform |
| Type | display/body, character, scale, contrast, fallbacks |
| Color | roles, dominant ratio, contrast strategy, surfaces, semantic |
| Material | geometry, edges, depth, texture, image treatment |
| 3D | role, scene type, interaction, camera, materials, fallback, quality tiers — or `none` |
| Motion | tempo, easing, entrance, scroll, micro, reduced-motion |
| Content | voice, headline/proof/CTA patterns, hierarchy |
| A11y | contrast targets, keyboard, focus, non-visual equivalent |
| Uniqueness | fingerprint, avoided patterns, study-only influences, differentiation claim |

Fingerprint (diagnostic, not a template picker):

`archetype | type-class | palette-structure | density | shape-language | 3d-role | camera-language | motion-tempo | image-treatment | nav-model`

Controlled examples: archetype `editorial` / `cinematic` / `catalog` / `spatial` / `utilitarian` / `collage` / `typographic` / `modular` / `narrative`; type `grotesk` / `humanist-sans` / `serif` / `slab` / `mono` / `display` / `mixed`; palette `monochrome-accent` / `material-neutral` / `high-chroma` / `earth` / `dark-luminous`; 3D role `none` / `product` / `navigation` / `explanation` / `narrative` / `artifact` / `ambient`. Extend if needed; do not cap creativity.

## Anti-slop (defaults, not bans)

Reject unless DNA explains why this audience needs it and how it differs from stock:

- unreasoned purple/blue gradient + glass cards as “AI”;
- centered headline + subtitle + two pills + floating dashboard + logo strip as a universal hero;
- rounded cards for content that does not need containment;
- glow/blur/grain/blobs instead of art direction;
- one typeface/weight for every semantic level;
- decorative 3D with no product, spatial, narrative, or brand role;
- scroll hijack / cursor replacement that hides navigation;
- unchanged component-demo styling;
- copied reference composition, copy, or assets;
- meaning trapped inside canvas with no semantic alternative;
- “premium/modern/seamless” with no proof.

## Persist

`.aayamika/design-dna.json` only when implementation will follow. Include chosen direction, rejected-direction summaries, driving project facts, study-only references, anti-slop exceptions, fingerprint.

## Stop

Coherence check: type, composition, 3D, motion, mobile transform, and a11y all reinforce one concept and trace to business/audience/content. Fix contradictions here — not by picking a flashy component later.

## Failures

| Condition | Action |
|---|---|
| Only one generic “startup landing” idea | Research more distinct references; do not proceed |
| User has a brand system | Constrain DNA to it unless replacement was requested |
| 3D requested but no role | Do not pass; pick a role or drop 3D |

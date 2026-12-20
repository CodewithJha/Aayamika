# Plan and Design DNA

Load for understanding → creative research → DNA → site plan. Do not install, migrate, or shop packages here. Do not preload other references.

Read [resources-and-3d.md](resources-and-3d.md) for role/camera/light tiers on every full-website run. Real sourced 3D is the default (see SKILL.md 3D-by-default). Opt out only when the user explicitly says `"2D only"` or `"no 3D"`.

---

## 0. Layman-Prompt Expansion

Run **before** writing DNA, plan, or code when the ask is a vague 5–15 word layman prompt (e.g. `"make a website around e-commerce"`, `"red or green color ka e-commerce website"`, `"make an edtech website"`).

**Do not** ask the user for a detailed spec. **Do not** settle for a generic template.

Invent and lock, then proceed into §1–3:

| Invent | Rule |
|---|---|
| Brand | Believable, non-cliché name + one-line positioning in a concrete niche (not “ShopEase” / “EduLearn”) |
| Typography | Editorial display + body pairing with a clear contrast strategy |
| Copy / proof | Realistic headlines, metrics, and product/course names — no lorem, no fake Latin |
| Modules | Domain-specific interactive sections (cart/PLP, lesson path, pricing calculator, case grid) — not a stock SaaS hero |
| Color | Rough hints → editorial palette. `"red and green"` → deep forest/pine + oxblood/vermilion + warm bone/charcoal. Never raw `#FF0000` + `#00FF00` |
| **3D centerpiece** | Mandatory unless user opted out. Pick a concrete, domain-relevant **sourced** scene (e.g. CC0 product on a studio turntable; interactive globe / molecule / architecture / mechanical object via Poly Haven / Sketchfab CC0 / Three.js+Drei). Plan provenance before code |

Record the invented brand + 3D centerpiece intent in the profile/DNA so implementation cannot silently drop either.

---

## 1. Project understanding

### Inputs

User prompt; target repository (or greenfield constraints). If a **brief file** is supplied, copy it **verbatim** into the workspace before building — use that brand name; do not invent an alternate maison/label. Redesign of a running fixture: **fixture features** (routes, stack, clickable behavior) win over marketing copy in the brief.

### Funnel

1. List manifests, lockfiles, framework/build config, and README/docs that name stack or commands.
2. Search for framework, styling, UI, animation, 3D, icon, and browser-test dependencies.
3. Read entry points, route table, and one representative page/component — not every file.
4. Follow imports only along paths this request will touch.
5. Summarize evidence. Record unknowns instead of guessing.

Greenfield: clarify audience, pages, content readiness, and brand constraints. Assume a sourced real-3D centerpiece unless the user opted out. Do not invent a framework. Smallest stack that ships the brief. Renderer choice is [resources-and-3d.md](resources-and-3d.md) — do not add React in order to use R3F. On layman prompts, invent brand/DNA/3D first (§0) — do not block on missing brand.

### Record (when the mode persists a profile)

`.aayamika/project-profile.json` — skip unless handoff needs it.

Include: stack/versions (from lockfile/manifest); relevant paths and scripts; existing design tokens / UI / animation / 3D / browser-test capabilities; pages/routes in scope; **locked business domain / product category**; audience and brand facts; constraints; open questions; evidence paths.

`status`: `draft` | `stable`. Promote to `stable` only after conclusions would survive a handoff. Do not copy private source, secrets, or long business prose.

### Stop

Enough to choose a mode and start creative research (or to say the repo cannot run — separately from design quality). Ask only when an unknown **changes the plan** (framework, brand replacement, explicit 3D opt-out, pages in/out). Silence on 3D ≠ opt-out.

| Condition | Action |
|---|---|
| Unknown framework | Record uncertainty; inspect evidence; do not migrate |
| Project does not run | Diagnose and report; not a design failure |
| Existing design system present | Constraint unless user asked to replace it |
| Brief file supplied | Copy verbatim; do not rename the brand |
| Redesign brief vs fixture | Fixture features win; do not add routes from marketing copy |

---

## 2. Design identity (creative research → DNA)

This phase is **creative research and Design DNA**. It is not package selection.

### Inputs

Stable project facts (profile or in-session). Existing brand/design system unless the user approved replacement.

### Research creative references

**Before** proposing directions or writing DNA: study a **small, diverse** set of high-quality creative/immersive website references for art direction, editorial composition, typography, imagery/material, storytelling, interaction, motion choreography, and 3D *roles*. Prefer industry-adjacent references when available.

Record per source: what it teaches; what must **not** be copied (layout, copy, assets, brand marks).

Do **not** select npm packages, fonts to install, or models here. Do not skip this step to jump to resource shopping.

### Propose directions

At least **three** directions on different foundations — not adjective swaps:

- one content/composition-led;
- one material/image/typography-led;
- one spatial/3D/interaction-led (default — omit only on explicit 2D-only / no-3D opt-out).

As a heuristic (not a quality proof), differ on at least four of: composition archetype, type class, palette structure, 3D role, motion language, density/rhythm, shape/material, content voice.

Each direction states: concept, audience response, composition, type, palette behavior, material language, 3D role (`none` only on explicit opt-out), motion, likely technical fit, major risk.

Ask the user when the choice is material. Otherwise recommend one and say why it serves the business.

### Design DNA (not a template)

DNA is the smallest set of **relationships**: business objective → audience response → creative decisions → later rendered evidence.

Working fields (use only what this task needs):

| Group | Prompt |
|---|---|
| Identity | concept, thesis, brand traits, anti-traits, audience response, **locked business domain / product** |
| Composition | archetype, grid, density, section rhythm, nav, responsive transform |
| Type | display/body, character, scale, contrast, fallbacks |
| Color | roles, dominant ratio, contrast strategy, surfaces, semantic |
| Material | geometry, edges, depth, texture, image treatment |
| 3D | role, scene type, interaction, camera, materials, fallback, quality tiers, **sourced provenance** — `none` only on explicit opt-out |
| Motion | tempo, easing, entrance, scroll, micro, reduced-motion |
| Content | voice, headline/proof/CTA patterns, hierarchy |
| A11y | contrast targets, keyboard, focus, non-visual equivalent |
| Uniqueness | fingerprint, avoided patterns, study-only influences, differentiation claim |

Fingerprint (diagnostic, not a template picker):

`archetype | type-class | palette-structure | density | shape-language | 3d-role | camera-language | motion-tempo | image-treatment | nav-model`

Controlled examples: archetype `editorial` / `cinematic` / `catalog` / `spatial` / `utilitarian` / `collage` / `typographic` / `modular` / `narrative`; type `grotesk` / `humanist-sans` / `serif` / `slab` / `mono` / `display` / `mixed`; palette `monochrome-accent` / `material-neutral` / `high-chroma` / `earth` / `dark-luminous`; 3D role `none` / `product` / `navigation` / `explanation` / `narrative` / `artifact` / `ambient`. Extend if needed; do not cap creativity.

### Anti-slop (defaults, not bans)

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

### Persist / stop

`.aayamika/design-dna.json` only when implementation will follow. Include chosen direction, rejected-direction summaries, driving project facts, study-only references, anti-slop exceptions, fingerprint.

Coherence check: type, composition, 3D, motion, mobile transform, and a11y all reinforce one concept and trace to business/audience/content. Fix contradictions here — not by picking a flashy component later.

| Condition | Action |
|---|---|
| Only one generic “startup landing” idea | Research more distinct references; do not proceed |
| User has a brand system | Constrain DNA to it unless replacement was requested |
| No 3D role and user did not opt out | Do not pass; assign a domain-fitted sourced 3D centerpiece |
| Explicit `"2D only"` / `"no 3D"` | `none` is valid; do not force WebGL |

---

## 3. Design planning

Load after Design DNA. Plan the **complete** in-scope site so implementation does not invent IA one component at a time.

If 3D / immersive WebGL is planned, [resources-and-3d.md](resources-and-3d.md) must already have been read.

Planning-only mode **stops after this section’s output** — no selections, no implementation, no QA claims.

### Plan contents

`.aayamika/design-plan.json` or an equally complete in-session plan:

- locked **business domain / product category** from the brief (revisions may not silently change it);
- page and section order with purpose;
- content each section must communicate; copy/assets still missing;
- desktop **and** mobile composition (mobile transforms the identity — it does not only shrink);
- type hierarchy, composition, animation choreography, and meaningful interaction planned as **one** experience;
- interaction and motion moments; one motion language;
- each 3D / immersive element’s **exact function** and **tier** (real 3D vs 2D WebGL atmosphere vs none) — prefer experience roles when a product mesh is unavailable;
- loading and fallback behavior (WebGL/asset failure, reduced motion);
- component boundaries (adapt from existing resources vs skip — never newly authored 3D);
- implementation sequence (structure/content before polish);
- QA gates and any stated performance budget.

Do not name npm packages unless they are already in the project. Resource discovery is the next phase.

### Immersive elements in the plan

Default: at least one real sourced 3D centerpiece with a role. Spec each scene per [resources-and-3d.md](resources-and-3d.md). Label CSS perspective / static render / unused `<canvas>` / 2D WebGL atmosphere honestly — not “real 3D” unless it is. Atmosphere may complement; it does not replace the mandated real-3D centerpiece. Do not put immersive WebGL in every section.

### Stop

A second agent could implement the pages without inventing IA, 3D role/tier, or fallback. Missing user copy is listed, not hallucinated.

| Condition | Action |
|---|---|
| Plan is a component shopping list | Rewrite around content and DNA |
| Immersive WebGL in every section “for impact” | Cut to the one (or few) roles that serve the brief |
| Existing routes/behavior in a redesign | Preserve the fixture contract unless the user asked to change them |
| Resource miss for the planned product mesh | Revise visual approach within the **same domain**; never plan a wrong-domain stand-in |

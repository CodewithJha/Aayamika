# Design planning

Load after Design DNA. Plan the **complete** in-scope site so implementation does not invent information architecture one component at a time.

If 3D is planned, [three-d.md](three-d.md) must already have been read.

## Inputs

Project facts + selected DNA. Planning-only mode **stops after this file’s output** — no selections, no implementation, no QA claims.

## Plan contents

`.aayamika/design-plan.json` or an equally complete in-session plan:

- page and section order with purpose;
- content each section must communicate; copy/assets still missing;
- desktop **and** mobile composition (mobile transforms the identity — it does not only shrink);
- interaction and motion moments; one motion language;
- each 3D element’s **exact function**, or explicit `none`;
- loading and fallback behavior (WebGL/asset failure, reduced motion);
- component boundaries (what to build vs adapt vs skip);
- implementation sequence (structure/content before polish);
- QA gates and any stated performance budget.

Do not name npm packages unless they are already in the project. Resource discovery is the next phase.

## 3D in the plan

Only if the brief or DNA assigned a role. For each scene list: composition, camera, lighting, materials, geometry source (model vs procedural), interaction, loading/compression, renderer lifecycle, quality tiers, mobile/low-power behavior, reduced-motion behavior, visible fallback.

A static render, CSS perspective, or unused `<canvas>` must be labeled as such — not “real 3D.”

## Stop

A second agent could implement the pages without inventing IA, 3D role, or fallback. Missing user copy is listed, not hallucinated.

## Failures

| Condition | Action |
|---|---|
| Plan is a component shopping list | Rewrite around content and DNA |
| 3D in every section “for impact” | Cut to the one (or few) roles that serve the brief |
| Existing routes/behavior in a redesign | Preserve unless the user asked to change them |

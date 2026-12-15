# Design planning

Load after Design DNA. Plan the **complete** in-scope site so implementation does not invent information architecture one component at a time.

If 3D is planned, [three-d.md](three-d.md) must already have been read.

## Inputs

Project facts + selected DNA. Planning-only mode **stops after this file’s output** — no selections, no implementation, no QA claims.

## Plan contents

`.aayamika/design-plan.json` or an equally complete in-session plan:

- locked **business domain / product category** from the brief (revisions may not silently change it);
- page and section order with purpose;
- content each section must communicate; copy/assets still missing;
- desktop **and** mobile composition (mobile transforms the identity — it does not only shrink);
- type hierarchy, composition, animation choreography, and meaningful interaction planned as **one** experience — not bolted on after layout;
- interaction and motion moments; one motion language;
- each 3D / immersive element’s **exact function**, or explicit `none`; prefer experience roles when a product mesh is unavailable;
- loading and fallback behavior (WebGL/asset failure, reduced motion);
- component boundaries (what to adapt from existing resources vs skip — never newly authored 3D);
- implementation sequence (structure/content before polish);
- QA gates and any stated performance budget.

Do not name npm packages unless they are already in the project. Resource discovery is the next phase.

## 3D in the plan

Only if the brief or DNA assigned a role. Spec each scene per [three-d.md](three-d.md). Label CSS perspective / static render / unused `<canvas>` — not “real 3D.” Do not put 3D in every section.

## Stop

A second agent could implement the pages without inventing IA, 3D role, or fallback. Missing user copy is listed, not hallucinated.

## Failures

| Condition | Action |
|---|---|
| Plan is a component shopping list | Rewrite around content and DNA |
| 3D in every section “for impact” | Cut to the one (or few) roles that serve the brief |
| Existing routes/behavior/features in a redesign | Preserve the fixture contract unless the user asked to change them; brief marketing copy does not add routes |
| Resource miss for the planned product mesh | Revise visual approach within the **same domain**; never plan a wrong-domain stand-in |

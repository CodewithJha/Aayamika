# Project understanding

Load only in this phase. Do not install, migrate, or read the whole repository into context.

## Inputs

User prompt; target repository (or greenfield constraints). If a **brief file** is supplied, copy it **verbatim** into the workspace before building — use that brand name; do not invent an alternate maison/label. Redesign of a running fixture: **fixture features** (routes, stack, clickable behavior) win over marketing copy in the brief.

## Funnel

1. List manifests, lockfiles, framework/build config, and README/docs that name stack or commands.
2. Search for framework, styling, UI, animation, 3D, icon, and browser-test dependencies.
3. Read entry points, route table, and one representative page/component — not every file.
4. Follow imports only along paths this request will touch.
5. Summarize evidence. Record unknowns instead of guessing.

Greenfield: clarify audience, pages, content readiness, brand constraints, and what “3D” means. Do not invent a framework. Smallest stack that ships the brief. Renderer choice is [three-d.md](three-d.md) — do not add React in order to use R3F.

## Record (when the mode persists a profile)

`.aayamika/project-profile.json` — skip unless handoff needs it.

Include:

- stack and versions (from lockfile/manifest, not rumor);
- relevant paths and scripts (`dev`, `build`, `lint`, `test`, `preview`);
- existing design tokens, UI kit, animation, 3D, and browser-test capabilities;
- pages/routes in scope;
- business domain / product category (locked — design may revise visuals, not the domain), audience, and brand facts the user supplied;
- constraints (a11y, performance, deploy, “do not replace the design system”);
- open questions;
- evidence paths.

`status`: `draft` | `stable`. Promote to `stable` only after conclusions would survive a handoff.

Do not copy private source, secrets, or long business prose into the file.

## Stop

- Enough to choose a mode and start creative research (or to say the repo cannot run — separately from design quality).
- Ask the user only when an unknown **changes the plan** (framework, brand replacement, 3D yes/no, pages in/out).

## Failures

| Condition | Action |
|---|---|
| Unknown framework | Record uncertainty; inspect evidence; do not migrate |
| Project does not run | Diagnose and report; do not treat as a design failure |
| Existing design system present | Treat as a constraint unless the user asked to replace it |
| Brief file supplied | Copy it in verbatim; do not rename the brand |
| Redesign brief vs fixture | Fixture features win; do not add routes from marketing copy |

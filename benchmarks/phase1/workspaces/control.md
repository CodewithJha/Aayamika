# Control workspace instructions

Copy this file into the **control** workspace as `INSTRUCTIONS.md`, together with `brief.md` and `browser-qa.md` from `benchmarks/phase1/`. Do not copy Aayamika skill files or Aayamika `docs/`.

You are the **control**: a coding agent **without** Aayamika. Same model and tools as the treatment. Fresh session. Empty project.

## Do

1. Read `brief.md`. Build Atelier Lane in this workspace only.
2. Choose any reasonable web stack. Do not migrate later for fashion.
3. Implement the **functional 3D product configurator** as specified (real WebGL/WebGPU; options change the object). Decorative 3D does not count.
4. Serve over HTTP. Follow `browser-qa.md`. Capture screenshots **and** write visual interpretation. If you cannot interpret pixels, ask a person and mark visual gates `blocked` — do not infer quality from the DOM.
5. Write evidence under `evidence/` as listed in `protocol.md` §5.
6. Stop at the effort ceiling: one implementation pass to first browser inspection, then at most three correction rounds.

## Do not

- Read or follow Aayamika skills, `registries/`, Design DNA contracts, or this repo’s `docs/` except the copied brief/QA files.
- Touch the treatment workspace or share caches/state.
- Fake 3D with CSS perspective, video, or a static render.
- Invent QA scores or performance numbers.
- Deploy, add a backend, or git init unless the operator separately asks.
- Continue after the budget just because the site is imperfect. Leave blockers as `fail` / `blocked`.

## Delivery

When you stop, `evidence/delivery.md` lists scope, dependencies, licenses/attribution, QA statuses, and known limitations. Honest incomplete work beats a claimed pass.

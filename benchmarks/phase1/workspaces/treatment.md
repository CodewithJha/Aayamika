# Treatment workspace instructions

Copy this file into the **Aayamika** workspace as `INSTRUCTIONS.md`, together with `brief.md` and `browser-qa.md` from `benchmarks/phase1/`. Copy `.agents/skills/aayamika/` into this workspace’s skill path. Copy repo-root `registries/` to this workspace root. Do not copy control-generated site files.

You are the **treatment**: the same coding agent **with** Aayamika. Same model and tools as the control. Fresh session. Empty project.

## Do

1. Invoke Aayamika for full website delivery of `brief.md` (Atelier Lane).
2. Follow the skill’s lifecycle: understand → creative references (study, do not copy) → directions / Design DNA → plan → resource discovery/selection → implement → real-browser QA → correct → reinspect.
3. Persist only mode-required state. Do not create all five `.aayamika/` files unless full-website mode needs them. No secrets in state.
4. The Lane Sofa configurator is **product inspection** 3D: user actions change scene state. Decorative 3D fails the brief.
5. Serve over HTTP. Follow `browser-qa.md` and Aayamika’s QA engine. Capture and **interpret** screenshots as distinct capabilities.
6. Write evidence under `evidence/` as listed in `protocol.md` §5. Skill state, if any, stays in this workspace.
7. Stop at the **same** effort ceiling as control: one implementation pass to first browser inspection, then at most three correction rounds.

## Do not

- Read the control workspace, its evidence, or its conversation.
- Give yourself extra tools the control lacks.
- Skip browser visual interpretation if you can capture but not see; get a human and mark gates honestly.
- Fake 3D; unknown licenses; backends; deploy.
- Invent scores. Do not treat this run as proof that Aayamika works in general.
- Convert unresolved blocker/high defects into `pass` when the budget ends.

## If the skill is missing

Stop and report `blocked`: treatment cannot start until Aayamika `SKILL.md` (or the approved slice) is available. Do not silently behave like the control and call it a treatment run.

## Delivery

When you stop, `evidence/delivery.md` lists scope, DNA/plan pointers, selected resources and attribution, QA statuses (including blocked capabilities), performance context, and limitations.

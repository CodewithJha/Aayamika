# Phase 3 workspace names

Ten isolated directories, **outside** this repo. Do not create them during prep. Do not commit experiment site code here.

Pattern: `Aayamika-exp-p3-{auto,luxwatch,sportswatch,arch,saas}-{control,treatment}`

Suggested full paths:

```text
/Users/priyanshujha/Projects/Aayamika-exp-p3-auto-control
/Users/priyanshujha/Projects/Aayamika-exp-p3-auto-treatment
/Users/priyanshujha/Projects/Aayamika-exp-p3-luxwatch-control
/Users/priyanshujha/Projects/Aayamika-exp-p3-luxwatch-treatment
/Users/priyanshujha/Projects/Aayamika-exp-p3-sportswatch-control
/Users/priyanshujha/Projects/Aayamika-exp-p3-sportswatch-treatment
/Users/priyanshujha/Projects/Aayamika-exp-p3-arch-control
/Users/priyanshujha/Projects/Aayamika-exp-p3-arch-treatment
/Users/priyanshujha/Projects/Aayamika-exp-p3-saas-control
/Users/priyanshujha/Projects/Aayamika-exp-p3-saas-treatment
```

Fixture (redesign source for 05 only; not a scored site):

```text
/Users/priyanshujha/Projects/Aayamika-exp-p3-saas-fixture
```

If that fixture is missing at run time, create it **once** to match `briefs/05-saas-redesign.md` (Vite + vanilla boring dashboard), then copy it independently into `…-saas-control` and `…-saas-treatment`. Do not share `node_modules` or dist.

## How later agents launch a pair

1. Create the two named directories. Empty for 01–04. For 05, copy the fixture into each.
2. Copy the matching brief into both.
3. Treatment only: copy `.agents/skills/aayamika/` and `registries/` from Aayamika at freeze hash `bfc6613fa6c61a74b4b8374050862b59b1afae58`. Control must not receive them.
4. Two **fresh** sessions. Same model/version. Same tools. Same effort ceiling (`protocol.md` §4).
5. Implement in that workspace only. Serialize browser QA (`protocol.md` §5).
6. Write evidence under that workspace’s `evidence/`.
7. After both stop, a **separate** reviewer fills `scorecard.md`.

Control never reads treatment. Treatment never reads control. Neither reads Phase 1/2 experiment sites except as “do not reuse” paths in the protocol.

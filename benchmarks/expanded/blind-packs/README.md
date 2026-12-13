# Blind packs

Unlabeled A/B PNGs for independent reviewers. Key is sealed (`assignment.key`).

**Status: review pending.** No independent reviewer filed scores. Do not treat operator notes as blind scores. Do not invent A/B preferences.

Packs now have A and B for pairs 01–10 (home, 390, loans, holds, or configure as captured). 390 is not present for every pair.

```text
blind-packs/
  assignment.key          # sealed; not for reviewers
  pairs/{nn}/{A,B}/       # home, journey, 390, 3D before/after if any
```

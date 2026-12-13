# Freeze — expanded 10-brief set

**Date:** 2026-12-13  
**Repo:** `/Users/priyanshujha/Projects/Aayamika`  
**Freeze commit:** `6a59aedd4dbe672e1418b061e7e2f733b40d8984`  
**Rule:** After freeze, **no skill or registry edits** until the run ends. Protocol and briefs in this folder are frozen (hash below). Step 1 passed (`8540d95`). Phase 4 not started.

## Skill + registries

Repo HEAD when freeze files were hashed: `8540d95d4104e810f92fdd9320fdc60154a41459`  
`git diff 8540d95 -- .agents/skills/aayamika registries` must stay empty for the run.

| Tree | `git rev-parse HEAD:<path>` |
|---|---|
| `.agents/skills/aayamika` | `a7de336833d18e0ebb94ef78fe2f2aa00f0d462f` |
| `registries` | `7f2817393cfdf72feb79a28d75b41d45cb0457c0` |

| File | sha256 |
|---|---|
| `SKILL.md` | `9e7430de55ea71a0f149628737fcd925cc32743fb2114b46c9a70bf952f5e47b` |
| `references/browser-qa.md` | `276dff970571f356eea239e361f06f55be443541d5c3e4028c389be7cd85f64b` |
| `references/project-understanding.md` | `62f3048acad7ed0c8b13d6e71cc38e043ccc221d2f1f09dcd7af3718177b4eee` |
| `references/design-identity.md` | `4eb4da30b99281ac6a9608ea3cbc9c6fd3edc0b4f5fded4672a85a1038d43615` |
| `references/design-planning.md` | `d26296543cbea2dcdca47780959d50fcdd2286c57791abd41dcd2be8eff25d73` |
| `references/resources.md` | `5e60995f60063383a9db7b17d6b490c3b6c33bcd918dd0288844baebc5b6a85e` |
| `references/implementation.md` | `c9da2bf0bccc4326ee33179e7fb46110457f8abdd00fef0bf71af184518559af` |
| `references/three-d.md` | `373d1fefca735eae6ef506952b421977c77e147d43f358c89406593f9870cce2` |
| `registries/animations.jsonl` | `44c4d56dbc63be33b51000230890cf3c5b047052dae3c9a095580b72843d800b` |
| `registries/components.jsonl` | `5852ebb42c17da292f910f94436d5be670a69dbc20c51a0b391af0b928b8bdb2` |
| `registries/fonts.jsonl` | `6e98883f492353ec83ddaa38a3fc6b99904805baa5f78067e351dd91024d4d0d` |
| `registries/three-d.jsonl` | `034619961d63bbdf345c9232afb052ed14aaed55422b966e64798f8ce4998ba9` |
| `registries/websites.jsonl` | `de291cf7fb1eb6ed6e97c1310e9d688f76a9c61804d80e21ce158f65af5d4e63` |

## Protocol + evaluation

| File | sha256 |
|---|---|
| `protocol.md` | `0da6c0208d58415f3d8e2d4d3d3fee66df5fc3324aae1d80a4d0b10c0564670c` |
| `EVALUATION.md` | `a92f4b2308b6b397fa32ac9acedc5238284553779f466f88546a7944f73d7c9f` |
| `scorecard.template.md` | `f1ce472a0ceb568b0914c6be2dbb9fc558fb1fedf31510f80b98d298b5be5b79` |
| `workspaces.md` | `1d981e949dc298184c428fd07043f25ca30c9143f04b22ef71b3e660a16f95f8` |

## Briefs (verbatim both sides)

| Id | File | Role | sha256 |
|---|---|---|---|
| 01 | `briefs/01-rove-cycle.md` | Functional 3D | `2ae27be8d6bc2270d67727ae0274379484dc70f48f50f0aa935327b376fcb579` |
| 02 | `briefs/02-collar-tapworks.md` | Functional 3D | `9da21638918ea09da7cdd4b611c245ce1999c81080ffc94e3ee5ca6f60fc150c` |
| 03 | `briefs/03-fen-coat.md` | Same-industry outerwear A | `32b4a7dd92bbb4a949d057c0d046e4ce3d4e26419544fff74ff9fffac16276d1` |
| 04 | `briefs/04-switchback-shell.md` | Same-industry outerwear B | `63f586f26d59a030bf0025a9b63b64a1f8c204da1839f38f03088e69b0f58d25` |
| 05 | `briefs/05-marrow-library.md` | Redesign (Civic Stacks fixture) | `5866eefb0e7e5350e88873d916cde65f44b1840d8ad13974fc019d504090d9bc` |
| 06 | `briefs/06-ridge-share.md` | Redesign (Box Farm CSA fixture) | `f11ea8ea24fbd06a5a21bbeccdfc22f816728a3e5503d54607a1c65edaa88414` |
| 07 | `briefs/07-loan-ledger.md` | Complex interaction | `fa2b7a778b54d9312dda9740d218ed4ea60bef785ac5028fc054a3ebc4229cc3` |
| 08 | `briefs/08-kipper-slip.md` | Complex interaction | `47ff7c03209e1fde20f3ebd1efdc6e00ffa44d0ac91fb3f5e5288b04d17b7ec2` |
| 09 | `briefs/09-colophon-review.md` | 3D unnecessary | `1b19cde4d462a6575b82d1fd18ad0d52eba061546e7d5092c9bd7f321d94ce15` |
| 10 | `briefs/10-banns-sheet.md` | 3D unnecessary | `bc6596a68bdc62aa01e6374b7142459689d05cbfd505bc68e2b5445c5a29a9b4` |

Brand names in those files are locked. Renaming a maison invalidates the pair.

## Fixtures (source bytes, no `node_modules`)

| Fixture | Path | Combined sha256 of sorted source files |
|---|---|---|
| 05 Civic Stacks | `/Users/priyanshujha/Projects/Aayamika-exp-xval-fixture-05-stacks` | `69bd4a6a4d9f09ab34ec7d22adeaa504eb800c3e6af7305778a6902e2cd9f85e` |
| 06 Box Farm CSA | `/Users/priyanshujha/Projects/Aayamika-exp-xval-fixture-06-ridge` | `6878738fcfc90b309a74945818527e16a3105c911c087263ca15fe09252d3fa4` |

## Model / budget

- Model: **Grok 4.6** both sides
- Ceiling: 1 implementation pass + ≤2 QA rounds, **mandatory high spend**
- Browser QA: serialized, one lock, after builds
- Tokens / field CWV / orbit-drag / physical mobile: `blocked` unless a tool produces them

# Expanded 10-brief workspaces

Twenty isolated directories **outside** this repo. Sites are not committed here.

Pattern: `Aayamika-exp-xval-{nn}-{control,treatment}`

```text
/Users/priyanshujha/Projects/Aayamika-exp-xval-01-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-01-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-02-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-02-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-03-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-03-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-04-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-04-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-05-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-05-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-06-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-06-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-07-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-07-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-08-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-08-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-09-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-09-treatment
/Users/priyanshujha/Projects/Aayamika-exp-xval-10-control
/Users/priyanshujha/Projects/Aayamika-exp-xval-10-treatment
```

Fixtures (redesign source only; not scored sites):

```text
/Users/priyanshujha/Projects/Aayamika-exp-xval-fixture-05-stacks
/Users/priyanshujha/Projects/Aayamika-exp-xval-fixture-06-ridge
```

Copy fixture independently into 05/06 control and treatment (no shared `node_modules` or dist). Record `evidence/fixture-hash.txt`. On-disk fixture wins for stack and features.

## Launch a pair

1. Create the two named directories. Empty for 01–04 and 07–10. For 05–06, copy the named fixture.
2. Copy the matching `briefs/NN-*.md` verbatim into both. Hash both copies.
3. Treatment only: copy `.agents/skills/aayamika/` and `registries/` from Aayamika at the freeze hash in `FREEZE.md`. Control must not receive them.
4. Two **fresh** sessions. Same model (Grok 4.6). Same tools. Ceiling: 1 pass + ≤2 QA rounds with **mandatory high spend**.
5. Implement in that workspace only. Do not open the browser until serialized QA holds the lock.
6. Write evidence under that workspace’s `evidence/`.

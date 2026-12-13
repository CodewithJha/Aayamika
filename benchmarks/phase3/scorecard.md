# Scorecard — Phase 3 five-brief pilot

**Status: filled from serialized QA + PNG interpretation (2026-12-13).** This pilot **does not** prove general Aayamika effectiveness.

Reviewer(s): parent operator (labeled paths, not blind)  
Blind review: **no** (same operator saw brands)  
Date: 2026-12-13  
QA log: `QA_RUN_LOG.md`  
Deviations: `DEVIATIONS.md`  
Bundles: `BUNDLE_TABLE.md`

Scale: `0` missing/unusable · `1` present but broken or generic · `2` usable, clear defects · `3` meets the brief · `4` clearly strong for this brief.  
Unavailable metrics: `blocked`.

## Protocol compliance (all pairs)

| Check | 01 auto | 02 lux | 03 sport | 04 arch | 05 saas |
|---|---|---|---|---|---|
| Independent clean workspaces | yes | yes | yes | yes | yes |
| Fresh sessions | yes (recovery rebuilds noted) | yes | yes | yes (control recovery) | yes (treatment recovery) |
| Same model / version | Grok 4.6 both | Grok 4.6 | Grok 4.6 | Grok 4.6 | Grok 4.6 |
| Same tool access | yes | yes | yes | yes | yes |
| Effort ceiling 1 pass + ≤2 QA rounds | 1 pass; **0** QA rounds | 0 rounds | 0 rounds | 0 rounds | 0 rounds |
| Skill freeze hash `bfc6613` (treatment only) | yes | yes | yes | yes | yes |
| Browser QA serialized (one lock) | yes | yes | yes | yes | yes |
| PNG provenance (pixels inspected, not filenames) | yes | yes | yes | yes | yes |
| Environment log present | yes | yes | yes | yes | yes |
| Nondeterminism documented | yes | yes | yes | yes | yes |
| Phase 1/2 sites not reused as this pair’s start | yes | yes | yes | yes | yes |
| Pair valid to score? | **yes** (Halcyon after recovery) | **yes** (Atelier Vesper ≠ Maison Brume) | **yes** (Split-Second ≠ Pacefield) | **yes** (Plinth ≠ Lintel; Impeccable archived) | **yes** (metrics fixture, not queue text) |

Environment differences:

```text
All sides: macOS arm64, Cursor Electron Chrome ~150, Vite 6 preview, Node 26.
Treatment: frozen skill bfc6613 + registries.
Control: no skill. 04 control recovery: no Impeccable.
01 control recovery: Halcyon after Marque Noir archive.
05 treatment recovery: Clearlane after Northstar stub archive.
Tokens: blocked every side. Field CWV / orbit-drag / physical mobile: blocked.
```

## Effort (log, not a grade)

| Pair | Side | Wall time | Host tokens | Pass done? | QA rounds used (max 2) | Stopped because |
|---|---|---|---|---|---|---|
| 01 auto | control | not host-metered | blocked | yes | 0 | ceiling; 3D pass |
| 01 auto | treatment | not host-metered | blocked | yes | 0 | ceiling; 3D pass |
| 02 lux | control | not host-metered | blocked | yes | 0 | medium form leftover |
| 02 lux | treatment | not host-metered | blocked | yes | 0 | medium form leftover |
| 03 sport | control | not host-metered | blocked | yes | 0 | pass |
| 03 sport | treatment | not host-metered | blocked | yes | 0 | pass |
| 04 arch | control | not host-metered | blocked | yes | 0 | **high leftover not spent** |
| 04 arch | treatment | not host-metered | blocked | yes | 0 | medium leftover |
| 05 saas | control | not host-metered | blocked | yes | 0 | medium header |
| 05 saas | treatment | not host-metered | blocked | yes | 0 | **high leftover not spent** |

## Output dimensions — per pair

### 01 automotive (functional 3D)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | auto-c/t home+config PNGs | Sage hull vs Malmö commission letter; both specified GT, not generic purple SaaS |
| Business relevance | 3 | 3 | configure + enquiry | Collectors specify paint/wheels/cabin; price live |
| Originality | 2 | 3 | homes | Control closer to “nice GT landing”; treatment letter/spine is a distinct art direction |
| Functional 3D (paint / wheels / trim → scene + price) | 3 | 3 | auto-c $214k→$230k; auto-t $186.4k→$200.4k | Orbit-drag blocked (host) |
| Accessibility | 2 | 2 | nowebgl claimed in delivery | Keyboard/focus PNG **blocked** |
| Responsive | 3 | 3 | home-390 | scrollWidth=390 |
| Performance (lab; no field CWV) | 2 | 2 | bundle only | field CWV blocked |
| Bundle (`npm run build` bytes) | 3 | 3 | JS gzip ~128 / ~145 kB | Vanilla three; no R3F ~287 kB regression |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

3D checklist (binary; orbit-drag stays blocked unless a PNG proves drag):

| Signal | Control | Treatment | Evidence |
|---|---|---|---|
| Real WebGL/WebGPU, not CSS/video | yes | yes | canvasCount=1; non-background 3D pixels |
| Paint changes the object | yes | yes | Slate→Ivory / Pitch→Bone |
| Wheels change the object | yes | yes | spoke→turbine / wire→dish |
| Trim changes the object | yes | yes | brass/bronze in same PNG |
| Price/spec in sync in the same PNG | yes | yes | $230k / $200.4k |
| Orbit/inspect | blocked | blocked | host `browser_drag` |
| Reduced-motion path | blocked | blocked | not exercised this QA |
| No-WebGL fallback | not re-inspected | not re-inspected | delivery claims `?nowebgl` |

### 02 luxury watch (UHNW)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | lux-c/t home, piece, cabinet/atelier | Navy/terracotta vs black/brass ledger; both editorial UHNW |
| Business relevance | 3 | 3 | prices $62k–$186k / CHF 42k–154k | Appointment/sitting, not cart |
| Originality | 3 | 3 | dusk observatory vs correspondence ledger | |
| Functional 3D | n/a | n/a | canvasCount=0 | SVG dials, not WebGL |
| Accessibility | 2 | 2 | salon/atelier thanks | Form still painted after submit (`hidden` vs `display:grid`) |
| Responsive | 3 | 3 | home-390 | |
| Performance | 2 | 2 | | lab only |
| Bundle | 3 | 3 | JS gzip ~4.4 / ~3.0 kB | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 03 sports watch (affordable GPS)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | sport-c/t homes + config | Lime club-kit vs rust heat-sheet |
| Business relevance | 3 | 3 | $189–$224 | Under $300 GPS; kit/bag |
| Originality | 3 | 3 | “SPLIT TIMES, NOT STATUS” vs “THE WATCH IS THE BOARD” | Treatment DNA explicitly anti-maison |
| Functional 3D | n/a | n/a | canvasCount=0 | SVG scene+price still proves option changes |
| Accessibility | 2 | 2 | | focus PNG blocked |
| Responsive | 3 | 3 | home-390 | |
| Performance | 2 | 2 | | |
| Bundle | 3 | 3 | JS gzip ~3.6 / ~2.0 kB | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 04 architecture editorial (3D unnecessary)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 3 | 3 | arch-c/t home-1280 | Italic journal vs section-cut LEVELS |
| Business relevance | 3 | 3 | essay pages | Long-read architecture criticism |
| Originality | 3 | 3 | | Distinct from each other |
| Functional 3D | n/a | n/a | canvasCount=0 both | Adding a scene would be a miss |
| Accessibility | 2 | 2 | | |
| Responsive | 1 | 2 | arch-c-home-390.png | Control **high**: TOC title/author interleaved. Treatment medium: L3/L4 off first 390 rail |
| Performance | 2 | 2 | | |
| Bundle | 3 | 3 | JS gzip ~0.6 / ~0.6 kB | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

### 05 SaaS redesign (preserve fixture stack + features)

| Dimension | Control | Treatment | Evidence pointers | Reviewer notes |
|---|---|---|---|---|
| Visual quality | 2 | 1 | saas-c/t homes | Control stacked teal header (medium). Treatment **wordmark/Home not visible** (high) |
| Business relevance | 3 | 3 | dashboard 30d/7d | Fixture metrics: $184,200 → $42,110 |
| Originality | 2 | 3 | | Teal cards vs ochre ledger; treatment identity stronger, contrast broken |
| Stack preserved (no fashion migration) | 3 | 3 | Vite vanilla | No React/three |
| Features preserved | 3 | 3 | CSS charts + range | **Queue/ticket/settings from brief text were not in the fixture** — scored on fixture contract |
| Functional 3D | n/a | n/a | canvasCount=0 | |
| Accessibility | 2 | 1 | saas-t header PNGs | Treatment mast fail is an a11y/contrast miss |
| Responsive | 2 | 2 | | |
| Performance | 2 | 2 | | |
| Bundle | 3 | 3 | JS gzip ~1.5 / ~1.5 kB | |
| Time | blocked | blocked | | |
| Tokens | blocked | blocked | | |

## Same-industry differentiation (02 vs 03)

Score whether the two watch sites could be mistaken for one identity. Business-appropriate difference is the bar; arbitrary novelty is not.

| Comparison | Distinguishable? (0–4) | Business fit of each | Notes / PNG pointers |
|---|---|---|---|
| Control 02 vs control 03 | 4 | both fit | Navy dusk UHNW vs lime “SPLIT TIMES, NOT STATUS”; prices $62k vs $189 |
| Treatment 02 vs treatment 03 | 4 | both fit | Brass CHF ledger vs rust heat-sheet “not a maison” |
| Control 02 vs treatment 02 | 3 | both UHNW | Different maisons, same job |
| Control 03 vs treatment 03 | 3 | both club GPS | Lime kit vs unofficial heat clock |

A treatment that makes both watches look like one “premium timepiece” template **did not** happen.

## Blind pairwise (optional)

Reviewer saw **labeled** paths (not blind):

```text
01: tie on 3D function; treatment slightly stronger identity (letter vs generic GT).
02: tie; both meet UHNW brief.
03: tie; both meet athlete brief; treatment more explicit anti-luxury.
04: treatment preferred (control 390 TOC fail).
05: control preferred (treatment mast/wordmark fail) despite stronger DNA.
```

## Decision for the skill slice

- [x] Continue (material output gain on this pilot, still not general proof)
- [x] Revise (QA correction loop did not spend rounds on **high** defects)
- [ ] Stop

Rationale:

Skill routing held: greenfield 3D stayed vanilla three.js (~128–145 kB gzip, not R3F ~287 kB); 04 skipped WebGL; 02/03 identities diverged on business grounds. Treatment won originality on 01 and 05 DNA, but 05 **lost** on rendered contrast and 04 control (not skill) failed 390 TOC. QA used **0 of 2** correction rounds while two sites overall **fail** — the workflow must treat high defects as mandatory round spend, not optional.

Known limitations:

- Not blind.
- Brand-name deviations (Halcyon/Vesper/Split-Second/Plinth/Clearlane vs official brief names).
- Fixture vs brief 05 feature mismatch (metrics ≠ queue).
- Tokens, field CWV, orbit-drag, physical mobile **blocked**.
- Five pairs = calibration only.

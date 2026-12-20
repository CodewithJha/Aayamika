# Aayamika Design System

Status: **Proposed Design DNA contract**. This document governs how Aayamika creates systems; it is not a reusable visual theme.

## 1. Design DNA

Design DNA is Aayamika's primary differentiator: the smallest explicit set of relationships that turns business objectives, audience, content, and brand constraints into a coherent rendered experience. It is not a component kit, style label, fixed taxonomy, or predefined aesthetic.

The chain must be visible: **business objective → desired audience response → creative decisions → rendered evidence**. Reference sites inform vocabulary and possibilities without donating their composition, copy, or asset arrangement. Existing brand guidelines and design systems are authoritative constraints unless the user approves replacement.

### Proposed working fields

| Group | Required fields |
|---|---|
| Identity | `conceptName`, `oneSentenceThesis`, `brandTraits`, `antiTraits`, `audienceResponse` |
| Composition | `archetype`, `gridLogic`, `density`, `sectionRhythm`, `navigationModel`, `responsiveTransformation` |
| Typography | `displayFamily`, `bodyFamily`, `typeCharacter`, `scaleLogic`, `contrastPattern`, `fallbacks` |
| Color | `paletteRoles`, `dominantRatio`, `contrastStrategy`, `surfaceBehavior`, `semanticColors` |
| Shape/material | `geometry`, `edgeLanguage`, `depthLanguage`, `texture`, `imageTreatment` |
| 3D | `role`, `sceneType`, `interaction`, `cameraLanguage`, `materialLanguage`, `fallback`, `qualityTiers` |
| Motion | `tempo`, `easingCharacter`, `entranceLogic`, `scrollLogic`, `microInteractions`, `reducedMotion` |
| Content | `voice`, `headlinePattern`, `proofPattern`, `ctaBehavior`, `contentHierarchy` |
| Accessibility | `contrastTargets`, `keyboardModel`, `focusTreatment`, `nonVisualEquivalent` |
| Uniqueness | `fingerprint`, `avoidedPatterns`, `referenceInfluences`, `differentiationClaim` |

Fields are prompts for relationships, not mandatory ceremony for every mode. A focused task records only applicable decisions. The composition, typography, content, imagery, interaction, motion, and any 3D must reinforce one another across pages and responsive states.

## 2. Direction generation

**Proposed.** For broad work, research references first, then generate multiple directions using different foundations—not adjective swaps:

- one content/composition-led direction;
- one material/image/typography-led direction;
- one spatial/3D/interaction-led direction when technically appropriate.

As an **experimental heuristic**, directions should differ on at least four major axes:

1. composition archetype;
2. typography class;
3. palette structure;
4. 3D role;
5. motion language;
6. density and rhythm;
7. shape/material language;
8. content voice.

Changing type, palette, motion, or density does not by itself establish visual distinctness. The agent may recommend a direction, but selection evidence must connect to business goals, audience, content, brand, and project constraints.

## 3. Anti-slop rules

These are defaults, not a ban on any isolated technique.

### Reject by default

- Purple/blue gradient plus glass cards as an unreasoned “AI” aesthetic.
- Centered headline, subtitle, two pill buttons, floating dashboard, and logo strip as a universal hero.
- Sticky top-bar + left-text/right-boxed-3D split-hero + 3-equal-card grid as a universal landing template (see ADR-018 Structural Archetypes).
- Repeated rounded cards for content that does not need containment.
- Random glow, blur, grain, or blobs used to substitute for art direction.
- One typeface and one weight across every semantic level.
- Decorative 3D with no content, interaction, or narrative role.
- Excessive scroll hijacking, cursor replacement, or motion that obscures navigation.
- Component-demo styling left unchanged.
- Copied reference composition, copy, or asset arrangement.
- Hidden content inside canvas without a semantic alternative.
- “Premium,” “modern,” “seamless,” and similar claims without concrete proof.

### Allowed when deliberate

Any pattern above may be used if the DNA states why it fits the audience, how it differs from stock execution, and how accessibility/performance are protected.

## 4. 3D role taxonomy

**Proposed.** Every requested 3D element selects one primary role:

| Role | Meaning | Pass signal |
|---|---|---|
| Product inspection | View, rotate, configure, or explain an object | User action changes a meaningful view/state |
| Spatial navigation | Space organizes content or navigation | Movement reveals or selects content |
| Data/object explanation | 3D clarifies structure, relation, or behavior | Scene communicates information unavailable from decoration alone |
| Narrative sequence | Camera/object state advances a story | Sequence aligns with content beats and remains controllable |
| Brand artifact | A unique interactive object embodies identity | Object is recognizable, purposeful, and not a stock background |
| Ambient world | Environment establishes place or mood | Scene supports legibility and has a lightweight fallback |

“Decorative background” alone is not a sufficient role when the user explicitly requests functional 3D.

Real 3D means a WebGL/WebGPU-rendered scene with depth, camera, geometry, lighting/material behavior, and scene lifecycle. CSS perspective, static 3D renders, video, and decorative 2D animation can be valid design choices but must be labeled accurately.

The plan covers scene composition, camera language, lighting/materials, existing model/texture/source resources (ADR-017: no newly authored procedural meshes/shaders), loading/compression, interaction, render scheduling, disposal/context lifecycle, adaptive quality, mobile/low-power, reduced motion, and WebGL/asset failure fallback. Do not force 3D into every site or section. If no suitable resource exists, revise the plan — do not invent geometry.

## 5. Coherence checks

Before implementation, the agent asks:

- Does typography express the named concept?
- Does composition reinforce content priority?
- Does 3D have one primary role and a bounded visual hierarchy?
- Do motion tempo and camera behavior belong to the same identity?
- Does mobile transform the composition rather than merely shrink it?
- Are accessible alternatives part of the design, not an afterthought?
- Can all major choices be traced to business, audience, or content?

A contradiction is resolved in DNA before components are selected.

Across multiple pages, recurring type roles, spatial logic, image treatment, interaction language, motion timing, and 3D behavior must feel related without making every page identical.

## 6. Uniqueness fingerprint

The fingerprint is a compact categorical representation:

```text
archetype | type-class | palette-structure | density | shape-language |
3d-role | camera-language | motion-tempo | image-treatment | nav-model
```

Examples of controlled vocabulary:

- archetype: editorial, cinematic, catalog, spatial, utilitarian, collage, typographic, modular, narrative;
- type class: grotesk, humanist sans, neo-grotesk, serif, slab, monospace, display, mixed;
- palette structure: monochrome-accent, split-complement, material-neutral, high-chroma, earth, dark-luminous;
- 3D role: none, product, navigation, explanation, narrative, artifact, ambient.

The vocabulary is descriptive and extensible. It must not become a template selector or cap creative directions.

## 7. Diversity-aware retrieval

Resource selection penalizes candidates that:

- repeat a dominant component or visual source already used;
- match too many fingerprint axes from a recent same-industry example;
- force the design toward a catalog demo;
- introduce a second incompatible motion or material language.

The selection engine favors complementary resources and records intended restyling. Diversity never overrides license, accessibility, compatibility, or functional fit.

## 8. Rendered-output differentiation

Meaningful difference is evaluated from the actual websites, not only DNA files. Reviewers compare:

- silhouette and composition at representative viewports;
- hierarchy, typography behavior, content framing, imagery/material treatment;
- navigation and interaction model;
- motion rhythm and state transitions;
- 3D role, camera, material, and interaction where used;
- cross-page consistency and business/audience relevance;
- resemblance to generic generated patterns or to references.

Use blind pairwise review where possible. A reviewer should be able to explain the experiential difference without relying on brand names or token values. Fingerprints diagnose convergence; they do not prove originality or quality.

## 9. Same-industry differentiation benchmark

**Proposed experiment.** Counts must match sample size. Numeric spread never outranks business relevance.

### 9.1 3–5-brief pilot — diagnostic observations only

1. Run Design Identity and Planning independently on 3–5 briefs.
2. Record pairwise overlap on the ten fingerprint axes, repeated major-axis tuples, and resource/source concentration.
3. Human-review direction summaries and hero compositions for distinguishability **and** business fit.

Do **not** apply the §9.2 numeric bars here: “four archetypes across five runs,” “three 3D roles,” or “no resource in more than two runs” are not valid pass/fail tests on a 3–5 sample. Shared resources or similar axes are acceptable when they serve the brief. Flag unexplained sameness; do not incentivize arbitrary visual difference.

### 9.2 10–20-brief benchmark — candidate acceptance (uncalibrated)

Expand only after workflow stability. Candidate bars for this larger sample:

- no pair matches more than 5 of 10 categorical axes;
- no pair shares the same combination of archetype + type class + palette structure + 3D role;
- at least four distinct composition archetypes appear across the set;
- at least three distinct 3D roles, including `none` where appropriate, appear;
- no identity-defining resource is selected in more than ~20% of runs (infrastructure excepted);
- reviewers can distinguish each direction without seeing brand names;
- all evaluated outputs still satisfy their business briefs.

These remain uncalibrated until the pilot. No numeric threshold can overrule clearly generic, incoherent, or business-inappropriate rendered output. High numeric diversity with weak business fit is a failure.

## 10. Responsive identity

**Proposed.** Responsive design preserves the identity's logic:

- spatial desktop layouts may become sequenced stories on mobile;
- detailed 3D may use lower quality, constrained interaction, poster fallback, or a focused viewer;
- typography preserves contrast relationships within safe bounds;
- motion reduces amplitude and concurrency before content is removed;
- navigation remains semantic and keyboard/touch usable.

## 11. Design evidence

`design-dna.json` records:

- chosen direction and rejected direction summaries;
- project facts that drove the choice;
- source references used for study, with “study, do not copy” notes;
- exceptions to anti-slop rules;
- fingerprint and benchmark vocabulary version.

## 12. Open questions

1. **Open Question:** Approve a 3–5 brief diagnostic pilot before applying §9.2 bars to a 10–20 brief benchmark?
2. **Open Question:** Should the 5-of-10 pairwise match threshold be stricter after baseline testing of the larger set?
3. **Open Question:** Should recent-project fingerprints remain local user state, or should only test fixtures be compared?

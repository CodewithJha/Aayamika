# Aayamika Research

Research date: **2026-12-08**  
Status: **Confirmed findings from cited sources**, with recommendations labeled **Proposed** and uncertainties labeled **Open Question**.

## 1. Method

Research prioritized official specifications, project documentation, upstream repositories, and license texts. Search-result metadata was treated as a lead; product decisions use upstream claims and require rechecking when a resource is selected. Popularity is not treated as quality or license compatibility.

Evidence labels:

- **Documented:** stated in an official vendor/project source.
- **Assumption:** a design inference that needs validation.
- **Experimentally verified:** reproduced in a named environment. No agent-host or output benchmark was run in this documentation-only phase.

## 2. Agent Skills and compatibility

### Findings

- The open Agent Skills specification defines a skill as a directory with required `SKILL.md`, required `name`/`description`, and optional scripts, references, and assets. It recommends progressive disclosure: metadata at startup, full instructions on activation, and resources on demand. It recommends keeping the main file below 500 lines. [Agent Skills specification](https://agentskills.io/specification) (accessed 2026-12-08).
- Claude Code follows the open standard but adds host-specific frontmatter and invocation behavior. Its docs explicitly distinguish portable fields from Claude-only extensions. [Claude Code skills](https://code.claude.com/docs/en/skills) (accessed 2026-12-08).
- OpenAI describes Codex/ChatGPT skills as open-standard directories with progressive loading, repository/user locations, and optional `agents/openai.yaml` UI/policy metadata. [OpenAI build skills](https://learn.chatgpt.com/docs/build-skills.md) and [OpenAI API skills guide](https://developers.openai.com/api/docs/guides/tools-skills) (accessed 2026-12-08).
- OpenCode searches its native skill paths plus compatibility paths such as `.claude/skills` and `.agents/skills`; supporting files are not loaded automatically. [OpenCode skills](https://opencode.ai/docs/skills/) (accessed 2026-12-08).
- Cursor officially documents project `.agents/skills/` and `.cursor/skills/`, matching user paths, metadata-based automatic selection, manual `/skill-name`, optional scripts/references/assets, and progressive loading. [Cursor Agent Skills](https://cursor.com/docs/context/skills) (accessed 2026-12-08).
- Factory Droid documents `.factory/skills/`, `.agents/skills`/`.agent/skills` compatibility, automatic and slash invocation, progressive disclosure, supporting files/scripts, and configurable permissions/sandboxing. Its browser QA is provided by the optional Droid Control plugin, not by the skill format itself. [Factory skills](https://docs.factory.com/harness/skills), [Droid Control](https://docs.factory.com/automations/droid-control), and [sandbox](https://docs.factory.com/autonomy-and-safety/sandbox) (accessed 2026-12-08).

### Implications

**Proposed.** Aayamika should use only portable standard fields in canonical `SKILL.md`, place detailed content in focused references, and keep agent-specific install/invocation metadata in adapters. Essential behavior must not depend on hooks, subagents, or MCP.

**Proposed.** Cursor is the first development/validation environment because it is the current host and has official skill/browser documentation. This sequencing does not make it a canonical dependency. Every host still requires runtime fixtures before support claims.

## 3. Existing design skills and resources

| Project | Confirmed strengths | Gap relative to Aayamika |
|---|---|---|
| Taste Skill | Documented: brief/copy/page planning, dealt visual systems, curated photography/icons/UI, shader/scroll scenes for selected categories, headless browser checks/screenshots/performance, three-round finish gate; MIT | Its starter/deal-based approach is intentionally opinionated. Whether Aayamika produces more business-specific diversity is an untested hypothesis. |
| Impeccable | Documented: product/design context, broad design vocabulary, anti-slop detector, critique/audit, browser live variants, rendered-page detection, responsive/a11y/performance work, many agent installs; Apache-2.0 | It states it is strongest on existing interfaces but also builds new pages. Claimed gaps require controlled testing. |
| Anthropic `frontend-design` | Documented: subject-led identity, typography/layout guidance, anti-generic calibration, plan/review/build/critique, screenshots when supported | No documented curated resource registry or specialized functional-3D QA; output limitations are untested. |
| UI UX Pro Max | Documented: searchable local design data, product/style/palette/type/layout reasoning, broad platform/stack guidance, pre-delivery checks; MIT | Whether its taxonomies constrain or improve visual originality is untested. |
| React Bits | Large copy-source React catalog including WebGL/3D; dependency notes; AI-friendly docs | React-centric resource, not a workflow; MIT + Commons Clause restricts redistribution of components themselves |
| Magic UI | MIT copy-source animated React components through shadcn-style registry | React/Tailwind-oriented catalog; no business analysis, identity generation, or browser correction lifecycle |
| Spline | Visual 3D authoring and exports for viewer/runtime/React/Three/R3F | Proprietary authoring platform and export workflow; not the default OSS engine or a freely redistributable scene source |

Sources, accessed 2026-12-08:

- [Taste Skill repository](https://github.com/Leonxlnx/taste-skill/)
- [Taste Skill site](https://www.tasteskill.dev/)
- [Impeccable repository](https://github.com/pbakaus/impeccable/)
- [Impeccable documentation](https://impeccable.style/docs/)
- [Anthropic frontend-design skill](https://github.com/anthropics/skills/blob/main/skills%2Ffrontend-design%2FSKILL.md)
- [UI UX Pro Max repository](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- [React Bits introduction and license summary](https://reactbits.dev/get-started/introduction)
- [React Bits repository](https://github.com/DavidHDev/react-bits)
- [Magic UI repository](https://github.com/magicuidesign/magicui/)
- [Magic UI installation](https://magicui.design/docs/installation)
- [Spline code export documentation](https://docs.spline.design/exporting-your-scene/web/exporting-as-code)

### Differentiation claim to test

Combining existing ideas does not establish uniqueness. Aayamika should exist only if controlled comparisons demonstrate that it:

1. preserve and understand the existing project;
2. create explicit, benchmarkable Design DNA;
3. retrieve resources to serve that DNA;
4. gate resources on license, stack, dependencies, performance, responsive behavior, and accessibility;
5. validate visible functional 3D;
6. produces better browser-corrected rendered output, including functional 3D when justified;
7. does so portably and with acceptable token/time cost.

Ideas such as anti-slop checks, browser iteration, and progressive context are industry patterns to learn from. Aayamika must not copy proprietary assets, source, wording, scoring, or starter templates.

## 4. 3D ecosystem

### Three.js

Three.js is an MIT-licensed general-purpose JavaScript 3D library whose current core renderers include WebGL and WebGPU, with other renderers available as addons. [Three.js repository](https://github.com/mrdoob/three.js/) (accessed 2026-12-08).

**Proposed role:** baseline framework-neutral engine.

### React Three Fiber and Drei

React Three Fiber (R3F) is an MIT-licensed React renderer for Three.js. Its docs emphasize React-major compatibility and list Drei as its helper ecosystem. R3F performance guidance covers demand rendering, resource reuse, instancing, level of detail, nested loading, and adaptive DPR. [R3F introduction](https://r3f.docs.pmnd.rs/getting-started/introduction), [R3F performance](https://r3f.docs.pmnd.rs/advanced/scaling-performance), and [Drei repository](https://github.com/pmndrs/drei) (accessed 2026-12-08).

**Proposed role:** preferred in compatible React projects; not a reason to migrate non-React projects.

### Spline

Spline exports scene integrations for vanilla JS, React, Next.js, Three.js, and R3F; some event/animation behavior depends on export route. Its runtime loads exported `.splinecode`; scene URLs are minted by the editor and cannot be invented. [Spline export docs](https://docs.spline.design/exporting-your-scene/web/exporting-as-code) and [Spline integration skill reference](https://docs.spline.design/skill.md) (accessed 2026-12-08).

**Proposed role:** optional user-authored source. Verify current export, attribution, plan, and runtime terms. Do not present Spline as OSS or fabricate scene URLs.

### glTF

Khronos describes glTF as a royalty-free runtime delivery format designed to reduce asset size and processing. The format supports scenes, nodes, meshes, PBR materials, textures, skins, and animations; GLB is the single-binary-container form. [Khronos glTF overview](https://www.khronos.org/gltf/) and [glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) (accessed 2026-12-08).

**Proposed role:** preferred runtime interchange/delivery format for models, subject to the model's separate content license.

## 5. Animation ecosystem

- Motion describes its JavaScript/React/Vue packages as MIT-licensed and supports declarative layout, gesture, and scroll animation. [Motion for React](https://motion.dev/docs/react) and [Motion license/product notes](https://motion.dev/llms.txt) (accessed 2026-12-08).
- GSAP's current standard license permits ordinary commercial website use at no charge and includes former paid plugins, but it is a custom license with restrictions for products competing with Webflow's visual animation builder. It is not OSI open source. [GSAP standard license](https://gsap.com/community/standard-license/) (effective 2025-04-30, modified 2025-05-30; accessed 2026-12-08).
- Lenis is MIT-licensed. Current documentation describes reduced-motion behavior and limitations including main-thread wheel scrolling and iframe/CSS scroll-snap caveats. [Lenis license](https://github.com/darkroomengineering/lenis/blob/main/LICENSE) and [Lenis integration/limitations](https://motion.dev/docs/lenis) (accessed 2026-12-08).

**Proposed.** Use CSS/WAAPI first, existing libraries second, Motion for compatible declarative UI motion, GSAP for justified timeline/scroll/SVG complexity after license review, and Lenis only when smooth scrolling materially serves the design.

## 6. Free and open 3D resources

- Poly Haven states that its HDRIs, textures, and models are CC0 and may be used commercially and redistributed without required asset attribution. Its website terms distinguish the assets from protected site content. [Poly Haven license](https://polyhaven.com/license) (accessed 2026-12-08).
- Poly Haven's public API provides metadata, file URLs, sizes, and hashes. Live API use has service conditions including a unique User-Agent and visible Poly Haven attribution, even though downloaded assets remain CC0. [Poly Haven API](https://polyhaven.com/our-api) (updated 2026-07-18; accessed 2026-12-08).
- Khronos' glTF sample asset repository includes per-model license/credit details and warns users to consult each model directory. [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets/) (accessed 2026-12-08).
- Sketchfab hosts models under multiple Creative Commons terms, including licenses that may prohibit commercial use or require share-alike. Platform presence is not license clearance. [Sketchfab glTF overview](https://sketchfab.com/features/gltf) (accessed 2026-12-08).

**Proposed.** Seed with Poly Haven metadata and carefully reviewed upstream samples; treat every model as independently licensed. Prefer official APIs or release data over scraping.

## 7. Fonts

- Google Fonts says its families are open source and commercially usable, but per-family conditions vary; common licenses include OFL, Apache, and Ubuntu Font License. Self-hosting avoids requests to Google but changes update/performance responsibilities. [Google Fonts FAQ](https://fonts.google.com/faq) (accessed 2026-12-08).
- The Google Fonts repository stores per-family metadata and license files and warns about OFL Reserved Font Names for modifications. [Google Fonts repository](https://github.com/google/fonts) (accessed 2026-12-08).
- Fontsource packages open fonts for self-hosting and exposes metadata such as subsets, weights, variable axes, versions, and license. [Fontsource introduction](https://fontsource.org/docs/getting-started/introduction) and [Fontsource installation](https://fontsource.org/docs/getting-started/install) (accessed 2026-12-08).

**Proposed.** Registry font families individually, including scripts/subsets, axes, source version, license, reserved-name constraints, and delivery cost.

## 8. Browser automation and visual QA

- Playwright supports screenshot comparison, but warns that output varies by OS, browser, settings, hardware, power, and headless mode; baselines should use the same environment. [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots) (accessed 2026-12-08).
- Playwright recommends testing user-visible behavior, resilient locators, isolated tests, web-first assertions, cross-browser projects, and trace-on-retry rather than recording every trace. [Playwright best practices](https://playwright.dev/docs/best-practices) and [Trace Viewer](https://playwright.dev/docs/trace-viewer) (accessed 2026-12-08).
- Current page APIs expose recent console messages and page errors, supporting explicit runtime gates. [Playwright Page API](https://playwright.dev/docs/api/class-page) (accessed 2026-12-08).

**Proposed.** Browser QA combines deterministic checks, visual review, before/after 3D interaction evidence, responsive screenshots, console/network capture, and environment-qualified performance. A screenshot diff alone cannot judge design quality.

- Chrome's official headless GPU guidance demonstrates environments where WebGL/WebGPU are software-only until compatible drivers/configuration are present. Browser startup or canvas presence does not prove representative GPU execution. [Chrome GPU testing](https://developer.chrome.com/blog/supercharge-web-ai-testing) (accessed 2026-12-08).
- Cursor, OpenCode, and Factory document browser automation/screenshot capture in relevant surfaces, but actual image interpretation depends on the selected model/workflow. These are separate capability dimensions.

## 9. Licensing and maintenance

- SPDX provides standardized license identifiers, canonical texts, and URLs. [SPDX License List](https://spdx.org/licenses/) (accessed 2026-12-08).
- REUSE 3.3 defines machine/human-readable per-file licensing and supports adjacent `.license` files for binary/uncommentable assets. It explicitly does not solve license compatibility. [REUSE specification 3.3](https://reuse.software/spec-3.3/) and [REUSE FAQ](https://reuse.software/faq/) (accessed 2026-12-08).
- Linux Foundation guidance recommends OSI-approved licenses for code, preserving attribution, scanning dependencies, and choosing licenses appropriate to content type. [Open Source License Best Practices](https://www.linuxfoundation.org/licensebestpractices) (accessed 2026-12-08).

**Proposed.** Use SPDX identifiers/evidence, do not infer missing licenses, track selected-resource attribution, and avoid bundling third-party content in v1. Apache-2.0 is recommended for Aayamika-authored material, pending approval.

## 10. Retrieval and token findings

The Agent Skills sources consistently support progressive disclosure. The initial 15–30-record collection has no requirement for semantic infrastructure. The needed dimensions are explicit and filterable. Therefore:

- **Proposed:** JSONL + deterministic weighted lexical retrieval.
- **Proposed:** metadata summaries first, full record second, source/code last.
- **Proposed:** retain evidence dates and freshness penalties.
- **Open Question:** embeddings should be evaluated only against a labeled miss-rate benchmark.

## 11. Node.js support

Official upstream sources accessed 2026-12-08 show Node.js 20 is EOL; Node.js 22 is Maintenance LTS until 2027-04-30, Node.js 24 until 2028-04-30, and Node.js 26 is Active LTS with EOL 2029-04-30. Upstream recommends production use only on Active or Maintenance LTS. [Node.js releases](https://nodejs.org/en/about/previous-releases) and [release schedule](https://github.com/nodejs/Release).

**Proposed:** core skill activation requires no Node. Optional scripts either support 22/24/26 with planned Node 22 deprecation or choose Node 24 as the floor.

## 12. Research limitations

- Product documentation, licenses, package versions, and plan terms can change after the research date.
- Repository popularity and self-reported performance were not independently benchmarked.
- This research is not legal advice.
- Official docs were read, but Cursor, Claude Code, Codex, OpenCode, and Droid were not fixture-tested in this phase.
- Browser screenshot interpretation, hardware WebGL, sandbox behavior, and cross-agent continuation remain environment/model-dependent.
- Asset-level licenses require verification at selection time even when a platform has a general policy.
- No production registry was assembled; the proposed first collection remains 15–30 reviewed entries.

## 13. Open research questions

1. Which host versions and independent capability dimensions should Aayamika fixture-test first?
2. Which 3D component sources have clear redistribution-compatible licenses and strong reduced-motion/mobile behavior?
3. What representative low/mid/high GPU devices should define performance fixtures?
4. What labeled query set would prove lexical registry retrieval insufficient?
5. How should maintainers review custom/source-available licenses without turning Aayamika into legal advice?

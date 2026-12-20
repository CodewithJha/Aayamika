<p align="center">
  <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/aayamika-logo.jpg" width="160" alt="Aayamika logo" />
</p>

<h1 align="center">Aayamika</h1>

<p align="center">
  <strong>Stop shipping purple-gradient AI slop.</strong><br />
  Turn any 5-word prompt into an art-directed 3D website — with Cursor, Claude Code, or Codex.
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/aayamika"><img src="https://img.shields.io/npm/v/aayamika?style=flat-square&logo=npm&color=CB3837" alt="npm version" /></a>
  <a href="https://github.com/CodewithJha/Aayamika/stargazers"><img src="https://img.shields.io/github/stars/CodewithJha/Aayamika?style=flat-square&logo=github&color=111111" alt="GitHub stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-blue.svg?style=flat-square" alt="Apache-2.0" /></a>
  <a href="docs/AGENT_COMPATIBILITY.md"><img src="https://img.shields.io/badge/Cursor-supported-000000.svg?style=flat-square" alt="Cursor supported" /></a>
  <a href="docs/AGENT_COMPATIBILITY.md"><img src="https://img.shields.io/badge/Claude%20Code-supported-D97757.svg?style=flat-square" alt="Claude Code supported" /></a>
  <a href="docs/AGENT_COMPATIBILITY.md"><img src="https://img.shields.io/badge/Codex-supported-10A37F.svg?style=flat-square" alt="Codex supported" /></a>
  <a href="registries/resource-intel/README.md"><img src="https://img.shields.io/badge/Registry-1%2C604%20sources-0A7B6F.svg?style=flat-square" alt="Registry 1,604 sources" /></a>
</p>

<p align="center">
  <a href="#quickstart"><b>Quickstart</b></a> ·
  <a href="#showcase"><b>Showcase</b></a> ·
  <a href="#try-it"><b>Try it</b></a> ·
  <a href="#why"><b>Why Aayamika</b></a> ·
  <a href="#install"><b>Install</b></a> ·
  <a href="#under-the-hood"><b>Under the hood</b></a>
</p>

Aayamika is an open-source **Cursor skill, Claude Code skill, and Codex skill for 3D web design, UI design, and website design**. It works as a frontend design system for AI coding agents: it pushes them past the same sticky top-bar + split-hero template and toward distinct layouts built with **Three.js**, **React Three Fiber**, and **WebGL**, using real sourced 3D assets instead of invented blobs.

---

<a id="quickstart"></a>

## ⚡ Quickstart (30 seconds)

```bash
npx aayamika
```

Then open your agent in the project and type something a client would actually say:

```text
make a 3D indie game studio website
```

<p align="center">
  <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/nullframe-hero.png" alt="NULLFRAME — 3D indie game studio website built by Aayamika" width="100%" />
  <br />
  <sub><b>NULLFRAME</b> — built from <code>"make a 3D indie game studio website"</code>. Poster-scale type, floating 3D console, bottom pill dock. No boxed hero card.</sub>
</p>

---

<a id="showcase"></a>

## 🖼 Showcase: 7 Real Websites from 5-Word Prompts

Same skill. Seven layman prompts. Seven distinct structures — **no template monoculture**.

<table>
  <tr>
    <td width="100%" colspan="2" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/nullframe-hero.png" alt="NULLFRAME — 3D website built by Aayamika from the prompt 'make a 3D indie game studio website'" width="100%" />
      <p>
        <strong>NULLFRAME</strong><br />
        <sub>Prompt: <code>"make a 3D indie game studio website"</code> · Archetype: Poster-Scale Type-Over-Floating-3D · 3D: Borderless floating 3D console over giant poster type</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/kocha-house-hero.png" alt="KŌCHA HOUSE — 3D website built by Aayamika from the prompt 'make a specialty matcha cafe website'" />
      <p>
        <strong>KŌCHA HOUSE</strong><br />
        <sub>Prompt: <code>"make a specialty matcha cafe website"</code> · Archetype: Full-Bleed Centered 3D Stage · 3D: Centered 100vh 3D ceramic vessel on warm stone</sub>
      </p>
    </td>
    <td width="50%" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/monolith-quarterly-hero.png" alt="MONOLITH QUARTERLY — 3D website built by Aayamika from the prompt 'make a boutique architecture magazine website'" />
      <p>
        <strong>MONOLITH QUARTERLY</strong><br />
        <sub>Prompt: <code>"make a boutique architecture magazine website"</code> · Archetype: Asymmetric Swiss Broadsheet Editorial Grid · 3D: Hairline 12-col grid with 3D specimens inset flush</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/maison-vaucher-hero.png" alt="MAISON VAUCHER — 3D website built by Aayamika from the prompt 'make a luxury watch store website'" />
      <p>
        <strong>MAISON VAUCHER</strong><br />
        <sub>Prompt: <code>"make a luxury watch store website"</code> · Archetype: Horizontal Chapter Lookbook / Filmstrip · 3D: Dramatic full-width stage, borderless product</sub>
      </p>
    </td>
    <td width="50%" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/axon-kinetics-hero.png" alt="AXON KINETICS — 3D website built by Aayamika from the prompt 'make a website for a robotics startup'" />
      <p>
        <strong>AXON KINETICS</strong><br />
        <sub>Prompt: <code>"make a website for a robotics startup"</code> · Archetype: Interactive OS-Workbench / Split-Canvas · 3D: Hardware inspector + HUD telemetry</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/signal-devrel-hero.png" alt="SIGNAL // DEVREL — 3D website built by Aayamika from the prompt 'make a 3D website for a DevRel'" />
      <p>
        <strong>SIGNAL // DEVREL</strong><br />
        <sub>Prompt: <code>"make a 3D website for a DevRel"</code> · Archetype: Developer Stage Split + Command Palette · 3D: Orbitable hero rig with camera presets</sub>
      </p>
    </td>
    <td width="50%" valign="top" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/kairo-tape-hero.png" alt="KAIRO // TAPE — 3D website built by Aayamika from the prompt 'make a 3D website for a music producer'" />
      <p>
        <strong>KAIRO // TAPE</strong><br />
        <sub>Prompt: <code>"make a 3D website for a music producer"</code> · Archetype: Poster-Scale Type-Over-Floating-3D · 3D: Transparent floating 3D over poster type</sub>
      </p>
    </td>
  </tr>
</table>

> Every site ships **≥3 sourced 3D moments**, a declared [Structural Archetype](.agents/skills/aayamika/references/plan-and-dna.md), and **zero** newly authored meshes or shaders ([ADR-017](docs/DECISIONS.md)).

---

<a id="try-it"></a>

## 🧪 Try It in 60 Seconds

Install, then paste any of these into Cursor, Claude Code, or Codex:

```text
make a luxury watch store website
make a website for a robotics startup
make a 3D website for a music producer
ek perfume brand ka immersive website banao
red aur green color ka edtech website
```

Hinglish works the same way. Leaving 3D out of the prompt is **not** an opt-out: only `"2D only"` or `"no 3D"` skips the multi-3D requirement.

---

<a id="why"></a>

## 🥊 Why Every AI Site Looks Identical

Generic prompting tends to converge on one layout: sticky top bar, left text, right boxed 3D card, three equal cards below. Aayamika is built to break that.

| | Generic AI prompt | **Aayamika** |
|---|---|---|
| **Layout** | Same sticky top-bar + boxed split-hero + 3-card grid | **6 Structural Archetypes**, each with its own navigation, 3D framing, and section rhythm |
| **3D presence** | One hero model (maybe), flat cards below | **Multi-3D by default**: ≥3 sourced moments on one shared WebGL context |
| **3D assets** | Procedural blobs, "just this one shader" | **Real sourced assets**: Poly Haven CC0 glTF/HDRI, Sketchfab CC0, Three.js / R3F / Drei staging |
| **UI & motion** | Hand-rolled from scratch, same every time | **Pull-Existing-First** from a curated registry of UI, motion, and 3D resources |
| **Palette & type** | Same warm paper + serif + accent, site after site | Domain-fitted art direction from a palette & typography matrix |
| **QA** | Screenshot and ship | **Browser QA gate** + `verify_qa.py`, which rejects blank, duplicate, or empty-canvas captures |

Portable. Local-first. No MCP server, no SaaS, no vector DB.

---

<a id="install"></a>

## 📦 Install Options

```bash
# 1 — npm / npx (zero-dependency CLI)
npx aayamika

# 2 — Agent Skills CLI
npx skills add CodewithJha/Aayamika

# 3 — shell installer (universal → .agents/skills/aayamika)
curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash
```

**Pick your agent:**

```bash
npx aayamika init --target cursor    # → .cursor/skills/aayamika
npx aayamika init --target claude    # → .claude/skills/aayamika
npx aayamika init --target codex     # → .agents/skills/aayamika
npx aayamika init --global           # install under $HOME instead of the project
```

<details>
<summary><b>All CLI flags</b> (<code>npx aayamika</code> and <code>install.sh</code>)</summary>

<br />

| Flag | What it does |
|---|---|
| `--target <universal\|cursor\|claude\|codex>` | Install target (default `universal`). `universal` / `codex` → `.agents/skills/aayamika`, `cursor` → `.cursor/skills/aayamika`, `claude` → `.claude/skills/aayamika` |
| `--global` | Install under `$HOME` instead of the current project |
| `--dest <dir>` | Explicit install directory (overrides `--target` / `--global`) |
| `--force` | Overwrite an existing install directory (`npx aayamika`) |
| `--ref <branch-or-tag>` | Git ref to download (`install.sh`, default `master`) |
| `--local` | Copy from a local checkout (`./install.sh --local`) |
| `-h, --help` / `-v, --version` | Help / version |

From a clone you can also run `node bin/aayamika.mjs`. Pass flags to the curl installer with `bash -s --`:

```bash
curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash -s -- --target cursor --global
```

</details>

---

<a id="under-the-hood"></a>

## 🔧 Under the Hood

<details>
<summary><b>The 6 Structural Archetypes</b></summary>

<br />

| # | Structural archetype | Navigation | 3D framing | Fits |
|---|---|---|---|---|
| 1 | **Full-Bleed Centered 3D Stage + Editorial Masthead** | Corner-pinned brand & menu | Borderless `100vh` 3D behind/beside oversized type | Luxury, flagship product, horology, audio, fragrance |
| 2 | **Cinematic Sticky Scrollytelling 3D Journey** | Sparse floating captions / chapter marks | One persistent sticky 3D stage; scroll shifts camera, light, or model | Storytelling, hospitality, automotive, space |
| 3 | **Poster-Scale Type-Over-Floating-3D + Staggered Masonry** | Bottom floating pill dock | Transparent floating 3D overlapping edge-to-edge display type | Creative studio, portfolio, music, fashion |
| 4 | **Asymmetric Swiss Broadsheet / Editorial Grid** | Left vertical index rail or hairline masthead | 3D specimens inset flush into hairline grid cells | Architecture, publishing, research, gallery |
| 5 | **Interactive OS-Workbench / Split-Canvas Studio** | Compact `⌘K` command bar + left tool rail | Hardware 3D inspector (≥65% viewport) + HUD telemetry | Dev tools, DevRel, robotics, hardware, SaaS |
| 6 | **Horizontal Chapter Lookbook / Filmstrip Showcase** | Pinned chapter strip (`01 / 04`) + bottom chapter rail | Full-width 3D stage transitions between chapters | Fashion, industrial design, collections |

The agent can also invent an equally distinct alternative. Collapsing back to the generic split-hero is a hard fail.

</details>

<details>
<summary><b>How it works: from prompt to website</b></summary>

<br />

```mermaid
flowchart LR
  A["5-word prompt"] --> B["Layman expansion\n+ Design DNA"]
  B --> C["Pick Structural\nArchetype axes"]
  C --> D["search_resources.py\nverified registry"]
  D --> E["Customize +\nintegrate sourced 3D/UI"]
  E --> F["Multi-3D site\nshared WebGL"]
  F --> G["Browser Visual QA\npass / fail / blocked"]
```

A full website run goes through seven phases: understanding → design identity (DNA) → planning → resource discovery → component selection → implementation → browser QA. The host agent loads [`.agents/skills/aayamika/SKILL.md`](.agents/skills/aayamika/SKILL.md) and reads one phase reference at a time.

| Dig deeper | |
|---|---|
| Architecture | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) |
| Decisions (ADR-017 / ADR-018) | [`docs/DECISIONS.md`](docs/DECISIONS.md) |
| Browser QA protocol | [`docs/BROWSER_QA.md`](docs/BROWSER_QA.md) |
| Agent compatibility | [`docs/AGENT_COMPATIBILITY.md`](docs/AGENT_COMPATIBILITY.md) |
| Registry + counting rules | [`registries/resource-intel/README.md`](registries/resource-intel/README.md) |

</details>

<details>
<summary><b>Verified resource catalog</b></summary>

<br />

| Catalog | Count | Meaning |
|---|---:|---|
| `verified-reusable.jsonl` | **1,006** | Sources with fetched SPDX / license evidence |
| `components.jsonl` | **418** | Individual reusable components indexed from verified parents (Drei, postprocessing, A-Frame kits, …) |
| Reusable sources (verified + pending) | **1,604** | Verified plus discovered sources still awaiting full license verification |

Pending sources are not treated as install-safe. Study-only inspiration is excluded from these totals.

</details>

<details>
<summary><b>ADR-017: zero authored 3D</b></summary>

<br />

Every 3D asset or effect must be **sourced**: `search_resources.py` hits, Three.js / React Three Fiber / Drei staging, environments, controls and effects, Poly Haven CC0 glTF/HDRI, Sketchfab CC0, or verified permissive WebGL engines. Newly authored procedural meshes and custom GLSL shaders are not accepted. If nothing suitable exists, the agent changes the design plan and picks an available alternative — no silent procedural fallback and no silent swap to a different business domain.

</details>

<details>
<summary><b>Local helper scripts</b> (from repo root)</summary>

<br />

```bash
python3 .agents/skills/aayamika/scripts/search_resources.py --query "ecommerce cart drawer" --limit 5
python3 .agents/skills/aayamika/scripts/search_resources.py --self-check
python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check
```

</details>

---

## 🤝 Community

Aayamika grows when people ship **distinct** sites and **evidence-backed** resources.

- 🖼 [**Submit a Showcase**](.github/ISSUE_TEMPLATE/submit-showcase.yml) — share a site Aayamika built
- 🧩 [**Submit a Resource**](.github/ISSUE_TEMPLATE/submit-resource.yml) — propose a permissively licensed UI, motion, or 3D resource
- 🛠 [**Contributing Guide**](CONTRIBUTING.md)
- 🛡 [**Security Policy**](SECURITY.md) · [**Code of Conduct**](CODE_OF_CONDUCT.md)
- 📄 [**Apache-2.0 License**](LICENSE) · [`NOTICE`](NOTICE)

Third-party assets in the registries and showcases stay under their upstream licenses; Aayamika does not relicense them.

## ⭐ Star History

<p align="center">
  <a href="https://www.star-history.com/#CodewithJha/Aayamika&Date">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=CodewithJha/Aayamika&type=Date&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=CodewithJha/Aayamika&type=Date" />
      <img alt="Star History Chart for CodewithJha/Aayamika" src="https://api.star-history.com/svg?repos=CodewithJha/Aayamika&type=Date" />
    </picture>
  </a>
</p>

<p align="center">
  <strong>If Aayamika saved you hours of fighting generic AI layouts, drop a ⭐ on the repo!</strong><br />
  <sub>It helps other developers find it. Then try <code>npx aayamika</code> on your next site.</sub>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/aayamika-logo.jpg" width="160" alt="Aayamika logo" />
</p>

<h1 align="center">Aayamika</h1>

<p align="center">
  <em>Dimension-first 3D web design and UI design skill for AI coding agents (Cursor, Claude Code, Codex) — turn a 5-word prompt into an art-directed, modern website with zero template monoculture.</em>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-blue.svg" alt="Apache-2.0" /></a>
  <a href="https://github.com/CodewithJha/Aayamika/releases"><img src="https://img.shields.io/badge/version-v0.4.1-brightgreen.svg" alt="v0.4.1" /></a>
  <a href="registries/resource-intel/README.md"><img src="https://img.shields.io/badge/Verified%20Registry-1%2C604%2B-0A7B6F.svg" alt="Verified Registry 1,604+" /></a>
  <a href="docs/DECISIONS.md"><img src="https://img.shields.io/badge/Zero%20Authored%203D-ADR--017-111111.svg" alt="Zero Authored 3D ADR-017" /></a>
  <a href="docs/AGENT_COMPATIBILITY.md"><img src="https://img.shields.io/badge/Agent%20Skills-Compatible-6E56CF.svg" alt="Agent Skills Compatible" /></a>
</p>

Aayamika is an open-source **frontend design system for creative web design**: it guides AI coding agents through website design, UI design, and 3D websites built with Three.js, React Three Fiber, and WebGL.

---

## 30-Second Install

```bash
# Option 1 — npm / npx (zero-dependency CLI)
npx aayamika

# Option 2 — Agent Skills CLI
npx skills add CodewithJha/Aayamika

# Option 3 — one-command shell installer (universal → .agents/skills/aayamika)
curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash
```

**Target the host you use** (`npx aayamika` or `install.sh`):

```bash
# Cursor
npx aayamika init --target cursor
# or: curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash -s -- --target cursor

# Claude Code
npx aayamika init --target claude

# Codex / Universal (default)
npx aayamika init --target universal

# Install into $HOME instead of the current project
npx aayamika init --global
```

From a clone: `node bin/aayamika.mjs` or `./install.sh --local` (optional `--dest`, `--target`, `--global`).

---

## Real Websites from 5-Word Prompts (3D Web Design Gallery)

Same skill. Seven layman prompts. **Distinct structural archetypes** — no sticky-top-bar + boxed-split-hero monoculture.

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/nullframe-hero.png" alt="NULLFRAME hero" />
      <p>
        <strong>NULLFRAME</strong><br />
        <code>"make a 3D indie game studio website"</code><br />
        <sub><b>Archetype:</b> Poster-Scale Type-Over-Floating-3D<br />
        <b>Navigation:</b> Bottom floating pill dock<br />
        <b>3D Framing:</b> Borderless floating 3D console over giant poster type</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/kocha-house-hero.png" alt="KŌCHA HOUSE hero" />
      <p>
        <strong>KŌCHA HOUSE</strong><br />
        <code>"make a specialty matcha cafe website"</code><br />
        <sub><b>Archetype:</b> Full-Bleed Centered 3D Stage<br />
        <b>Navigation:</b> 4-corner pinned chrome<br />
        <b>3D Framing:</b> Centered 100vh 3D ceramic vessel on warm stone</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/monolith-quarterly-hero.png" alt="MONOLITH QUARTERLY hero" />
      <p>
        <strong>MONOLITH QUARTERLY</strong><br />
        <code>"make a boutique architecture magazine website"</code><br />
        <sub><b>Archetype:</b> Asymmetric Swiss Broadsheet Editorial Grid<br />
        <b>Navigation:</b> Left fixed <code>64px</code> vertical issue rail<br />
        <b>3D Framing:</b> Hairline 12-col grid with 3D specimens inset flush</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/maison-vaucher-hero.png" alt="MAISON VAUCHER hero" />
      <p>
        <strong>MAISON VAUCHER</strong><br />
        <code>"make a luxury watch store website"</code><br />
        <sub><b>Archetype:</b> Horizontal Chapter Lookbook / Filmstrip<br />
        <b>Navigation:</b> Pinned chapter strip (<code>01 / 04</code>)<br />
        <b>3D Framing:</b> Dramatic full-width stage (borderless product)</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/axon-kinetics-hero.png" alt="AXON KINETICS hero" />
      <p>
        <strong>AXON KINETICS</strong><br />
        <code>"make a website for a robotics startup"</code><br />
        <sub><b>Archetype:</b> Interactive OS-Workbench / Split-Canvas<br />
        <b>Navigation:</b> Compact command bar + left tool rail<br />
        <b>3D Framing:</b> Hardware inspector + HUD telemetry</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/signal-devrel-hero.png" alt="SIGNAL // DEVREL hero" />
      <p>
        <strong>SIGNAL // DEVREL</strong><br />
        <code>"make a 3D website for a DevRel"</code><br />
        <sub><b>Archetype:</b> Developer Stage Split + Command Palette<br />
        <b>Navigation:</b> Compact top command bar (<code>⌘K</code>)<br />
        <b>3D Framing:</b> Orbitable hero rig with camera presets</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" colspan="2" align="center">
      <img src="https://raw.githubusercontent.com/CodewithJha/Aayamika/master/assets/showcases/kairo-tape-hero.png" alt="KAIRO // TAPE hero" width="50%" />
      <p>
        <strong>KAIRO // TAPE</strong><br />
        <code>"make a 3D website for a music producer"</code><br />
        <sub><b>Archetype:</b> Poster-Scale Type-Over-Floating-3D<br />
        <b>Navigation:</b> Bottom floating pill dock<br />
        <b>3D Framing:</b> Transparent floating 3D over poster type</sub>
      </p>
    </td>
  </tr>
</table>

> Every site ships **≥3 sourced 3D moments**, a declared [Structural Archetype](.agents/skills/aayamika/references/plan-and-dna.md) (ADR-018), and **zero** newly authored meshes/shaders ([ADR-017](docs/DECISIONS.md)).

---

## Why Aayamika for 3D Website and UI Design?

| | Generic AI prompting | **Aayamika** |
|---|---|---|
| 3D presence | One hero GLB (maybe) + flat cards | **Multi-3D by default** — ≥3 sourced moments, one shared WebGL context |
| Layout | Same sticky top-bar + boxed split-hero | **6 Structural Archetypes** + nav / framing / rhythm axes |
| Assets | Invent meshes / “just this shader” | **Pull-Existing-First** against a verified permissive registry |
| Authored 3D | Procedural fallback on miss | **Strict ADR-017** — acceptance for newly authored 3D = **ZERO** |
| QA | Screenshot and ship | **Headed Visual QA Gate** — `pass` / `fail` / `blocked`, never invent numbers |

Portable. Local-first. No MCP server. No SaaS. No vector DB. The host agent loads [`.agents/skills/aayamika/SKILL.md`](.agents/skills/aayamika/SKILL.md), follows one phase reference at a time, and filters [`registries/resource-intel/`](registries/resource-intel/README.md) with stdlib Python.

---

## Try It Right Now

Paste one of these into your agent after install:

```text
make a 3D website for a music producer
make a luxury watch store website
make a website for a robotics startup
make a 3D website for a DevRel
ek perfume brand ka immersive website banao
red aur green color ka edtech website
```

Silence on 3D is **not** an opt-out. Only `"2D only"` / `"no 3D"` skips the multi-3D mandate.

---

## How It Works: From Prompt to Modern Website

```mermaid
flowchart LR
  A["5-word prompt"] --> B["Layman expansion\n+ Design DNA"]
  B --> C["Pick Structural\nArchetype axes"]
  C --> D["search_resources.py\nverified registry"]
  D --> E["Customize +\nintegrate sourced 3D/UI"]
  E --> F["Multi-3D site\nshared WebGL"]
  F --> G["Headed Visual QA\npass / fail / blocked"]
```

| Dig deeper | |
|---|---|
| Architecture | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) |
| Decisions (ADR-017 / ADR-018) | [`docs/DECISIONS.md`](docs/DECISIONS.md) |
| Browser QA protocol | [`docs/BROWSER_QA.md`](docs/BROWSER_QA.md) |
| Registry + counting rules | [`registries/resource-intel/README.md`](registries/resource-intel/README.md) |

**Local helpers** (from repo root):

```bash
python3 .agents/skills/aayamika/scripts/search_resources.py --query "ecommerce cart drawer" --limit 5
python3 .agents/skills/aayamika/scripts/search_resources.py --self-check
python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check
```

---

## Contribute & Star

Aayamika grows when people ship **distinct** sites and **evidence-backed** resources — not more of the same template.

- Read the warm, actionable [**Contributing Guide**](CONTRIBUTING.md)
- Submit a site via the [**Showcase**](.github/ISSUE_TEMPLATE/submit-showcase.yml) template
- Propose a permissive hit via the [**Resource**](.github/ISSUE_TEMPLATE/submit-resource.yml) template
- Be kind: [**Code of Conduct**](CODE_OF_CONDUCT.md) · report issues via [**Security Policy**](SECURITY.md)

If Aayamika helped you escape template monoculture — **star the repo** and open a showcase. The gallery should keep proving that five words can still surprise you.

**License:** Apache-2.0 — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). Third-party assets in registries / showcases remain under their upstream licenses; Aayamika does not relicense them.

# Aayamika

Portable, local-first **Agent Skill** for distinctive, browser-verified creative and 3D websites.

No MCP server. No SaaS. No vector DB. No ranking service. The host agent loads the skill, follows the phase references, and uses local registry metadata plus deterministic filters.

## What it is

Aayamika is an installable skill under `.agents/skills/aayamika/`. It steers an agent through Design DNA, resource-first implementation, and honest browser QA. It does **not** generate 3D components, shaders, or procedural meshes.

## Core principles

- **Design DNA before packages.** Project-specific identity first; no theme kits or cloned layouts.
- **Anti-layout-repetition (ADR-018).** Declare a Structural Archetype + nav/framing/rhythm before code — no sticky-top-bar + boxed-split-hero + 3-card-grid monoculture.
- **Resource-first / ZERO newly authored 3D or shaders (ADR-017).** Discover → fetch → customize supported params → integrate existing resources. On miss, revise the plan — never invent geometry or silently swap domain.
- **Domain lock.** Wrong-domain assets fail even when license-clear (perfume ≠ wine).
- **Provenance and license hygiene.** Inspect licenses and upstream subject matter today; unknown license → reject or mark blocked. Do not invent SPDX identifiers.
- **Honest browser QA.** Gates are `pass` / `fail` / `blocked`. Capture ≠ inspect. Round budgets never flip leftover blockers into a pass.

## Quickstart

### Install the skill

Copy or symlink the skill into a host that supports Agent Skills (e.g. Cursor):

```bash
# from this repo root
mkdir -p ~/.cursor/skills   # or your host's skills path
cp -R .agents/skills/aayamika ~/.cursor/skills/aayamika
```

In-repo use: point the agent at `.agents/skills/aayamika/SKILL.md`. Load **one** phase reference at a time — do not preload every file.

### Search local registries

From the skill root (stdlib only; cwd-independent). Resolution order: `$AAYAMIKA_REGISTRY` → walk-up `registries/resource-intel` → skill-local `data/` (standalone copies).

```bash
cd .agents/skills/aayamika

# role prefers item-level components over whole libraries
python3 scripts/search_resources.py --role scroll-hero --framework r3f --license MIT --limit 8 --kind both

# category + stack
python3 scripts/search_resources.py --category scroll-3d --framework r3f --license MIT --limit 8 --kind both

# particles (do not AND unrelated roles)
python3 scripts/search_resources.py --category particles --keyword particle --framework three --limit 8 --kind sources

# layman multi-word (--query aliases --keyword; token overlap + synonyms)
python3 scripts/search_resources.py --query "ecommerce cart drawer" --limit 5

python3 scripts/search_resources.py --self-check
```

Stdout is a compact JSON array: `id`, `name`, `canonicalUrl`, `license`, `categories`, `frameworks`, `verificationStatus` (plus `parentSourceId` on components). `verificationStatus: pending` is not install-safe. Never load whole JSONL catalogs into chat.

### Browser QA

QA is protocol-driven ([`references/browser-qa.md`](.agents/skills/aayamika/references/browser-qa.md)), not a separate scoring service. The agent captures headed desktop and mobile evidence, judges pixels against DNA/plan/domain, and records each gate as `pass`, `fail`, or `blocked`. Host limits (e.g. canvas drag refused, empty CWV APIs) stay `blocked` — do not invent numbers.

Deterministic capture guardrail (stdlib only):

```bash
# synthetic fixtures for every pass/fail gate
python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check

# validate a manifest JSON (array or {captures:[...]}) or a directory of PNGs
python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa/manifest.json
python3 .agents/skills/aayamika/scripts/verify_qa.py showcases/_qa/
```

Exit `0` on pass, `1` on fail. Showcase evidence lives under `showcases/_qa/`.

## Repository layout

| Path | Role |
|---|---|
| `.agents/skills/aayamika/SKILL.md` | Skill entry — modes, routing, safety |
| `.agents/skills/aayamika/references/` | Phase engines (understanding → QA) |
| `.agents/skills/aayamika/scripts/` | Local helpers (`search_resources.py`, `verify_qa.py`) |
| `.agents/skills/aayamika/data/` | Slim vendored catalog for standalone skill copies |
| `registries/` | Local JSONL resource indexes (+ `resource-intel/`) |
| `showcases/` | Three resource-first immersive validation sites |
| `docs/` | Specs, ADRs, architecture, workflow |
| `benchmarks/` | Frozen historical evidence — do not rewrite |

## Showcases

Exactly three immersive sites on `master`. Zero newly authored 3D components at validation time. Item-level credits: each site’s `PROVENANCE.md`. Screenshots: `showcases/_qa/`.

| # | Site | Brief | Notes |
|---|---|---|---|
| 01 | `showcases/01-atelier-nocturne/` | Luxury fragrance — interactive sillage | `webgl-fluid` + Lenis; wine bottles rejected as domain swap |
| 02 | `showcases/02-aether-transit/` | Space exploration — cinematic narrative | Poly Haven CC0 assets + `three-nebula` + Lenis; no planet/rocket SKU |
| 03 | `showcases/03-signal-form/` | Experimental studio — interactive dish | Khronos Iridescent Dish GLB + library postprocessing; no custom shaders |

Known remaining defects (honest): Aether nebula can read soft/blurry; Nocturne keeps orphan unused model files under `public/models/`; Signal credits/trademarks follow upstream CC-BY text. See `showcases/_qa/NOTES.md`.

Preview (after `npm install` in each site):

```bash
cd showcases/01-atelier-nocturne && npm run dev -- --port 5173 --host
cd showcases/02-aether-transit && npm run dev -- --port 5174 --host
cd showcases/03-signal-form && npm run dev -- --port 5175 --host
```

## License

Aayamika-authored material is licensed under the **Apache License, Version 2.0**. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Third-party libraries, fonts, and 3D assets indexed in `registries/` or demonstrated in `showcases/` remain under their own upstream licenses. Aayamika does not relicense them.

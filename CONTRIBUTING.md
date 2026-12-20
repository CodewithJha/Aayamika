# Contributing to Aayamika

Thanks for showing up. Aayamika is a **dimension-first, resource-first** Agent Skill — it steers AI coding agents to ship art-directed, multi-3D websites **without** inventing meshes, shaders, or template monoculture.

This guide covers the four contribution paths that move the project forward. Read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before opening a PR.

## Quick orientation

| Path | What you ship | Start here |
|---|---|---|
| Showcase | A site built *with* Aayamika (proof, not a theme kit) | [Submit a Showcase](#1-submitting-a-showcase-built-with-aayamika) |
| Resource | A verified permissive 3D / UI entry for the registry | [Add a Resource](#2-adding-a-verified-permissive-3dui-resource) |
| Archetype | A new structural composition row for the diversity matrix | [Propose an Archetype](#3-proposing-a-new-structural-archetype) |
| Checks | Local self-checks + ADR-017 compliance | [Local checks](#4-running-local-checks) |

Install the skill first if you have not already:

```bash
curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash
# or from a clone
./install.sh --local
```

---

## 1. Submitting a Showcase built with Aayamika

Showcases prove the skill works on **real layman prompts** — not that we added another template.

**What makes a great showcase**

- Started from a short prompt (≈5–15 words), optionally Hinglish
- Declares a **Structural Archetype + Navigation Paradigm + 3D Framing Mode + Below-the-Fold Rhythm** *before* code (ADR-018)
- Ships **≥3 distinct sourced 3D moments** on one page (unless the user explicitly asked for `2D only` / `no 3D`)
- **Zero** newly authored meshes / custom GLSL (ADR-017)
- Item-level provenance (license + URL) for every sourced asset / component
- Headed desktop + mobile visual QA evidence (`pass` / `fail` / `blocked` — never invent numbers)

**How to submit**

1. Open a [Submit Showcase](https://github.com/CodewithJha/Aayamika/issues/new?template=submit-showcase.yml) issue **or** a PR that adds under `showcases/` (or links a public deploy + evidence).
2. Include: exact prompt, brand name invented by the agent, archetype axes, stack, `PROVENANCE.md` (or equivalent), and QA screenshots / manifest.
3. Prefer a 2×2-style hero still we can feature in the README gallery.

We will not merge showcases that silently swap domain, invent SPDX identifiers, or fall back to procedural geometry.

---

## 2. Adding a Verified Permissive 3D/UI Resource

Registry contributions live under [`registries/resource-intel/`](registries/resource-intel/README.md).

**Rules of the road**

- Prefer **SPDX-clear, fetchable** sources (MIT, Apache-2.0, BSD, CC0, CC-BY as documented, etc.)
- Unknown license → `pending.jsonl` or `rejected.jsonl` — **never invent** a license
- Study-only inspiration → `study-only.jsonl` (does **not** count as reusable)
- Deduplicate by normalized `canonicalUrl`
- Components belong in `components.jsonl` only when they inherit from a verified parent with evidence

**How to submit**

1. Open a [Submit Resource](https://github.com/CodewithJha/Aayamika/issues/new?template=submit-resource.yml) issue with: name, canonical URL, license + evidence URL, categories / frameworks / roles, and why it is install-safe.
2. Or open a PR that appends a well-formed JSONL row (one object per line) with `checkedAt` set to today (ISO date).

Do **not** mass-harvest. Quality and evidence beat volume.

---

## 3. Proposing a New Structural Archetype

Layout monoculture is a hard fail. New archetypes keep the matrix alive.

**Proposal shape** (issue or PR against [`.agents/skills/aayamika/references/plan-and-dna.md`](.agents/skills/aayamika/references/plan-and-dna.md)):

| Field | Required |
|---|---|
| Name | Short, evocative |
| Navigation paradigm | Must differ from sticky 3-zone top bars as the default |
| 3D framing mode | Must **not** default every scene to a rounded card box |
| Below-the-fold rhythm | Must **not** default to a 3-equal-card grid |
| Fits | Domains / briefs it serves well |
| Anti-example | What this archetype is *not* |

Include one sketch or reference site (study-only is fine) and confirm it is distinct from the six existing matrix rows.

---

## 4. Running local checks

From the repository root:

```bash
# Skill search + synonym / role filters
python3 .agents/skills/aayamika/scripts/search_resources.py --self-check

# Browser QA capture guardrails (stdlib fixtures)
python3 .agents/skills/aayamika/scripts/verify_qa.py --self-check

# Installer smoke (optional)
bash -n install.sh
./install.sh --local --dest /tmp/aayamika-install-test
rm -rf /tmp/aayamika-install-test
```

### ADR-017 compliance checklist (every creative PR)

- [ ] Every 3D asset / effect is **sourced** (registry hit, Drei helper, Poly Haven CC0, Sketchfab CC0, verified engine) — not newly authored
- [ ] No new procedural meshes, custom GLSL, or “just this once” shaders
- [ ] On miss: the **plan** changed — domain did **not** silently swap
- [ ] `.aayamika/selected-components.json` (or showcase `PROVENANCE.md`) lists role, id/package, source URL, SPDX

### ADR-018 checklist (layout diversity)

- [ ] Structural Archetype + nav + framing + rhythm declared before code
- [ ] Not the generic sticky top-bar + boxed split-hero + 3-card grid default

---

## Pull requests

- Keep PRs focused — one concern per PR when possible
- Use the [pull request template](.github/PULL_REQUEST_TEMPLATE.md)
- Reference related issues
- Expect review on provenance, license evidence, and visual QA honesty — not just green CI

## License

By contributing, you agree that your contributions are licensed under the **Apache License, Version 2.0**. See [LICENSE](LICENSE) and [NOTICE](NOTICE). You retain copyright; you do **not** relicense third-party assets you index or demonstrate.

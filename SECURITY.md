# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| `master` / latest release (`v0.3.x`) | ✅ |
| Older tags / archived branches | ❌ |

Aayamika is a portable Agent Skill (Markdown + Python stdlib helpers). It does **not** run a network service, MCP server, or hosted API. Still, registry metadata, install scripts, and documentation can affect how agents fetch third-party resources — treat provenance and license hygiene as security-adjacent.

## Reporting a vulnerability

Please **do not** open a public GitHub issue for security-sensitive reports.

Preferred paths (pick one):

1. **GitHub Private Vulnerability Reporting** on [`CodewithJha/Aayamika`](https://github.com/CodewithJha/Aayamika/security/advisories/new) (if enabled for the repo).
2. Contact the maintainer **[@CodewithJha](https://github.com/CodewithJha)** via GitHub with a clear subject line: `SECURITY: Aayamika …`.

Include:

- Affected path / script / version (commit SHA or tag)
- Impact (what an attacker or misconfigured agent could do)
- Reproduction steps or a minimal proof of concept
- Whether the issue is already public elsewhere

You should receive an acknowledgement within **72 hours**. We will coordinate a fix, credit (if you want it), and disclosure timing.

## Scope

**In scope**

- Secrets, tokens, or credentials accidentally committed to this repository
- Remote code execution / arbitrary file overwrite bugs in `install.sh` or skill scripts when run as documented
- Supply-chain issues in how the installer downloads or extracts the skill archive
- Guidance that would cause agents to bypass license / provenance checks in a way that ships unlicensed or malicious assets

**Out of scope**

- Third-party packages, CDN assets, Sketchfab / Poly Haven / npm upstreams indexed in `registries/` (report those upstream)
- Social-engineering of individual agents or host IDE configurations outside this repo
- Theoretical issues that require ignoring documented ADR-017 / license hygiene rules

## Safe disclosure guidelines

- Do not exfiltrate private user data while testing
- Do not open public PRs that include exploit payloads before coordinated disclosure
- Prefer minimal, local reproductions

Thank you for helping keep Aayamika — and the sites agents build with it — safe.

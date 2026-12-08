# Aayamika Agent Compatibility

Status: **Proposed compatibility contract** based on official documentation accessed **2026-12-08**. Documentation evidence is not runtime verification; no host is universally supported until fixtures pass.

## 1. Portable core

Aayamika's canonical `SKILL.md` uses only the open Agent Skills frontmatter:

- `name`
- `description`
- `license`
- `compatibility`
- `metadata`

`allowed-tools` is part of the specification but remains experimental across clients, so **Proposed:** omit it from the canonical v1 file. Permissions are handled by each host.

The skill directory follows the standard:

```text
aayamika/
├── SKILL.md
├── references/
├── scripts/
├── schemas/
└── registries/
```

Essential workflow instructions never depend on host-specific hooks, slash-command syntax, dynamic prompt injection, subagents, or MCP.

## 2. Compatibility principles

1. One canonical skill; adapters document install paths and tested differences.
2. Explicit invocation and natural-language invocation must both work where the host supports them.
3. Supporting files are loaded through paths stated in `SKILL.md`; never assume automatic inclusion.
4. Scripts are optional acceleration. The agent can follow the same workflow manually.
5. Browser and web capabilities are feature-detected per run.
6. A host is “supported” only after invocation, file access, script, state, and completion fixtures pass.
7. Unsupported extensions are ignored, not emulated in core logic.

## 3. Documented host matrix

| Host | Official install/discovery paths | Invocation and disclosure | Supporting files/scripts | Browser, images, permissions |
|---|---|---|---|---|
| Cursor | Project `.agents/skills/`, `.cursor/skills/`; user `~/.agents/skills/`, `~/.cursor/skills/`; compatibility paths include Claude/Codex directories | Agent decides from metadata or user invokes `/skill-name`; body/resources load on demand | `scripts/`, `references/`, `assets/` documented; execution uses ordinary host tools | Built-in browser is documented and on by default unless admin-disabled. Screenshot interpretation remains model-dependent and must be tested. Sandbox/approval behavior varies by mode/policy. |
| Claude Code | Project `.claude/skills/<name>/SKILL.md`; personal `~/.claude/skills/`; enterprise, nested, plugin, and added-directory scopes also exist | Automatic when relevant and explicit `/skill-name`; frontmatter can disable either side; metadata first, body on invocation | Supporting files read on demand; scripts run through Bash and need permission unless allowed by policy | App driving depends on available tools/environment. Claude Code uses local machine authority under permissions; Claude API skill containers have no network or runtime installs. |
| OpenAI Codex | Repository ancestors/root `.agents/skills/`; user `~/.agents/skills`; admin `/etc/codex/skills`; system skills | Implicit description matching; explicit `$skill-name` or `/skills`; progressive list/body/resource loading | Optional scripts/references/assets and `agents/openai.yaml`; local versus hosted shell changes execution | Screenshot capture is documented, but browser availability and visual interpretation depend on attached tools/model/environment. |
| OpenCode | Project `.opencode/skills/`; global `~/.config/opencode/skills`; compatibility `.claude/skills` and `.agents/skills` | Advertised by description and loaded with skill tool; explicit `@skill-id`; supporting contents not automatic | Relative references/scripts; shell executes with host authority under permission rules | Desktop browser includes navigation, screenshots, console/network/performance. Images reach only image-capable models. Browser and other actions can be denied independently. |
| Factory Droid | Project/folder `.factory/skills/`; personal `~/.factory/skills/`; `.agents/skills` and `.agent/skills` compatibility; mission/automation/plugin scopes | Natural matching or `/skill-name`; metadata/body/resources progressively disclosed | Supporting files and small scripts are documented and referenced from `SKILL.md` | Droid Control is an optional plugin for browser/desktop QA, not core skill capability. OS sandbox and autonomy/permission rules are configurable; `allowed-tools` metadata does not grant tools. |

This table is not a guarantee of tool availability. Skill compatibility and browser automation compatibility are separate.

## 4. Independent capability dimensions

Capability is not a ladder: a host may capture screenshots but lack image interpretation, or browse but deny shell.

- skill discovery, explicit invocation, and automatic invocation;
- on-demand supporting-file access;
- project read/write scope and script/project-command execution;
- network search/fetch;
- browser execution and DOM/console/network automation;
- screenshot capture;
- screenshot/image interpretation by the selected model;
- interaction/motion/video inspection;
- hardware-accelerated WebGL availability;
- permission prompts, sandbox boundaries, and non-interactive behavior.

Full automated delivery needs the applicable project capabilities plus browser execution, screenshot capture **and interpretation**, interaction inspection, and correction/reinspection. Missing dimensions are reported individually.

## 5. Installation design

Adapters contain instructions, not duplicate skill content.

- Prefer the host's standard project or user skill directory.
- For multi-agent installations, use a shared canonical directory only where the hosts officially discover it.
- Symlinks are convenient for contributors but copied directories are safer on Windows or sandboxed hosts.
- Installers, if later added, display planned paths and avoid modifying unrelated agent configuration.
- No installer configures MCP or grants permissions.

## 6. Invocation

The description must state:

- what Aayamika does: design, build, and browser-verify distinctive websites with meaningful 3D;
- when to use it: website creation, redesign, visual identity, 3D web experience, or iterative visual QA;
- exclusions: backend-only tasks, template lookup alone, and trivial styling fixes.

Host-specific invocation examples belong in adapters/README. The core workflow also works when the user says “read and follow this skill.”

## 7. Host limitations and graceful degradation

| Missing capability | Required behavior |
|---|---|
| No automatic skill matching | Use explicit invocation |
| No script execution | Agent performs validation/search from files and reports reduced determinism |
| No network | Use local registry and surface stale evidence |
| No browser console access | Use screenshots/interactions plus project logs; mark console gate blocked |
| No screenshots | Request user captures; visual gate blocked until supplied |
| No subagents | Continue serially; no workflow loss |
| Context cap | Load one engine reference and narrow state slices |
| No symlink support | Copy canonical directory and record version |

## 8. Multi-agent compatibility

State files are the handoff interface. No host-specific subagent protocol is required. Each handoff includes:

- Aayamika and schema versions;
- completed phase;
- relevant project revision or changed paths;
- open approvals/blockers;
- next engine;
- QA status.

Concurrent writers are not supported by Aayamika itself. Use host isolation/version-control workflows.

## 9. Versioning

**Proposed.**

- `MAJOR`: incompatible state/schema/workflow contract.
- `MINOR`: compatible new engine behavior, registry fields, or supported host.
- `PATCH`: documentation, metadata, source evidence, and compatible registry corrections.
- State files include `schemaVersion` and `aayamikaVersion`.
- Adapters include `testedWith` host version/date.
- Registry records include independent `checkedAt` freshness.

## 10. Compatibility test suite

For each claimed host/version:

1. Install at project scope.
2. Confirm metadata discovery and explicit invocation.
3. Run a planning-only fixture.
4. Read one on-demand reference.
5. Run registry search/validation script when execution exists.
6. Create/update only the state required by the fixture mode.
7. Execute an existing project command.
8. Complete available browser checks.
9. Resume with a second session.
10. Verify host-specific metadata is unnecessary for correctness.

## 11. Security and permissions

The canonical skill requests no blanket permissions. Agents follow host approvals for shell, network, browser, package installation, and project writes. Aayamika never asks users to disable sandboxing or trust unknown scripts as an installation prerequisite.

## 12. Official sources

Accessed 2026-12-08:

- [Agent Skills specification](https://agentskills.io/specification)
- [Cursor Agent Skills](https://cursor.com/docs/context/skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenAI build skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenCode skills](https://opencode.ai/docs/skills/) and [tools](https://opencode.ai/docs/tools)
- [Factory Droid skills](https://docs.factory.com/harness/skills), [Droid Control](https://docs.factory.com/automations/droid-control), and [sandbox](https://docs.factory.com/autonomy-and-safety/sandbox)

No end-to-end host fixture was run during this documentation-only phase. Browser, screenshot interpretation, WebGL, and sandbox behavior remain experimentally unverified.

## 13. Open questions

1. **Open Question:** Which hosts are release-blocking for v1? Cursor is the proposed first development/validation environment, not a core dependency.
2. **Open Question:** Which capability dimensions must pass for each host's advertised support tier?
3. **Open Question:** Should optional Codex UI metadata ship in v1?
4. **Open Question:** What host-version support window will maintainers promise?

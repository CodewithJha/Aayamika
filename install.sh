#!/usr/bin/env bash
# Aayamika — one-command cross-agent skill installer
# Usage (remote):  curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash
# Usage (local):   ./install.sh --local
set -euo pipefail

REPO_SLUG="CodewithJha/Aayamika"
REPO_URL="https://github.com/${REPO_SLUG}"
ARCHIVE_BASE="https://github.com/${REPO_SLUG}/archive/refs"
SKILL_REL=".agents/skills/aayamika"

TARGET="universal"
DEST=""
GLOBAL=0
LOCAL=0
REF="master"
SHOW_HELP=0

die() {
  printf 'error: %s\n' "$*" >&2
  exit 1
}

usage() {
  cat <<'EOF'
Aayamika installer — install the dimension-first 3D web design skill for AI coding agents.

Usage:
  curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash
  ./install.sh --local
  ./install.sh --local --target cursor --global
  ./install.sh --dest /path/to/skills/aayamika

Options:
  --target <universal|cursor|claude|codex>
                          Install target (default: universal)
                            universal / codex → .agents/skills/aayamika
                            cursor            → .cursor/skills/aayamika
                            claude            → .claude/skills/aayamika
  --global                Install under $HOME instead of the current project
                          (universal/codex → ~/.agents/skills/aayamika,
                           cursor → ~/.cursor/skills/aayamika,
                           claude → ~/.claude/skills/aayamika)
  --dest <dir>            Explicit install directory (overrides --target/--global)
  --ref <branch-or-tag>   Git ref to download (default: master). Tags use
                          archive/refs/tags/<ref>.tar.gz; branches use heads/.
  --local                 Copy from this repository checkout (no download)
  -h, --help              Show this help

Examples:
  # Project-local universal install (remote)
  curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash

  # Cursor skills directory (global)
  curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash -s -- --target cursor --global

  # Claude Code skills directory (global)
  curl -fsSL https://raw.githubusercontent.com/CodewithJha/Aayamika/master/install.sh | bash -s -- --target claude --global

  # Local checkout → custom dest (CI / smoke test)
  ./install.sh --local --dest /tmp/aayamika-install-test
EOF
}

resolve_default_dest() {
  local base=""
  case "$TARGET" in
    universal|codex)
      if [[ "$GLOBAL" -eq 1 ]]; then
        base="${HOME}/.agents/skills/aayamika"
      else
        base="$(pwd)/.agents/skills/aayamika"
      fi
      ;;
    cursor)
      if [[ "$GLOBAL" -eq 1 ]]; then
        base="${HOME}/.cursor/skills/aayamika"
      else
        base="$(pwd)/.cursor/skills/aayamika"
      fi
      ;;
    claude)
      if [[ "$GLOBAL" -eq 1 ]]; then
        base="${HOME}/.claude/skills/aayamika"
      else
        base="$(pwd)/.claude/skills/aayamika"
      fi
      ;;
    *)
      die "unknown --target '${TARGET}' (expected universal|cursor|claude|codex)"
      ;;
  esac
  printf '%s\n' "$base"
}

is_tag_ref() {
  # Heuristic: v-prefixed semver, or contains no slash and matches a tag-like shape.
  # Prefer tags/ archive when REF looks like a version tag; otherwise heads/.
  case "$REF" in
    v[0-9]*|[0-9]*.[0-9]*) return 0 ;;
    *) return 1 ;;
  esac
}

archive_url() {
  if is_tag_ref; then
    printf '%s/tags/%s.tar.gz\n' "$ARCHIVE_BASE" "$REF"
  else
    printf '%s/heads/%s.tar.gz\n' "$ARCHIVE_BASE" "$REF"
  fi
}

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || die "missing required command: $1"
}

copy_tree() {
  local src="$1"
  local dest="$2"
  [[ -d "$src" ]] || die "skill source not found: $src"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  mkdir -p "$dest"
  # Prefer cp -a; fall back to recursive copy.
  if cp -a "$src"/. "$dest"/ 2>/dev/null; then
    return 0
  fi
  cp -R "$src"/. "$dest"/
}

install_from_local() {
  local repo_root="$1"
  local dest="$2"
  local src="${repo_root}/${SKILL_REL}"
  [[ -f "${src}/SKILL.md" ]] || die "local skill missing SKILL.md at ${src}"
  printf '→ Installing from local checkout: %s\n' "$src"
  copy_tree "$src" "$dest"
}

install_from_remote() {
  local dest="$1"
  local url tmp extract_root skill_src
  need_cmd curl
  need_cmd tar
  url="$(archive_url)"
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/aayamika-install.XXXXXX")"
  # shellcheck disable=SC2064
  trap 'rm -rf "'"$tmp"'"' RETURN

  printf '→ Downloading %s @ %s\n' "$REPO_SLUG" "$REF"
  if ! curl -fsSL "$url" -o "${tmp}/archive.tar.gz"; then
    # If heads/ failed and ref looked like a branch, try tags/ (and vice versa).
    local alt
    if is_tag_ref; then
      alt="${ARCHIVE_BASE}/heads/${REF}.tar.gz"
    else
      alt="${ARCHIVE_BASE}/tags/${REF}.tar.gz"
    fi
    printf '→ Retrying alternate archive: %s\n' "$alt"
    curl -fsSL "$alt" -o "${tmp}/archive.tar.gz" || die "failed to download archive for ref '${REF}'"
  fi

  mkdir -p "${tmp}/extract"
  tar -xzf "${tmp}/archive.tar.gz" -C "${tmp}/extract"

  # GitHub archives unpack to <repo>-<ref>/ with slashes in ref replaced by '-'.
  extract_root=""
  for d in "${tmp}/extract"/*; do
    if [[ -d "$d" ]]; then
      extract_root="$d"
      break
    fi
  done
  [[ -n "$extract_root" ]] || die "archive extracted empty"
  skill_src="${extract_root}/${SKILL_REL}"
  [[ -f "${skill_src}/SKILL.md" ]] || die "archive missing ${SKILL_REL}/SKILL.md"

  printf '→ Extracting skill → %s\n' "$dest"
  copy_tree "$skill_src" "$dest"
}

run_self_checks() {
  local dest="$1"
  if ! command -v python3 >/dev/null 2>&1; then
    printf '⚠ python3 not found — skipped self-checks\n'
    return 0
  fi
  local search="${dest}/scripts/search_resources.py"
  local verify="${dest}/scripts/verify_qa.py"
  local out
  [[ -f "$search" ]] || die "missing ${search}"
  [[ -f "$verify" ]] || die "missing ${verify}"

  printf '→ Running search_resources.py --self-check\n'
  if ! out="$(python3 "$search" --self-check 2>&1)"; then
    printf '%s\n' "$out" >&2
    die "search_resources.py --self-check failed"
  fi
  printf '→ Running verify_qa.py --self-check\n'
  if ! out="$(python3 "$verify" --self-check 2>&1)"; then
    printf '%s\n' "$out" >&2
    die "verify_qa.py --self-check failed"
  fi
  printf '✓ Self-checks passed\n'
}

print_success() {
  local dest="$1"
  cat <<EOF

╔══════════════════════════════════════════════════════════════╗
║  Aayamika installed                                          ║
╚══════════════════════════════════════════════════════════════╝

  Destination : ${dest}
  Entry point : ${dest}/SKILL.md
  Target      : ${TARGET}$([[ "$GLOBAL" -eq 1 ]] && printf ' (global)' || true)

  Try this next (5-word prompt):

    make a 3D website for a music producer

  Or in Hinglish:

    ek luxury watch store ka 3D website banao

  Docs: ${REPO_URL}#readme
EOF
}

# --- argv ---
while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      [[ $# -ge 2 ]] || die "--target requires a value"
      TARGET="$2"
      shift 2
      ;;
    --dest)
      [[ $# -ge 2 ]] || die "--dest requires a value"
      DEST="$2"
      shift 2
      ;;
    --ref)
      [[ $# -ge 2 ]] || die "--ref requires a value"
      REF="$2"
      shift 2
      ;;
    --global)
      GLOBAL=1
      shift
      ;;
    --local)
      LOCAL=1
      shift
      ;;
    -h|--help)
      SHOW_HELP=1
      shift
      ;;
    *)
      die "unknown option: $1 (try --help)"
      ;;
  esac
done

if [[ "$SHOW_HELP" -eq 1 ]]; then
  usage
  exit 0
fi

case "$TARGET" in
  universal|cursor|claude|codex) ;;
  *) die "unknown --target '${TARGET}' (expected universal|cursor|claude|codex)" ;;
esac

if [[ -z "$DEST" ]]; then
  DEST="$(resolve_default_dest)"
fi

# Absolute dest for clearer messaging
case "$DEST" in
  /*) ;;
  *) DEST="$(pwd)/${DEST}" ;;
esac

SCRIPT_DIR=""
if [[ "${BASH_SOURCE[0]+x}" == "x" && -n "${BASH_SOURCE[0]}" && "${BASH_SOURCE[0]}" != "bash" && "${BASH_SOURCE[0]}" != "-" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

printf 'Aayamika installer\n'
printf '  ref=%s  target=%s  dest=%s\n' "$REF" "$TARGET" "$DEST"

if [[ "$LOCAL" -eq 1 ]]; then
  [[ -n "$SCRIPT_DIR" ]] || die "--local requires running install.sh from a clone (not via curl | bash)"
  install_from_local "$SCRIPT_DIR" "$DEST"
else
  install_from_remote "$DEST"
fi

[[ -f "${DEST}/SKILL.md" ]] || die "install incomplete: ${DEST}/SKILL.md missing"
run_self_checks "$DEST"
print_success "$DEST"

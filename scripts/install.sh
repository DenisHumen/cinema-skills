#!/usr/bin/env bash
# Copy cinema skills into a Claude Code skills directory.
#
#   ./scripts/install.sh                         # all skills -> ~/.claude/skills
#   ./scripts/install.sh color-grading editing   # only these disciplines
#   ./scripts/install.sh --project ~/my-film     # -> ~/my-film/.claude/skills
#   ./scripts/install.sh --link                  # symlink instead of copy (macOS/Linux, for skill authors)
#
# Skills are installed flat (<target>/<skill-name>/SKILL.md), which is the
# layout Claude Code discovers. Existing folders with the same name are replaced.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="${HOME}/.claude/skills"
MODE="copy"
DISCIPLINES=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --project) TARGET="$(cd "${2:?--project needs a path}" && pwd)/.claude/skills"; shift 2 ;;
    --link)    MODE="link"; shift ;;
    -h|--help) sed -n '2,11p' "$0"; exit 0 ;;
    *)         DISCIPLINES+=("$1"); shift ;;
  esac
done

if [[ ${#DISCIPLINES[@]} -eq 0 ]]; then
  for d in "$ROOT"/skills/*/; do DISCIPLINES+=("$(basename "$d")"); done
fi

mkdir -p "$TARGET"
installed=0
for discipline in "${DISCIPLINES[@]}"; do
  dir="$ROOT/skills/$discipline"
  [[ -d "$dir" ]] || { echo "unknown discipline: $discipline" >&2; exit 1; }
  for skill in "$dir"/*/; do
    [[ -f "$skill/SKILL.md" ]] || continue
    name="$(basename "$skill")"
    rm -rf "${TARGET:?}/$name"
    if [[ "$MODE" == "link" ]]; then
      ln -s "${skill%/}" "$TARGET/$name"
    else
      cp -R "${skill%/}" "$TARGET/$name"
    fi
    echo "  + $name  ($discipline)"
    installed=$((installed + 1))
  done
done

if [[ $installed -eq 0 ]]; then
  echo "No skills found yet in: ${DISCIPLINES[*]} — the library is still being filled."
else
  echo "Installed $installed skill(s) into $TARGET (restart Claude Code or run /skills to see them)."
fi

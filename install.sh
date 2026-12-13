#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_SKILL="$SCRIPT_DIR/skills/modcore"
TARGET="${1:-all}"
WORKSPACE_PATH="${2:-$(pwd)}"

if [ ! -f "$SOURCE_SKILL/SKILL.md" ]; then
  echo "Error: cannot find $SOURCE_SKILL/SKILL.md" >&2
  exit 1
fi

install_to() {
  local dest_parent="$1"
  local label="$2"
  local dest_dir="$dest_parent/modcore"
  mkdir -p "$dest_parent"
  rm -rf "$dest_dir"
  cp -R "$SOURCE_SKILL" "$dest_dir"
  echo "[ModCore] Installed to $label -> $dest_dir"
}

case "$TARGET" in
  claude)
    install_to "$HOME/.claude/skills" "Claude Code"
    ;;
  codex)
    install_to "$HOME/.codex/skills" "OpenAI Codex"
    ;;
  antigravity)
    install_to "$HOME/.gemini/config/skills" "Antigravity"
    ;;
  workspace)
    install_to "$WORKSPACE_PATH/.agents/skills" "Workspace (.agents/skills)"
    ;;
  all)
    install_to "$HOME/.claude/skills" "Claude Code"
    install_to "$HOME/.codex/skills" "OpenAI Codex"
    install_to "$HOME/.gemini/config/skills" "Antigravity"
    ;;
  *)
    echo "Usage: $0 {claude|codex|antigravity|workspace|all} [workspace_path]" >&2
    exit 1
    ;;
esac

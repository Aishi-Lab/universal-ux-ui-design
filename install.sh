#!/usr/bin/env bash
# SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
# Universal UX/UI Design — install for every coding agent on this machine.
#
#   ./install.sh                 global: Claude Code, Codex, Antigravity (agy), Gemini CLI, Cursor, ~/.agents
#   ./install.sh --project DIR   also add to a project (.agents/skills, .claude/skills) + rule files
#                                for tools without skills (Cursor rules, Copilot, Windsurf, AGENTS.md, GEMINI.md)
#   ./install.sh --copy          copy instead of symlink (symlinks keep every agent on the same, updatable copy)
#   ./install.sh --uninstall     remove the links/copies this script made
#
# One-liner:  git clone https://github.com/Aishi-Lab/universal-ux-ui-design ~/.universal-ux-ui-design && ~/.universal-ux-ui-design/install.sh
set -euo pipefail

NAME="universal-ux-ui-design"
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODE="link"; PROJECT=""; UNINSTALL=0
while [ $# -gt 0 ]; do
  case "$1" in
    --copy) MODE="copy" ;;
    --project) PROJECT="${2:?--project needs a folder}"; shift ;;
    --uninstall) UNINSTALL=1 ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

# label | tool home (skip if missing; "-" = always) | global skills folder
TARGETS=(
  "Claude Code|-|$HOME/.claude/skills"
  "Codex (OpenAI)|-|$HOME/.codex/skills"
  "Agent standard (Codex, Gemini CLI, others)|-|$HOME/.agents/skills"
  "Antigravity / agy (App, IDE, CLI)|$HOME/.gemini|$HOME/.gemini/config/skills"
  "Antigravity CLI|$HOME/.gemini/antigravity-cli|$HOME/.gemini/antigravity-cli/skills"
  "Antigravity (older versions)|$HOME/.gemini/antigravity|$HOME/.gemini/antigravity/skills"
  "Gemini CLI|$HOME/.gemini|$HOME/.gemini/skills"
  "Cursor|$HOME/.cursor|$HOME/.cursor/skills"
  "OpenCode|$HOME/.config/opencode|$HOME/.config/opencode/skills"
)

place() { # $1 = parent dir
  local dest="$1/$NAME"
  mkdir -p "$1"
  if [ -L "$dest" ] || [ -e "$dest" ]; then
    if [ "$(cd "$dest" 2>/dev/null && pwd -P)" = "$(cd "$SRC" && pwd -P)" ]; then echo "    already linked"; return; fi
    rm -rf "$dest"
  fi
  if [ "$MODE" = "link" ]; then ln -s "$SRC" "$dest"; else
    mkdir -p "$dest"; (cd "$SRC" && tar --exclude=.git --exclude='references/learned/sites' --exclude='tests/react/node_modules' --exclude='tests/react/dist' -cf - .) | (cd "$dest" && tar -xf -)
  fi
}

remove() { local dest="$1/$NAME"; if [ -L "$dest" ] || [ -d "$dest" ]; then rm -rf "$dest"; echo "  removed $dest"; fi; }

if [ "$UNINSTALL" = 1 ]; then
  for t in "${TARGETS[@]}"; do remove "${t##*|}"; done
  [ -n "$PROJECT" ] && { remove "$PROJECT/.agents/skills"; remove "$PROJECT/.claude/skills"; }
  echo "Done. Rule files in projects (AGENTS.md etc.) were left in place; delete the Universal UX/UI Design block by hand if you want."
  exit 0
fi

echo "Installing $NAME ($MODE) from $SRC"
for t in "${TARGETS[@]}"; do
  IFS='|' read -r label home dir <<< "$t"
  if [ "$home" != "-" ] && [ ! -d "$home" ]; then echo "  - $label: not installed, skipped"; continue; fi
  echo "  + $label → $dir/$NAME"
  place "$dir"
done

if [ -n "$PROJECT" ]; then
  PROJECT="$(cd "$PROJECT" && pwd)"
  echo "Project: $PROJECT"
  for d in .agents/skills .claude/skills; do echo "  + $d/$NAME"; place "$PROJECT/$d"; done
  add_block() { # file, template
    local f="$PROJECT/$1" tpl="$SRC/integrations/$2"
    mkdir -p "$(dirname "$f")"
    if [ -f "$f" ] && grep -q "universal-ux-ui-design:start" "$f"; then echo "  = $1 (already has block)"; return; fi
    { [ -f "$f" ] && echo; cat "$tpl"; } >> "$f"; echo "  + $1"
  }
  add_block "AGENTS.md" "AGENTS.snippet.md"            # Codex, Antigravity, Cursor, Copilot agent, Windsurf, Zed, Jules, others
  add_block "GEMINI.md" "GEMINI.snippet.md"            # Gemini CLI / Antigravity context file
  add_block "CLAUDE.md" "AGENTS.snippet.md"            # Claude Code project memory
  mkdir -p "$PROJECT/.cursor/rules"; cp "$SRC/integrations/cursor-rule.mdc" "$PROJECT/.cursor/rules/$NAME.mdc"; echo "  + .cursor/rules/$NAME.mdc"
  add_block ".github/copilot-instructions.md" "AGENTS.snippet.md"
  mkdir -p "$PROJECT/.windsurf/rules"; cp "$SRC/integrations/windsurf-rule.md" "$PROJECT/.windsurf/rules/$NAME.md"; echo "  + .windsurf/rules/$NAME.md"
fi

echo
echo "Done. Restart your agent, then ask e.g. \"ใช้ Universal UX/UI Design redesign หน้านี้\" or invoke /$NAME (Claude, Antigravity) or \$$NAME (Codex)."
if [ "$MODE" = "link" ]; then echo "Update later with: git -C \"$SRC\" pull   (all agents share this copy)"; fi
exit 0

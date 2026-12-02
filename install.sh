#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="devrecap"

echo "Installing ${SKILL_NAME} CLI and agent skill..."

# 1. Install CLI in editable or standard user mode if pip/uv available
if command -v uv >/dev/null 2>&1; then
  uv tool install --force "${SCRIPT_DIR}" >/dev/null 2>&1 || python3 -m pip install --user -e "${SCRIPT_DIR}" >/dev/null 2>&1 || true
elif command -v python3 >/dev/null 2>&1; then
  python3 -m pip install --user -e "${SCRIPT_DIR}" >/dev/null 2>&1 || true
fi

# 2. Install SKILL.md into detected agent skill directories
TARGETS=(
  "${HOME}/.agents/skills/${SKILL_NAME}"
  "${HOME}/.claude/skills/${SKILL_NAME}"
  "${HOME}/.codex/skills/${SKILL_NAME}"
)

INSTALLED=0
for dir in "${TARGETS[@]}"; do
  parent="$(dirname "${dir}")"
  if [ -d "${parent}" ] || [ "${dir}" = "${HOME}/.agents/skills/${SKILL_NAME}" ]; then
    mkdir -p "${dir}"
    cp "${SCRIPT_DIR}/SKILL.md" "${dir}/SKILL.md"
    echo "  -> Installed skill to ${dir}/SKILL.md"
    INSTALLED=$((INSTALLED + 1))
  fi
done

echo ""
echo "Done! Installed skill into ${INSTALLED} agent directory(ies)."
echo "Quick test:"
echo "  python3 -m devrecap doctor"
echo "  python3 -m devrecap scan --root . --days 1"

#!/usr/bin/env bash
# Everything a participant needs, pre-installed. Nothing here touches the host laptop.
set -euo pipefail

# uv/uvx (tests, ruff, scb-check) and warm the tools the course uses
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv python install 3.12
uvx --python 3.12 --with pytest python -c "import pytest" >/dev/null
uvx ruff --version >/dev/null
uvx scb-check==0.1.3 --version >/dev/null || true

# Agents: OpenCode is the default, Claude Code is optional
npm install -g opencode-ai @anthropic-ai/claude-code @github/copilot

# Code intelligence and structural search
npm install -g pyright @ast-grep/cli

# Optional context tools for the "Measure, don't believe" stretch
curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/master/install.sh | sh || echo "rtk install failed (optional)"

# Pull the hidden material into ~/.cache now, so scoring works offline later
git fetch -q origin hidden || true

# Model access. With OPENROUTER_API_KEY set (Codespaces secret or `export`), Claude Code goes through
# OpenRouter too; OpenCode reads the key from opencode.json. Without it, log in with your own subscription.
cat >> ~/.bashrc <<'RC'
if [ -n "${OPENROUTER_API_KEY:-}" ]; then
  export ANTHROPIC_BASE_URL="https://openrouter.ai/api" ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY" ANTHROPIC_API_KEY=""
fi
RC

echo
echo "Ready. Model access: an OPENROUTER_API_KEY, or log in (OpenCode: /connect, Claude Code: /login)."
echo "Then: make doctor && make start"

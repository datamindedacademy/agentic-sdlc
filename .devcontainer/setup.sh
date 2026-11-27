#!/usr/bin/env bash
# Runs once, when the codespace is created. Every step runs even if an earlier one fails,
# and the summary at the end names what failed, so one broken install doesn't silently
# leave you without the rest. Nothing here touches the host laptop.
set -u
cd "$(dirname "$0")/.."

failed=()
step() {
  echo "==> $1"
  shift
  "$@" || failed+=("$*")
}

# Warm the tools the course runs with uvx (tests, ruff, scb-check)
step "pytest" uvx --python 3.12 --with pytest python -c "import pytest"
step "ruff" uvx ruff --version
uvx scb-check==0.1.3 --version >/dev/null || echo "scb-check failed (optional)"

# Agents: OpenCode is the default (configured in opencode.json at the repo root), Claude Code and Copilot CLI are optional
step "opencode" bash -c "curl -fsSL https://opencode.ai/v2/install | bash -s -- --version 2.4.2"
step "claude code and copilot" npm install -g @anthropic-ai/claude-code @github/copilot

# Code intelligence and structural search
step "pyright and ast-grep" npm install -g pyright @ast-grep/cli

# Optional context tools for the "Measure, don't believe" stretch
curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/master/install.sh | sh || echo "rtk install failed (optional)"

# Pull the hidden material into ~/.cache now, so scoring works offline later
git fetch -q origin hidden || true

# Model access. OpenCode reads OPENROUTER_API_KEY (the Codespaces secret) from the environment its background server
# starts with; without it, log in with /connect. With the key set, the optional Claude Code goes through OpenRouter too.
cat >> ~/.bashrc <<'RC'
if [ -n "${OPENROUTER_API_KEY:-}" ]; then
  export ANTHROPIC_BASE_URL="https://openrouter.ai/api" ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY" ANTHROPIC_API_KEY=""
fi
RC

if [ ${#failed[@]} -gt 0 ]; then
  echo
  echo "These setup steps failed; rerun them by hand:"
  printf '  %s\n' "${failed[@]}"
  exit 1
fi
echo
echo "Setup done. Model access: an OPENROUTER_API_KEY, or run \`opencode\` and log in with /connect."
echo "Then: make doctor && make start"

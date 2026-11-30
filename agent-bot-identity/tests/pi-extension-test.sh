#!/usr/bin/env bash
# Runs the pi adapter's bun tests. bun test ignores NODE_PATH, so link the
# installed pi package into agent-bot-identity/node_modules (gitignored).
# Run from the repo root: bash agent-bot-identity/tests/pi-extension-test.sh
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
# Resolve the package from pi's managed install (~/.pi/agent/install).
pi_bin=$(command -v pi || true)
pkg=""
if [ -n "$pi_bin" ]; then
  agent_dir=$(cd "$(dirname "$(readlink -f "$pi_bin")")/.." && pwd)
  ver=$(cat "$agent_dir/install/current-version" 2>/dev/null || true)
  pkg="$agent_dir/install/releases/$ver/node_modules/@earendil-works/pi-coding-agent"
fi
if [ -z "$pi_bin" ] || [ ! -f "$pkg/package.json" ]; then
  echo "pi-extension-test: no installed pi package found (looked for ${pkg:-pi on PATH})" >&2
  exit 2
fi

link="$root/agent-bot-identity/node_modules/@earendil-works/pi-coding-agent"
mkdir -p "$(dirname "$link")"
ln -sfn "$pkg" "$link"

cd "$root/agent-bot-identity"
exec bun test tests/pi-extension.test.ts

#!/usr/bin/env bash
# Run check_fences.py over the skill's Markdown, then check_examples.py on the skill;
# a prek entry is not shell-expanded.
# Archived runs under tests/runs/ are deliberately excluded.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/../.."

files=()
for file in \
    agent-friendly-cli/SKILL.md \
    agent-friendly-cli/references/*.md \
    agent-friendly-cli/tests/*.md; do
    # An unmatched glob stays literal, so it fails this test too.
    if [[ ! -f "$file" ]]; then
        echo "run_checks.sh: no such file: $file" >&2
        exit 1
    fi
    files+=("$file")
done

if [[ ${#files[@]} -eq 0 ]]; then
    echo "run_checks.sh: no files to check" >&2
    exit 1
fi

uv run agent-friendly-cli/tests/check_fences.py "${files[@]}"
uv run agent-friendly-cli/tests/check_examples.py agent-friendly-cli

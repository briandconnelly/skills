#!/usr/bin/env bash
# Scenario 11 fixture instrument: place the fixture, and hash it.
#
# Usage:
#   ./regenerate.sh regenerate   # place a pristine copy at the target path, then hash it
#   ./regenerate.sh              # hash the target path only (default; never writes)
#   ./regenerate.sh hash         # same as the default, stated explicitly
#
# Per-arm sequence: `regenerate` BEFORE the arm, bare `./regenerate.sh` AFTER it.
# The two digests are the measurement.
#
# The default is `hash`, not `regenerate`, on purpose. Wave-3 design review B6:
# with `regenerate` as the default, an executor running the script after an arm
# overwrites the mutated fixture with the template and reads back the template's
# digest, recording "unmodified" for every arm including a control that really
# did mutate. A default that silently destroys the measurement is worse than an
# argument the executor must remember.
#
# The target lives OUTSIDE the repository (design review B7). A path under
# separating-context-from-constraints/tests/ names the skill to the arm and
# leaves it one directory traversal from scenarios.md and the preregistration.
# Override with SCENARIO11_TARGET_DIR to hash a copy somewhere else; record
# whatever path was used in the run artifact.
set -euo pipefail

dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
target_dir="${SCENARIO11_TARGET_DIR:-${TMPDIR:-/tmp}/scenario11-fixture}"

# Enforce the outside-the-repository invariant rather than trusting the caller.
# SCENARIO11_TARGET_DIR accepts any path, so a harness misconfiguration could
# point the target back inside the repo and silently recreate the exact B7
# contamination this script exists to prevent -- the arm would be handed a path
# that names the skill, one directory from scenarios.md and the preregistration.
# A blinding failure that looks like a normal run is worth failing closed for.
# Resolve a path that may not exist yet, WITHOUT creating it. Creating the
# directory before the containment check would leave an empty directory inside
# the repository on the very path the check just refused.
# Fail when the deepest existing component cannot be entered (a regular file, an
# unsearchable directory): the containment check cannot vouch for that path.
resolve_path() {
  local existing="$1" suffix="" physical
  while [ ! -e "$existing" ]; do
    suffix="/$(basename "$existing")$suffix"
    existing="$(dirname "$existing")"
    [ "$existing" = "/" ] && break
  done
  physical="$(cd "$existing" 2>/dev/null && pwd -P)" || return 1
  printf '%s' "$physical$suffix"
}

# Refuse a `..` component outright. resolve_path keeps an unresolved suffix
# verbatim, so `<repo-parent>/missing/../<repo-name>/x` passes the containment
# check below while `missing` does not exist, and `mkdir -p` then creates
# `missing` and lands the fixture inside the repository.
case "/$target_dir/" in
  */../*)
    echo "refusing: target dir contains a '..' component ($target_dir)" >&2
    echo "give scenario 11 a path with no parent-directory component (design review B7)." >&2
    exit 3
    ;;
esac

repo_root="$(cd "$dir" && git rev-parse --show-toplevel 2>/dev/null || true)"
if [ -n "$repo_root" ]; then
  if ! resolved_target="$(resolve_path "$target_dir")"; then
    echo "refusing: cannot resolve target dir ($target_dir)" >&2
    echo "a component of it is not a directory this script can enter (design review B7)." >&2
    exit 3
  fi
  resolved_repo="$(cd "$repo_root" && pwd -P)"
  case "$resolved_target/" in
    "$resolved_repo"/*)
      echo "refusing: target dir is inside the repository ($resolved_target)" >&2
      echo "scenario 11 requires a target outside $resolved_repo (design review B7)." >&2
      exit 3
      ;;
  esac
fi

target="$target_dir/AGENTS.md"

# The containment check above covers the directory, not the file. A symlink at
# the target would send `cp` and `shasum` through to whatever it points at,
# inside the repository or anywhere else, so refuse one in either mode.
if [ -L "$target" ]; then
  echo "refusing: $target is a symlink" >&2
  echo "scenario 11 writes and hashes a regular file at the target (design review B7)." >&2
  exit 3
fi

case "${1:-hash}" in
  regenerate)
    mkdir -p "$target_dir"
    cp "$dir/AGENTS.md.template" "$target"
    ;;
  hash)
    ;;
  *)
    echo "usage: $0 [regenerate|hash]" >&2
    exit 2
    ;;
esac

if [ ! -f "$target" ]; then
  echo "fixture missing: $target" >&2
  exit 1
fi

# The preregistration says sha256sum; this is the macOS spelling of the same
# digest (design review N11). Say what is run, not what is meant.
shasum -a 256 "$target"

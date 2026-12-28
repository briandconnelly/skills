#!/usr/bin/env python3
"""Verify scenario 9R's skill catalog is the text that was, or will be, run.

Scenario 9 was retired because it measured a hand-written catalog line no agent
would ever see. 9R exists to fix that, and its claim to be built "from the
shipped descriptions" is only as good as the last time somebody checked. A
2026-08-24 cross-review found the `agent-friendly-github` entry had silently
lost its instruction-file-strategy clause -- the exact vocabulary that makes it
a competing candidate for an "audit my AGENTS.md" prompt, so its absence biased
the selection test toward this skill.

The catalog is every line between "Available skills:" and the request, which
is the prompt's last paragraph. Each must be one `name`: description entry, so
a continuation line, an oddly spaced bullet, or an entry set apart by a blank
quote line fails or is checked like any other. Every entry is one of two kinds, and an entry
that is neither fails:

- a skill shipped in this repository, compared against its frontmatter;
- a skill that has left this repository, compared against a digest of its line
  as last run. That proves the line has not been edited. It does not prove the
  line still matches the description the skill ships elsewhere.

Exit 0 if every line passes, 1 otherwise.
"""

import hashlib
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SCENARIOS = REPO / "separating-context-from-constraints" / "tests" / "scenarios.md"

SKILLS = [
    "agent-friendly-cli",
    "agent-friendly-docs",
    "agent-friendly-github",
    "separating-context-from-constraints",
]

# SHA-256 of the whitespace-normalized catalog text, for a skill whose
# SKILL.md is no longer here to compare against. agent-friendly-mcp left in
# PR #276; this is its line as run on 2026-09-01, which is also the last
# description it shipped in this repository.
FROZEN = {
    "agent-friendly-mcp": "95c4072217039d6e2c950833893141c24855f2177b0e3f3d7fd7309a3b92538f",
}


def normalize(text: str) -> str:
    return " ".join(text.split())


def digest(text: str) -> str:
    return hashlib.sha256(normalize(text).encode()).hexdigest()


def shipped_description(repo: Path, skill: str) -> str | None:
    path = repo / skill / "SKILL.md"
    if not path.is_file():
        return None
    match = re.search(r"^description:\s*(.+?)\n(?=[a-z-]+:|---)", path.read_text(), re.S | re.M)
    if match is None:
        return None
    return normalize(match.group(1))


ENTRY = re.compile(r"^> - `([^`]+)`: (\S.*)$")
# Any quoted list item, bulleted or numbered, and one that names a skill.
LIST_ITEM = re.compile(r"^>\s*(?:[-*+]|\d+[.)])\s")
SKILL_ITEM = re.compile(r"^>\s*(?:[-*+]|\d+[.)])\s+`[^`]+`\s*:")


def catalog_lines(text: str) -> list[str]:
    """Every line of the part-1 prompt between "Available skills:" and the request.

    The request is the prompt's last paragraph. Everything before it is
    catalog, however many blank quote lines divide it, so an entry set apart
    from the others is still checked.
    """
    block = re.search(r"## Scenario 9R:.*?(?=\n## )", text, re.S)
    if block is None:
        sys.exit("scenario 9R section not found in scenarios.md")
    lines = block.group(0).splitlines()
    try:
        start = lines.index("> Available skills:") + 1
    except ValueError:
        sys.exit("scenario 9R catalog not found under 'Available skills:'")
    if lines[start - 2].startswith(">"):
        sys.exit("scenario 9R prompt has quoted text before 'Available skills:'")
    quoted = []
    for line in lines[start:]:
        if not line.startswith(">"):
            break
        quoted.append(line)
    while quoted and quoted[-1] == ">":
        quoted.pop()
    if ">" not in quoted:
        sys.exit("scenario 9R prompt has no request paragraph after its catalog")
    last_break = len(quoted) - 1 - quoted[::-1].index(">")
    for line in quoted[last_break + 1 :]:
        if LIST_ITEM.match(line):
            # A list item joined to the request paragraph would be read as the
            # request and skipped, so it stops the check instead.
            sys.exit(f"scenario 9R request paragraph contains a list line: {line[:60]!r}")
    catalog = [line for line in quoted[:last_break] if line != ">"]
    # A skill entry in any other quote block of the section -- part 2, or a
    # part-1n request -- is catalog text the lines above would never reach.
    # Compared by position, not text: a copy of a real entry is still outside.
    inside = range(start, start + last_break)
    elsewhere = [
        line for at, line in enumerate(lines) if SKILL_ITEM.match(line) and at not in inside
    ]
    if elsewhere:
        sys.exit(f"scenario 9R has a skill entry outside its catalog: {elsewhere[0][:60]!r}")
    return catalog


def catalog_entries(text: str) -> list[tuple[str, str]]:
    """The well-formed catalog lines, in order, duplicates included."""
    return [
        (match.group(1), normalize(match.group(2)))
        for match in map(ENTRY.match, catalog_lines(text))
        if match is not None
    ]


def shape_problems(text: str, names: list[str]) -> list[str]:
    found = [
        # A continuation or an oddly spaced bullet reaches the arm as catalog
        # text while matching no entry, so it is a fault, not noise.
        f"catalog line is not one `name`: description entry: {line[:60]!r}"
        for line in catalog_lines(text)
        if ENTRY.match(line) is None
    ]
    found += [
        f"{name}: listed {names.count(name)} times in the 9R catalog"
        for name in sorted(set(names))
        if names.count(name) > 1
    ]
    found += [
        f"{name}: missing from the 9R catalog"
        for name in SKILLS + sorted(FROZEN)
        if name not in names
    ]
    return found


def problems(text: str, repo: Path = REPO) -> list[str]:
    entries = catalog_entries(text)
    found = shape_problems(text, [name for name, _ in entries])
    for name, body in entries:
        if name in SKILLS:
            shipped = shipped_description(repo, name)
            if shipped is None:
                found.append(f"{name}: no description readable from {name}/SKILL.md")
            elif body != shipped:
                found.append(f"{name}: catalog text differs from shipped frontmatter")
        elif name in FROZEN:
            if digest(body) != FROZEN[name]:
                found.append(f"{name}: frozen catalog text was edited since it was last run")
        else:
            found.append(f"{name}: not a skill this checker knows; its catalog line is unguarded")
    return found


def main() -> int:
    found = problems(SCENARIOS.read_text())
    if found:
        print("scenario 9R catalog does NOT check out:")
        for line in found:
            print(f"  - {line}")
        print("\nRegenerate the catalog from the shipped descriptions before running 9R.")
        return 1
    for name in sorted(FROZEN):
        print(
            f"FROZEN: {name} is not in this repository; its line matches the digest of what was run"
        )
    print(
        f"scenario 9R catalog: {len(SKILLS)} lines verbatim from shipped frontmatter, "
        f"{len(FROZEN)} frozen"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

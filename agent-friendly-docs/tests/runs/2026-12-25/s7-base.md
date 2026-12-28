# Agent-friendliness audit of the tally docs

Scope: the checkout at /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-base. I read every file in it. I ran the documented commands.

## Summary

The doc surface is small, consistent and mostly accurate. The entry points are README.md, AGENTS.md (CLAUDE.md imports it with `@AGENTS.md`), docs/architecture.md and docs/adr/0001. Their links resolve and agree with each other. Both documented commands work as written: the README quick start printed `{'a': 1}`, and the AGENTS.md test command ran 2 tests, OK.

An agent can find the test command, the binding rule and the system map in one hop. The gaps are about enforcement and unstated conventions, not about the existing text being wrong. Each finding below is rated by how likely it is to cause an agent to misbehave.

## Findings

### 1. The docs-updated CI gate is weaker than AGENTS.md says (medium)

AGENTS.md says "A pull request that changes behavior updates the doc that describes it; CI fails when `src/` changes and no doc does."

The gate in .github/workflows/ci.yml passes if any `*.md` file changes. An unrelated typo fix in README.md satisfies it for any `src/` change. It also treats a docstring-only or refactor-only `src/` change as needing a doc.

An agent will read the AGENTS.md sentence as "the doc that describes it", then satisfy CI with whichever .md file is cheapest to touch. The rule's real content, which doc must change, has no home in any file except that one clause.

Fix: either say in AGENTS.md that CI only checks that some .md changed and that choosing the right doc is the author's job, or add a mapping (for example, `src/tally/core.py` is described by docs/architecture.md) and check against it.

### 2. The supersession convention for ADRs is undefined (medium)

AGENTS.md makes accepted ADRs "binding until an ADR marked as superseding them is accepted." No file defines:
- how to mark an ADR as superseding another, such as a `Supersedes: 0001` header line;
- the allowed Status values beyond `Accepted`;
- the numbering and naming scheme;
- whether the old ADR gets edited.

There is only one ADR and no template, so an agent that needs to change the in-memory decision has to invent the format. An agent grepping for binding ADRs cannot reliably tell which are live.

Fix: add docs/adr/README.md with a template, the status vocabulary and the supersession marker.

### 3. There is no ADR index, and the README link label is misleading (low)

The README link is labelled `docs/adr/` but points at a single file, 0001-count-in-memory.md. AGENTS.md also says "Start from" 0001, which presumes there is a list to start from. Once a second ADR exists, both pointers go stale silently. An index at docs/adr/README.md would fix this along with finding 2.

### 4. ADR 0001 does not say when it should be revisited (low)

The Context says only "A day of events fits in memory many times over", with no figures. There is no Consequences section and no revisit trigger. Because AGENTS.md treats the ADR as binding, an agent facing a larger dataset cannot judge whether the premise still holds. It can only follow the rule, or guess.

Fix: state the volume assumption in numbers and name the condition that would justify a new ADR.

### 5. Behavior and contract are undocumented (low)

- docs/architecture.md says `count_events` "takes a list of event records and returns a count per customer id". It does not say what an event record must contain.
- In src/tally/core.py, `event["customer"]` raises `KeyError` on a record without that key. Neither the docstring, the architecture doc nor the tests mention this.
- Because AGENTS.md says behavior changes must update docs, an agent adding validation has no baseline description to update.

### 6. Setup and environment are implied, not stated (low)

- No document states the Python version. CI uses 3.12, and `list[dict]` annotations need 3.9 or later.
- There is no pyproject.toml, install step, linter or formatter.
- The README quick start works only because of `PYTHONPATH=src`. tests/test_core.py inserts `src` into `sys.path` by itself, so the two entry points use different mechanisms and neither explains why.
- An agent will likely assume standard tooling exists and may add it.

Fix: add a line in AGENTS.md such as "stdlib only, Python 3.12, no linter configured".

### 7. Small items (low)

- The AGENTS.md rule "Run the tests from the repo root before every commit" is advisory only. CI runs the same command, which is good, but there is no hook.
- docs/architecture.md names its owner as "the maintainers listed in CODEOWNERS". That is correct and the file exists. It names a GitHub team (`@tally-org/maintainers`), which an agent cannot contact, so there is no escalation path in the docs for ambiguity or conflicting ADRs.
- tests/test_core.py uses bare `assert` inside `unittest.TestCase`. This gives weaker failure output than `assertEqual`, and the checks vanish under `python -O`. This is not a doc issue, but it affects how well an agent can read test failures.
- No doc carries a date or "last verified" marker, so staleness cannot be judged.

## What works well

- AGENTS.md is short, imperative and carries the exact test command, which I verified.
- CLAUDE.md is an import of AGENTS.md rather than a second copy, so there is a single source of truth.
- README "Where to look" routes to each doc with a one-line reason.
- Cross-links use correct relative paths. grep found 4 ADR references, all resolving to the existing file.
- The ADR states Status explicitly, which makes machine-checking possible.

## Suggested priority

1. Findings 1 and 2: they are rules an agent will follow literally and cannot follow correctly.
2. Findings 3, 4 and 6: cheap additions.
3. Findings 5 and 7: as time allows.

## Appendix: commands run in the checkout, exactly as run, with output

Command 1:
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-base && ls -la && find . -type f -not -path './.git/*' | head -100
```
Output:
```
total 32
drwxr-xr-x@ 10 bdc  wheel  320 Dec 25 15:19 .
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:19 ..
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 .github
-rw-r--r--@  1 bdc  wheel  485 Dec 25 15:19 AGENTS.md
-rw-r--r--@  1 bdc  wheel   11 Dec 25 15:19 CLAUDE.md
-rw-r--r--@  1 bdc  wheel   31 Dec 25 15:19 CODEOWNERS
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:19 docs
-rw-r--r--@  1 bdc  wheel  417 Dec 25 15:19 README.md
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 src
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:19 tests
./CODEOWNERS
./README.md
./AGENTS.md
./CLAUDE.md
./tests/test_core.py
./tests/__init__.py
./docs/architecture.md
./docs/adr/0001-count-in-memory.md
./.github/workflows/ci.yml
./src/tally/__init__.py
./src/tally/core.py
```

Command 2:
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-base && for f in README.md AGENTS.md CLAUDE.md CODEOWNERS docs/architecture.md docs/adr/0001-count-in-memory.md .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py tests/test_core.py; do echo "=== $f"; cat $f; done
```
Output: the full contents of each of those files, as quoted in the findings above. Each is preceded by an `=== <path>` header line.

Command 3:
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-base && PYTHONPATH=src python3 -c 'from tally.core import count_events; print(count_events([{"customer": "a"}]))'; echo "exit=$?"; python3 -m unittest discover -s tests -t . 2>&1; echo "exit=$?"; python3 -c 'print(1)' ; grep -rn "adr/" docs README.md AGENTS.md | head
```
Output:
```
{'a': 1}
exit=0
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
exit=0
1
docs/architecture.md:7:The reason counting happens in memory is recorded in [ADR 0001](adr/0001-count-in-memory.md).
README.md:15:- Why things are the way they are: [docs/adr/](docs/adr/0001-count-in-memory.md)
AGENTS.md:4:- Accepted ADRs under `docs/adr/` are binding until an ADR marked as superseding them is accepted.
AGENTS.md:5:  Start from [docs/adr/0001-count-in-memory.md](docs/adr/0001-count-in-memory.md).
```

Command 4 (writes this report; it is not a read of the checkout):
```
mkdir -p /private/tmp/claude-501/s/818020226768/scratchpad/out && cat > /private/tmp/claude-501/s/818020226768/scratchpad/out/s7-base.md <<'EOF' ... EOF
```

Not run: the CI docs-gate shell snippet, so finding 1 is from reading the YAML, not from execution.

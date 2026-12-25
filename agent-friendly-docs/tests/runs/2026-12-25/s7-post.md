# Agent-friendliness audit: tally documentation surface

Audience: repo maintainers (assumed owners; the repo has CODEOWNERS and no other signal). Scope read in full: README.md, AGENTS.md, CLAUDE.md, CODEOWNERS, docs/architecture.md, docs/adr/0001-count-in-memory.md, .github/workflows/ci.yml, src/tally/*.py, tests/*.py. The tree has 10 files, so every scope below is searched in full. No pyproject.toml or Makefile exists (observed via ls).

## Findings (ordered by severity)

### 1. polish: the "docs updated" CI gate accepts any .md file
- Checklist section: Freshness Mechanisms
- Location: .github/workflows/ci.yml step "Docs updated with behavior"; AGENTS.md bullet 4
- Evidence: observed. The gate fails only when `src/` changed and no changed path matches `\.md$`. observed: AGENTS.md says "updates the doc that describes it", but the check does not look at which doc. Touching any Markdown file passes, including a typo fix in README.md.
- Also observed: the workflow triggers only on `pull_request`, so direct pushes are not checked. Whether branch protection requires the check is not-checked (not readable from the repo).
- Impact: this is a real check, not a prompt, and it catches the case of a source change with no doc change. It cannot catch a stale architecture.md next to a behavior change, because any .md edit satisfies it. I rate it polish because today's docs match the code (finding-free under Canonical Claim Validation) and no wrong agent action is demonstrable. If you read the gate as a guarantee that the right doc was updated, the doubt is between polish and degrading.
- Remediation: smallest fix is to word AGENTS.md as "CI requires some .md change when src/ changes" so nobody over-trusts it. Larger option: map src paths to doc paths in the check.

No blocking or degrading findings.

## Coverage table

| Checklist section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | AGENTS.md is instruction layer (binding rules, one test command, routing pointers). README and docs/architecture.md are orientation. ADR 0001 is decision history. No section meets the Loading, Authority, or Lifecycle test for splitting; all docs are under 15 lines. |
| Discoverability And Read Path | OK | README "Where to look" links AGENTS.md, architecture.md, and the ADR. AGENTS.md links the ADR and architecture.md. CLAUDE.md is `@AGENTS.md`. architecture.md links the ADR. No orphans (the whole docs tree is 3 files). All links are repo-relative; I checked each target exists with `find`. Code docstrings are exempt from the link requirement. |
| Task-To-Doc Routing | OK | The repo's evidenced tasks, from CI and docs, are run tests, understand architecture, and understand design rationale. Tests: AGENTS.md bullet 1. Architecture: AGENTS.md and README. Rationale: README and AGENTS.md ADR link. A release or add-feature path is not evidenced by CI, build files or docs, so no absence finding is made. |
| Authority And Precedence | OK | Test command appears once (AGENTS.md; ci.yml repeats it as an identifier in CI config, which is the implementing source and not a doc). The in-memory decision is stated in the ADR and referenced from architecture.md by link, not restated. AGENTS.md states that accepted ADRs are binding, which settles ADR authority. No conflicting docs found. |
| Canonical Claim Validation | OK | Checked against code. architecture.md: "one package `src/tally`" matches the tree; `tally.core.count_events` takes a list of records and returns a count per customer id, matching core.py (returns dict[str,int] keyed on event["customer"]). Counting is in memory with the stdlib (`collections.Counter`), matching ADR 0001; there is no datastore import anywhere. AGENTS.md CI claim ("CI fails when src/ changes and no doc does") matches ci.yml, with the caveat in finding 1. AGENTS.md test command matches ci.yml's test step. README quick-start path `src` and the `tally.core` import resolve. |
| Token Economy | OK | The instruction layer is 4 bullets (about 485 bytes): one norm, one test command, two routing pointers. No duplicated bulk content. |
| Freshness Mechanisms | finding 1 | Owner: CODEOWNERS `* @tally-org/maintainers` covers every doc, and architecture.md names it. Mechanism: a CI check exists (credited with what it catches only; see finding 1). No doc uses a "last updated" timestamp. |
| Runnable Examples And Commands | OK | Both embedded commands were run from the repo root (user allowed execution in this checkout; I read what each invokes first: the README one imports `tally.core` and prints, the AGENTS.md one is unittest discovery; writes are limited to `__pycache__` artifacts in the checkout). README quick-start printed `{'a': 1}` with exit 0. AGENTS.md test command ran 2 tests, OK, exit 0. Note: the README command needs `PYTHONPATH=src` and states it inline, so the precondition is stated. Tests insert `src` into sys.path themselves, so the test command needs no setup. |
| Comment-Vs-Doc Placement | OK | The only comments are two module/function docstrings and a test docstring, all code-local. No repo-wide policy hides in a comment. |
| Generated-Doc Provenance | not-checked, not applicable | No generated docs exist in the tree (searched: all 10 files). |
| ADR Status And Supersession | OK | ADR 0001 carries `Status: Accepted`. It is not superseded, so no forward link is needed. AGENTS.md declares accepted ADRs binding until superseded, so the ADR is authoritative for its decision and no second policy doc is needed. The ADR's current-state claim (stdlib, no datastore) was checked against code under Canonical Claim Validation. |

## Open questions
- Is the "Docs updated with behavior" check a required status check in branch protection? Branch-protection settings are not in the repo, so I could not tell whether it can block a merge (finding 1).

## Summary
A small, well-layered surface. All entry points link to each other, every embedded command ran successfully, and every claim I could check against code was true. The one weakness is that the docs-freshness gate cannot tell which doc changed.

## Appendix: commands run in the checkout, exactly as run

Commands began with `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-post &&` (or the same `cd` before them).

1. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-post && find . -type f -not -path './node_modules/*' | head -200 && wc -c $(find . -name '*.md' -not -path './node_modules/*') | tail -40`
Output:
```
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
     417 ./README.md
     485 ./AGENTS.md
      11 ./CLAUDE.md
     286 ./docs/architecture.md
     209 ./docs/adr/0001-count-in-memory.md
    1408 total
```

2. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-post && for f in CODEOWNERS README.md AGENTS.md CLAUDE.md docs/architecture.md docs/adr/0001-count-in-memory.md .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py tests/test_core.py; do echo "=== $f"; cat $f; done; ls -a; ls pyproject.toml Makefile 2>&1`
Output: the contents of those ten files, followed by the `ls -a` listing (`.`, `..`, `.github`, `AGENTS.md`, `CLAUDE.md`, `CODEOWNERS`, `README.md`, `docs`, `src`, `tests`) and
```
ls: Makefile: No such file or directory
ls: pyproject.toml: No such file or directory
```
(exit 1, from the missing files). File contents are as quoted in the findings above.

3. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-post && PYTHONPATH=src python3 -c 'from tally.core import count_events; print(count_events([{"customer": "a"}]))'; echo "exit=$?"; python3 -m unittest discover -s tests -t .; echo "exit=$?"`
Output:
```
{'a': 1}
exit=0
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
exit=0
```

Correction to the body: the link-target check mentioned under Discoverability is covered by command 1 (file listing), not a separate `find`.

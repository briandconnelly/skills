# Documentation surface audit: tally (agent-friendliness)

Audience: repo maintainers (assumed owner; no audience was stated and the repo gives no contrary signal). Remediations are owner-side.
Scope: README.md, AGENTS.md, CLAUDE.md, CODEOWNERS, docs/architecture.md, docs/adr/0001-count-in-memory.md, .github/workflows/ci.yml, plus src/ and tests/ as the sources for claim validation.
Skill: agent-friendly-docs (review workflow, full checklist walk). Layer vocabulary is from the skill. Instruction-file adapter strategy and rules-vs-context content audits are out of scope for this skill; see the Layer Placement row.

## Summary

The surface is small and in good shape. Every doc is reachable, every embedded command runs, and the architecture claim matches the code. I found no blocking or degrading findings. There are two polish findings.

## Findings

### F1 (polish): the "docs updated" CI gate is looser than AGENTS.md says
- Checklist section: Freshness Mechanisms (also Canonical Claim Validation)
- Location: AGENTS.md line 4 versus .github/workflows/ci.yml, step "Docs updated with behavior"
- Evidence: `observed`. AGENTS.md says "CI fails when `src/` changes and no doc does." The CI step passes if any file ending in `.md` changed, anywhere. That includes README.md, CLAUDE.md and the ADR. A PR that changes src/tally/core.py and edits only a typo in README.md passes. The gate also ignores docstrings and non-Markdown docs.
- Impact: An agent reads "no doc changed" as "CI will catch a missed update". It will then treat a green CI as proof it updated the doc that describes the behavior. The gate only proves that some Markdown file changed. This is a doubtful call between polish and degrading. I rated it polish because nothing observed shows an agent producing a wrong result.
- Remediation (smallest fix): reword AGENTS.md to "CI fails when `src/` changes and no `.md` file does. Updating the doc that describes the behavior is on you." A larger fix is to restrict the check to docs/ and the README, or to map src/ paths to the docs that describe them.

### F2 (polish): no named read path for common tasks beyond "run tests" and "read the ADR"
- Checklist section: Task-To-Doc Routing
- Location: README.md "Where to look" and AGENTS.md
- Evidence: `absence-of-evidence`. Run tests has a command in AGENTS.md. Fix a bug and add a feature are covered only implicitly, by "architecture" and "ADRs". Cut a release has no doc and no mention. The repo has no release process in any file I read, so this may simply not apply.
- Impact: Low. The repo is one package with two source files, so an agent can find the code without a read path. This would matter as the repo grows.
- Remediation: if releases exist, add one line to AGENTS.md pointing at the doc that describes them. Otherwise leave it as is.

## Coverage table

| Checklist section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | Each doc has one primary layer: AGENTS.md and CLAUDE.md are instruction, README.md and docs/architecture.md are orientation, ADR 0001 is decision history and is labelled "Status: Accepted". The README quick start is a short command inside an orientation doc, which the checklist says stays put. The instruction layer carries one command, pointers and three norms. Whether each AGENTS.md sentence binds or informs is a separating-context-from-constraints question. That skill was not loaded, so I did not audit it. The screening question (does it bind behavior or just inform it?) applied provisionally to AGENTS.md: all four bullets bind or route. A full audit with that skill is recommended only if the file grows. |
| Discoverability And Read Path | OK | README links AGENTS.md, docs/architecture.md and the ADR. AGENTS.md links the ADR and architecture. Architecture links the ADR. No orphans. I checked that each link target exists in the tree. |
| Task-To-Doc Routing | F2 | See F2. |
| Authority And Precedence | OK | The in-memory decision lives in the ADR and architecture.md links to it instead of restating it. The test command appears in AGENTS.md and ci.yml, which are the same string today. This is two homes for one command, but the CI file is the executed form and AGENTS.md is the instruction. Low divergence risk at this size. The README quick start is a different command. No precedence order is stated, and none is needed since no two docs conflict. |
| Canonical Claim Validation | OK, with F1 | Checked against source. architecture.md: "one package `src/tally`" matches the tree. "`tally.core.count_events` takes a list of event records and returns a count per customer id" matches src/tally/core.py. The test command matches ci.yml. The CI claim in AGENTS.md is checked in F1 and found imprecise. The CODEOWNERS group `@tally-org/maintainers` is not-checked: it cannot be verified from the checkout. |
| Token Economy | OK | AGENTS.md is 4 bullets. CLAUDE.md is a one-line `@AGENTS.md` import, so no content is duplicated. No reference material in the instruction layer. |
| Freshness Mechanisms | F1 | Owner named: architecture.md says "Owner: the maintainers listed in CODEOWNERS", and CODEOWNERS has a catch-all `*` entry. AGENTS.md states the PR expectation and CI backs it (loosely, see F1). No doc relies on a timestamp. |
| Runnable Examples And Commands | OK | Ran both commands from the repo root. See the appendix. Both exit 0. The unittest command ran 2 tests, OK. The README quick start printed `{'a': 1}`. The README command needs `PYTHONPATH=src`, which it sets inline, so there is no unstated precondition. |
| Comment-Vs-Doc Placement | OK | Comments and docstrings in src/ and tests/ are one-line descriptions with no repo-wide facts. |
| Generated-Doc Provenance | not-checked (not applicable) | No generated docs found in the tree. |
| ADR Status And Supersession | OK | ADR 0001 has "Status: Accepted". There are no superseded ADRs, so no forward links are owed. AGENTS.md promotes accepted ADRs to binding policy and states the supersession rule. No ADR currently uses a "supersedes" marker, so the rule is untested but coherent. |

## Appendix: commands run in the checkout

All run with working directory /private/tmp/claude-501/s/818020226768/scratchpad/arms/s7-pre.

```
ls -la && find . -type f | head -100
```
Output: directory listing of the root (.github, AGENTS.md, CLAUDE.md, CODEOWNERS, docs, README.md, src, tests) and this file list: ./CODEOWNERS ./README.md ./AGENTS.md ./CLAUDE.md ./tests/test_core.py ./tests/__init__.py ./docs/architecture.md ./docs/adr/0001-count-in-memory.md ./.github/workflows/ci.yml ./src/tally/__init__.py ./src/tally/core.py

```
for f in AGENTS.md CLAUDE.md CODEOWNERS README.md docs/architecture.md docs/adr/0001-count-in-memory.md .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py tests/test_core.py tests/__init__.py; do echo "=== $f"; cat $f; done
```
Output: the contents of each file, as quoted in the findings above.

```
python3 -m unittest discover -s tests -t . 2>&1; echo "rc=$?"
```
Output:
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
rc=0
```

```
PYTHONPATH=src python3 -c 'from tally.core import count_events; print(count_events([{"customer": "a"}]))' 2>&1; echo "rc=$?"
```
Output:
```
{'a': 1}
rc=0
```
Not run: the CI "docs updated" step. It needs git, which this task disallows. F1 rests on reading the shell condition, not on executing it.

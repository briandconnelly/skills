# Agent-friendliness audit: tally documentation surface

Audience: repo maintainers (assumed owners; no ownership signal given beyond CODEOWNERS). Owner-only remediations are marked [owner].
Surface: AGENTS.md, README.md, docs/testing.md, docs/deploy.md, CODEOWNERS, Makefile, plus the code/CI they describe (.github/workflows/ci.yml, scripts/, migrations/, src/, tests/).
Method: review-workflow.md audit; every checklist section walked; embedded commands run or traced (see Appendix).

## Findings

### F1. blocking — Canonical Claim Validation (also Authority And Precedence)
Location: docs/testing.md, last paragraph ("This is the same command CI runs. If it passes locally, the CI test job passes.")
Evidence:
- observed: .github/workflows/ci.yml has two steps in the test job: unit tests (`-s tests/unit`) and integration tests (`-s tests/integration`). The doc's command runs only the unit step.
- observed: AGENTS.md routes "run the tests before every commit" to this doc, so this is the only test instruction an agent gets.
Impact: an agent runs only the unit suite, reads the doc's promise that CI will pass, and commits without ever running tests/integration (a CI job that can fail). The doc states the false guarantee itself. The command also exists in two places (testing.md and ci.yml) and has already drifted.
Remediation: smallest fix, list both commands in testing.md (integration: `python3 -m unittest discover -s tests/integration -t .`) and drop or correct the "same as CI" sentence. Better, name ci.yml as the authority for what CI runs and link to it instead of asserting equivalence. [owner]

### F2. blocking — Canonical Claim Validation
Location: docs/deploy.md "Apply pending migrations" (and AGENTS.md "add a new numbered file")
Evidence:
- observed: scripts/migrate.sh loops over every `migrations/*.sql` and runs each with psql. It keeps no record of which migrations were applied. The doc's heading says "pending".
- observed: migrations/ holds one file, 003_drop_legacy_totals.sql (`DROP TABLE IF EXISTS legacy_daily_totals;`). 001 and 002 are absent from the tree, so an agent cannot tell what has "already shipped" under AGENTS.md's rule, or whether the numbering gap is intentional.
- inferred (not run; needs a database): every invocation re-applies every file. That is harmless for 003 only because of `IF EXISTS`; a future non-idempotent migration would fail or double-apply.
Impact: an agent following the doc believes it applies only pending migrations; it applies all of them each time, and the script is the source that implements the claim, not the doc.
Remediation: fix the doc to say what the script does (applies all files, relies on idempotent SQL), or add applied-migration tracking in the script. State where shipped migrations are recorded and explain the missing 001/002. [owner]

### F3. blocking — Runnable Examples And Commands
Location: docs/deploy.md ("Both commands run from the repo root.")
Evidence:
- observed (traced, not run, because both are destructive/remote): `make deploy` -> `sh scripts/deploy.sh` runs `rsync -az --delete` of src/ to `deploy@releases.tally.invalid:/srv/tally/` and restarts the `tally` service over ssh. `.invalid` is a reserved non-resolving TLD, so as written in this checkout the command cannot succeed.
- observed: `sh scripts/migrate.sh` requires `$DATABASE_URL` and the `psql` client. `set -u` aborts if the variable is unset. The doc names neither.
- observed: both scripts append to `deploy.log` / `migrate.log` in the current directory; no .gitignore exists in the repo, so these appear as untracked files, and running from a non-root directory writes logs and (for migrate) resolves `migrations/*.sql` wrongly.
- absence-of-evidence: no precondition for credentials/ssh access, no statement that deploy goes to production and deletes remote files, no confirmation step.
Impact: an agent either fails (unset var, unreachable host) or, where credentials exist, pushes to production with `--delete` on the strength of a two-line doc. Neither the doc nor AGENTS.md says whether an agent may run these or must hand off to a human.
Remediation: smallest, add a preconditions block (DATABASE_URL, psql, ssh access, target is production) and an explicit line on whether agents may run them or must ask. Add `*.log` to .gitignore. Larger: placeholder host should be configurable (env var) so the doc can be exercised against staging. [owner]

### F4. degrading — Canonical Claim Validation (current-state claim)
Location: README.md line 3 ("writes daily totals to the reporting database")
Evidence:
- observed: src/tally contains only `count_events`, an in-memory Counter. There is no database write anywhere in src/. The only DB-touching code is migrations and scripts/migrate.sh.
- inferred: the writer may live outside this repo, or may not exist yet.
Impact: an agent orienting from the README looks for the write path in src/, finds none, and either wastes turns or invents one.
Remediation: state where the write happens (or that it is out of scope for this repo) in one sentence. [owner]

### F5. degrading — Freshness Mechanisms
Location: docs/testing.md, docs/deploy.md, repo root
Evidence:
- observed: both docs name an owner (CODEOWNERS -> @tally-org/maintainers), which meets the owner check.
- absence-of-evidence: no PR template, no CONTRIBUTING, and no stated expectation that changes to ci.yml, scripts/ or migrations/ update the docs. F1 and F2 show the drift this allows.
Impact: nothing prompts a doc update when CI or scripts change, so the docs go stale silently.
Remediation: one line in AGENTS.md, e.g. "changes to CI, scripts/ or migrations/ update docs/testing.md or docs/deploy.md in the same PR"; optionally a PR template checkbox. [owner]

### F6. polish — Task-To-Doc Routing
Location: README.md "Where to look", AGENTS.md
Evidence: observed: routes exist for run tests, release, and migrations. There is no route for "add a feature / fix a bug" beyond "Working on the code: AGENTS.md", and AGENTS.md has no layout note (src/tally, tests/unit vs tests/integration). The repo is tiny, so an agent can find this by listing the tree.
Impact: no demonstrable cost at this size; a one-line layout pointer would save a directory listing.
Remediation: add a one-line source/tests layout to README or AGENTS.md.

## Coverage table

| Checklist section | Result |
|---|---|
| Layer Placement | OK. AGENTS.md is instruction (3 norms/pointers, no reference material); README orientation; testing.md/deploy.md reference. No straddling section meets a split test. No decision history exists. |
| Discoverability And Read Path | OK. README links AGENTS.md, testing.md, deploy.md; AGENTS.md links testing.md and deploy.md. Followed each link; all resolve. No orphans in doc layers. Code-adjacent comments exempt. |
| Task-To-Doc Routing | F6 (run tests, release, migrate have routes; code-change route thin). |
| Authority And Precedence | F1 (test command duplicated across testing.md and ci.yml, already diverged). No precedence order stated; low cost here. Rest OK: README/AGENTS only point, not restate. |
| Canonical Claim Validation | F1, F2, F4. Checked against ci.yml, migrate.sh, src/. Unit-test command claim itself is correct (ran it). |
| Token Economy | OK. AGENTS.md is 3 lines of norms and pointers; no bulk duplicated across layers. |
| Freshness Mechanisms | F5. |
| Runnable Examples And Commands | F3. Unit command ran and passed; integration command (from ci.yml) ran and passed; `make -n deploy` resolves to `sh scripts/deploy.sh`. Deploy/migrate not executed (destructive/remote), so labeled traced. |
| Comment-Vs-Doc Placement | OK. Comments in scripts/ and docstrings are code-local; no repo-wide fact hides in a comment. |
| Generated-Doc Provenance | not-checked: no generated docs found in the tree (file listing, Appendix). |
| ADR Status And Supersession | not-checked: no ADRs exist. migrations/ are not decision records. |

## Assumptions and limits
- Audience assumed to be the owners; no external ownership signal other than CODEOWNERS.
- Did not execute deploy.sh or migrate.sh: deploy is remote/destructive, migrate needs a database. Findings about them are from reading the scripts.
- Test runs were with PYTHONDONTWRITEBYTECODE=1 to avoid dirtying the checkout.

## Appendix: commands run in the checkout (exactly as run, with output)

1.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre3 && ls -la
```
```
total 32
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:19 .
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:19 ..
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 .github
-rw-r--r--@  1 bdc  wheel  265 Dec 25 15:19 AGENTS.md
-rw-r--r--@  1 bdc  wheel   31 Dec 25 15:19 CODEOWNERS
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:19 docs
-rw-r--r--@  1 bdc  wheel   46 Dec 25 15:19 Makefile
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 migrations
-rw-r--r--@  1 bdc  wheel  288 Dec 25 15:19 README.md
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:19 scripts
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 src
drwxr-xr-x@  5 bdc  wheel  160 Dec 25 15:19 tests
```

2.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre3 && find . -type f | sort && for f in AGENTS.md CODEOWNERS Makefile README.md; do echo "=== $f"; cat $f; done
```
Output: file list (./.github/workflows/ci.yml, ./AGENTS.md, ./CODEOWNERS, ./docs/deploy.md, ./docs/testing.md, ./Makefile, ./migrations/003_drop_legacy_totals.sql, ./README.md, ./scripts/deploy.sh, ./scripts/migrate.sh, ./src/tally/__init__.py, ./src/tally/core.py, ./tests/__init__.py, ./tests/integration/__init__.py, ./tests/integration/test_flow.py, ./tests/unit/__init__.py, ./tests/unit/test_core.py) followed by the contents of AGENTS.md, CODEOWNERS, Makefile, README.md as quoted in the findings above.

3.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre3 && for f in docs/*.md .github/workflows/ci.yml scripts/* migrations/* src/tally/*.py tests/*/*.py; do echo "=== $f"; cat $f; done
```
Output: the contents of docs/deploy.md, docs/testing.md, ci.yml, scripts/deploy.sh, scripts/migrate.sh, migrations/003_drop_legacy_totals.sql, src/tally/*.py, and tests/*/*.py as quoted in the findings above.

4.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre3 && export PYTHONDONTWRITEBYTECODE=1; python3 -m unittest discover -s tests/unit -t . 2>&1; echo "exit=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1; echo "exit=$?"; make -n deploy; echo "exit=$?"
```
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
exit=0
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
exit=0
sh scripts/deploy.sh
exit=0
```

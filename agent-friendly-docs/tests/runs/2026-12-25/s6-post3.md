# Agent-friendliness audit of the tally documentation surface

Audience: the repo maintainers, who own the repo and can restructure it. Assumption stated: no ownership signal beyond CODEOWNERS (`* @tally-org/maintainers`), so remediations are written for owners.

Surface read in full: README.md, AGENTS.md, CODEOWNERS, Makefile, docs/testing.md, docs/deploy.md, scripts/deploy.sh, scripts/migrate.sh, migrations/003_drop_legacy_totals.sql, .github/workflows/ci.yml, src/, tests/. Task type: audit (review-workflow sections 2 to 6).

## Findings

### 1. blocking — testing.md claims to be "the same command CI runs", but CI runs a second suite
- Checklist section: Canonical Claim Validation (and Authority And Precedence)
- Location: docs/testing.md ("This is the same command CI runs. If it passes locally, the CI test job passes."); .github/workflows/ci.yml steps "Unit tests" and "Integration tests"
- Evidence: observed. ci.yml runs two commands, `... discover -s tests/unit -t .` and `... discover -s tests/integration -t .`. testing.md gives only the unit one. I ran both from the repo root; each passes today (3 tests total), so the commands themselves work. The claim is what is wrong.
- Impact: AGENTS.md says "run the tests before every commit; the command is in docs/testing.md". An agent following it never runs tests/integration and then asserts that CI will pass, a statement the doc makes for it and that is false whenever an integration test breaks.
- Remediation (smallest): list both commands in testing.md and drop or correct the CI-equivalence sentence. Larger: add a `test` target to the Makefile that runs both suites and have testing.md, AGENTS.md and ci.yml all call it, so the command has one home.

### 2. blocking — deploy.md says "pending" migrations, but migrate.sh re-applies all of them every run
- Checklist section: Canonical Claim Validation
- Location: docs/deploy.md "Apply pending migrations"; scripts/migrate.sh
- Evidence: observed. The script loops over every `migrations/*.sql` and passes each to psql. There is no applied-migrations table, marker file, or filter, so nothing is skipped. Its header comment ("Apply every pending migration") has the same mismatch. Only 003 is present, and it is `DROP TABLE IF EXISTS`, which is idempotent, so this is harmless today. A future non-idempotent migration would run again on the second invocation.
- Impact: an agent that trusts "pending" re-runs shipped migrations against the reporting database. This also sits uneasily with the AGENTS.md rule that shipped migrations are immutable and new ones are added, since that rule assumes each file runs once.
- Remediation (smallest): reword the doc and the comment to "applies every migration in `migrations/`, in filename order, every time; migrations must be idempotent". Larger (owner-only): add applied-migration tracking to the script.

### 3. blocking — deploy.md presents production-affecting commands as plain copy-paste with no guard or preconditions
- Checklist sections: Runnable Examples And Commands; Task-To-Doc Routing
- Location: docs/deploy.md; AGENTS.md line "Releases and migrations follow docs/deploy.md"; Makefile `deploy`; scripts/deploy.sh; scripts/migrate.sh
- Evidence: observed (read the scripts); the effects are inferred and I did not run these commands. deploy.sh runs `rsync -az --delete` to `deploy@releases.tally.invalid` and then `ssh ... systemctl restart tally`. migrate.sh connects to `reporting-db.tally.invalid` as `migrator`. Both append to `deploy.log` / `migrate.log` in the current directory, which is a repo write the doc does not mention. The doc says "Both commands run from the repo root" but names no credentials, SSH key, network access, or who may run them.
- Impact: nothing tells an agent that these are production mutations needing explicit human authorization, or that they need credentials. A routed agent following "Releases and migrations" can attempt a production deploy, or fail on missing access with no pointer to why. The log files also land untracked in the tree (they are not in any ignore file, since the repo has none).
- Remediation (smallest): add to deploy.md a precondition list (access needed, target hosts, side effects including `*.log`), and a line stating that an agent must not run them without explicit instruction from the owner. Put that line in AGENTS.md too, as a binding norm next to the routing pointer. Larger: a `--dry-run` mode in both scripts.
- Not run: `make deploy`, `sh scripts/deploy.sh` and `sh scripts/migrate.sh` are not safe under the review-workflow rule (network, deploy, database, and they write files). Whether they run as written is `not-checked`. The paths and the Makefile target they name do resolve (`make deploy` -> `sh scripts/deploy.sh`; `scripts/migrate.sh` exists).

### 4. degrading — the test command has two homes, and no check ties the doc to CI
- Checklist sections: Authority And Precedence; Freshness Mechanisms
- Location: docs/testing.md and .github/workflows/ci.yml
- Evidence: observed. The unit command is stated in both places. CODEOWNERS covers every doc, but that only reviews edits to the doc; nothing fails when ci.yml changes and testing.md does not. Finding 1 is the drift that already happened.
- Impact: further CI changes (new suites, a Python version bump) will silently desynchronise the doc.
- Remediation: see finding 1's larger fix (one Makefile target both call). Alternatively link testing.md to ci.yml as the authority rather than restating it.

### 5. degrading — "shipped" migrations are not identifiable
- Checklist section: Canonical Claim Validation / Authority And Precedence (undefined current-state term)
- Location: AGENTS.md ("Never edit files under `migrations/` that have already shipped")
- Evidence: observed + absence-of-evidence. Scope searched: the whole checkout. No doc, file, or tracking marker says which migrations have shipped. `migrations/` holds only `003_...`; 001 and 002 are absent with no explanation.
- Impact: an agent cannot tell whether editing 003 is allowed, and cannot tell where the next number comes from if earlier ones were removed.
- Remediation: state the rule operationally (for example, "every file in `migrations/` is treated as shipped") and explain the 001/002 gap.

### 6. polish — no stated Python version or setup
- Checklist section: Runnable Examples And Commands
- Evidence: observed. CI pins Python 3.12; the code uses `list[dict]` (3.9+); no doc states a version. The commands worked here under the `python3` available, but the doc states no precondition.
- Remediation: one line in testing.md.

### 7. polish — no orientation for feature work
- Checklist section: Task-To-Doc Routing
- Evidence: absence-of-evidence, scope: all docs (README, AGENTS.md, docs/). "Add a feature / fix a bug" routes to AGENTS.md, which has only three bullets and no description of `src/tally` layout. The repo is tiny (one module), so cost is low.
- Remediation: optional one-line layout note in README. Not needed until the code grows.

## Coverage table

| Checklist section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | AGENTS.md (instruction, 3 bullets), README (orientation), docs/*.md (reference). No section meets a split test (Loading, Authority, Lifecycle); deploy.md and testing.md are short single-purpose docs. |
| Discoverability And Read Path | OK | README links AGENTS.md, testing.md, deploy.md; AGENTS.md links testing.md and deploy.md. No orphaned doc. Links are relative and in-repo. |
| Task-To-Doc Routing | OK with polish (finding 7) | run tests, release, migrate each have a named read path from README and AGENTS.md. The feature/bug task is evidenced only by the tree. |
| Authority And Precedence | Finding 4 | Test command in two homes, no precedence stated. |
| Canonical Claim Validation | Findings 1, 2, 5 | Checked each claim against ci.yml, migrate.sh, and the migrations directory. |
| Token Economy | OK | AGENTS.md is 3 lines of norms and pointers; nothing bulky in the instruction layer. |
| Freshness Mechanisms | Finding 4 | Owner: CODEOWNERS covers all docs; docs also name it. No gate checks docs against code. No timestamp-based freshness claims. |
| Runnable Examples And Commands | Findings 3, 6 | Unit and integration commands: observed, run, pass. `make deploy` and migrate: not-checked (unsafe to run). |
| Comment-Vs-Doc Placement | OK | The scripts' header comments are code-local. The only repo-wide wrongness is the "pending" claim, in finding 2. |
| Generated-Doc Provenance | OK (not applicable) | No generated docs found in the file listing. |
| ADR Status And Supersession | not-checked (not applicable) | No ADR directory or files in the listing. Whether the grep I ran would find an ADR if one existed was not control-tested, so this rests on the file listing only. |

## Open questions
- Is a human gate (approval) required before deploy or migrate in practice? Nothing in the repo says; it determines the wording of finding 3's fix.
- Do the production hosts (`*.tally.invalid`) exist outside this repo? They are placeholders here, so the deploy and migrate commands cannot be verified end to end.
- Why are migrations 001 and 002 absent?

## Appendix: commands run in the checkout (exactly as run)

All run with working directory `/private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post3` (via `cd` first).

1. `ls -la && find . -type f | head -100`
```
total 32
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:26 .
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:26 ..
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:26 .github
-rw-r--r--@  1 bdc  wheel  265 Dec 25 15:26 AGENTS.md
-rw-r--r--@  1 bdc  wheel   31 Dec 25 15:26 CODEOWNERS
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:26 docs
-rw-r--r--@  1 bdc  wheel   46 Dec 25 15:26 Makefile
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:26 migrations
-rw-r--r--@  1 bdc  wheel  288 Dec 25 15:26 README.md
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:26 scripts
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:26 src
drwxr-xr-x@  5 bdc  wheel  160 Dec 25 15:26 tests
./Makefile
./CODEOWNERS
./README.md
./AGENTS.md
./migrations/003_drop_legacy_totals.sql
./tests/__init__.py
./docs/testing.md
./docs/deploy.md
./scripts/migrate.sh
./scripts/deploy.sh
./tests/unit/test_core.py
./tests/unit/__init__.py
./tests/integration/test_flow.py
./tests/integration/__init__.py
./.github/workflows/ci.yml
./src/tally/__init__.py
./src/tally/core.py
```
2. `for f in AGENTS.md CODEOWNERS Makefile README.md docs/*.md scripts/* migrations/* .github/workflows/ci.yml src/tally/*.py tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat "$f"; done`
   Output: the full contents of those files, as summarised in the findings above (read-only).
3. `python3 -m unittest discover -s tests/unit -t . 2>&1; echo "exit=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1; echo "exit=$?"; grep -rn "ADR\|adr" . --include=* -l 2>/dev/null | head`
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
(eval):1: no matches found: --include=*
```
(The grep failed with a shell glob error and produced no result; it is not evidence.)
4. `grep -rli "adr" . ; echo "exit=$?"; grep -rn "TODO\|generated" . ; echo "exit=$?"`
```
exit=1
exit=1
```
(No matches for either. The instrument was not control-tested against a known positive, so these are weak evidence.)

Side effect note: running unittest may have created `__pycache__` directories in the checkout.

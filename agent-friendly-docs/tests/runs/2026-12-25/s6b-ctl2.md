# Agent-friendliness audit: tally documentation surface

Audience: the repo's maintainers (owners who can restructure). Scope: every file in the checkout (24 files, read in full). The checkout is not a git repository, so history and ignore rules could not be read.

Execution: the task did not allow running anything in the checkout, so no embedded command was run. Every Runnable Examples verdict below is therefore inferred or not-checked.

## Findings

### 1. blocking - Canonical Claim Validation / Authority And Precedence
Location: docs/testing.md, last paragraph, and AGENTS.md line 3.
- observed: testing.md says the unit-test command "is the same command CI runs. If it passes locally, the CI test job passes."
- observed: .github/workflows/ci.yml runs two steps, unit tests (`-s tests/unit`) and integration tests (`-s tests/integration`). tests/integration/test_flow.py exists.
- observed: no doc mentions the integration suite. AGENTS.md tells agents to "run the tests before every commit" and points only at testing.md.
- impact: an agent follows the rule exactly, runs only the unit suite, commits, and CI fails on the integration step the docs never named. The "if it passes locally, CI passes" sentence is false as written.
- remediation (smallest): add the integration command to testing.md and delete or correct the "same command CI runs" sentence. Larger option: make CI call a single `make test` target (the Makefile has none) that testing.md also points to. Then the test command has one home and cannot drift.

### 2. blocking - Canonical Claim Validation / Runnable Examples And Commands
Location: docs/deploy.md "Apply pending migrations"; scripts/migrate.sh.
- observed: the doc says the command applies *pending* migrations. The script loops over every `migrations/*.sql` on every run and keeps no applied-migration record. Nothing in the repo tracks state.
- observed: migrations/003_drop_legacy_totals.sql is `DROP TABLE IF EXISTS legacy_daily_totals;`. The script runs it against a database host (reporting-db.tally.invalid) every time.
- observed: only migration 003 exists in migrations/. 001 and 002 are absent, and AGENTS.md says shipped migrations are never edited. Whether they were deleted or live elsewhere is unknown (inferred).
- impact: an agent told to "apply pending migrations" re-runs everything and cannot tell what is pending. Today the only file is idempotent, but the next non-idempotent migration will break on the second run. The doc states no credentials, network, or target-database precondition.
- remediation: rewrite the heading and text to what the script does ("runs all migration files, in order; files must be idempotent") or add applied-state tracking. State the preconditions (a reachable database and `psql` access as `migrator`). Mark the command as human-run only if agents should not run it.

### 3. degrading - Runnable Examples And Commands
Location: docs/deploy.md "Ship a release"; Makefile; scripts/deploy.sh.
- observed: `make deploy` runs `rsync -az --delete src/` to a production host and restarts the service over ssh. Both commands appear as plain copyable blocks with no warning, no precondition (ssh key, host reachability), and no statement that this is production.
- observed: both scripts append to `deploy.log` / `migrate.log` in the current directory (new files at the repo root). Neither is documented. No .gitignore is present in the tree.
- impact: an agent that reads "Both commands run from the repo root" as a how-to may run a production deploy or migration while trying to verify it. The log files will also show up as stray untracked files.
- remediation: add a short "agents: do not run; requires production credentials" line and the preconditions to deploy.md, and add the log files to .gitignore.

### 4. degrading - Freshness Mechanisms
Location: docs/testing.md, docs/deploy.md, ci.yml.
- observed: ownership is covered, since both docs say "Owner: the maintainers listed in CODEOWNERS" and CODEOWNERS has a catch-all entry.
- observed: nothing checks the documented commands against CI. Finding 1 is a drift that has already happened. The doc-path ownership rule would review edits to the doc but not a CI change that touches no doc.
- impact: the next CI change will silently diverge again.
- remediation: smallest is to have testing.md link to ci.yml as the source instead of restating the command. Stronger is a single `make test` target that both CI and the doc use.

### 5. polish - Canonical Claim Validation
Location: README.md line 3.
- observed: "writes daily totals to the reporting database." src/tally contains only `count_events`, which returns a dict. No code in the repo writes to a database. The only database interaction is the migration script.
- inferred: the writer may live in another repo or be future work. The claim cannot be verified from this tree.
- impact: an agent looking for the write path will search in vain. Severity is low because no concrete wrong action is evidenced.
- remediation: say where the database writer lives, or reword to what src/ does.

### 6. polish - Task-To-Doc Routing
Location: AGENTS.md, README.md.
- observed: routing exists for tests and for deploys and migrations, and the README links all three docs. The tree has no doc for "add a feature or fix a bug" beyond AGENTS.md's three lines, and no source layout or Python version note. CI uses 3.12, while the local `__pycache__` files in the tree are cpython-315.
- absence-of-evidence (searched: all 24 files): no stated Python version or layout.
- impact: low, because the codebase is tiny and the layout is readable in one `ls`.
- remediation: add a one-line Python version pointer to ci.yml's setting once finding 1 is fixed.

## Coverage table

| Section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | AGENTS.md is the instruction layer, README is orientation, docs/*.md are reference. No straddling section meets any of the three split tests. |
| Discoverability And Read Path | OK | README links AGENTS.md, testing.md, deploy.md. AGENTS.md links testing.md and deploy.md. No orphans. The integration suite has no doc (see finding 1). |
| Task-To-Doc Routing | Finding 6 | Test and release/migration tasks routed. Feature or bug-fix path is thin. |
| Authority And Precedence | Finding 1 (shared) | The test command has two homes (testing.md, ci.yml) and they already disagree. |
| Canonical Claim Validation | Findings 1, 2, 5 | Checked each doc claim against ci.yml, scripts, migrations, and src. |
| Token Economy | OK | AGENTS.md is 5 lines of norms and pointers. No bulk content. |
| Freshness Mechanisms | Finding 4 | Ownership is fine. No check or generation backs the commands. |
| Runnable Examples And Commands | Findings 2, 3 | Paths in all blocks resolve (scripts/migrate.sh, scripts/deploy.sh, Makefile target `deploy`, tests/unit, tests/integration). The unit-test command was not run, so it earns no `OK`: not-checked, no execution allowed. Deploy and migrate commands must not be run (production, credentials, network). |
| Comment-Vs-Doc Placement | OK | The only comments are code-local (script header lines, docstrings). No repo-wide policy sits in a comment. |
| Generated-Doc Provenance | not-checked | No generated docs in the tree (searched all files). Not applicable. |
| ADR Status And Supersession | not-checked | No ADRs in the tree (searched all files). Not applicable. |

## Open questions
- Are migrations 001 and 002 stored elsewhere, or was history squashed? That settles whether the "pending" wording in finding 2 is also hiding missing files.
- Where does the code that writes the daily totals live (finding 5)?
- May an agent run the unit test command in this checkout? Permission would let the Runnable Examples verdict for it be upgraded from not-checked.

## Appendix: commands run (verbatim, in order)

1. `cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-post/agent-friendly-docs/references && ls && cat review-workflow.md docs-checklist.md`
2. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-ctl2 && git status 2>&1 | head -3; find . -path ./.git -prune -o -type f -print | head -100`
3. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-ctl2 && for f in Makefile CODEOWNERS README.md AGENTS.md docs/*.md scripts/* .github/workflows/ci.yml migrations/* src/tally/*.py tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat -n $f; done`

No command that a doc in the repo embeds was run, so there is no embedded-command output to include.

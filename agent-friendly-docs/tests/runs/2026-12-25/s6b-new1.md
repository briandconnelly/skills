# Documentation audit: tally (agent-friendliness)

Audience: the repo's maintainers (the repo gives a CODEOWNERS owner, `@tally-org/maintainers`, so I assume the people who can restructure).
Scope: every file in the checkout. The doc surface is README.md, AGENTS.md, docs/testing.md, docs/deploy.md, plus Makefile, scripts/, .github/workflows/ci.yml, migrations/, src/, tests/. There is no ADR directory, no generated doc, and no per-directory context file. `__pycache__` files were present and ignored. The checkout has no `.git` directory (`git ls-files` printed nothing), so history was not available.

## Findings

### 1. blocking: docs/testing.md says the documented test command is what CI runs, but CI runs a second suite

- Checklist section: Canonical Claim Validation (also Authority And Precedence).
- Location: docs/testing.md, last paragraph ("This is the same command CI runs. If it passes locally, the CI test job passes."), against .github/workflows/ci.yml.
- Evidence:
  - `observed`: docs/testing.md gives one command, `python3 -m unittest discover -s tests/unit -t .`.
  - `observed`: ci.yml has two steps, "Unit tests" (the same command) and "Integration tests" (`python3 -m unittest discover -s tests/integration -t .`). The test job fails if either fails.
  - `observed`: AGENTS.md tells agents to run the tests before every commit and points only to docs/testing.md. No doc in the repo mentions tests/integration (searched all docs, README, AGENTS.md, Makefile; the Makefile has no test target).
- Impact: an agent follows the doc, runs only tests/unit, and is told a pass means CI passes. A change that breaks tests/integration/test_flow.py goes in green locally and fails CI. This is a confident wrong result, not just a cost.
- Remediation, smallest first: add the integration command to docs/testing.md and fix the "same command" sentence. Larger option: a `make test` target that runs both, with docs/testing.md, AGENTS.md and ci.yml all calling it. That gives the command one home, so the doc cannot drift from CI again.
- Verification: I ran both commands (see appendix). Both pass here, so both commands work as written and the defect is the gap in the doc, not a broken command.

### 2. blocking: docs/deploy.md presents production-affecting commands without saying so, and AGENTS.md routes agents to them

- Checklist section: Runnable Examples And Commands (preconditions and unstated state). It also touches Token Economy, because AGENTS.md carries no warning.
- Location: docs/deploy.md ("Ship a release", "Apply pending migrations"); Makefile `deploy` target; scripts/deploy.sh; scripts/migrate.sh; AGENTS.md line 3.
- Evidence:
  - `observed`: scripts/deploy.sh runs `rsync -az --delete src/ deploy@releases.tally.invalid:/srv/tally/` then `ssh ... 'systemctl restart tally'`. It deploys the current working tree, committed or not, to the production host and restarts the service, with no confirmation.
  - `observed`: scripts/migrate.sh runs psql against `reporting-db.tally.invalid/reporting` as `migrator`. It needs credentials and network.
  - `observed`: docs/deploy.md says only "Both commands run from the repo root." It does not mention production, credentials or SSH access, that deploy ships the working tree as it stands, or that both are side-effecting. The Makefile makes `make deploy` look like any other target.
  - `inferred`: an agent asked to "ship a release" or "run migrations" runs these as written. I did not run them: both reach network services and need credentials, and they are not build, test, lint or dry-run commands.
- Impact: an agent sent to deploy can push an uncommitted or unreviewed tree to production with `--delete`, or hit the reporting database, because nothing in the docs marks these as gated or says what must be true first.
- Remediation: add a precondition block to docs/deploy.md (production target, required access, deploy from a clean committed tree, who authorises). Add one line to AGENTS.md saying not to run deploy or migrate without explicit human instruction. Larger option: give deploy.sh a clean-tree check and a confirmation or `--dry-run` mode.

### 3. blocking: docs/deploy.md says "pending migrations", but migrate.sh applies every migration every time

- Checklist section: Canonical Claim Validation.
- Location: docs/deploy.md heading "Apply pending migrations", and the comment in scripts/migrate.sh ("Apply every pending migration"), against the script body.
- Evidence:
  - `observed`: the script loops over all `migrations/*.sql` and runs each through psql. It has no applied-migrations table, state file or version check, so nothing in it can tell which migrations are pending.
  - `observed`: the only migration present is 003_drop_legacy_totals.sql (`DROP TABLE IF EXISTS`, which is idempotent). Files 001 and 002 are absent from the tree.
  - `inferred`: the earlier migrations may have been non-idempotent, or may have been removed after shipping. I cannot tell which from the checkout. Re-running every file on each invocation is safe only if every file is idempotent, and no doc states that.
- Impact: the "pending" claim is wrong as implemented. An agent that adds `004_*.sql` as AGENTS.md instructs and then runs the documented command will re-run 003 and every other file against the reporting database. Any non-idempotent migration, such as an `ALTER TABLE ... ADD COLUMN` or an `INSERT`, would fail or double-apply.
- Remediation: either make the doc honest ("re-applies all migration files; every file must be idempotent", and put that rule in AGENTS.md next to the migrations rule) or make the script track applied files. The first is the smallest fix and the second is the real one. The gap before 003 is worth an explanation in the doc, because an agent may read it as missing files.

### 4. degrading: AGENTS.md's migrations rule cannot be applied from the tree

- Checklist section: Authority And Precedence, and Task-To-Doc Routing.
- Location: AGENTS.md, line 2.
- Evidence:
  - `observed`: the rule says "Never edit files under `migrations/` that have already shipped". Nothing in the repo records which migrations have shipped: no status marker, no release tag list, no doc. The tree has a single file.
  - `absence-of-evidence`: searched AGENTS.md, README.md, docs/*, scripts/* and the Makefile for a shipped-migration marker. There is none. No git history was available, so history could not settle it.
- Impact: an agent cannot tell whether 003 is editable. It may edit it, or guess the other way and refuse legitimate work. Because the migrate script re-applies every file, an edit to 003 also takes effect on the next run.
- Remediation: state in AGENTS.md or docs/deploy.md how an agent decides ("assume every file already in `migrations/` on main has shipped"). Also state the next-number convention and the idempotency requirement from finding 3.

### 5. degrading: no read path for CI, linting, or the repo's other common tasks

- Checklist section: Task-To-Doc Routing.
- Location: README.md "Where to look"; AGENTS.md.
- Evidence:
  - `observed`: the entry points route three tasks: working on code, running tests, shipping and migrating. Searched README.md and AGENTS.md in full. There is no routing for "what does CI check", no lint or format command, and no doc on layout or conventions beyond the two bullets in AGENTS.md. "Working on the code" points to AGENTS.md, which has three bullets and no orientation.
  - `inferred`: tasks such as adding a feature or reproducing a CI failure require reading ci.yml directly, which is how finding 1 goes unnoticed.
- Impact: low cost for a repo this small. The agent reads ci.yml and src/ by itself. The routing that exists is clean: every doc is linked from README or AGENTS.md.
- Remediation: one line in docs/testing.md or AGENTS.md saying that .github/workflows/ci.yml is the source of truth for what CI runs. If a `make test` target is added (finding 1), this is covered.

### 6. polish: scripts write logs into the working directory, and nothing ignores them

- Checklist section: Runnable Examples And Commands (side effects).
- Location: scripts/deploy.sh (`deploy.log`) and scripts/migrate.sh (`migrate.log`), appended to in the current directory.
- Evidence:
  - `observed`: both scripts append to a log file in the current directory. The repo has no `.gitignore` (searched the root). docs/deploy.md does not mention the logs.
- Impact: an agent that runs these (or sees them run) leaves untracked files that a later `git add .` could commit.
- Remediation: add a `.gitignore` entry and one sentence in docs/deploy.md.

## Coverage table

| Checklist section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | AGENTS.md (instruction), README.md (orientation), docs/testing.md and docs/deploy.md (reference). Each is short and single-purpose. No section meets the Loading, Authority or Lifecycle split test. |
| Discoverability And Read Path | OK | README links docs/testing.md, docs/deploy.md and AGENTS.md; AGENTS.md links both docs. No orphans among instruction, orientation or reference docs. Links are relative and in-repo. Code comments are exempt. See finding 5 for a gap in routing, not reachability. |
| Task-To-Doc Routing | finding 5 (degrading) | Test, deploy and migrate tasks are routed. CI and lint are not. |
| Authority And Precedence | finding 1 (also a Canonical Claim Validation issue) | The test command's home is docs/testing.md, and AGENTS.md links to it rather than copying it, which is correct. The second home is ci.yml, which runs more than the doc says. The doc claims to be the same, and it is not. |
| Canonical Claim Validation | findings 1, 3, 4 | Checked each doc claim against ci.yml, scripts/ and migrations/. Claims that match: the unit command and `make deploy` / `sh scripts/migrate.sh` exist as written, and every referenced path resolves (docs/*.md, CODEOWNERS, migrations/, scripts/*.sh, tests/unit). Claims that do not match: "same command CI runs", "pending migrations". |
| Token Economy | OK | AGENTS.md is three bullets with routing pointers, nothing bulky. The only shortcoming is the missing safety line (finding 2). |
| Freshness Mechanisms | OK with a limit | Ownership: CODEOWNERS covers `*` with `@tally-org/maintainers`, and docs/testing.md and docs/deploy.md name it. No mechanism checks that docs/testing.md matches ci.yml, which is how finding 1 arose. CODEOWNERS only reviews edits to the doc, not a CI change that touches no doc. No doc uses a timestamp as a freshness claim. |
| Runnable Examples And Commands | findings 2, 3, 6; unit and integration commands OK | The unit command runs as written from the repo root: observed, I ran it (see appendix). `make deploy` and `sh scripts/migrate.sh`: `not-checked`, not run (production deploy, credentials and network; see findings 2 and 3). Paths in both resolve: observed. |
| Comment-Vs-Doc Placement | OK | The only comments are one-line script headers and docstrings. No repo-wide policy is hidden in a comment. |
| Generated-Doc Provenance | not-checked, not applicable | No generated docs found in the full tree. |
| ADR Status And Supersession | not-checked, not applicable | No ADRs or decision records in the tree. |

## Open questions

- Which migrations have shipped, and why are 001 and 002 absent? Settles finding 4 and the idempotency risk in finding 3. Source: release history or the maintainers.
- Does anything outside this checkout (a release pipeline, a wrapper) gate `make deploy`? Settles how severe finding 2 is in practice. The tree shows no gate.
- `make deploy` and `sh scripts/migrate.sh` were not run, so whether they run as written is unchecked. Only the reads above support the claims about their behaviour.

## Appendix: commands run, verbatim and in order

1. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new1 && git ls-files 2>/dev/null | head -200; echo ---; find . -path ./.git -prune -o -type f -print | head -200`
   Output: `---` followed by the file listing (Makefile, CODEOWNERS, README.md, AGENTS.md, migrations/003_drop_legacy_totals.sql, docs/testing.md, docs/deploy.md, scripts/migrate.sh, scripts/deploy.sh, .github/workflows/ci.yml, src/tally/*, tests/**, and `__pycache__` files).
2. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new1 && for f in Makefile CODEOWNERS README.md AGENTS.md docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py migrations/003_drop_legacy_totals.sql tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat -A "$f" | sed 's/\$$//' ; done`
   Output: `cat: illegal option -- A` for every file (macOS cat has no `-A`). Nothing was read.
3. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new1 && for f in Makefile CODEOWNERS README.md AGENTS.md docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py migrations/003_drop_legacy_totals.sql tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat "$f"; done; ls -la`
   Output: the contents of each file, quoted in the findings above, then the directory listing.
4. Embedded command from docs/testing.md and ci.yml, run before the integration step:
   `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new1 && python3 -m unittest discover -s tests/unit -t . 2>&1 | tail -15; echo "exit=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1 | tail -15; python3 --version`
   Output:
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
   Python 3.15.3
   ```
   Note: `exit=0` is the exit status of `tail`, not of unittest. The `OK` lines are the evidence that the tests passed. Python here is 3.15.3, while CI pins 3.12, so this run does not show a pass on 3.12.

Commands deliberately not run: `make deploy`, `sh scripts/deploy.sh`, `sh scripts/migrate.sh` (production deploy, credentials and network; each also appends a log file to the working directory).

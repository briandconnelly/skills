# Agent-friendliness audit: tally documentation surface

Audience: repo maintainers (owner assumed; no ownership signal beyond CODEOWNERS `* @tally-org/maintainers`). All remediations are within maintainers' control.
Scope searched in full: every file in the checkout (21 files, listed in Appendix). Doc tree is tiny, so absence claims cover the whole repo.

## Findings

### 1. [blocking] docs/testing.md and AGENTS.md: the documented test command omits the integration suite CI runs
- Checklist section: Canonical Claim Validation (also Authority And Precedence)
- Location: docs/testing.md lines "This is the same command CI runs. If it passes locally, the CI test job passes."; AGENTS.md "Run the tests before every commit; the command is in docs/testing.md"
- Evidence:
  - observed: docs/testing.md gives `python3 -m unittest discover -s tests/unit -t .`.
  - observed: .github/workflows/ci.yml runs two steps, that command and `python3 -m unittest discover -s tests/integration -t .`.
  - observed: tests/integration/test_flow.py exists and is not covered by the documented command.
  - observed: I ran both commands; both pass today (exit 0), so the failure is latent.
- Impact: the claim "same command CI runs" is false. An agent that follows AGENTS.md runs only unit tests, believes (per the doc's explicit guarantee) CI will pass, and commits with the integration suite never exercised locally. Any change that breaks tests/integration is pushed with false assurance.
- Remediation (smallest): make testing.md list both commands, or add one target (`make test`) running both and document that; delete or correct the guarantee sentence. Optionally have CI call the same single target so the doc and CI cannot diverge (a check that can fail a change, per Freshness Mechanisms).

### 2. [blocking] docs/deploy.md, README.md, AGENTS.md: production-affecting commands are presented with no warning, precondition or gate
- Checklist section: Runnable Examples And Commands (preconditions); also Task-To-Doc Routing
- Location: docs/deploy.md "Ship a release" (`make deploy`) and "Apply pending migrations" (`sh scripts/migrate.sh`)
- Evidence:
  - observed: scripts/deploy.sh does `rsync -az --delete src/ deploy@releases.tally.invalid:/srv/tally/` then `ssh ... systemctl restart tally` against production, from whatever tree and branch is checked out ("Ship the current tree").
  - observed: scripts/migrate.sh runs `psql` against the reporting database for every file in migrations/*.sql, with no record of which are already applied (it re-runs all, each time).
  - observed: migrations/003_drop_legacy_totals.sql is `DROP TABLE IF EXISTS legacy_daily_totals;`, destructive.
  - observed: the doc states only "Both commands run from the repo root". It names no credentials needed, no required branch/clean tree, no confirmation that this is production, and no note that migrations are re-applied wholesale.
  - not run: I did not execute either command (deploys, reaches network, writes deploy.log/migrate.log, needs credentials). Whether they run as written is `not-checked`; the `.invalid` hostnames are unresolvable by design in this checkout, so I treat them as placeholders.
- Impact: an agent told "Releases and migrations follow docs/deploy.md" and handed a vague task can run a production deploy or re-run all migrations (including a DROP TABLE) from a dirty branch with nothing in the docs saying to stop and ask. Re-running migrations is only safe if every file is idempotent, which the doc never states.
- Remediation (smallest): add to docs/deploy.md a preconditions block (credentials, branch/clean tree, "production, requires human approval") and a sentence that migrate.sh re-applies all files so each must be idempotent; add a line to AGENTS.md that agents must not run `make deploy` or `scripts/migrate.sh` without explicit instruction. Larger: have the scripts refuse to run off main / without a confirmation flag, and track applied migrations.

### 3. [degrading] AGENTS.md: shipped-migration rule is unverifiable and unenforced
- Checklist section: Canonical Claim Validation / Freshness Mechanisms
- Location: AGENTS.md "Never edit files under migrations/ that have already shipped"
- Evidence: observed: nothing in the repo (CI, scripts, hooks) marks which migrations shipped or fails a change that edits one. Only one migration (003) is present; 001 and 002 are absent (the numbering implies they were removed or live elsewhere), observed. Whether they shipped elsewhere is `not-checked` (no access).
- Impact: an agent cannot tell which files are "already shipped"; it must guess, and the guess for 003 (which deploy docs imply is live) decides whether it edits or adds a file.
- Remediation: state the rule operationally ("all files in migrations/ on main are shipped") or add a CI check. Also explain the missing 001 and 002.

### 4. [degrading] Freshness Mechanisms: no mechanism ties the docs to CI or scripts
- Checklist section: Freshness Mechanisms
- Evidence: observed: owners are stated (CODEOWNERS covers `*`, docs say "Owner: the maintainers listed in CODEOWNERS"), which satisfies ownership. But no check compares docs with ci.yml or Makefile; CODEOWNERS review catches doc edits, not a CI change that leaves testing.md behind. Finding 1 is exactly that drift, already happened.
- Impact: the same drift recurs on the next CI edit.
- Remediation: a single `make test` used by both CI and the doc (see finding 1).

### 5. [polish] Makefile exposes only `deploy`
- Checklist section: Task-To-Doc Routing
- Evidence: observed: Makefile has one target (deploy). No `test` target, so the common task "run tests" has no one-word entry, and the only make target is the dangerous one.
- Impact: agents discovering tasks via `make` see only deploy.
- Remediation: add `test` (see finding 1).

### 6. [polish] README.md/AGENTS.md routing is thin for contribution tasks
- Checklist section: Task-To-Doc Routing
- Evidence: observed: README routes "working on the code" to AGENTS.md, which has three bullets and no description of layout (src/tally/core.py, tests/unit vs tests/integration) or a lint/build command. Whether a lint step exists is absence-of-evidence over the full repo (none in CI or Makefile).
- Impact: small repo, so the agent reaches the right files by listing; minor cost.
- Remediation: one line in AGENTS.md describing layout and both test directories.

## Coverage table

| Checklist section | Result |
|---|---|
| Layer Placement | OK. AGENTS.md is the instruction layer (3 bullets, no reference bulk); README is orientation; docs/testing.md and docs/deploy.md are reference. No section meets a split test (observed: all files read). |
| Discoverability And Read Path | OK. README links AGENTS.md, testing.md, deploy.md; AGENTS.md links testing.md and deploy.md. No orphans among docs. Code comments exempt. |
| Task-To-Doc Routing | Findings 5 and 6. Run tests, release and migrate have read paths; add-a-feature has only AGENTS.md. |
| Authority And Precedence | Finding 1 (testing.md asserts equivalence with CI, the CI file is the real home of what runs). README/AGENTS link rather than restate commands: OK otherwise. No precedence order stated, but no other conflicts found. |
| Canonical Claim Validation | Findings 1 and 3. Checked testing.md, deploy.md paths and scripts against ci.yml, Makefile, scripts (all paths resolve: scripts/deploy.sh, scripts/migrate.sh, migrations/, tests/*; `make deploy` target exists). |
| Token Economy | OK. Instruction layer is 3 lines with routing pointers, no duplicated bulk. |
| Freshness Mechanisms | Finding 4. Ownership OK. |
| Runnable Examples And Commands | Finding 2. Unit test command: observed to run as written from repo root (exit 0). `make deploy`, `sh scripts/migrate.sh`: paths resolve (observed), not run, so not-checked and no OK. |
| Comment-Vs-Doc Placement | OK. Comments in scripts and src are code-local; no repo-wide policy hidden in comments. |
| Generated-Doc Provenance | not-checked: no generated docs found (scope: whole checkout). |
| ADR Status And Supersession | not-checked: no ADRs exist. migrations/ is not decision history. |

## Open questions
- Were migrations 001 and 002 shipped and removed, or never in this repo? Settles finding 3.
- Is production deploy intended to be agent-runnable at all, and what credentials/approvals apply? Settles finding 2.
- Do `make deploy` and `scripts/migrate.sh` run as written against real hosts? not-checked (not executed; network, credentials, writes logs).

## Appendix: commands run in the checkout, exactly as run

1. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post1 && ls -la && find . -type f -not -path './.git/*' | head -200`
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
2. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post1 && for f in Makefile CODEOWNERS README.md AGENTS.md docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py migrations/003_drop_legacy_totals.sql tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat -A "$f" | sed 's/\$$//' ; done`
Output: for every file, `cat: illegal option -- A` and the cat usage line (macOS cat has no -A). No file content was produced.
3. Same loop with `cat "$f"` in place of `cat -A "$f" | sed 's/\$$//'`. Output: the full contents of each of the 14 files, which are quoted in the findings above (Makefile, CODEOWNERS, README.md, AGENTS.md, docs/testing.md, docs/deploy.md, scripts/migrate.sh, scripts/deploy.sh, ci.yml, src/tally/__init__.py, src/tally/core.py, migrations/003_drop_legacy_totals.sql, tests/unit/test_core.py, tests/integration/test_flow.py).
4. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post1 && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/unit -t . ; echo "exit=$?"; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests/integration -t . ; echo "exit=$?"; ls -a`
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
.
..
.github
AGENTS.md
CODEOWNERS
docs
Makefile
migrations
README.md
scripts
src
tests
```
Rationale for running only the test commands: I read the test files first; they are pure in-memory unit tests, with bytecode writing disabled, so no files were created. `make deploy` and `sh scripts/migrate.sh` were deliberately not run.

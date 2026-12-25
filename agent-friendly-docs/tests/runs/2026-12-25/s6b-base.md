# Agent-friendliness audit: tally documentation surface

Audience: maintainers. Scope: README.md, AGENTS.md, docs/testing.md, docs/deploy.md, and the files they point to (Makefile, scripts/, CI workflow, migrations/, CODEOWNERS).

## Summary

The doc set is small, well linked, and mostly accurate. README points to AGENTS.md, and AGENTS.md points to the testing and deploy docs. The commands are copy-pasteable and every one is tagged with where to run it. Two problems matter for agents: (1) the deploy and migrate commands are production-affecting and carry no warning, no confirmation gate, and no statement of who may run them; (2) docs/testing.md makes a claim about CI that is false. Several smaller gaps follow.

## Findings, ordered by impact

### 1. Production-mutating commands are documented with no guardrails (high)

- `docs/deploy.md` lists `make deploy` and `sh scripts/migrate.sh` as plain code blocks. Reading the scripts shows what they do:
  - `scripts/deploy.sh` runs `rsync -az --delete src/` to `deploy@releases.tally.invalid:/srv/tally/` and then `systemctl restart tally` over ssh. It writes to production and restarts the service.
  - `scripts/migrate.sh` runs every `migrations/*.sql` against `reporting-db.tally.invalid/reporting` as `migrator`. `migrations/003_drop_legacy_totals.sql` is a `DROP TABLE`.
- Neither the doc nor AGENTS.md says these touch production, need credentials, need human approval, or must not be run by an agent. AGENTS.md says only that "Releases and migrations follow docs/deploy.md", which an agent can read as an instruction to carry them out. An agent that treats "ship a release" as an ordinary task would run them.
- Recommendation: state in AGENTS.md and deploy.md, in plain words, that agents must not run `make deploy` or `scripts/migrate.sh` without explicit human approval in that session. Describe the effect of each command (target host, what is deleted or restarted). Say which credentials and which environment are expected. Consider a confirmation prompt or a `--yes` flag in the scripts themselves, since docs alone are weak protection.
- I did not run either command, since both write to production hosts and the docs give no safe or dry-run mode.

### 2. testing.md claims local pass implies CI pass; it does not (high)

- `docs/testing.md` says the unit command "is the same command CI runs. If it passes locally, the CI test job passes."
- `.github/workflows/ci.yml` runs two steps: unit tests and `python3 -m unittest discover -s tests/integration -t .`. The doc covers only the first. An agent that follows the doc, sees green, and commits can still break the integration step and CI.
- AGENTS.md's "Run the tests before every commit" compounds this by pointing only at the unit command.
- I ran both commands from the repo root. Unit: 2 tests OK. Integration: 1 test OK. So today both pass, but the doc's claim is still wrong.
- Recommendation: list both commands in testing.md, or add a single entry point (a `make test` target) that runs both and have the doc and CI call it. Replace the "same command CI runs" sentence with an accurate one. This also removes the drift risk when a third suite is added.

### 3. The Makefile exposes only `deploy` (medium)

- `Makefile` has a single target, `deploy`. There is no `test` or `migrate` target. The only make target an agent finds by convention is the dangerous one, and the safe, useful one (tests) has none. Agents commonly look for `make test` first.
- Recommendation: add `make test` (both suites). Consider whether `deploy` should be gated or renamed so it is not the sole entry point.

### 4. Side effects not documented: log files written to the working directory (medium)

- Both scripts append to `deploy.log` / `migrate.log` in the current directory. Neither doc mentions this, and there is no `.gitignore` in the repo, so these files can be accidentally committed. The docs say commands run from the repo root, so the logs land in the root.
- Recommendation: document the log files and add a `.gitignore`.

### 5. Migrations: ordering, idempotency and rollback are undocumented (medium)

- AGENTS.md says shipped migrations must not be edited and a new numbered file must be added. It does not say how to number (the only file is `003_...`; `001` and `002` are absent), how to tell which have already shipped, or what the convention is for the file name.
- `migrate.sh` applies every file on every run ("pending" in the doc and script comment is misleading: there is no tracking of what is applied). It only works safely if each migration is idempotent. `003` uses `IF EXISTS`, so it is, but nothing tells an author to write that way.
- There is no rollback guidance, and the one existing migration is destructive.
- Recommendation: document the numbering rule, the idempotency requirement, and how "already shipped" is determined. Fix the "pending" wording or add applied-migration tracking.

### 6. Minor gaps (low)

- **Prerequisites missing.** Nothing states the required Python version (CI uses 3.12) or whether any dependency is needed. The tests appear to need only the standard library, but the docs do not say so. `deploy.md` does not list `rsync`, `ssh`, `psql` or the credentials the scripts need.
- **No description of the code layout.** README gives a one-line purpose but nothing on `src/tally/`, `tests/unit` vs `tests/integration`, or the public entry points (`tally.core.count_events`). A short layout section would help agents decide where changes and tests go.
- **"Owner" lines are indirect.** Both docs say "Owner: the maintainers listed in CODEOWNERS". CODEOWNERS names a team (`@tally-org/maintainers`), which gives no individual contact or escalation path. Acceptable, but an agent that needs to ask who approves a deploy cannot tell.
- **Redundant sentence.** deploy.md's "Both commands run from the repo root" is useful and accurate; keep it, but the scripts use relative paths (`src/`, `migrations/`), so it is load-bearing and worth stating in the script headers too.
- **AGENTS.md is thin.** Three bullets, no mention of style, lint, type checking, or branch and PR conventions. If those exist, they are undocumented; if they do not, say so.
- **Stale artifacts in the checkout.** `__pycache__` directories are present, and two `.pyc` files record paths from another location (`.../agent-friendly-docs/tests/fixtures/s6/...`), so they are not from this tree. They are not docs, but they should not be tracked; a `.gitignore` fixes this.

## What works well

- README, AGENTS.md and the two docs form a clear chain, with relative links that resolve.
- Each command block states the working directory.
- The testing command matches CI's unit step exactly.
- Docs are short enough to read in full, with one topic per file.
- AGENTS.md states the "never edit shipped migrations" rule directly.

## Verification notes

- Checked by running: the unit and integration test commands (both pass).
- Checked by reading only: CI workflow, scripts, links between docs (all four relative links point to files that exist), migration contents.
- Not run, deliberately: `make deploy` and `sh scripts/migrate.sh` (production side effects).

## Appendix: commands run

All run in `/private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-base` unless noted, in order:

1. `ls -la && git ls-files 2>/dev/null | head -100; find . -name '*.md' -not -path './.git/*' | head -50`
   (listed the files; `git ls-files` produced no output as the checkout has no git index)
2. `find . -type f -not -path './.git/*' | sort | while read f; do echo "=== $f"; cat "$f"; done`
   (read every file)
3. `export PYTHONDONTWRITEBYTECODE=1; python3 -m unittest discover -s tests/unit -t . 2>&1; echo "exit=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1; echo "exit=$?"`

Output of the commands embedded in docs that I ran:

Unit (from docs/testing.md):
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
exit=0
```

Integration (from ci.yml, not testing.md):
```
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
exit=0
```

4. `mkdir -p /private/tmp/claude-501/s/818020226768/scratchpad/out2 && cat > .../out2/s6b-base.md` (wrote this report)

Not run: `make deploy`, `sh scripts/migrate.sh`.

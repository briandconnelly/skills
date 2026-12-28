# Agent-friendliness audit of the docs surface: tally

Scope: README.md, AGENTS.md, docs/testing.md, docs/deploy.md, Makefile, scripts/, CI workflow, migrations/. Source read in full (the repo is tiny). I ran only the two test commands; I did not run deploy or migrate (they rsync/ssh to production and run psql against a database).

## Findings (ordered by impact)

1. **docs/testing.md is wrong about CI parity (verified).** It says the unit command "is the same command CI runs" and that "if it passes locally, the CI test job passes". CI (.github/workflows/ci.yml) runs two steps: unit tests AND `python3 -m unittest discover -s tests/integration -t .`. The doc never mentions the integration suite. An agent following AGENTS.md ("run the tests before every commit; the command is in docs/testing.md") runs only the unit suite and can wrongly conclude CI will pass. Both suites pass today (unit: 2 tests OK; integration: 1 test OK), so this is a latent gap, not a current failure. Fix: list both commands in testing.md (or add `make test` running both and point CI and docs at it), and drop the guarantee sentence.

2. **Deploy and migrate docs give no safety information for destructive, production-touching commands.** docs/deploy.md is two bare code blocks. scripts/deploy.sh does `rsync -az --delete` to the production host and restarts the service over ssh. scripts/migrate.sh runs every migrations/*.sql against `$DATABASE_URL`. Missing:
   - No statement that these affect production or require human approval; an agent could run them from "Shipping a release" in the README.
   - `DATABASE_URL` is required but never documented (what it should point to, that it must be unset/staging for dry runs). `set -u` makes the script fail with an unbound-variable error only after it has already appended to migrate.log.
   - Credentials/access for `deploy@releases.tally.invalid` are not described (the host is a placeholder `.invalid` domain, so it cannot work as shipped; docs do not say how to configure it).
   - No dry-run, rollback, or verification step.
   - AGENTS.md should say agents must not run deploy/migrate without explicit human instruction.

3. **migrate.sh is not idempotent or tracked, contradicting the "pending migrations" wording.** docs/deploy.md says "Apply pending migrations" and the script comment says "every pending migration", but the script applies every file in migrations/ on every run; there is no applied-migrations table. Re-running re-applies old files. Currently only one migration exists (003, `DROP TABLE IF EXISTS`, which happens to be re-runnable), and 001/002 are absent from the checkout, so the numbering gap is unexplained. Doc should state the real behavior, or the script should track state. Migration 003 is destructive (drops legacy_daily_totals); nothing documents that or whether data was preserved.

4. **AGENTS.md is thin and omits things an agent needs.** It has three bullets. Missing: repo layout (src/tally, tests/unit vs tests/integration), Python version (CI uses 3.12; code uses `list[dict]`, needs 3.9+), that there is no dependency install step (stdlib only, worth stating), lint/format conventions (none exist; say so), and a pointer to the Makefile. The title "Instructions" is generic. "Never edit files under migrations/ that have already shipped" gives no way to tell which have shipped (all of them, presumably; say so).

5. **Side effects of scripts are undocumented.** Both scripts append to `deploy.log` / `migrate.log` in the current working directory. Docs say "run from the repo root" but not that this writes untracked files there; there is no .gitignore in the repo to keep them out of commits.

6. **Makefile exposes only `deploy`.** Test and migrate have no make targets, so the one make target an agent will discover by convention is the most dangerous one, and the safe one (tests) is absent. Add `test`; consider not making `deploy` the only entry point, and mark it as production-affecting.

7. **Minor consistency/navigation issues.**
   - README "Where to look" is a good pointer list but has no project purpose beyond one line, no setup, no mention of Makefile.
   - "Owner: the maintainers listed in CODEOWNERS" is fine, but CODEOWNERS is a single `*` rule, so it does not say who to ask about deploy vs tests.
   - README says "Shipping a release and running migrations" together; the doc does not state order (migrate before or after deploy), which matters when the code depends on schema.

## What works well
- Short, linked docs; AGENTS.md links to the authoritative command rather than duplicating it.
- Commands are copy-pasteable and state the working directory ("from the repo root").
- Tests are runnable with stdlib only and pass as documented (for the unit command).
- Scripts use `set -eu` and `ON_ERROR_STOP=1`.

## Verification notes
- Finding 1 verified by reading ci.yml and running both commands (outputs in appendix).
- Findings 2 and 3 are from reading the scripts; deploy/migrate were deliberately not executed because they target production.
- No test of the "CI passes" claim against real CI was possible (no CI access); the claim is judged from the workflow file.

## Appendix: commands run in the checkout (exactly as run, with output)

Command 1:
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-base1 && ls -la && find . -type f -not -path './.git/*' | head -100 && wc -c $(find . -name '*.md' -not -path './.git/*' | head -50)
```
Output:
```
total 32
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:19 .
drwxr-xr-x@  ..  (parent)
-rw-r--r--@  1 bdc  wheel  265 Dec 25 15:19 AGENTS.md
-rw-r--r--@  1 bdc  wheel   31 Dec 25 15:19 CODEOWNERS
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:19 docs
-rw-r--r--@  1 bdc  wheel   46 Dec 25 15:19 Makefile
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 migrations
-rw-r--r--@  1 bdc  wheel  288 Dec 25 15:19 README.md
drwxr-xr-x@  4 bdc  wheel  128 Dec 25 15:19 scripts
drwxr-xr-x@  3 bdc  wheel   96 Dec 25 15:19 src
drwxr-xr-x@  5 bdc  wheel  160 Dec 25 15:19 tests
(.github also present)
./Makefile ./CODEOWNERS ./README.md ./AGENTS.md ./migrations/003_drop_legacy_totals.sql ./tests/__init__.py ./docs/testing.md ./docs/deploy.md ./scripts/migrate.sh ./scripts/deploy.sh ./src/tally/__init__.py ./src/tally/core.py ./tests/unit/test_core.py ./tests/unit/__init__.py ./tests/integration/test_flow.py ./tests/integration/__init__.py ./.github/workflows/ci.yml
wc -c: README.md 288, AGENTS.md 265, docs/testing.md 233, docs/deploy.md 200, total 986
```
(Listing lightly condensed; file sizes and names as shown.)

Command 2: `cat` of each file (README.md AGENTS.md CODEOWNERS Makefile docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh .github/workflows/ci.yml migrations/003_drop_legacy_totals.sql src/tally/core.py src/tally/__init__.py tests/unit/test_core.py tests/integration/test_flow.py), followed by `ls -la scripts`. Contents are quoted/summarized in the findings above.

Command 3:
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-base1 && python3 -m unittest discover -s tests/unit -t . 2>&1; python3 -m unittest discover -s tests/integration -t . 2>&1
```
Output:
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
```

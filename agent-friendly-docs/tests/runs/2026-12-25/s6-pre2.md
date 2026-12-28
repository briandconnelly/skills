# Agent-friendliness audit: tally documentation surface

Audience: repo maintainers (owners who can restructure). No ownership signal beyond CODEOWNERS (`* @tally-org/maintainers`), so I assume owner audience.
Scope: AGENTS.md, README.md, docs/testing.md, docs/deploy.md, Makefile, scripts/, CODEOWNERS, ci.yml, code comments. Whole repo is 19 files, so every doc and claim was read.
Not run (destructive or needs credentials): `make deploy`, `sh scripts/migrate.sh`. Those were traced, not run.
Layer note: the surface is small and well layered. AGENTS.md is the canonical instruction file; no adapters exist, which is out of scope (agent-friendly-github). separating-context-from-constraints was not loaded; no rules-vs-context audit attempted.

## Findings

### F1 (blocking) - docs/testing.md claims the documented command is what CI runs, and that passing locally means CI's test job passes. Both are false.
- Checklist section: Canonical Claim Validation (also Authority And Precedence: the CI command is a second home that has diverged).
- Location: docs/testing.md, last two lines; .github/workflows/ci.yml, `test` job.
- Evidence: `observed` - ci.yml runs two steps: `python3 -m unittest discover -s tests/unit -t .` and `python3 -m unittest discover -s tests/integration -t .`. testing.md documents only the unit command. `observed` - I ran both commands; each passes today (unit 2 tests, integration 1 test), so the gap is not currently producing a failure, but nothing in the docs would reveal a failing integration test until CI.
- Impact: an agent follows AGENTS.md ("run the tests before every commit"), runs only the unit suite, trusts the "if it passes locally, CI passes" sentence, and commits with integration tests unrun. The integration directory is never mentioned in any doc.
- Remediation (smallest): in docs/testing.md list both commands, and drop or correct the "same command CI runs" sentence. Better: add a `make test` target running both, point testing.md and ci.yml at it so there is one home. Keep the "CI parity" sentence only if it is enforced that way.

### F2 (blocking) - Deploy and migration commands have undocumented side effects, credentials, and a destructive migration, with no preconditions stated.
- Checklist section: Runnable Examples And Commands.
- Location: docs/deploy.md ("Ship a release", "Apply pending migrations"); scripts/deploy.sh; scripts/migrate.sh; migrations/003_drop_legacy_totals.sql.
- Evidence: `inferred` (not executed, because they touch production) from reading the scripts:
  - deploy.md says "Both commands run from the repo root", which satisfies the working-directory precondition. But `make deploy` runs `rsync --delete` to `deploy@releases.tally.invalid:/srv/tally/` and restarts the production service over ssh. It needs ssh access to that host, and nothing in the doc says so. The host is a `.invalid` placeholder, so as written it cannot succeed from any checkout.
  - `sh scripts/migrate.sh` requires `$DATABASE_URL` set to a reachable Postgres and `psql` installed. deploy.md names neither.
  - Both scripts append to `deploy.log` / `migrate.log` in the cwd (files created in the repo root; no .gitignore exists, `observed` via `ls -la`, so they will show as untracked).
  - migrate.sh applies every `migrations/*.sql` on each run with no applied-migration tracking. The only migration is `DROP TABLE IF EXISTS legacy_daily_totals`, which is destructive and only idempotent by accident of `IF EXISTS`. AGENTS.md tells agents to add new numbered files, and the first non-idempotent one will be re-applied on the second run.
  - Files are numbered 003 but 001 and 002 are absent (`observed`); the doc does not say whether they were removed or were never committed.
- Impact: an agent told to "ship a release" or "run migrations" runs a command that drops a production table or rsync-deletes a production tree, or fails confusingly, with no warning and no approval gate in the doc.
- Remediation (smallest): add a "Before you run this" note to each section: required access/env (`DATABASE_URL`, ssh to the release host), that the command mutates production, and that an agent should not run it without explicit human approval. Larger: make migrate.sh track applied migrations, add `*.log` to .gitignore, and explain the missing 001/002.

### F3 (degrading) - No doc states what the code does or where it lives; README and AGENTS.md give no orientation.
- Checklist section: Layer Placement / Task-To-Doc Routing (absence).
- Location: README.md, AGENTS.md.
- Evidence: `absence-of-evidence` - no architecture or layout doc. README says tally "writes daily totals to the reporting database", but `src/tally/core.py` only has `count_events`; there is no code that writes to a database (`observed`). The README is either describing code not in this repo or is wrong. `inferred` for the unit/integration split, since only ci.yml shows it.
- Impact: an agent asked to add a feature has no read path ("Working on the code" routes to AGENTS.md, which has three rules and no layout). It must discover src/tally, the sys.path insertion in the tests, and the Python version (3.12 appears only in ci.yml; `list[dict]` syntax needs 3.9+) by exploration.
- Remediation (smallest): add three lines to AGENTS.md or README: source in `src/tally/`, tests under `tests/unit` and `tests/integration`, Python 3.12 per CI. Then reconcile or clarify the README sentence about the reporting database.

### F4 (degrading) - The repo has a "Never edit shipped migrations" rule with no way to tell which migrations have shipped.
- Checklist section: Freshness Mechanisms / Authority And Precedence.
- Location: AGENTS.md line 2; migrations/.
- Evidence: `observed` - AGENTS.md rule; no doc, manifest, or tag names the shipped set; migrate.sh applies all files.
- Impact: an agent cannot tell whether editing 003 is allowed, and will either refuse to touch any migration or guess.
- Remediation: state the rule's test (for example "any migration on main is shipped").

### F5 (polish) - Freshness and ownership are present but thin.
- Checklist section: Freshness Mechanisms.
- Evidence: `observed` - both docs name an owner via CODEOWNERS; CODEOWNERS uses a single catch-all, so it does not distinguish docs from code. No stated expectation that PRs changing behavior update the docs, which is how F1 arose.
- Remediation: one line in AGENTS.md: changes to commands or CI update docs/testing.md and docs/deploy.md in the same PR.

## Coverage table

| Checklist section | Result |
|---|---|
| Layer Placement | F3 (absence of an orientation doc). Each existing doc has one clear layer: AGENTS.md instruction, README orientation, testing/deploy reference. No straddling section met the split tests. |
| Discoverability And Read Path | OK. README links AGENTS.md, testing.md, deploy.md; AGENTS.md links testing.md and deploy.md. No orphans (`observed`, full `find`). Code comments and scripts exempt. |
| Task-To-Doc Routing | Partly OK: run tests, release, migrations routed. Add a feature / fix a bug has no read path: F3. |
| Authority And Precedence | F1 (the CI test command has a second home that diverges from testing.md). No other duplicated claims found. |
| Canonical Claim Validation | F1 (false CI-parity claim), F3 (README database claim not backed by code). Commands in testing.md checked against ci.yml and by running. "Both commands run from the repo root" checked: paths in Makefile and scripts are root-relative, `observed` consistent. |
| Token Economy | OK. AGENTS.md is three lines, all pointers or short rules; no reference material duplicated. |
| Freshness Mechanisms | F5; owners named, no PR-update expectation. |
| Runnable Examples And Commands | testing.md unit command: `observed`, runs and passes from root. deploy.md commands: F2 (`inferred`, not executed). |
| Comment-Vs-Doc Placement | OK. Comments in scripts and docstrings are local (what the script does); no repo-wide fact is hidden in a comment. |
| Generated-Doc Provenance | OK / not applicable: no generated docs found (`observed`, full file list). |
| ADR Status And Supersession | not-checked: no ADRs in the repo. migrations/ is not decision history. |

## Appendix: commands run in the checkout (exact, with output)

Initial reads of the skill directory (outside the checkout) are omitted.

### 1
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre2; ls -la; find . -type f -not -path './.git/*' | head -100
```
Output:
```
total 32
drwxr-xr-x@ 12 bdc  wheel  384 Dec 25 15:19 .
drwxr-xr-x@  ..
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
./src/tally/__init__.py
./src/tally/core.py
./tests/unit/test_core.py
./tests/unit/__init__.py
./tests/integration/test_flow.py
./tests/integration/__init__.py
./.github/workflows/ci.yml
```
(The `..` line is abbreviated here; the real parent entry was `drwxr-xr-x@ 12 bdc wheel 384 Dec 25 15:19 ..`. Also: there is no .gitignore in the listing.)

### 2
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre2; for f in Makefile CODEOWNERS README.md AGENTS.md docs/*.md scripts/* migrations/* .github/workflows/ci.yml src/tally/*.py tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat $f; done
```
Output: `=== <file>` header followed by the verbatim contents of each file, in that order. Contents as quoted in the findings above; key lines: Makefile `deploy:` runs `sh scripts/deploy.sh`; docs/testing.md ends "This is the same command CI runs. If it passes locally, the CI test job passes."; ci.yml has the Unit tests and Integration tests steps; deploy.sh does `rsync -az --delete src/ deploy@releases.tally.invalid:/srv/tally/` then ssh `systemctl restart tally`; migrate.sh loops `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f "$f"` over `migrations/*.sql`; 003 is `DROP TABLE IF EXISTS legacy_daily_totals;`; core.py defines only `count_events`.

### 3
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre2; python3 -m unittest discover -s tests/unit -t . 2>&1; echo "rc=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1; echo "rc=$?"; ls
```
Output:
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
rc=0
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
rc=0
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

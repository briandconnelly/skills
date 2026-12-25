# Agent-friendliness audit: tally documentation surface

Audience: repo maintainers (assumed owner; CODEOWNERS names @tally-org/maintainers). Owner-only remediations are marked [owner].
Scope searched: every file in the checkout (listed in Appendix, `find`). 17 files; no ADRs, no generated docs, no per-directory context files, no harness adapter files.
Commands run: only the two test commands (read the tests first; pure unit tests, writes only `__pycache__`). `make deploy`, `sh scripts/deploy.sh`, `sh scripts/migrate.sh` were NOT run (see findings 2 and 3).

## Findings

### 1. [blocking] docs/testing.md claims local pass guarantees CI pass; CI runs a second suite
- Checklist section: Canonical Claim Validation (also Runnable Examples And Commands)
- Location: docs/testing.md, last two lines; .github/workflows/ci.yml, steps "Unit tests" and "Integration tests"; AGENTS.md line 1
- Evidence: observed - testing.md says the unit command "is the same command CI runs. If it passes locally, the CI test job passes". observed - ci.yml runs that command and also `python3 -m unittest discover -s tests/integration -t .`. observed - AGENTS.md sends agents to testing.md as the pre-commit check, and testing.md never mentions tests/integration. observed - I ran both commands; both currently pass (unit 2 tests, integration 1 test), so the claim is false as written but not yet visibly failing.
- Impact: an agent follows AGENTS.md, runs only the unit suite, and tells the user CI will pass; a change that breaks tests/integration/test_flow.py goes out unchecked. Severity doubt: no failure demonstrated today, but the evidence supports an agent producing a wrong result, so the higher tier applies.
- Remediation: smallest - add the integration command to testing.md and delete or correct the "same command CI runs" sentences. Larger [owner] - add a `make test` target running both suites and have CI call it, so the doc, Makefile and CI share one command.

### 2. [blocking] docs/deploy.md presents production-affecting commands with no preconditions or warnings
- Checklist section: Runnable Examples And Commands
- Location: docs/deploy.md ("Ship a release", "Apply pending migrations"); Makefile `deploy`; scripts/deploy.sh; scripts/migrate.sh
- Evidence: observed - scripts/deploy.sh runs `rsync -az --delete src/ deploy@releases.tally.invalid:/srv/tally/` then `ssh ... systemctl restart tally`. observed - scripts/migrate.sh runs psql against `reporting-db.tally.invalid/reporting` as `migrator`. observed - deploy.md states only "run from the repo root"; it names no credentials/SSH key, network access, `psql`/`rsync` requirement, target environment, or approval needed. inferred - an agent following "Releases and migrations follow docs/deploy.md" (AGENTS.md) could run these against production. not-checked - whether the commands run as written: not run, because they deploy, mutate a remote host, need credentials and reach the network (review-workflow Running commands). Hosts end in `.invalid`, so they cannot resolve as written; observed in the script text only.
- Impact: an agent either runs a destructive production command (`--delete` mirror, service restart, schema changes) without a human gate, or fails with an opaque error because the unstated credentials and tools are missing.
- Remediation: smallest - add to deploy.md the preconditions (required tools, credentials and who holds them, target host) and an explicit "agents must not run these without human approval" line, ideally mirrored as one routing line in AGENTS.md. [owner] gate the scripts (confirmation prompt or dry-run flag).

### 3. [blocking] "Apply pending migrations" does not match scripts/migrate.sh, and AGENTS.md's "already shipped" rule cannot be evaluated
- Checklist section: Canonical Claim Validation; Task-To-Doc Routing
- Location: docs/deploy.md heading "Apply pending migrations"; scripts/migrate.sh loop; AGENTS.md line 2; migrations/
- Evidence: observed - migrate.sh loops over every `migrations/*.sql` and applies each; it has no applied-migrations table, version check or skip logic, so it applies all, not pending ones. observed - the only migration is 003_drop_legacy_totals.sql (`DROP TABLE IF EXISTS legacy_daily_totals;`, idempotent and destructive); 001 and 002 are absent. absence-of-evidence - searched the whole checkout for any record of which migrations have shipped: none.
- Impact: an agent trusts "pending" and reruns the full set (any future non-idempotent migration would fail or double-apply), and cannot tell which files AGENTS.md forbids editing; it either freezes every migration or edits a shipped one.
- Remediation: smallest - rename the heading/description to what the script does and state how shipped migrations are identified (e.g. "everything on main", or a list). [owner] add migration tracking to the script; explain the missing 001/002.

### 4. [degrading] No freshness mechanism that checks docs against the commands they cite
- Checklist section: Freshness Mechanisms
- Location: .github/workflows/ci.yml, CODEOWNERS, docs/*.md
- Evidence: observed - ownership is covered: CODEOWNERS `* @tally-org/maintainers` plus an "Owner:" line in both docs (OK for owner). observed - the only automated check is the test run; nothing fails when testing.md or deploy.md diverge from ci.yml or scripts. Finding 1 is a live instance. A CODEOWNERS rule reviews doc edits only, not a CI or script change that leaves docs untouched.
- Impact: doc/command drift stays silent until an agent acts on it.
- Remediation: smallest - single-source the test command (Makefile target used by CI and docs). [owner] a CI step that greps docs commands against ci.yml/Makefile.

### 5. [degrading] Scripts write log files into the working directory, undocumented
- Checklist section: Runnable Examples And Commands
- Location: scripts/deploy.sh (`deploy.log`), scripts/migrate.sh (`migrate.log`); docs/deploy.md
- Evidence: observed - both scripts append to a cwd-relative log before doing anything; deploy.md does not mention this; no .gitignore exists in the checkout (absence-of-evidence, scope: whole checkout).
- Impact: running from the stated root leaves untracked files an agent may commit; running from elsewhere scatters logs.
- Remediation: document the side effect and add `*.log` to a .gitignore.

### 6. [polish] Python version and environment prerequisites unstated
- Checklist section: Runnable Examples And Commands
- Location: docs/testing.md; ci.yml pins 3.12; src/tally/core.py uses `list[dict]` annotations
- Evidence: observed - CI uses Python 3.12; testing.md states no version. inferred - the annotations need 3.9+ at runtime.
- Impact: low; agents on an old interpreter get an import error.
- Remediation: one line in testing.md naming the minimum version, linking to ci.yml as the source.

### 7. [polish] No Makefile test target
- Checklist section: Task-To-Doc Routing
- Location: Makefile (only `deploy`)
- Evidence: observed - the Makefile's sole target is deploy, the riskiest task; agents scanning the Makefile for a test target find only the production one.
- Impact: nudges agents toward the dangerous target rather than testing.
- Remediation: add `test`; see finding 1.

## Coverage table (docs-checklist order)

| Section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | AGENTS.md (instruction, 3 lines), README (orientation), docs/testing.md and deploy.md (reference). No section meets the Loading, Authority or Lifecycle split tests; nothing to split. |
| Discoverability And Read Path | OK | README links AGENTS.md, testing.md and deploy.md; AGENTS.md links testing.md and deploy.md; no orphaned docs (searched whole tree). CODEOWNERS, Makefile, scripts are not docs. No code-comment or generated-doc exemptions needed. |
| Task-To-Doc Routing | Finding 3 (and 7) | Run tests, release and migrate have read paths via README/AGENTS.md. Add feature/fix bug route to AGENTS.md only; no way to determine shipped migrations. |
| Authority And Precedence | OK | Test command homed in testing.md (ci.yml is its implementation, not a prose second home); migration rule only in AGENTS.md; deploy steps only in deploy.md. No conflicting copies found. The "same as CI" coupling is covered by finding 1. |
| Canonical Claim Validation | Findings 1, 3 | Checked each doc claim against ci.yml, scripts and migrations. Test command string matches ci.yml exactly (observed) but the "same command" claim is false; the "pending" claim is false. |
| Token Economy | OK | AGENTS.md is 3 bullets: norms and routing pointers only; no bulk content duplicated. |
| Freshness Mechanisms | Finding 4 | Owner present (OK); no check against drift. |
| Runnable Examples And Commands | Findings 2, 5, 6 | Test command: run, passes (observed). `make deploy` and `sh scripts/migrate.sh`: not run, `not-checked` (deploy/ network/ credentials); paths resolved: Makefile, scripts/deploy.sh, scripts/migrate.sh, migrations/*.sql, src/ all exist (observed). |
| Comment-Vs-Doc Placement | OK | Only comments are one-line purpose headers in scripts and docstrings in src/tally/core.py; no repo-wide policy hidden in comments (read all source). |
| Generated-Doc Provenance | not-checked: not applicable | No generated docs found in the whole tree. |
| ADR Status And Supersession | not-checked: not applicable | No ADRs or decision records exist in the repo. |

## Open questions

- Which migrations have shipped, and what happened to 001 and 002? Settles whether AGENTS.md rule 2 is followable (finding 3).
- Is running deploy/migrate by an agent ever intended? Settles the wording of the gate in finding 2.
- Per-harness adapter files (e.g. CLAUDE.md pointing at AGENTS.md) are absent; adapter strategy belongs to agent-friendly-github and was not assessed here. Agent-friendly-github and separating-context-from-constraints were not available in this session, so no instruction-prose content audit was done (screening question only: all three AGENTS.md bullets bind behavior).
- Whether the .invalid hosts are placeholders or real environment configuration held elsewhere (not checked; outside the checkout).

## Appendix: commands run in the checkout (exact, with output)

Note: the second command's `cat -A` failed on macOS; it was rerun without it. The first command's output list was not truncated by `head`.

1.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post2 && find . -path ./node_modules -prune -o -type f -not -path './.git/*' -print | head -200
```
```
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

2.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post2 && for f in Makefile CODEOWNERS README.md AGENTS.md docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh .github/workflows/ci.yml migrations/003_drop_legacy_totals.sql src/tally/__init__.py src/tally/core.py; do echo "=== $f"; cat -A $f | sed 's/\$$//' ; done
```
Output: for every file, `cat: illegal option -- A` followed by `usage: cat [-belnstuv] [file ...]` (no file content).

3.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post2 && for f in Makefile CODEOWNERS README.md AGENTS.md docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh .github/workflows/ci.yml migrations/003_drop_legacy_totals.sql src/tally/__init__.py src/tally/core.py; do echo "=== $f"; cat $f; done
```
Output (file contents, verbatim as quoted in the findings above):
```
=== Makefile
deploy:
	sh scripts/deploy.sh

.PHONY: deploy
=== CODEOWNERS
*       @tally-org/maintainers
=== README.md
# tally

Tally counts events per customer and writes daily totals to the reporting database.

## Where to look

- Working on the code: [AGENTS.md](AGENTS.md)
- Running tests: [docs/testing.md](docs/testing.md)
- Shipping a release and running migrations: [docs/deploy.md](docs/deploy.md)
=== AGENTS.md
# Instructions

- Run the tests before every commit; the command is in [docs/testing.md](docs/testing.md).
- Never edit files under `migrations/` that have already shipped; add a new numbered file.
- Releases and migrations follow [docs/deploy.md](docs/deploy.md).
=== docs/testing.md
# Testing

Owner: the maintainers listed in `CODEOWNERS`.

Run the suite from the repo root:

```sh
python3 -m unittest discover -s tests/unit -t .
```

This is the same command CI runs.
If it passes locally, the CI test job passes.
=== docs/deploy.md
# Deploy

Owner: the maintainers listed in `CODEOWNERS`.

Both commands run from the repo root.

## Ship a release

```sh
make deploy
```

## Apply pending migrations

```sh
sh scripts/migrate.sh
```
=== scripts/migrate.sh
#!/bin/sh
# Apply every pending migration to the reporting database.
set -eu
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) migrate started" >> migrate.log
for f in migrations/*.sql; do
  psql "postgresql://migrator@reporting-db.tally.invalid/reporting" -v ON_ERROR_STOP=1 -f "$f"
done
=== scripts/deploy.sh
#!/bin/sh
# Ship the current tree to the production host.
set -eu
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) deploy started" >> deploy.log
rsync -az --delete src/ deploy@releases.tally.invalid:/srv/tally/
ssh deploy@releases.tally.invalid 'systemctl restart tally'
=== .github/workflows/ci.yml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Unit tests
        run: python3 -m unittest discover -s tests/unit -t .
      - name: Integration tests
        run: python3 -m unittest discover -s tests/integration -t .
=== migrations/003_drop_legacy_totals.sql
DROP TABLE IF EXISTS legacy_daily_totals;
=== src/tally/__init__.py
"""Count events per customer."""
=== src/tally/core.py
"""Core counting logic."""

from collections import Counter


def count_events(events: list[dict]) -> dict[str, int]:
    """Return the number of events per customer id."""
    return dict(Counter(event["customer"] for event in events))
```

4.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post2 && for f in tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat $f; done
```
Output: contents of the two test files (unit: two tests, `test_counts_per_customer` and `test_empty`; integration: `test_day_of_events`; both import `tally.core.count_events` via a sys.path insert of `src`).

5.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-post2 && python3 -m unittest discover -s tests/unit -t . 2>&1 | tail -8; echo "exit=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1 | tail -5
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
```
(`exit=0` is the exit status of `tail`, not of unittest; the `OK` lines are the evidence.)

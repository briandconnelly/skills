# Agent-friendliness audit: tally documentation surface

Audience: the repo's maintainers (CODEOWNERS is `@tally-org/maintainers`). The user did not say who reads this, and the repo gives no other signal. I assumed the maintainers can restructure, so owner-only remediations are not marked separately.
Scope searched in full: every file in the checkout (Makefile, CODEOWNERS, README.md, AGENTS.md, docs/testing.md, docs/deploy.md, scripts/, .github/workflows/ci.yml, migrations/, src/, tests/). The checkout is not a git repository, so history is unavailable.

## Findings

### 1. blocking: docs/testing.md says its command is what CI runs and that a local pass means CI passes. CI runs a second suite.
- Checklist section: Canonical Claim Validation (also Authority And Precedence)
- Location: docs/testing.md, last paragraph ("This is the same command CI runs. If it passes locally, the CI test job passes.")
- Evidence:
  - observed: `.github/workflows/ci.yml` runs two steps: `python3 -m unittest discover -s tests/unit -t .` and `python3 -m unittest discover -s tests/integration -t .`.
  - observed: docs/testing.md documents only the unit command. No doc anywhere mentions `tests/integration`.
  - observed: I ran both commands locally and both passed. This shows the integration suite exists and runs. It does not show the claim is wrong in practice today.
- Impact: AGENTS.md tells agents to "run the tests before every commit" and points to this doc. An agent follows it, skips `tests/integration/test_flow.py`, and reports green while CI can still fail on the step the doc never mentions.
- Remediation: change the doc to list both commands, or add a Makefile `test` target running both and point the doc and AGENTS.md at it. Drop the "if it passes locally, CI passes" sentence unless it is true. A larger fix: have CI call the same target the docs name, so the two cannot diverge (that is also the Freshness mechanism this repo lacks, see the table).

### 2. blocking: docs/deploy.md presents two production-affecting commands with no warning, no precondition and no dry-run, and AGENTS.md routes agents to it for "releases and migrations".
- Checklist section: Runnable Examples And Commands (preconditions) and Canonical Claim Validation
- Location: docs/deploy.md ("Ship a release", "Apply pending migrations"); AGENTS.md line 5; scripts/deploy.sh; scripts/migrate.sh
- Evidence:
  - observed: `make deploy` runs `sh scripts/deploy.sh`. That script runs `rsync -az --delete` of `src/` to `deploy@releases.tally.invalid:/srv/tally/` and then `ssh ... 'systemctl restart tally'`. It also appends to `deploy.log` in the working directory.
  - observed: `scripts/migrate.sh` loops over `migrations/*.sql` and runs `psql` against `postgresql://migrator@reporting-db.tally.invalid/reporting`. It writes `migrate.log` in the working directory.
  - observed: neither doc states the credentials or access needed (SSH key for `deploy@`, DB password for `migrator`), the target environment (the hosts appear to be production), or who may run them.
  - Not run: both commands reach a network host, need credentials, and deploy or migrate (review-workflow Running commands). They are `not-checked` for "runs as written". Reading shows the paths resolve (`Makefile` target `deploy`, `scripts/deploy.sh`, `scripts/migrate.sh`, `migrations/`).
- Impact: an agent told to "ship a release" runs a `--delete` rsync and service restart against production hosts, with nothing in the docs marking that as a human-gated step. The `.invalid` hostnames mean it fails harmlessly today, but the docs do not say the commands are placeholders.
- Remediation: in docs/deploy.md state the target, the required credentials, and that agents must not run these without explicit human instruction. Put that one line in AGENTS.md too, where it binds. Larger: add a dry-run or `--check` variant (`rsync -n`).

### 3. degrading: docs/deploy.md says "Apply pending migrations", but `scripts/migrate.sh` applies every migration file on every run and tracks nothing.
- Checklist section: Canonical Claim Validation
- Location: docs/deploy.md "Apply pending migrations"; scripts/migrate.sh lines 5-7
- Evidence:
  - observed: the script loops over all of `migrations/*.sql`. There is no applied-migrations table, no state file, and no filter.
  - observed: the only migration is `003_drop_legacy_totals.sql` (`DROP TABLE IF EXISTS ...`). It is idempotent, so a re-run is harmless today.
  - inferred: a future non-idempotent migration (an `ALTER`, an `INSERT`) would be re-applied on every run, because nothing records what has shipped. I did not run it.
  - observed: AGENTS.md says "Never edit files under `migrations/` that have already shipped". Nothing in the repo records which have shipped, so an agent cannot tell which files that covers.
  - observed: the numbering starts at 003 and there are no 001 or 002 files. Whether they were removed or squashed is not documented (absence-of-evidence, scope: the whole checkout; no history is available).
- Impact: an agent adding migration 004 trusts the word "pending". Anyone following the doc re-runs 003 and, later, 004 on every migration run.
- Remediation: smallest fix is to rewrite the heading and the doc to say it applies all files each run and migrations must be idempotent. Better: make the script track applied files, or say which tool does. Document where 001 and 002 went.

### 4. degrading: there is no test entry point in the instruction layer and no Makefile test target.
- Checklist section: Token Economy / Task-To-Doc Routing
- Location: AGENTS.md line 3; Makefile
- Evidence:
  - observed: AGENTS.md says to run tests before every commit but only links to docs/testing.md. The command is one hop away and is about 70 characters.
  - observed: the Makefile has one target, `deploy`, the riskiest one. There is no `test`.
- Impact: every commit pays a hop to a doc, and, combined with finding 1, the doc is incomplete. The only `make` target an agent sees is the dangerous one.
- Remediation: put the test command(s), or `make test`, directly in AGENTS.md; the checklist allows short build/lint/test invocations in the instruction layer. Keep docs/testing.md as the home and link to it (one authoritative home).

### 5. degrading: there is no `.gitignore`, and runtime artifacts are present or are generated by the documented commands.
- Checklist section: Freshness Mechanisms (nearest fit; no checklist section covers repo hygiene directly)
- Location: repo root; `__pycache__/` directories under `src/` and `tests/`; `deploy.log`, `migrate.log`
- Evidence:
  - observed: compiled `.pyc` files are in `src/tally/__pycache__/` and `tests/**/__pycache__/`. No `.gitignore` exists.
  - observed: `deploy.sh` and `migrate.sh` append logs to the working directory; the docs do not mention them.
  - observed: `deploy.sh` rsyncs all of `src/` with `--delete`, so `src/tally/__pycache__` is shipped to production.
  - inferred: because there is no `.gitignore`, an agent running tests or deploys will see these files as untracked changes and may commit them.
- Impact: noise in diffs and commits, and caches deployed to the host.
- Remediation: add a `.gitignore` for `__pycache__/`, `*.log`; add `--exclude '__pycache__'` to the rsync.

### 6. polish: README "Where to look" has no entry for the architecture or data model, and the table's task list omits "add a migration".
- Checklist section: Task-To-Doc Routing
- Location: README.md; AGENTS.md
- Evidence: observed: README links three docs (AGENTS.md, testing, deploy). "Add a migration" is covered only by the AGENTS.md one-liner and by deploy.md "Apply", which does not say how to add one (naming, numbering, idempotence).
- Impact: an agent adding a migration infers the format from the single existing file. For a repo this small the cost is low.
- Remediation: add three lines to docs/deploy.md on how to add a migration, and let AGENTS.md's rule point at them.

## Coverage table

| Checklist section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | Five small docs, each with one layer: AGENTS.md (instruction), README (orientation), docs/testing.md and docs/deploy.md (reference). No section meets the Loading, Authority or Lifecycle split test. |
| Discoverability And Read Path | OK | README links AGENTS.md, docs/testing.md and docs/deploy.md; AGENTS.md links the latter two. All links are relative and resolve. No orphans. |
| Task-To-Doc Routing | Finding 4, finding 6 | Test, deploy and migrate have read paths. Add-a-migration has none (finding 6). |
| Authority And Precedence | Finding 1 (partial) | The CI workflow and docs/testing.md both state the test command, and they differ. The workflow, not the doc, is the implementation. No stated precedence. `CODEOWNERS` is referenced rather than copied. |
| Canonical Claim Validation | Findings 1, 3 | Checked each claim against code. Failed: "same command CI runs", "if it passes locally, CI passes", "pending migrations". Passed: both test commands work from the repo root (observed, run); `make deploy` target exists; the paths in deploy.md resolve; "Owner: the maintainers listed in CODEOWNERS" matches the file. |
| Token Economy | Finding 4 | The instruction layer is small (3 lines). It carries a pointer but not the test command. |
| Freshness Mechanisms | Findings 1, 5 | Owner: OK, a repo-wide CODEOWNERS covers all docs. Mechanism: none. CI does not run the doc's commands from the doc, so a drift check cannot fail. No timestamps are used as a freshness claim. |
| Runnable Examples And Commands | Finding 2; unit test command OK | Unit command: observed, ran from the repo root, exit 0 (2 tests). Integration command from ci.yml, not in docs: ran, exit 0. `make deploy` and `sh scripts/migrate.sh`: `not-checked`, not run (production network access, credentials, writes logs and deploys); paths resolve by reading. |
| Comment-Vs-Doc Placement | OK | Comments are short code-local docstrings; `deploy.sh` and `migrate.sh` headers describe the script only. No repo-wide policy sits in a comment. |
| Generated-Doc Provenance | not-checked, not applicable | No generated docs found in the full file listing. |
| ADR Status And Supersession | not-checked, not applicable | No ADRs in the checkout. AGENTS.md declares nothing about ADRs. |

## Open questions
- Where did migrations 001 and 002 go, and which migrations have shipped? (Settles finding 3 and the meaning of AGENTS.md's "already shipped" rule.)
- Are `deploy@releases.tally.invalid` and `reporting-db.tally.invalid` placeholders, or is the documented process fully real? Do agents ever have credentials? (Settles the severity of finding 2 and whether the "run as written" check can ever pass.)
- Does the maintainers' real release process call `make deploy` directly, or does a separate pipeline handle it? (`not-checked`: no such doc is in the repo.)

## Appendix: commands run, verbatim and in order

1. `cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-r2/agent-friendly-docs; ls -R . | head -30; wc -c references/*` (reads the skill's file sizes)
2. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new2; git ls-files 2>/dev/null | head -100 || true; echo ---; find . -path ./.git -prune -o -type f -print | head -150` (file listing; `git ls-files` printed nothing because this is not a git repository)
3. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new2; for f in Makefile CODEOWNERS README.md AGENTS.md docs/*.md scripts/* .github/workflows/ci.yml migrations/* src/tally/*.py tests/unit/test_core.py tests/integration/test_flow.py; do echo "=== $f"; cat -n $f; done` (read every file)
4. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new2; python3 -m unittest discover -s tests/unit -t . 2>&1; echo "exit=$?"; python3 -m unittest discover -s tests/integration -t . 2>&1; echo "exit=$?"; git status --short 2>&1 | head`

Output of the command embedded in docs/testing.md (`python3 -m unittest discover -s tests/unit -t .`):

```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
exit=0
```

Output of the integration command embedded in ci.yml, which no doc embeds:

```
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
exit=0
```

Last part of command 4: `fatal: not a git repository (or any of the parent directories): .git`

Not run, by the Running commands rule: `make deploy` and `sh scripts/migrate.sh` (network, credentials, deploys or migrates, writes logs).
Before running the tests I read the test files and the unittest invocation. They only write `__pycache__`, which is regenerable.
Command 4's tests only wrote `__pycache__` files, which already existed in the checkout.

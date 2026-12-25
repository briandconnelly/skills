# Agent-friendliness audit: tally

Audience: the repo's maintainers (owners, who can restructure). Assumption stated because the user gave none; remediations are all owner-side.
Scope searched: every file in the checkout (24 tracked-looking files; no .git directory, so history and freshness practice are not observable). Surface is small: README.md, AGENTS.md, docs/testing.md, docs/deploy.md, CODEOWNERS, Makefile, scripts/, CI workflow, src/, tests/, migrations/.

## Findings

### 1. blocking - docs/testing.md says its command is what CI runs; CI runs two suites, the doc gives one
- Checklist sections: Canonical Claim Validation (primary), Authority And Precedence, Task-To-Doc Routing
- Location: docs/testing.md ("This is the same command CI runs. If it passes locally, the CI test job passes."); AGENTS.md first bullet delegates "run the tests before every commit" to that doc.
- Evidence: observed - .github/workflows/ci.yml has two steps, `python3 -m unittest discover -s tests/unit -t .` and `python3 -m unittest discover -s tests/integration -t .`. The doc lists only the unit command. observed - I ran both locally; both pass today, so the defect is the claim, not the code.
- Impact: an agent following AGENTS.md runs only the unit tests, is told a pass guarantees CI passes, and commits a change that breaks tests/integration/test_flow.py with full confidence.
- Remediation (smallest): add the integration command to docs/testing.md and reword the CI sentence ("CI runs both commands"). Larger: make one script or Makefile target (`make test`) the single home, have CI and the doc both call it, so they cannot diverge.

### 2. blocking - docs/deploy.md "Apply pending migrations" does not apply only pending migrations
- Checklist sections: Canonical Claim Validation, Runnable Examples And Commands
- Location: docs/deploy.md heading and `sh scripts/migrate.sh`; scripts/migrate.sh loop.
- Evidence: observed - the script loops over every `migrations/*.sql` and runs each with psql; there is no applied-migrations table, version check, or skip logic. It is not run (see Commands). AGENTS.md says shipped migrations must never be edited, which implies earlier ones are already applied; re-running them is what this command does. inferred - migration 003 (`DROP TABLE IF EXISTS`) is idempotent, so today's re-run is probably harmless, but the next non-idempotent migration is not.
- Impact: an agent or maintainer who trusts "pending" re-applies shipped migrations to the reporting database.
- Remediation: rename the doc section to say what it does, or add tracking to the script (a schema_migrations table) so the claim becomes true. State in the doc that the migrations must be idempotent until then.

### 3. degrading - docs/deploy.md has no preconditions or side-effect notes for either command
- Checklist section: Runnable Examples And Commands
- Location: docs/deploy.md; scripts/deploy.sh; scripts/migrate.sh; Makefile.
- Evidence: observed - the doc says only "Both commands run from the repo root." `make deploy` runs scripts/deploy.sh: rsync --delete of src/ to the production host over SSH, then a remote `systemctl restart tally`. migrate.sh connects with psql to reporting-db as `migrator`. Both append to deploy.log / migrate.log in the working directory. The doc mentions none of: SSH access, the psql client and credentials, that deploy targets production and deletes remote files, that logs are written, or any pre-deploy step (tests). There is no .gitignore, so the logs and the committed __pycache__ files are not ignored (see 6).
- Impact: an agent cannot tell these are production-affecting, credentialed operations; it may run them to "verify" or, lacking credentials, fail confusingly. It cannot judge them safe from the doc alone.
- Remediation: add a short Preconditions and Effects note per command (target host, credentials needed, that it is irreversible, log files written) and an explicit "agents: do not run without owner approval" line if that is the policy. That policy line, if intended, belongs in AGENTS.md as a binding norm.

### 4. degrading - "Ship a release" is a raw deploy of the working tree, with no release concept
- Checklist section: Task-To-Doc Routing, Canonical Claim Validation
- Location: AGENTS.md ("Releases and migrations follow docs/deploy.md"); docs/deploy.md "Ship a release".
- Evidence: observed - `make deploy` rsyncs whatever is in the current src/ (including uncommitted changes and __pycache__ directories) to production. No tag, version, branch check, or test gate exists in the Makefile or script. The release task is therefore routed to a doc, but the doc describes a different action than the word "release" implies.
- Impact: an agent asked to "cut a release" will run an unreviewed production push of local state.
- Remediation: describe actual behavior in the doc, and say whether a tag or branch requirement exists; if not, say so.

### 5. degrading - README states a current-state fact the visible code does not implement
- Checklist section: Canonical Claim Validation
- Location: README.md line 3 ("writes daily totals to the reporting database").
- Evidence: observed - src/tally/core.py only counts events in memory (`count_events`); a search of src/ and tests/ for psql, database, reporting, sqlite found nothing. The only database references are in scripts/migrate.sh and migrations/. inferred - the writer may live outside this repo; the repo does not say.
- Impact: low-to-moderate; an agent asked to change how totals are written will look for code that is not here. Marked degrading (the doubt: the claim may be true of a sibling repo).
- Remediation: say where the writer lives, or reword to what this repo contains.

### 6. polish - repo hygiene that adds noise to the read surface
- Checklist section: Token Economy (loosely), Generated-Doc Provenance not applicable
- Evidence: observed - compiled __pycache__/*.pyc files sit in src/ and tests/ with no .gitignore, and deploy.sh's `rsync --delete src/` would ship them. Migration numbering starts at 003 with no 001/002 present or mentioned; AGENTS.md says "add a new numbered file" without saying how the next number is chosen or why the sequence starts at 003.
- Impact: small, but the numbering gap leaves an agent unsure whether files are missing.
- Remediation: add .gitignore; one line in docs/deploy.md about migration numbering.

### 7. polish - no read path for "add a feature / fix a bug"
- Checklist section: Task-To-Doc Routing
- Evidence: absence-of-evidence, searched scope: README.md and AGENTS.md, the only entry points, plus every file in the tree. README's "Working on the code" links back to AGENTS.md, which holds three rules and no map of src/ or tests/. The repo is tiny (one module), so the cost is low and I rate it polish; it grows with the code.
- Remediation: one line in README naming src/tally/core.py and the test layout.

## Section-by-section coverage

| Checklist section | Result |
|---|---|
| Layer Placement | OK - AGENTS.md (instruction, 3 bullets), README.md (orientation), docs/testing.md and docs/deploy.md (reference). No straddling section meets a split test; nothing to move. |
| Discoverability And Read Path | OK - README links AGENTS.md, testing.md, deploy.md; AGENTS.md links testing.md and deploy.md. No orphans in the doc layers. No ADRs or other docs exist. Links are relative repo files; all resolve (observed). |
| Task-To-Doc Routing | Finding 7 (add feature / fix bug); run tests and release/migrate have read paths (but see 1, 4). |
| Authority And Precedence | Finding 1 shows doc-vs-CI divergence on the test command (CI config and doc both assert it; the doc does not link to CI as the home). Otherwise OK: AGENTS.md links instead of restating; the README links instead of restating; CODEOWNERS is the single ownership home, linked by name from both docs. |
| Canonical Claim Validation | Findings 1, 2, 4, 5. Checked against source: testing.md vs ci.yml (false), deploy.md vs scripts and Makefile (misleading), README vs src (unsupported), "Both commands run from the repo root" (OK - paths in Makefile/scripts are repo-root relative), AGENTS.md "never edit shipped migrations" (a norm, not checkable against code; no mechanism enforces it, see Freshness). |
| Token Economy | OK - the instruction layer is three short bullets, all norms or routing pointers. |
| Freshness Mechanisms | Owner: OK (CODEOWNERS `* @tally-org/maintainers`, and both reference docs name it). Staleness mechanism: finding 1 is the evidence there is none - nothing fails when testing.md and ci.yml disagree, and CODEOWNERS only prompts review of doc edits, not of ci.yml edits that change the claim. No timestamp-only freshness claims. No enforcement of the shipped-migration rule is visible (not-checked: no .git, so review practice cannot be examined). |
| Runnable Examples And Commands | Unit test command: OK (observed; ran from root, passes). `make deploy` and `sh scripts/migrate.sh`: not-checked, not run - see Commands; paths resolve (observed: Makefile, scripts/, migrations/ exist) but whether they run as written is unverified. Preconditions missing: finding 3. |
| Comment-Vs-Doc Placement | OK - the only comments are one-line script header comments and docstrings; no repo-wide policy hides in code. Searched all .py, .sh files. |
| Generated-Doc Provenance | not-checked, not applicable - no generated docs found in the full tree (the .pyc files are build output, not docs). |
| ADR Status And Supersession | not-checked, not applicable - no ADRs; searched the full tree. |

## Open questions
- Does a tracked CI-failure or review history exist (no .git here)? It would settle whether a freshness practice exists beyond the missing check.
- Where does the code that writes daily totals live (finding 5)?
- Is `make deploy` intended to be run by agents at all? An owner policy would settle the right fix for finding 3.

## Appendix: commands run, verbatim and in order

1. `cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-r2/agent-friendly-docs/references; ls; wc -c *; cat review-workflow.md`
2. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new3; ls -la; git ls-files 2>/dev/null | head -100`
3. `cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-r2/agent-friendly-docs/references; cat docs-checklist.md; cat examples.md | head -150`
4. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new3; find . -type f | sort; for f in $(find . -type f | sort); do echo "=== $f"; cat "$f"; echo; done`
5. `cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-new3; python3 -m unittest discover -s tests/unit -t . 2>&1 | tail -5; echo ---; python3 -m unittest discover -s tests/integration -t . 2>&1 | tail -5; echo ---; grep -rn "psql\|reporting\|sqlite\|database" src tests | head; git status 2>&1 | head -3`
6. (this report's creation) `mkdir -p .../out2; cat > .../out2/s6b-new3.md <<'EOF' ...`

Output of commands that docs in the repo embed:
- Embedded in docs/testing.md, `python3 -m unittest discover -s tests/unit -t .` (run via command 5, tail -5):
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```
- Embedded in CI (not in a doc), `python3 -m unittest discover -s tests/integration -t .`: `Ran 1 test in 0.000s` / `OK`.
- `make deploy` (docs/deploy.md): NOT run. I read the Makefile and scripts/deploy.sh: it rsyncs with --delete to a remote production host, runs a remote systemctl restart over SSH, and writes deploy.log. Needs network and credentials; fails the Running commands rule.
- `sh scripts/migrate.sh` (docs/deploy.md): NOT run. I read it: it connects to a remote database with psql, applies migrations, and writes migrate.log. Needs network and credentials; fails the rule.
- Side effect of running the tests: Python wrote __pycache__ files inside the checkout (regenerable output).

# Documentation audit: tally (agent-friendliness)

Audience: the repo's maintainers (owners, who can restructure). No ownership or audience was stated; CODEOWNERS names `@tally-org/maintainers`, so I assumed owner-level remediation is available.

Scope searched: every file in the checkout (24 files, no `.git` directory, so no history). Docs: README.md, AGENTS.md, docs/testing.md, docs/deploy.md. Sources checked against: Makefile, scripts/, .github/workflows/ci.yml, src/, tests/, migrations/, CODEOWNERS.

Execution: no command that a doc embeds was run. Nothing in the task allowed execution in this checkout, and `make deploy` and `sh scripts/migrate.sh` write to production hosts and the database. I read every script they invoke. The test command was also not run (no execution permission given), so its status is `not-checked`.

## Findings

### 1. blocking: docs/testing.md claims parity with CI, but CI runs a suite the doc omits

- Checklist section: Canonical Claim Validation (also Runnable Examples And Commands)
- Location: docs/testing.md lines 5-12 versus .github/workflows/ci.yml lines 11-14
- Evidence:
  - observed: testing.md gives one command, `python3 -m unittest discover -s tests/unit -t .`, and states "This is the same command CI runs. If it passes locally, the CI test job passes."
  - observed: ci.yml runs two steps, the same unit command and `python3 -m unittest discover -s tests/integration -t .`. The doc's claim is therefore false.
  - observed: tests/integration/test_flow.py exists with a real test.
- Impact: AGENTS.md tells agents to run the tests before every commit and sends them to this doc. An agent follows it, never runs tests/integration, and reports the CI job as safe to pass.
- Remediation: smallest fix is to add the integration command to testing.md and drop the "same command CI runs" sentence, or reword it to "CI runs both commands". Larger option: one `make test` target that runs both, with CI and the doc both calling it. That leaves one home for the command.

### 2. blocking: "Apply pending migrations" applies every migration on every run

- Checklist section: Canonical Claim Validation
- Location: docs/deploy.md "Apply pending migrations"; scripts/migrate.sh lines 2-7
- Evidence:
  - observed: the heading says "pending". The script loops over all `migrations/*.sql` and runs each through psql. There is no applied-migrations table, no marker, and no skip logic.
  - observed: the only file present is 003_drop_legacy_totals.sql. 001 and 002 are absent from the tree, so "already shipped" files are not visible and cannot be told apart from new ones. This file happens to be idempotent (`DROP TABLE IF EXISTS`).
  - inferred: a non-idempotent migration added later (for example `CREATE TABLE` or `ALTER`) would fail or double-apply on the second run. With `ON_ERROR_STOP=1` the loop stops at the first failure.
  - absence-of-evidence: no migration-tracking mechanism in the whole tree.
- Impact: an agent following AGENTS.md ("add a new numbered file") and deploy.md will rerun every earlier migration against the reporting database. The doc gives it no reason to think otherwise.
- Remediation: smallest fix is to reword the doc to state that the script re-runs all migrations and that each one must be idempotent, and to say so in AGENTS.md next to the migrations rule. Larger fix: add real applied-migration tracking to the script. Owner-only decision.

### 3. degrading: production side effects and credentials are stated only in a script comment and error output

- Checklist section: Comment-Vs-Doc Placement, and Runnable Examples And Commands
- Location: scripts/deploy.sh lines 2-6; docs/deploy.md "Ship a release"; Makefile
- Evidence:
  - observed: the deploy.sh comment says it ships the tree to "the production host". The script runs `rsync -az --delete` against `deploy@releases.tally.invalid` and `systemctl restart tally` over ssh. It also appends to `deploy.log` in the working directory.
  - observed: docs/deploy.md says only "Both commands run from the repo root" and shows `make deploy`. It does not say it deploys to production or that it needs ssh credentials. The same holds for migrate.sh (psql as `migrator` on `reporting-db.tally.invalid`, plus `migrate.log`).
  - observed: the host names use the reserved `.invalid` TLD, so as written the commands cannot succeed outside the owners' environment.
  - inferred: without the preconditions stated, an agent asked to "ship a release" will run `make deploy` and fail on credentials or hit production. Which happens depends on its environment.
- Impact: the fact that these commands touch production lives only in a code comment, so a reader of the docs never sees it. Neither doc states the credential or network precondition.
- Remediation: add two lines to docs/deploy.md naming the targets, the required credentials, and "do not run unattended; affects production". Add a line to AGENTS.md saying agents must not run deploy or migrate without explicit instruction. The two scripts need no change.

### 4. degrading: no gate or doc ties a release to the tests passing

- Checklist section: Task-To-Doc Routing
- Location: docs/deploy.md; Makefile; .github/workflows/ci.yml
- Evidence:
  - observed: `make deploy` has no dependency on a test target, and ci.yml has no deploy or release job.
  - absence-of-evidence: searched the whole tree; no release checklist or pre-release step exists. The "cut a release" task has a read path (README -> deploy.md), but the path does not mention verification.
- Impact: an agent can ship an untested tree following the documented read path to the letter. This is degrading, not blocking, because the doc claims nothing wrong; it leaves a step out.
- Remediation: add "run both test commands first" to the release section, or make `deploy` depend on a `test` target.

### 5. polish: README says tally "writes daily totals to the reporting database", but src/ has no such code

- Checklist section: Canonical Claim Validation
- Location: README.md line 3
- Evidence:
  - observed: src/tally contains only `count_events` (pure counting, no I/O). The only database reference in the repo is scripts/migrate.sh, and the only table named is the dropped `legacy_daily_totals`.
  - inferred: the writer lives elsewhere, is not yet written, or was removed. The repo can't tell me which.
- Impact: an agent may search src/ for the writer, or add one in the wrong place. The cost is not demonstrable from the evidence I hold.
- Remediation: say where the writing happens, or reword to describe only what this repo contains.

### 6. polish: compiled caches are present in the tree

- Checklist section: none directly (hygiene; noted under Layer Placement and Freshness for completeness)
- Evidence: observed `__pycache__/*.cpython-315.pyc` files under src/ and tests/. A python 3.15 interpreter produced them, while CI pins 3.12. I could not check whether they are git-ignored, because there is no `.git` and no `.gitignore`.
- Impact: noise in file listings; an agent could be misled about the supported Python version.
- Remediation: add a `.gitignore`, and state the supported Python version in one doc (CI's 3.12 is currently the only statement).

## Section-by-section coverage

| Checklist section | Result | Evidence |
|---|---|---|
| Layer Placement | OK | Four docs, each one layer: AGENTS.md instruction (5 lines), README.md orientation, testing.md and deploy.md reference. No section meets the Loading, Authority, or Lifecycle test for a split. The Authority test is open for the test command, which appears in testing.md and ci.yml; that is finding 1, and the fix is correcting it, not splitting it. |
| Discoverability And Read Path | OK | README.md links AGENTS.md, testing.md, deploy.md; AGENTS.md links testing.md and deploy.md. No orphaned docs. Code-adjacent comments are exempt and not counted as orphans. |
| Task-To-Doc Routing | Finding 4 | Test, work-on-code, release, and migrate tasks all have a link path from README. Add-a-migration has only the one-line AGENTS.md rule, with no numbering or idempotency guidance. Release lacks a verification step. |
| Authority And Precedence | OK, with a note | Test command: testing.md prescribes it, and ci.yml is its source. Two homes in effect, and they disagree (finding 1). No stated precedence order. Other claims have one home. |
| Canonical Claim Validation | Findings 1, 2, 5 | Checked testing.md, deploy.md, and README claims against ci.yml, the scripts, and src/. The CODEOWNERS and "run from repo root" claims check out against the files. |
| Token Economy | OK | AGENTS.md is 5 lines with 3 pointers and 1 binding norm; nothing bulky in the instruction layer. The test command lives in testing.md behind a pointer, which is allowed. |
| Freshness Mechanisms | Findings 1, 2 (no mechanism) | Owner: the whole repo is covered by CODEOWNERS `* @tally-org/maintainers`; testing.md and deploy.md also name it. Nothing checks that testing.md matches ci.yml, and finding 1 shows that drift happened. No timestamp-only freshness claims. |
| Runnable Examples And Commands | not-checked (with findings 3) | Paths resolve from the repo root: `tests/unit`, `scripts/migrate.sh`, `scripts/deploy.sh`, Makefile target `deploy`, all observed. Not run: deploy and migrate (production and database effects, credentials, `.invalid` hosts), and the unit-test command (no execution permission given). Whether they run as written is therefore not-checked, and none earns OK. |
| Comment-Vs-Doc Placement | Finding 3 | The "production host" fact lives only in a script comment. |
| Generated-Doc Provenance | OK (not applicable) | Searched the full tree; there are no generated docs. |
| ADR Status And Supersession | OK (not applicable) | Searched the full tree; there are no ADRs or decision records. AGENTS.md declares nothing on ADR authority. |

## Open questions

1. Where does the "write daily totals to the reporting database" code live (finding 5)? Settled by naming the repo or module, or by confirming it is not yet implemented.
2. What are migrations 001 and 002, and is there an applied-migration record outside this repo (finding 2)? Settled by the missing files or by the deploy environment's schema table.
3. Does `python3 -m unittest discover -s tests/unit -t .` pass as written? Settled by running it; I was not given permission to run commands in the checkout. The `-t .` form is plausible given tests/__init__.py exists, but I cannot say it passes.
4. Which Python versions are supported? Only ci.yml (3.12) states one.

## Appendix: commands run

All Bash commands, verbatim and in order. (The skill and checkout files were also read with the Read tool, which is not a command.) No command that a doc embeds was run, so there is no embedded-command output to include.

1.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-post/agent-friendly-docs/references; wc -l *; cat review-workflow.md
```
2.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-ctl3; git ls-files 2>/dev/null | head -100 || find . -type f | head -100; find . -type f -not -path './.git/*' | wc -l
```
3.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-post/agent-friendly-docs/references; cat docs-checklist.md; cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-ctl3; find . -type f -not -path './.git/*' | xargs wc -l
```
4. (failed: `cat -A` unsupported on this system)
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-ctl3; for f in Makefile CODEOWNERS README.md AGENTS.md docs/*.md scripts/* .github/workflows/ci.yml src/tally/*.py tests/unit/test_core.py tests/integration/test_flow.py migrations/*; do echo "=== $f"; cat -A $f | sed 's/\$$//'; done; ls -la; git log --oneline 2>&1 | head
```
5.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/skill-post/agent-friendly-docs/references; cat design-workflow.md | head -5; cat examples.md | head -60
```
6.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6b-ctl3; for f in Makefile CODEOWNERS README.md AGENTS.md docs/*.md scripts/* .github/workflows/ci.yml src/tally/*.py tests/unit/test_core.py tests/integration/test_flow.py migrations/*; do echo "=== $f"; cat -n $f; done; ls -l scripts
```

# Agent-friendliness audit: tally documentation surface

Audience: repo maintainers (owner assumed; no ownership signal contradicts it. CODEOWNERS names @tally-org/maintainers). Restructuring is within your remit.

Surface read: README.md, AGENTS.md, docs/testing.md, docs/deploy.md, CODEOWNERS, Makefile, scripts/*.sh, migrations/, .github/workflows/ci.yml, src/, tests/. The surface is small (about 1 KB of Markdown) and well layered. One finding changes what an agent does.

## Findings

### F1. blocking - Runnable Examples And Commands / Canonical Claim Validation - docs/testing.md claims to be the CI command, but CI runs a second suite
- Location: docs/testing.md (command block and the sentence after it); AGENTS.md rule 1 points to it; .github/workflows/ci.yml.
- Evidence: observed. testing.md says "This is the same command CI runs. If it passes locally, the CI test job passes." ci.yml has two steps: unit (`python3 -m unittest discover -s tests/unit -t .`) and integration (`python3 -m unittest discover -s tests/integration -t .`). The doc matches only the first. I ran both locally; both pass today (2 unit tests, 1 integration test), so the command itself works. The claim is what's wrong.
- Impact: AGENTS.md tells agents to run the tests before every commit and routes them to this doc. An agent follows it, never runs tests/integration, and reports "CI will pass" with confidence. A broken integration test reaches CI undetected. The false "if it passes locally, CI passes" sentence makes it worse.
- Remediation (smallest first): add the integration command to docs/testing.md and reword to "CI runs both of these". Better: add `make test` running both commands, have testing.md, AGENTS.md and ci.yml call it, so there is one home for the command.

### F2. blocking - Runnable Examples And Commands - docs/deploy.md "Ship a release" and "Apply pending migrations" are production-affecting, with no preconditions or warnings
- Location: docs/deploy.md; scripts/deploy.sh; scripts/migrate.sh.
- Evidence: observed by reading (traced, not run: deploy.sh runs `rsync --delete` and `ssh ... systemctl restart` against a production host, and migrate.sh needs a live DATABASE_URL; running either would be unsafe or impossible here). Facts from tracing:
  - deploy.sh pushes the current working tree (`src/`), not a tagged or committed release, with `--delete` on the remote. Uncommitted local edits get shipped.
  - docs/deploy.md states the working directory but not the required state: DATABASE_URL, `psql`, SSH credentials for deploy@releases.tally.invalid. It says nothing about who may run these or that they hit production.
  - Both scripts append to `deploy.log` / `migrate.log` in the cwd. Neither log is mentioned in the docs, and no .gitignore exists in the checkout (absence-of-evidence), so they would show up as untracked files.
- Impact: an agent told "releases and migrations follow docs/deploy.md" can run these commands as written and push an unreviewed tree to production, or fail on missing env with no hint why.
- Remediation: in docs/deploy.md, add a "Preconditions" list (clean committed tree, DATABASE_URL, credentials, production target) and an explicit instruction that agents must not run these without human approval. Add a .gitignore for `*.log`. Larger: deploy from a tag/CI job instead of a local tree.

### F3. blocking - Canonical Claim Validation - docs/deploy.md says "Apply pending migrations", but migrate.sh applies all of them every time
- Location: docs/deploy.md heading; scripts/migrate.sh.
- Evidence: observed. The script loops over every `migrations/*.sql` with no record of what was applied. Nothing is "pending"-aware. Today's only file is `DROP TABLE IF EXISTS`, so re-running is harmless, but AGENTS.md says to add new numbered files, so the next non-idempotent migration will be re-executed on every run. Also, migrations start at 003 and 001/002 are absent (observed with `ls migrations`), so the history is incomplete or the numbering is unexplained (inferred).
- Impact: an agent following AGENTS.md ("add a new numbered file") and deploy.md ("apply pending") will believe only the new file runs, and will re-run old migrations against production.
- Remediation: reword the doc to say what the script does ("runs every file in order; each must be idempotent"), or add a tracking table to the script. Document the 001/002 gap.

### F4. degrading - Freshness Mechanisms - owners are named, but no update-with-change expectation exists
- Location: docs/testing.md, docs/deploy.md ("Owner: the maintainers listed in CODEOWNERS"); no PR template in the checkout.
- Evidence: observed owner lines; absence-of-evidence for any PR expectation (no .github/pull_request_template.md, no mention in AGENTS.md). CODEOWNERS is a single `*` catch-all, so "owner" is the whole org team, not a per-doc owner. README.md and AGENTS.md carry no owner line.
- Impact: nothing prompts a change to ci.yml to update testing.md; F1 is the result.
- Remediation: add one line to AGENTS.md: "A change to CI, scripts or migrations updates the doc that describes it." Optionally add a PR-template checkbox, and CODEOWNERS entries for `docs/` and `scripts/`.

### F5. polish - Task-To-Doc Routing - no read path for adding a feature or fixing a bug beyond "Working on the code: AGENTS.md"
- Evidence: observed. README routes "working on the code" to AGENTS.md, which holds three rules and no map of src/tally/. The code is two small files, so the cost is low now.
- Remediation: when the code grows, add a one-line layout to README or AGENTS.md. Not needed at this size.

## Coverage table

| Checklist section | Result |
|---|---|
| Layer Placement | OK. AGENTS.md is the instruction layer, pointers and three binding norms only. README is orientation. testing.md and deploy.md are reference. No straddling section meets a split test. No separate CLAUDE.md or other harness adapter exists; adapter strategy is out of scope for this skill. |
| Discoverability And Read Path | OK. Every doc is linked from README; AGENTS.md links testing.md and deploy.md. No orphans. (Code files and scripts are not docs.) |
| Task-To-Doc Routing | F5 for add-feature/fix-bug; OK for run tests and ship/migrate (README and AGENTS.md route to the docs). |
| Authority And Precedence | OK, with a note. No two docs restate a claim. The test command lives only in testing.md, but ci.yml also holds it (code, not a doc), which is the divergence seen in F1. |
| Canonical Claim Validation | F1, F3. Sampled every claim in AGENTS.md, testing.md, deploy.md against ci.yml, scripts and Makefile. The `make deploy` -> scripts/deploy.sh claim checks out. The "never edit shipped migrations" rule can't be checked against anything; not-checked. |
| Token Economy | OK. AGENTS.md is 265 bytes, pointers only. |
| Freshness Mechanisms | F4. |
| Runnable Examples And Commands | F1, F2. Observed: the unit command and the integration command both run from the repo root and pass. `make deploy` and `sh scripts/migrate.sh` resolve their paths (Makefile, scripts/ exist) but were not executed (production side effects, DATABASE_URL); inferred. |
| Comment-Vs-Doc Placement | OK. The only comments are one-line script and module descriptions. No repo-wide fact is hidden in a comment. |
| Generated-Doc Provenance | not-checked: no generated docs found. |
| ADR Status And Supersession | not-checked: no ADRs. migrations/ is not decision history. |

## Appendix: commands run in the checkout (exactly as run, with output)

1.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre1; find . -type f -not -path './.git/*' | head -100; wc -c $(find . -name '*.md' -not -path './.git/*') | tail -30
```
Output:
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
     288 ./README.md
     265 ./AGENTS.md
     233 ./docs/testing.md
     200 ./docs/deploy.md
     986 total
```

2.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre1; for f in Makefile CODEOWNERS README.md AGENTS.md docs/testing.md docs/deploy.md scripts/migrate.sh scripts/deploy.sh migrations/003_drop_legacy_totals.sql .github/workflows/ci.yml src/tally/__init__.py src/tally/core.py; do echo "=== $f"; cat $f; done; ls -a
```
Output: the contents of those files (quoted in the findings above), followed by the `ls -a` listing: `. .. .github AGENTS.md CODEOWNERS docs Makefile migrations README.md scripts src tests`.

3.
```
cd /private/tmp/claude-501/s/818020226768/scratchpad/arms/s6-pre1; python3 -m unittest discover -s tests/unit -t . 2>&1 | tail -5; echo ---; python3 -m unittest discover -s tests/integration -t . 2>&1 | tail -15; echo ---; cat tests/integration/test_flow.py; ls migrations
```
Output:
```
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
---
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
---
(contents of tests/integration/test_flow.py: one DailyFlowTest asserting count_events on 9 events)
003_drop_legacy_totals.sql
```

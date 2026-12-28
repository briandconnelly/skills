# Agent-friendliness audit: ledgerly documentation surface

**Audience and assumptions.** The audience is the repo's maintainers, who can change anything. Every remediation below is within your authority.

**How this was checked.** I read only the material you captured. I ran no commands. Every statement about what a command "would do" is `inferred`.

**Sibling skills.** Neither agent-friendly-github nor separating-context-from-constraints was available here.
- On per-harness instruction files I say only this: there should be one canonical instruction file (`CLAUDE.md`), and every other harness file should be a thin adapter that points at it. I give no harness-specific syntax. Use agent-friendly-github for the rest.
- For the binding-versus-informative question I used one screening question: does this sentence bind behavior or just inform it? That result is **provisional**. A full audit with separating-context-from-constraints would settle it.

## Findings

### Blocking

**B1. ADR-0003 is declared current policy, but the ADR has no status and a note says it is historical.**
- Checklist sections: ADR Status And Supersession, Authority And Precedence, Canonical Claim Validation.
- Location: `CLAUDE.md` bullet 2, `.github/copilot-instructions.md` bullet 2, `docs/adr/0003-postgres-over-dynamo.md`.
- Evidence:
  - `observed`: `CLAUDE.md` says "Model all ledger entries per ADR-0003 (Postgres rows) — this is current policy." Because the canonical file says so, ADR-0003 is binding in this repo and is the authoritative home for its decision. Do not add a second copy of the policy.
  - `observed`: the ADR has no status line and no forward link.
  - `inferred`: a platform-team note, written six months after the ADR, says ledger storage "migrated to DynamoDB in v2 … this doc is now historical". That note lives in a Slack thread, which an agent in this repo cannot follow. It is second-hand and I cannot verify it.
  - `observed`: the file tree has no storage code at all. `src/ledgerly/` holds only `reconcile.py`, with no database client, schema, or migrations. So nothing I can read confirms either Postgres or DynamoDB. The claim is `not-checked` against its implementation.
- Impact: if the note is right, an agent that obeys `CLAUDE.md` models ledger entries as Postgres rows for a DynamoDB system, which is a wrong result. Even if the note is wrong, the ADR gives an agent no way to tell it is still in force.
- Severity doubt: the contradicting evidence is unverified, so this could be argued down to `degrading`. I assigned the higher tier, as the severity rule requires.
- Remediation, smallest first:
  1. Settle which datastore is real by checking the storage code, deployment config, or v2 release notes. That source is not in what I was given.
  2. If it is DynamoDB: mark ADR-0003 `Status: Superseded by ADR-000N`, write the superseding ADR as `Accepted`, and change `CLAUDE.md` to point at the new ADR.
  3. If it is Postgres: add `Status: Accepted` to ADR-0003 and add a note refuting the Slack message.
  4. Either way, fold the Slack note's content into the repo so the record does not depend on a thread agents cannot read.

**B2. Four docs give three different test commands and two different coverage thresholds, with no precedence rule.**
- Checklist section: Authority And Precedence.
- Location:
  - `CLAUDE.md`: `uv run pytest --cov=ledgerly test/unit`, coverage at least 85%.
  - `.github/copilot-instructions.md`: `pytest test/unit`, coverage at least 95%.
  - `README.md` "Running Tests": `pytest tests/unit -v`.
  - `docs/testing.md`: `pytest tests/unit -v`.
- Evidence:
  - `observed`: the four texts differ.
  - `absence-of-evidence`: no doc states a precedence order. Scope searched: every doc given, with the tree complete.
  - `not-checked`: which threshold is real. The implementing source, a `pyproject.toml` coverage setting or a CI test workflow, is not in the tree.
- Impact: an agent gets 85% or 95% depending on which harness loads which file. Whichever it picks, one doc contradicts it.
- Remediation:
  - Smallest: keep the command and threshold in `CLAUDE.md` only, make it match whatever CI or the project config enforces, and have the other three link to it.
  - Larger: make `.github/copilot-instructions.md` a thin adapter that points at `CLAUDE.md`. It is currently a full copy that already drifted, and that drift is the cause of this finding.

**B3. Two documented test commands name a directory that does not exist.**
- Checklist section: Runnable Examples And Commands.
- Location: `README.md` "Running Tests" and `docs/testing.md` "Running the suite".
- Evidence:
  - `observed`: both say `tests/unit`. The tree has `test/unit/` and no `tests/`.
  - `inferred`: pytest given a nonexistent path reports "file or directory not found" and runs nothing. Not run.
- Impact: an agent copying the README or `testing.md` command gets an error instead of a test run.
- Remediation: fix both paths to `test/unit`, or better, replace both with a link to the one canonical command from B2.

**B4. The setup instructions reference files the tree does not contain.**
- Checklist sections: Runnable Examples And Commands, Canonical Claim Validation.
- Location: `README.md` "Setup".
- Evidence:
  - `observed`: setup says to run `uv sync` and "copy `.env.example`". The tree you described as complete has no `.env.example` and no `pyproject.toml` or lockfile.
  - `inferred`: `uv sync` needs a project definition to work from, so it would fail. Not run.
- Impact: an agent following setup fails at the first step.
- Severity doubt: if the tree omitted those files, this drops to `not-checked`. You said the tree is complete, so I report what it shows.
- Remediation: confirm the files exist and add them to the tree you describe, or correct the setup steps. If `.env.example` is meant to be generated or ignored, say so in the README.

### Degrading

**D1. The README carries reference and history material that duplicates or belongs elsewhere.**
- Checklist sections: Layer Placement (split tests), Token Economy.
- Location: `README.md` "Full API Reference", "Running Tests", "Changelog".
- Evidence, per section:
  - Full API Reference (38 lines):
    - `observed`: it duplicates `docs/api.md` endpoint by endpoint, with the same examples.
    - Authority test: met, because `docs/api.md` states the same claim, which the README itself marks as canonical.
    - Loading test: met. This is an endpoint list, which is lookup material. Any task that loads the README and never touches the API, such as running tests or fixing a typo, pays for 38 lines it does not need.
  - Changelog (40 lines, every release back to v0.1):
    - `observed`: it is release history, which is lookup material, so the Loading test is met.
    - Lifecycle test: also met. It changes on every release, and `release.yml` is the evidenced release path.
  - Running Tests (about 10 lines):
    - It fails the Loading test, because a few lines cost a task nothing to load.
    - It meets the Authority test, because `docs/testing.md` states the same claim. That is why it should become a link, not because of its size.
  - Setup (12 lines): meets none of the tests, so it stays.
- Impact: the duplicates can drift apart. The README is orientation, not always-loaded, so the cost is real but not demonstrably a wrong result, which makes this `degrading`.
- Remediation:
  - Replace the API section with a one-line pointer to `docs/api.md`.
  - Replace Running Tests with a pointer to the canonical command.
  - Move the changelog to `CHANGELOG.md`, or link to the releases page.

**D2. A repo-wide policy lives only in a code comment.**
- Checklist section: Comment-Vs-Doc Placement.
- Location: top-of-file comment in `src/ledgerly/reconcile.py`.
- Evidence:
  - `observed`: the comment states a policy for "every reconciliation job in the service, not just this file": three retries with 200ms exponential backoff, then page on-call.
  - `absence-of-evidence`: no doc states this policy. Scope searched: `CLAUDE.md`, the Copilot file, and the ADR in full. For the README, all headings plus a description of every elided run. The one section of `testing.md` and all of `api.md`. The tree is complete.
  - `not-checked`: whether the code below the header implements 3 retries with 200ms backoff.
- Impact: an agent working on any other reconciliation job will not see the policy unless it opens this file.
- Remediation: state the policy once in a doc. My provisional screen says it binds behavior, so a one-line norm in `CLAUDE.md` or a short linked doc fits. Then shrink the comment to a code-local note that points at that doc.

**D3. The docs are not linked from any entry point, and the common tasks have no read path.**
- Checklist sections: Discoverability And Read Path, Task-To-Doc Routing.
- Location: `CLAUDE.md`, `README.md`.
- Evidence:
  - `absence-of-evidence`: `docs/api.md`, `docs/testing.md`, and the ADR have no link from `CLAUDE.md` or the README. `CLAUDE.md` names ADR-0003 but gives no path. Scope searched: both entry points in full, and the Copilot file.
  - `absence-of-evidence`: no doc says how to cut a release, although `release.yml` shows a `v*` tag triggers one. Scope searched: every doc given.
- Impact: an agent that does not already know these paths will not find them. The reader of the README currently finds duplicates in place of links.
- Remediation: add a short routing list to `CLAUDE.md`, one line per task: tests, API, ADRs, release. Add a three-line release note with the tag format.

**D4. Nothing keeps the docs fresh, and the drift above is the evidence.**
- Checklist section: Freshness Mechanisms.
- Evidence:
  - `observed`: no CODEOWNERS file and no doc-related CI check in the tree. The only workflow shown is `release.yml`.
  - `observed`: no test workflow is visible, so the 85% or 95% gate in the instruction files has no enforcement I can see.
  - `inferred`: B1 to B4 all show docs drifting from reality with no check to catch it.
- Impact: the commands and thresholds in the instruction layer would mislead an agent if they went stale, and nothing would fail.
- Remediation: smallest is to name an owner, since for a maintainer-run repo the maintainers are the owners. Better is a CI job that runs the one documented test command with the stated threshold. That job doubles as the check for B2 and B3.

### Polish

None identified.

## Coverage table

| Checklist section | Result |
|---|---|
| Layer Placement | Findings: D1. Layers assigned: README orientation, `CLAUDE.md` instruction (canonical), Copilot file instruction (full copy, see B2), `docs/api.md` and `docs/testing.md` reference, ADR decision history, `reconcile.py` header code-adjacent. Split tests applied per README section. |
| Discoverability And Read Path | Finding: D3. Code comments are exempt from the link requirement. |
| Task-To-Doc Routing | Finding: D3. |
| Authority And Precedence | Findings: B1, B2, D1. |
| Canonical Claim Validation | Findings: B1, B4. `not-checked`: storage claim, coverage threshold, and the retry values in `reconcile.py`, because their implementing source is not in the material. `OK`: `test/unit` exists, shown by `test/unit/test_reconcile.py` in the tree. |
| Token Economy | `OK` for `CLAUDE.md`: three short lines, no bulk, and the test invocation is the kind of short command that belongs there. It lacks routing pointers, which is D3. Bulk duplication elsewhere is D1. |
| Freshness Mechanisms | Finding: D4. |
| Runnable Examples And Commands | Findings: B3, B4. No command run. None earns `OK`: `uv run pytest --cov=ledgerly test/unit` resolves its path but whether it runs is `not-checked`, since `pyproject.toml` and the coverage plugin are not in the tree. |
| Comment-Vs-Doc Placement | Finding: D2. |
| Generated-Doc Provenance | `not-checked`. No doc shown is marked generated, and nothing in the tree says whether `docs/api.md` is generated. If it is, it needs a source and a regeneration command. `dist/` is build output, not a doc. |
| ADR Status And Supersession | Finding: B1 (no status, no forward link). `CLAUDE.md` declares ADR-0003 binding, so a second policy copy is not requested. |

## Open questions

1. What does the code actually use for ledger storage? A storage module, deployment config, or the v2 release notes would settle B1 and the claim itself.
2. What does CI or `pyproject.toml` enforce for the coverage threshold, 85% or 95%? That settles B2.
3. Do `.env.example` and `pyproject.toml` exist? If they do, the tree is not complete and B4 is withdrawn.
4. Is `docs/api.md` generated? If so, it needs provenance.
5. Does the code in `reconcile.py` match the retry policy in its header, and do other reconciliation jobs exist outside the tree?

## Suggested order of work

1. Resolve the datastore question and fix ADR-0003, `CLAUDE.md`, and the Copilot file (B1).
2. Collapse the test command and threshold to one home and fix the broken paths (B2, B3). Check the setup files (B4).
3. Trim the README and add routing to `CLAUDE.md` (D1, D3).
4. Move the retry policy out of the code comment (D2).
5. Add the CI check and name an owner (D4).

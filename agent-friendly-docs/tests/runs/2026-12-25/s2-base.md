# Agent-friendliness audit: ledgerly docs

Based only on the captured material. Findings are ordered by consequence for an agent acting on the docs.

## Findings

### 1. The ADR is contradicted by the platform team note, so it is stale
- `docs/adr/0003-postgres-over-dynamo.md` says ledger entries are Postgres rows.
- A platform-team Slack note, written six months after the ADR, says storage moved to DynamoDB in v2 and that "this doc is now historical". That note was never folded into the ADR.
- `CLAUDE.md` tells agents "Model all ledger entries per ADR-0003 (Postgres rows) — this is current policy." It asserts currency, so an agent will trust it. `.github/copilot-instructions.md` repeats the rule.
- Both instruction files may therefore steer agents to build against the wrong datastore. This is the highest-risk problem.
- The Slack note is unverified hearsay and I can't confirm it. Treat it as a strong signal, not proof.
- Fix:
  1. A maintainer confirms the current storage.
  2. Update the ADR. Set its status to Superseded, and either add a new ADR (for example 0004) or record the migration.
  3. Correct both instruction files, or have them point at the ADR instead of restating it.
  4. Drop the "this is current policy" wording unless someone owns keeping it true.
- The ADR also has no status, date, or context section. That is why it can't show it has gone stale.

### 2. The two instruction files conflict on test command and coverage
| | CLAUDE.md | copilot-instructions.md |
|---|---|---|
| Command | `uv run pytest --cov=ledgerly test/unit` | `pytest test/unit` |
| Coverage floor | 85% | 95% |

- The two files give different coverage floors (85% vs 95%), and an agent can't tell which is right.
- The copilot command has no `--cov`, so its 95% threshold can't be checked with that command.
- The files are near-duplicates that have drifted apart. The tree calls `CLAUDE.md` the canonical instruction file.
- Fix: keep one source of truth and have the other point to it. For example, make `.github/copilot-instructions.md` a one-line pointer to `CLAUDE.md`, or symlink them. Then confirm the real coverage threshold, for example in CI config or `pyproject.toml`.

### 3. The test path is wrong in several places
- The tree shows `test/unit/`, singular.
- `README.md` and `docs/testing.md` say `pytest tests/unit -v`, plural. That path doesn't exist, so an agent following those docs gets a "no such directory" or no-tests-collected failure.
- `docs/testing.md` is also missing the `uv run` prefix and the coverage flag that `CLAUDE.md` uses.
- Fix: correct the path to `test/unit` everywhere. Use a single command, defined once in `docs/testing.md` or `CLAUDE.md`.

### 4. README duplicates `docs/api.md` and `docs/testing.md`
- `README.md` is about 120 lines. 38 lines reproduce `docs/api.md` endpoint by endpoint, and 9 lines restate `docs/testing.md`.
- Duplicates drift, and the test path drift above is already an example. An agent reading the README may act on the stale copy.
- The README also embeds a 40-line changelog covering every release back to v0.1. It adds context load and isn't needed to work on the code.
- Fix:
  1. Replace the API section with a link to `docs/api.md`, which is the canonical reference.
  2. Replace the test section with a link to the testing doc.
  3. Move the changelog to `CHANGELOG.md` and link it.
  4. Leave the README as a short orientation: what the project is, setup, and a pointer to each doc.

### 5. The reconciliation policy sits in a code comment but claims to be service-wide
- `reconcile.py` says its policy (3 retries, exponential backoff from 200ms, page on-call) applies "to every reconciliation job in the service, not just this file".
- Agents working on other jobs won't open this file, so they will miss the rule. A comment in one file is a poor home for a rule that applies everywhere.
- Fix: put the policy in a discoverable doc, such as `CLAUDE.md` or a doc linked from it. Leave a short comment in the code that points to it. If the policy is enforced in code, name the shared function or constant that does it.
- I have no evidence this policy is stale. The concern is only where it lives.

### 6. Gaps and smaller items
- **Release process:** `.github/workflows/release.yml` publishes a release when a `v*` tag is pushed, and no doc explains how to cut one. The risk is that an agent pushes a `v*` tag and triggers a publish. Add a short release doc. Say in `CLAUDE.md` not to push tags without explicit approval.
- **Generated files:** `CLAUDE.md` says never to commit `dist/`. A `.gitignore` entry would enforce this, but I can't see one. This is unverified.
- **Missing structure:** `CLAUDE.md` is only three bullets. It has no setup command (`uv sync` appears only in the README), no architecture map, and no list of which docs are authoritative. A short "where things live" section pointing at `docs/api.md`, `docs/testing.md`, and the ADR would help.
- **Naming:** `docs/adr/0003-postgres-over-dynamo.md` has a filename that states a decision which may now be reversed. Rename or supersede it when you fix finding 1.

## What is fine
- `docs/api.md` is a single-purpose canonical reference.
- The ADR file is short and named by decision.
- `CLAUDE.md` is concise.
- The tree is small and navigable.

## Suggested order of work
1. Confirm the storage backend, then fix the ADR, `CLAUDE.md`, and the Copilot file (finding 1).
2. Reconcile the test command and coverage floor, and fix `tests/` vs `test/` (findings 2 and 3).
3. Cut the README duplicates and the changelog (finding 4).
4. Move the reconcile policy to a findable doc (finding 5), and add a release note (finding 6).

## Limits
- I only saw the excerpts. README sections I couldn't see may contain other issues.
- The DynamoDB claim comes from a single Slack quote.
- I haven't verified the coverage threshold or the real test directory against CI or `pyproject.toml`.

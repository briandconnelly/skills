# Agent-friendliness audit of the ledgerly documentation surface

Findings are ordered by how likely they are to cause an agent to do the wrong thing. Everything below comes from the captured material. I could not check anything beyond it.

## 1. Stale ADR-0003 conflicts with the platform team's migration note (highest risk)

- ADR-0003 says ledger entries are Postgres rows.
- A Slack note from the platform team, six months later, says storage migrated to DynamoDB in v2 and that the ADR is "now historical". That note was never folded into the ADR.
- `CLAUDE.md` says "Model all ledger entries per ADR-0003 (Postgres rows) — this is current policy". It states the policy as current and cites the ADR as its authority.
- `.github/copilot-instructions.md` repeats the Postgres instruction.

Both agent-facing instruction files tell agents to build on a datastore the platform team says was replaced. An agent will follow them and write Postgres-shaped code against a DynamoDB system. Agents can't see the Slack thread. They will trust the written, "current policy" instruction.

I can't tell from this material which side is right. The note is a quoted Slack message, not a verified record. The maintainers need to decide. Either way, fix it as follows:

- If the migration happened:
  - Mark ADR-0003 "Superseded".
  - Write a new ADR (for example ADR-0004) recording the DynamoDB decision.
  - Update both instruction files, or point them at the new ADR.
  - Remove "this is current policy" from `CLAUDE.md`, since the claim is false.
- If the migration did not happen, record that the Slack note is wrong. Otherwise it will keep resurfacing.

An ADR needs a status field (Accepted, Superseded by X) so an agent can tell whether it is live. This one has none.

## 2. `CLAUDE.md` and `copilot-instructions.md` disagree

| Item | CLAUDE.md | copilot-instructions.md |
|---|---|---|
| Test command | `uv run pytest --cov=ledgerly test/unit` | `pytest test/unit` |
| Coverage floor | 85% | 95% |

- An agent gets a different bar depending on which tool it runs under.
- The Copilot version has no `--cov` flag, so it can't measure the 95% threshold it states.
- Neither file says which number is right. `CLAUDE.md` is described as canonical, but nothing in the Copilot file says so.
- Keep one source of truth and make the other point to it, or generate the second from the first. A short "see CLAUDE.md" pointer in the Copilot file would remove the drift.
- Decide the real coverage threshold and make the file match it.

## 3. The test path and command are inconsistent across docs

- The real directory is `test/unit/` (singular), per the file tree and both instruction files.
- `README.md` ("Running Tests") says `pytest tests/unit -v`. `docs/testing.md` says `pytest tests/unit -v`. Both use `tests/` (plural), which doesn't exist.
- An agent following the README or testing doc gets a "file or directory not found" error or collects nothing.
- The plain `pytest` calls also differ from the `uv run` form in `CLAUDE.md`. The `uv run` form is probably the one that works in this environment.
- Fix the path in both docs. Better, cut the duplication (see finding 4).

## 4. Duplicated content in `README.md` will drift

- The README's "Full API Reference" (38 lines) duplicates `docs/api.md`, which is labelled the canonical endpoint reference. The two will diverge, and an agent can't tell which to trust.
- The README's test section duplicates `docs/testing.md` "almost verbatim". Finding 3 shows this has already produced a shared error.
- Replace both README sections with a one-line link to the canonical doc.
- This also shrinks the README, which is about 120 lines, so an agent reading it spends less context on duplicate content.
- The 40-line changelog "back to v0.1" could move to `CHANGELOG.md`. That is lower priority. It is noise for an agent that only wants setup or usage, but it isn't wrong.

## 5. Repo-wide policy is buried in a source-file comment

- The retry and paging policy ("every mismatch retries 3x with exponential backoff starting at 200ms", "pages the on-call rotation") is stated as applying to every reconciliation job in the service, not just this file.
- It sits in the header of `src/ledgerly/reconcile.py`. An agent working on another reconciliation job or on a different part of the service won't open that file. It could write a job with different retry behaviour and no paging.
- Service-wide rules belong where agents look first: `CLAUDE.md`, plus the Copilot file or a pointer to it. A short ADR or `docs/` page also works, with `CLAUDE.md` linking to it.
- The header comment can stay, but should point to the canonical statement, so the policy isn't defined in one place and only mentioned in another.
- I can't verify the policy is current or enforced in code. I only know what the comment says.

## 6. Gaps in what agents need

- `CLAUDE.md` is only three bullets. It has no project overview, no layout map, no pointer to `docs/api.md` or the ADRs, and no setup or lint commands. It does say what "generated files under `dist/`" means only implicitly, since there is no `dist/` in the tree.
- `.github/workflows/release.yml` builds and publishes on any `v*` tag push. Nothing in the captured docs warns agents not to push or create tags. Add a line to `CLAUDE.md`, for example "never create or push `v*` tags; releases are maintainer-only", with a pointer to the release process. That action publishes, so the cost of an agent doing it by accident is high. I haven't seen how the workflow is gated (approvals, environments), so I can't say how real the risk is. A guard line is cheap either way.
- The README's `## Setup` is 12 lines of install steps. I can't judge their quality.
- `docs/testing.md` is reportedly a single section. It adds nothing beyond what `CLAUDE.md` says once the path is corrected, so it could be merged away.

## Suggested fix order

1. Resolve the Postgres/DynamoDB question, and update the ADR status and both instruction files.
2. Reconcile the two instruction files (one canonical source, one threshold).
3. Fix `tests/` to `test/` in the README and `docs/testing.md`, then replace the duplicated README sections with links.
4. Move the service-wide reconciliation policy into `CLAUDE.md` or a linked doc.
5. Add release-tag and layout guidance to `CLAUDE.md`.

## What I could not verify

- Whether the DynamoDB migration really happened. I only have the quoted Slack message.
- Which coverage threshold is enforced in CI.
- Whether the retry policy in `reconcile.py` is accurate or implemented.
- The content of the elided README sections beyond the markers' descriptions, and the full text of `docs/api.md` and `docs/testing.md`. The README duplication claims rest on the markers' wording.

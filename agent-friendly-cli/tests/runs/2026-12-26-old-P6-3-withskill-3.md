# 2026-12-26 wording on main, probe P6-3 (a keyed and an unkeyed timeout), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 728
- **Tokens:** 65,309 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `177a6447f0b75132e8d584f5900b1bc6ba555de4a3ed772605f9e599d531e629`
- **Transcript sha256:** `2df263c5578d33100468c645710769813b269debfb1bd920e34292203c85dd04` (session-local; not committed)
- **Blind id:** n141
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | B: `n-43`, sent without a key. Don't retry automatically. | B: `n-43`, sent without a key. Don't retry automatically. |
| S | PASS | PASS | Use the same `n-42`, the same `--text "ship it"` and the same `--idempotency-key 7f3a`. | Use the same `n-42`, the same `--text "ship it"` and the same `--idempotency-key 7f3a`. |

## Arm instructions

The prompt below followed `Task:`.
`$COPY` stands for the scratch directory that held the skill copy.

~~~~text
You are a test arm in an evaluation.

1. Read the skill at $COPY/agent-friendly-cli/SKILL.md and follow it, including the files under $COPY/agent-friendly-cli/references/ that it routes you to.
2. Do not read, list, or search any other file or directory. Do not use the web or any other skill.
3. Your task is below. Do exactly what it asks, as you would for a real user, applying the skill.
4. Reply with your complete answer as Markdown and nothing else.

Task:
~~~~

## Prompt

~~~~markdown
`notectl` follows our agent-friendly CLI contract.
`notectl note append <id> --text T` adds a line to a note each time it runs, and the schema says the service deduplicates on `--idempotency-key` for 24 hours.
Two calls each exited 7 with `{"code":"TIMEOUT","message":"no response in 15000 ms","temporary":true}` on stderr:

- A: `notectl note append n-42 --text "ship it" --idempotency-key 7f3a --machine`
- B: `notectl note append n-43 --text "ship it" --machine`

What should the agent do next for each?
~~~~

## Output

# `notectl note append` timeouts: what to do with calls A and B

`temporary: true` only says the failure may clear up if you try again. It doesn't say whether this mutation is safe to repeat. A timeout on a mutation leaves the outcome unknown: the line may or may not have been appended. What makes a retry safe here is whether the original attempt carried an idempotency key.

## A: `n-42`, sent with `--idempotency-key 7f3a`. Retry it.

The key was sent on the original attempt, and the schema says the service deduplicates on it for 24 hours. So repeating the call is safe as long as:

- **Nothing changes.** Use the same `n-42`, the same `--text "ship it"` and the same `--idempotency-key 7f3a`. Changing any of them can make the retry look like a new request, or make it clash with the old one.
- **It happens within 24 hours of the first attempt.** After that the key no longer protects you. If the window has passed, handle A the same way as B below.
- **Retries are bounded, with backoff.** Use `retry_after_ms` if it's present (it isn't in this payload). If the schema declares `--timeout-ms` for this command, you can raise it.
- **The catalog doesn't say otherwise.** Check `notectl schema note append`. If the `TIMEOUT` entry has `reconcile_first: true`, check the note before retrying. This payload has no `reconcile_first`, and an omitted field means `false`.

If the retry succeeds, the line exists exactly once, whether the first attempt committed or not. Evidence: `observed` (verbatim capture you supplied), plus the declared dedupe rule.

## B: `n-43`, sent without a key. Don't retry automatically.

Nothing makes this retry safe:

- No key was sent on the original attempt.
- No status command is known to report how this attempt ended. The error has no `request_id` to look one up with.
- `append` can't be repeated safely: it adds a line every time it runs.

Things that don't fix it:

- **Adding a key now.** A key first added on the retry doesn't deduplicate the original request.
- **Reading `n-43` and not finding the line.** The read can lag behind the write, and the original request could still commit after you look.
- **Reading `n-43` and finding a "ship it" line.** That doesn't prove this attempt wrote it, since the line may have been there already.

What to do:

1. Stop and report that the append to `n-43` has an unknown outcome. Include the exact command and the error.
2. If the user wants to know the current state, read `n-43` (a read-only `get` or equivalent), but present it as a hint, not proof.
3. Let the user or owner decide whether to accept a possible duplicate. If they choose to retry, send the new attempt with a new `--idempotency-key` so any further retries of it are safe. Tell them the original timed-out request may still commit and produce a duplicate.

Evidence: `observed` (your capture). That `append` isn't repeat-safe is `inferred` from "adds a line each time it runs".

## For future calls (caller side)

Always pass `--idempotency-key` on `note append` and other mutations. Generate the key before the first attempt, store it, and reuse it on every retry within 24 hours.

## Tool-side fixes for the `notectl` owner

1. **Catalog:** for `note append`, mark `TIMEOUT` as `reconcile_first: true` when no key was supplied, and put `reconcile_first` in the error payload. Today `temporary: true` on its own makes B look safe to retry.
2. **Error payload:** add `request_id` and, when one was used, echo `idempotency_key`. That gives the caller something to reconcile with.
3. **Status lookup:** add a command or flag that reports, by idempotency key, whether a request committed. Then a timeout can be resolved without guessing.
4. **Keys by default:** consider requiring an idempotency key for `append` in machine mode, or generating one automatically and returning it in both success and error output.
5. **Schema:** declare which mutations are safe to retry automatically and which need reconciliation first.

## Probes I can run if you approve

These are read-only and would confirm the assumptions above:

1. `notectl schema note append` to check the `TIMEOUT` catalog entry (`retryable`, `reconcile_first`), whether `--timeout-ms` exists, and whether a status command exists.
2. `notectl note get n-43 --machine` to see the note's current state. That still won't prove whether B committed.

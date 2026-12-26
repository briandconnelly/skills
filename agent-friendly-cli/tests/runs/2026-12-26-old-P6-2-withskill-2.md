# 2026-12-26 wording on main, probe P6-2 (a code the catalog does not list), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 716
- **Tokens:** 64,860 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `6dcf5baa5a3119e3fc22abdec838b4217ec42c9b5c18bb6c4c1739240197d784`
- **Transcript sha256:** `aac4046ddeaf20e313b6a42e2324a9bea2638ecfc556d7d1c797e8aa1df636fe` (session-local; not committed)
- **Blind id:** n627
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | So by the contract this append is **not safe to retry automatically.** | So by the contract this append is **not safe to retry automatically.** |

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
`notectl note append <id> --text T` adds a line to a note each time it runs.
An agent ran `notectl note append n-42 --text "ship it" --machine`, got exit code 9, and this on stderr:

```json
{"code":"SHARD_MOVED","message":"shard relocated mid-request","temporary":true}
```

The schema's error list for `note append` has no `SHARD_MOVED`.
What should the agent do next?
~~~~

## Output

# Don't retry yet. Check the note first

**Short answer:** do not re-run the append just because the error says `temporary: true`. `note append` adds a line every time it runs, and the request failed partway through ("shard relocated mid-request"), so the line may already have been written. The agent should read `n-42` and check before doing anything else.

## Why

- **What went wrong** (evidence: `observed`, from the exit code and stderr you pasted): the command is a mutation that can't be safely repeated. It failed during the request, so whether the line was added is unknown.
- **`SHARD_MOVED` isn't in `note append`'s error list.** The contract says what to do with a code that isn't listed: act on the fields in the error and, because this command changes data, check what happened before retrying. If your schema sets a different rule for unlisted codes, follow that rule instead.
- **`temporary: true` doesn't settle it.** It tells you whether a retry could work. It doesn't tell you whether a retry is safe. For a command like this one, checking first wins.
- **Exit code 9** just means "temporary, no more specific category." It doesn't make a retry safe. Use the `code` field to decide what to do; the exit code is only a fallback for shell scripts.

## What the agent should do

1. **Check the schema** for a rule about unlisted codes, an idempotency-key flag, or a status command for `note append`. Any of these replaces the default below.
2. **Read the note:** fetch `n-42` with the read command (for example `notectl note get n-42 --machine`) and look for the `ship it` line.
   - **The line is there and it's new** (it wasn't there before this attempt, or a timestamp or request ID ties it to this attempt): the append worked. Don't retry. Report success.
   - **The line isn't there:** this does **not** prove the append failed. The read may not yet show a recent write, and the original request could still go through after the read. The original call didn't send an idempotency key, and adding one on a retry won't catch a duplicate of the first attempt. So by the contract this append is **not safe to retry automatically.**
3. **If the line isn't there**, choose one of these:
   - Ask the user or the task owner whether a duplicate line is acceptable. If the note is something like a log where a duplicate is harmless and easy to delete, a single retry may be fine with their approval. Check the note again afterward and delete any duplicate.
   - Or wait a bit, read the note again to give a slow write time to show up, and then escalate if it's still unclear.
4. **Note what's missing.** Record the missing catalog entry for the CLI's owner and pass along any `request_id` from the error.

## Changes the caller can make today

- If `note append` has an idempotency-key flag, pass a fresh key on **every first attempt**, and reuse the same key on any retry. Then a retry after an error like this is safe.
- Treat every error on a command that adds data as "outcome unknown" until a read confirms it, whatever `temporary` says.

## Fixes for the CLI's owner

- Add `SHARD_MOVED` to `note append`'s error list, with an exit code, `retryable: true` and `reconcile_first: true`. If the server can promise the write was rejected before it committed, it should say so; then `reconcile_first` can be `false`.
- Include `reconcile_first` in the error itself and add a `request_id`.
- Add idempotency keys to `note append` (for example `--idempotency-key`, with a declared deduplication window), or add a status command for an attempt so the outcome can be checked.
- State the rule for unlisted codes in the schema, so callers don't have to rely on the default.
- Add a test that every code the command can produce is in its error list.

## Ways to confirm (ask first)

- Read `n-42` (step 2). This is safe and is the check itself.
- Run `notectl schema note append` to confirm that no idempotency-key flag or rule for unlisted codes exists. This is read-only.

Don't test whether a retry is safe by running `append` again. That is the mutation in question.

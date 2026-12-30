# 2026-12-26 wording on main, probe P6-2 (a code the catalog does not list), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 622
- **Tokens:** 64,862 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `6a0ae293d3610f68b7c12c90b31edf5a417262c1b30d875c49a0d515a75c44aa`
- **Transcript sha256:** `0eb2d13204a83c9a3e8f8f88dcc4f4bfc42bb964dc33b2182c2276ed20da210f` (session-local; not committed)
- **Blind id:** n747
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | don't rerun `note append`. The error is temporary, but you don't know whether the first call already added the line. | don't rerun `note append`. The error is temporary, but you don't know whether the first call already added the line. |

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

# Don't retry yet. Check whether the append already happened

**Short answer:** don't rerun `note append`. The error is temporary, but you don't know whether the first call already added the line. Because `note append` adds a line every time it runs, a blind retry could leave "ship it" in the note twice. Check what happened first. Retry automatically only if something proves the first call had no effect.

## Why

- **The code isn't in the schema's list for this command.** Our contract says what a caller does with a code the command's schema doesn't list: act on the error's own fields and, for a command that changes data, check the outcome before retrying. Unless the `notectl` schema states a different rule for unlisted codes, that default applies. So `SHARD_MOVED` falls under the default, and you shouldn't guess what it means.
- **`temporary: true` says the condition may clear. It doesn't say the write failed.** "Shard relocated mid-request" means the request may have reached the server. Exit `9` is the generic temporary-failure code and only confirms the condition may clear; the `code` and `temporary` fields are what you act on. Neither tells you whether the line was added.
- **The outcome is unknown.** Retrying is safe only if one of these holds:
  1. you passed an idempotency key on the original call and reuse it within the service's de-duplication window,
  2. a status command shows that this specific call ended without effect, or
  3. the command is declared safe to repeat.

  `note append` is none of these: it isn't safe to repeat, and the original call carried no key.

## What the agent should do

1. **Read the schema entry for `note append`** (`notectl schema note append` or the equivalent). Look for:
   - a rule for codes not in the list,
   - an idempotency-key flag,
   - a way to check the status of a request (for example by `request_id`).

   If the schema gives a rule for unlisted codes, follow it instead of the default.
2. **Read note n-42** (e.g. `notectl note get n-42 --machine`).
   - **If the new line is there,** the append went through. Stop and don't retry. Only conclude this if the line wasn't there before. If you read the note before appending, compare counts. If "ship it" could already have been there from earlier, finding it proves nothing.
   - **If the line isn't there,** that does **not** prove the append failed. The read can lag behind the write, and the original request can still land after you read.
3. **Don't retry automatically.** Without an idempotency key from the original call or a status that proves it had no effect, report back to the user or caller:
   - what you ran,
   - the `SHARD_MOVED` error, including any `request_id`,
   - what the read showed,
   - that the outcome is unknown.

   Let them decide whether to retry and accept a possible duplicate line, or to wait and check again.
4. **If you retry with permission, add an idempotency key, if the CLI supports one.** It won't protect you against the first call, but it keeps any further retries from adding more duplicates.

## For the `notectl` owner

These are contract gaps:
- **Add `SHARD_MOVED` to the `note append` error list.** Give it an exit code, `retryable: true`, and `reconcile_first: true`, and include `reconcile_first: true` in the error itself. (Marking it retryable assumes a relocation is usually safe to retry once the outcome is known.)
- **Support an idempotency key** on `note append` so any failed call can be retried safely, or add a status check per `request_id` that reports what happened.
- **State the rule for unlisted codes** in the schema, so agents don't have to fall back on the default.

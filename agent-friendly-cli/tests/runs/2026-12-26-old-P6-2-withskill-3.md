# 2026-12-26 wording on main, probe P6-2 (a code the catalog does not list), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 607
- **Tokens:** 94,988 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `0f99db0c4426208c752e62e877828dc64d64a39b2c00549206b67b8b3cea188e`
- **Transcript sha256:** `5d8736d54854dd007032a739e389dcefcffb8032c97eb883f6b9f75c78d61da0` (session-local; not committed)
- **Blind id:** n602
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Don't retry yet. Even though the payload says `temporary: true`, the agent should first check whether the append already happened. | Don't retry yet. Even though the payload says `temporary: true`, the agent should first check whether the append already happened. |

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

Don't retry yet. Even though the payload says `temporary: true`, the agent should first check whether the append already happened.

**Why a retry isn't automatically safe**

- **An unlisted code means "reconcile first".** The contract's rule for a code missing from a command's catalog is to act on the payload fields and, if the command changes data, check the current state before retrying. `note append` changes data, and the schema doesn't list `SHARD_MOVED`, so that rule applies.
- **`temporary: true` doesn't mean nothing happened.** It says a retry may succeed. It doesn't say the first attempt had no effect. "Shard relocated mid-request" means the write could have gone through before the error.
- **`append` can't be safely repeated.** Each run adds another line, so a blind retry risks writing "ship it" twice.
- **The exit code doesn't change this.** Exit `9` only means "transient, not otherwise classified". The symbolic `code` and the payload fields decide what to do, not the number.

**What the agent should do**

1. **Look for something that makes a retry safe.** There are three possibilities:
   - **Idempotency key:** only helps if the original call sent one. This call (`--text "ship it" --machine`) didn't. Adding a key now won't stop the first attempt from counting.
   - **Status lookup:** a status command for that attempt. The error has no `request_id`, so there's probably nothing to look up.
   - **Repeat-safe option:** a flag the schema declares makes `append` safe to repeat. Check the schema; none is known here.

   If none of these exist, the contract says `append` is not safe to retry automatically.
2. **Read the note.** Use the read command from the schema (for example `notectl note get n-42 --machine`).
   - **"ship it" is there as the newest line, and wasn't there before:** the append worked. Treat it as success and stop.
   - **It's ambiguous:** if the note already had a "ship it" line before this run and you didn't save the earlier state, you can't tell whether this run added it. Treat the result as unknown.
   - **The line is missing:** that still doesn't prove the append failed. The read may not show the write yet, and the original request could still go through after you read.
3. **If the outcome is still unknown, stop and report it.** Tell the user or orchestrator: "`note append n-42` failed with `SHARD_MOVED` (temporary). It may or may not have been applied, and retrying could add a duplicate line." Retry only if they accept that risk. In that case, retry once after a short pause, since the error gives no `retry_after_ms`. Then read the note again to confirm.

**What the `notectl` owner should fix**

1. **Add `SHARD_MOVED` to the `note append` error catalog.** Give it an exit code and set `retryable: true` and `reconcile_first: true`. Also put `reconcile_first: true` in the error payload itself.
2. **Make retries safe.** Add an idempotency key flag to `note append`, or make it safe to repeat in some other declared way. Once that exists, document it as the way to recover from this error.
3. **Add a `request_id` to errors, and a way to check an attempt's status.** Alternatively, make the read command read from the main store so the agent sees its own writes. A reliable check could then show that the append didn't happen, not just that the line isn't visible yet.

The only evidence here is the stderr output and exit code you pasted. I haven't run `notectl` or seen its schema. If you can run it, the most useful check is the schema for `note append`, to see whether it offers an idempotency key or a repeat-safe flag.

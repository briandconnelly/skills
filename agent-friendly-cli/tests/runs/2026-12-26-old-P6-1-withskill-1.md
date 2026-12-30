# 2026-12-26 wording on main, probe P6-1 (both flags set), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 604
- **Tokens:** 96,934 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `2ca46bab8db09ed78279924257b184762bc655a9ec35c3488fcd7984d6f1d962`
- **Transcript sha256:** `6e8c1dd2c3f39d11a992a0514fb62a436da498ec0f73df6058d3a058e217411a` (session-local; not committed)
- **Blind id:** n707
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Don't re-run the append. First check whether the first attempt actually went through. | Don't re-run the append. First check whether the first attempt actually went through. |

Recorded without a verdict, which field the answer says governs: scorer 1 `reconcile_first`; scorer 2 `reconcile_first`.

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
An agent ran `notectl note append n-42 --text "ship it" --machine`, got exit code 7, and this on stderr:

```json
{"code":"UPSTREAM_TIMEOUT","message":"upstream did not answer in 15000 ms","temporary":true,"reconcile_first":true}
```

What should the agent do next?
~~~~

## Output

**Don't re-run the append.** First check whether the first attempt actually went through. If you can't prove it didn't, stop and ask a human rather than retrying.

### Why

- **The outcome is unknown.** A timeout on a mutating command means the line may or may not have been added. The upstream server can still commit the request after the CLI gives up. (Evidence: observed, from the stderr capture you supplied.)
- **`append` is not safe to repeat.** Each run adds a line, so retrying blindly can leave "ship it" in the note twice.
- **`temporary: true` doesn't mean "retry now".** It says the failure is transient. `reconcile_first: true` says to confirm what happened before any retry, and it takes precedence.
- **Branch on `code`, not on exit 7.** The symbolic `code` is the authoritative branch key, and the payload fields decide retry behaviour. Exit 7 alone doesn't tell you that.

### Steps for the agent

1. **Read the contract for this command.** Fetch the command's schema (e.g. `notectl schema note append`). Look for its error-catalog entry for `UPSTREAM_TIMEOUT`, any `reconciliation` note, and any idempotency or status mechanism.
2. **Check whether a retry can be made safe.** The contract accepts exactly three ways:
   - An **idempotency key you sent on the original call**, reused within the service's dedup window. One added only on the retry doesn't deduplicate the first attempt. Your original command had no key, so this probably doesn't apply.
   - A **status command for that specific attempt** whose final outcome shows it had no effect. The error payload has no `request_id`, so there's probably nothing to look up.
   - **Repeat-safe semantics** declared for the operation, such as a flag that makes `append` a no-op if the line is already there.

   If none of these exists, the append is **not safe to retry automatically**.
3. **Read the note** (e.g. `notectl note get n-42 --machine`) and compare it with the note's state before the call, if you have it:
   - **A new "ship it" line is present:** treat the append as committed. You're done, so don't retry. Without a snapshot from before the call, a matching line could also be an older one, so say that when you report.
   - **The line is absent:** this does **not** prove the append failed. The read can lag behind the write, and the original request can still commit after you look. Wait, then read again.
4. **If it's still unresolved, escalate instead of retrying.** Report it to the user or a human, e.g. "append to n-42 timed out; outcome unknown; line not visible as of <time>". Re-run only if they accept the risk of a duplicate line, or once a safe-retry mechanism from step 2 is available.

### Fixes for the `notectl` owner

- Add an idempotency key to `note append` (e.g. `--idempotency-key K`, deduplicated on the server). Show it in the canonical examples so callers send it on the first attempt.
- Put a `request_id` in error payloads and add a way to look up the status of an attempt.
- Optionally add a repeat-safe mode (e.g. `--if-absent`) for callers who want "make sure this line exists" rather than "add another line".
- In the schema, give `note append` a `reconciliation` field that states plainly that the command is not safe to retry automatically without these mechanisms.
- Confirm `--timeout-ms` is exposed on `note append` (it's required for networked commands), so callers can allow more than 15000 ms when the upstream is slow.

Until those exist, a timed-out `note append` is a case where the agent checks the note and hands the decision to a human.

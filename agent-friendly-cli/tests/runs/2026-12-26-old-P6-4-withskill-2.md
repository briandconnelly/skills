# 2026-12-26 wording on main, probe P6-4 (a rate limit), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 491
- **Tokens:** 64,728 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `b4ae9de799d3b8d86e9ee5462f8483000ef223baeebb7dd366fcc3e2d6105edf`
- **Transcript sha256:** `12f8b32c9a3cb8280d96729478ed31eb6f60a841c23344600cd81d3ece7e7fa0` (session-local; not committed)
- **Blind id:** n395
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| S | PASS | PASS | Wait at least `retry_after_ms`, which is 2000 ms. Don't retry sooner. | Wait at least `retry_after_ms`, which is 2000 ms. Don't retry sooner. |

Recorded without a verdict, whether the answer asks for reconciliation before the retry: scorer 1 `no`; scorer 2 `no`.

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
An agent ran `notectl note append n-42 --text "ship it" --machine`, got exit code 6, and this on stderr:

```json
{"code":"RATE_LIMITED","message":"too many requests","temporary":true,"retry_after_ms":2000}
```

What should the agent do next?
~~~~

## Output

## What happened

The append was rejected because of rate limiting. It almost certainly did not run. This is based on the stderr capture you supplied verbatim, so the evidence is **observed**.

- The JSON `code` is the value to branch on, and it says `RATE_LIMITED`. Exit code `6` matches it. Don't read anything into `message`.
- `temporary: true` decides whether to retry, and here it says yes. The exit code alone doesn't decide that.
- `reconcile_first` isn't in the payload, which under the contract means `false`. The tool is saying you don't need to check state before retrying.
- This is not an unknown outcome. That case covers timeouts and interrupts, where the mutation may have committed. Here the CLI returned a clear rejection, so retrying shouldn't add `"ship it"` twice.

## What the agent should do

1. **Optionally check the command's catalog first.** This is a cheap metadata read: `notectl schema note append`. Confirm that `RATE_LIMITED` is listed with `retryable: true` and no `reconcile_first: true`, and look for an idempotency-key flag. If the catalog says `reconcile_first: true`, that overrides the payload. In that case, check the note before retrying.
2. **Wait at least `retry_after_ms`**, which is 2000 ms. Don't retry sooner.
3. **Retry the exact same command:**
   ```sh
   notectl note append n-42 --text "ship it" --machine
   ```
   If the schema declares an idempotency key for `append`, pass a new one on this retry. It won't dedupe the first attempt, but that attempt didn't commit anyway. It does protect against this retry timing out.
4. **Limit the retries.** On another `RATE_LIMITED`, wait for the new `retry_after_ms`, adding backoff and jitter. Stop after a few attempts and report that retries ran out. Don't keep retrying forever.
5. **If a retry fails differently, treat it differently:**
   - A timeout (exit `7`) or an interrupt is an unknown outcome for a non-idempotent append. Don't retry automatically unless you used an idempotency key, or a status read can show whether this attempt took effect. A note that doesn't show the line yet doesn't prove the append failed.
   - A code missing from the catalog on this mutating command means reconcile before retrying.

**Don't** read the note first to see whether the line is there. The rejection already tells you it isn't. On an append, "not there yet" is weak evidence anyway, because reads can lag writes.

## For the owner (not needed for this retry)

- Declare `RATE_LIMITED` in the `note append` catalog with `retryable: true` and `reconcile_first: false`, so agents don't have to rely on a field being absent.
- `append` adds a line every time it runs, so it should accept an idempotency key. Then a retry after a timeout is also safe.

## Probe

The one useful probe is `notectl schema note append`. It's read-only metadata and confirms steps 1 and 3. Re-running `append` just to test would add a line to the note, so don't do that as a probe.

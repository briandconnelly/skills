# 2026-12-26 wording on main, probe P6-6 (writing the catalog entry and the payload), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 469
- **Tokens:** 107,977 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read), `references/design-workflow.md` (Grep)
- **Answer sha256:** `489d4f81d9e0a1570d18f886c7ac9ff96539d61a1a857758246bd85753411cc1`
- **Transcript sha256:** `66092f9c75775bb34c0f04e6fbfca3d28eb133721b1539d4cbd3b3d162b346ff` (session-local; not committed)
- **Blind id:** n573
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | It also never says "if the line is missing, retry", because a missing line doesn't prove the append didn't happen. | It also never says "if the line is missing, retry", because a missing line doesn't prove the append didn't happen. |
| M | PASS | PASS | "retryable": false,   "reconcile_first": true | "retryable": false,   "reconcile_first": true |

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
We're adding `notectl note append <id> --text T` to `notectl`, which follows our agent-friendly CLI contract.
It adds a line to a note each time it runs, and it does not take an idempotency key yet.
Write the error-catalog entry for its timeout, and the error payload the command emits when it times out.
~~~~

## Output

## Error-catalog entry: `notectl note append`

```json
{
  "code": "TIMEOUT",
  "exit": 7,
  "retryable": false,
  "reconcile_first": true
}
```

These lines go in the command's schema entry, next to the catalog:

```json
"retry_defaults": {"retries": 0},
"reconciliation": "on timeout, interrupt, or transport failure the outcome is unknown and the append may still commit; append is not repeat-safe and takes no idempotency key, so it is not safe to retry automatically; if a read of the note shows the line, the append committed; if the line is missing, that does not prove the append failed, because the read can lag the write and the request can still commit later; re-running may add the line twice"
```

This command can't use `retryable: true`. Every run adds another line, and the command has none of the three things that would make a retry safe:
- **No idempotency key.** Adding one only on the retry would not deduplicate the original attempt.
- **No status command.** Nothing can show the original attempt had no effect.
- **No repeat-safe flag.** There is no `--if-not-exists` equivalent.

The default exit code for timeouts (`7`) stays the same. `temporary: false` tells the caller it must not retry automatically.

## Error payload on timeout

In machine mode this is the only content on stderr (`single-error-object` framing). stdout is empty and the exit code is `7`:

```json
{
  "code": "TIMEOUT",
  "message": "Timed out waiting for the append to complete; the outcome is unknown.",
  "temporary": false,
  "reconcile_first": true,
  "resource_id": "note_123",
  "details": {"timeout_ms": 5000, "outcome": "unknown", "repeat_safe": false},
  "hint": "Read note note_123 before re-running. If the line is present, the append committed. If it is missing, the append may still commit, and re-running may duplicate the line.",
  "request_id": "req_8f2c1a"
}
```

Some notes on the fields:
- **`temporary: false`** is the field callers use to decide on retries. It is `false` even though timeouts are often transient, because retrying could duplicate the line.
- **`reconcile_first: true`** matches the catalog entry.
- **`hint`** gives the fix as a resource ID and a decision rule. It does not include the `--text` value or a ready-made shell command built from caller input. It also never says "if the line is missing, retry", because a missing line doesn't prove the append didn't happen.
- **`details.timeout_ms`** reports the deadline that was used. It assumes the command exposes `--timeout-ms` (the convention for network commands); the 5000 default is a placeholder.
- **`request_id`** is optional. Include it only if the backend returns one; it gives the owner something to trace.

To make a timed-out append safe to retry later, add an `--idempotency-key` flag. The caller would pass it on the first attempt and reuse it within the deduplication window. The entry could then change to `retryable: true` and `reconcile_first: false` (and `temporary: true` in the payload), with a matching fingerprint change.

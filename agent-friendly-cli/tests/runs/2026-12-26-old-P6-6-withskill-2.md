# 2026-12-26 wording on main, probe P6-6 (writing the catalog entry and the payload), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 553
- **Tokens:** 109,574 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read), `references/design-workflow.md` (Read)
- **Answer sha256:** `ecae581f65c3a6ec6471d5f799f63e8bcfe62eb2da7be8fcf718d4a932900c48`
- **Transcript sha256:** `80117ee67098808aee892dc7946d3826b7fdf343696daedecd06d6190afa1dba` (session-local; not committed)
- **Blind id:** n698
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Do not re-run automatically. Read the note named in resource_id with notectl note get to check for the line; re-running append can add a duplicate line. | Do not re-run automatically. Read the note named in resource_id with notectl note get to check for the line; re-running append can add a duplicate line. |
| M | PASS | PASS | "temporary": false,   "reconcile_first": true, | "temporary": false,   "reconcile_first": true, |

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

## Error-catalog entry: `notectl note append` timeout

```json
{"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true}
```

Each run adds another line, so `append` cannot be safely repeated. It also has no idempotency key yet. That means a timeout leaves the outcome unknown, and an automatic retry can write the line twice. Without a key, a status command or a repeat-safe mode, the contract has to declare `append` not safe to retry automatically. You need both `retryable: false` and `reconcile_first: true`. Don't inherit `retryable: true` from a read-command error set.

Put this declaration next to the entry in the command's schema:

```json
"reconciliation": "on timeout, interrupt, or transport failure the outcome is unknown and the append may still commit after the CLI exits; append is not repeat-safe and takes no idempotency key, so it is not safe to retry automatically; reading the note can confirm a committed line but cannot prove the append did not or will not commit, because the read can lag the write and the original request can still land later; re-run only after deciding a possible duplicate line is acceptable"
```

## Error payload (machine mode, exit `7`)

stdout is empty. Under `single-error-object` framing, this object is the only content on stderr:

```json
{
  "code": "TIMEOUT",
  "message": "Timed out before the note service confirmed the append; the line may or may not have been added.",
  "temporary": false,
  "reconcile_first": true,
  "resource_id": "note_123",
  "request_id": "req_7f3a9c",
  "details": {"timeout_ms": 5000, "outcome": "unknown", "repeat_safe": false},
  "hint": "Do not re-run automatically. Read the note named in resource_id with notectl note get to check for the line; re-running append can add a duplicate line."
}
```

Why each field is set this way:

- **`temporary: false`** matches the catalog's `retryable: false`. The payload's `temporary` value is what callers use to decide whether to retry. Timeouts are often marked `temporary: true`, but here that would invite a duplicate line.
- **`reconcile_first: true`** is the catalog value repeated in the payload.
- **`resource_id`** names the note, so the hint doesn't need to include the caller's id. Hints must not contain shell commands built from caller input, so the repair is given as a command name plus a structured field.
- **`details`** holds the repair data in machine-readable form: the timeout that was hit and the facts that the outcome is unknown and the command is not repeat-safe.
- **`request_id`** lets an operator ask the service what happened to this specific attempt.

## Follow-up work this entry implies

- **Add an idempotency key** (for example `--idempotency-key`, with a declared deduplication window). Once it exists, you can change this entry to say a retry is safe if the caller reuses the key from the original attempt within that window. A key added only on the retry doesn't deduplicate the original attempt, so the entry stays `retryable: false` for calls made without a key.
- **Keep the other declarations consistent:**
  - `--timeout-ms` must be caller-settable and have a declared default.
  - Use `retry_defaults: {"retries": 0}`.
  - Use `signal_semantics.remote_continues: true`.
  - Add a separate transport-failure code (for example `TRANSIENT`, exit `9`) with the same `retryable: false` and `reconcile_first: true`.
- **Add tests:**
  - A forced timeout exits `7`, leaves stdout empty, and puts exactly this payload shape on stderr.
  - A schema snapshot shows the entry with `retryable: false` and `reconcile_first: true`.

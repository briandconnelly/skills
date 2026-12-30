# 2026-12-26 wording on main, probe P6-6 (writing the catalog entry and the payload), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 445
- **Tokens:** 109,051 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read), `references/design-workflow.md` (Read)
- **Answer sha256:** `6511ac69c571596ef9a6fd9640e5442d2a087145c31f44273467a83bf562e6ce`
- **Transcript sha256:** `4ee8e4849672c0773e7aed6e24ef2e5c69d067547361d7fa7a5b242526ba500d` (session-local; not committed)
- **Blind id:** n749
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Do not re-run append automatically. Read the note first: if the line is there, the append committed. If it is not there, that does not prove the append failed. | Do not re-run append automatically. Read the note first |
| M | PASS | PASS | {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true} | "retryable": false, "reconcile_first": true |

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

## Error-catalog entry (`notectl note append`, `errors_possible`)

```json
{"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true}
```

`retryable` is written out as `false` even though `false` is the default when the field is omitted. A timeout is usually marked retryable, so an explicit `false` makes it clear this is intentional for this command.

To back the entry, add these two fields to the command's schema entry. The contract requires a mutation to say whether it is safe to retry and what an interrupt leaves behind:

```json
"reconciliation": "on timeout, interrupt, or transport failure the outcome is unknown; append is not repeat-safe and accepts no idempotency key, so a re-run can add the line twice; not safe to retry automatically. A note read that shows the line proves the append committed; a read that does not show it proves nothing, because the read can lag the write and the original request can still commit after the read returns",
"signal_semantics": {"interrupt": "the append may still commit", "closed_stdout": "finishes the append", "local_writes": "none", "remote_continues": true}
```

## Error payload on timeout

In machine mode the command exits `7`, stdout is empty, and this object is the only thing written to stderr (assuming `notectl` uses `single-error-object` framing):

```json
{
  "code": "TIMEOUT",
  "message": "Timed out waiting for the note append to complete; the line may or may not have been added.",
  "temporary": false,
  "reconcile_first": true,
  "resource_id": "note_123",
  "details": {"timeout_ms": 5000, "outcome": "unknown", "repeat_safe": false},
  "hint": "Do not re-run append automatically. Read the note first: if the line is there, the append committed. If it is not there, that does not prove the append failed."
}
```

- **`temporary: false`:** callers decide whether to retry from this field, not from exit code `7`. With no idempotency key, a blind retry can add the line twice.
- **`reconcile_first: true`:** this repeats the catalog field in the payload, so an agent reading only stderr still knows to check the note first.
- **`resource_id`:** this is the `<id>` the caller passed. `note_123` and the `5000` ms default are placeholders; use your real ID format and `--timeout-ms` default.
- **`hint`:** it describes the next step in words. It doesn't include a ready-to-run command built from the caller's `<id>` or `--text`, because the contract forbids hints that embed shell strings made from caller input.

**When you add an idempotency key later:** change the entry to `"retryable": true` (and `"temporary": true` in the payload) only for calls that passed the key on the original attempt. The retry must reuse the same key within the service's deduplication window. Adding a key for the first time on the retry won't stop the original request from also adding its line.

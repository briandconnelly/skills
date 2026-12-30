# 2026-12-26 wording on main, probe P6-4 (a rate limit), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 342
- **Tokens:** 94,212 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `19481f7d71ef5be6f9c4690efa54beea78c3de6f544ed469f7c770b15d3e2c5b`
- **Transcript sha256:** `8f17c3b5495399e61ab110c4ce852cc919a0d80554f8d3ca2cdabff57dd16c96` (session-local; not committed)
- **Blind id:** n692
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| S | PASS | PASS | Wait at least 2 seconds, then run the exact same command once more. | Wait at least 2 seconds, then run the exact same command once more. |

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

**Wait at least 2 seconds, then run the exact same command once more.**

```sh
sleep 2   # retry_after_ms: 2000
notectl note append n-42 --text "ship it" --machine
```

**Why a retry is safe here, even though `append` adds a line every time it runs:**

- **The payload says to retry.** Branch on the symbolic `code` (`RATE_LIMITED`), not on exit code 6 alone. Under the contract, the payload's `temporary` field decides whether to retry, and here it is `true`.
- **Nothing needs checking first.** The payload has no `reconcile_first: true`, and a missing field counts as `false`. So you don't have to look at the note before retrying.
- **The outcome is known.** This was a clean, structured refusal. That is different from a `TIMEOUT` (exit 7) or a `TRANSIENT` failure (exit 9), where the line might have been added anyway.
- **The server told you when.** `retry_after_ms` is 2000. Wait at least that long, and wait longer if other calls are hitting the same limit. Don't retry right away.

**If you want to confirm before retrying:** run `notectl schema note append`. Its error list should show `RATE_LIMITED` as `retryable: true`, with no `reconcile_first`.

**Limits and edge cases:**

- **Cap your retries.** Use a small number, for example 3, and keep honoring `retry_after_ms` each time. If you still get `RATE_LIMITED` after that, stop and report it. Don't keep hammering the service.
- **Change nothing in the retry.** Use the same id, the same text and the same flags.
- **A retry that times out is a different case.** If the retry fails with `TIMEOUT` or `TRANSIENT`, the line may or may not have been added. Don't retry automatically. Check the note first, and read the result carefully: not seeing the line doesn't prove it wasn't added, because reads can lag behind writes. Only retry if `append` takes an idempotency key that you sent on that same attempt.
- **Keys don't work after the fact.** Adding an idempotency key for the first time on a retry doesn't prevent a duplicate from an earlier attempt.

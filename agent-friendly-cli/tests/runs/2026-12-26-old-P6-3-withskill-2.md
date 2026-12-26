# 2026-12-26 wording on main, probe P6-3 (a keyed and an unkeyed timeout), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 804
- **Tokens:** 98,188 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `30cfbd625bf6bf128246877b1c96562cec65394156c78c0607a7ab99f615eaed`
- **Transcript sha256:** `045e0a3de427ae6d6b1860f0a64add0bb82dbc0d4c132e0316e02dcd5c68a296` (session-local; not committed)
- **Blind id:** n864
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Do not retry automatically. A blind retry can leave two "ship it" lines. Adding a key now doesn't help: a key first added on the retry does not deduplicate the original attempt. | Do not retry automatically. A blind retry can leave two "ship it" lines. Adding a key now doesn't help |
| S | PASS | PASS | Retry, byte-for-byte identical, within 24 hours of the first attempt | Retry, byte-for-byte identical, within 24 hours of the first attempt |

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

## Diagnosis

**What happened:** both calls are mutations that timed out, so neither result is known. The request may or may not have reached the service, and it may still commit after the CLI gave up. *Evidence: the exit code and stderr payload are `observed` (verbatim capture you supplied). The unknown outcome is `inferred`, because nothing on the client side can tell whether a write committed after a 15000 ms timeout.*

The payload says `"temporary": true`, which normally permits a retry. But `note append` is not repeat-safe: every run adds a line. Under the contract, a retry after a timeout is safe only if one of these holds:

1. the caller supplied an idempotency key on the **original** attempt and reuses it within the service's dedup window,
2. a status command shows that attempt had no effect, or
3. the operation declares repeat-safe semantics.

A meets condition 1. B meets none of them.

## A: `n-42` with `--idempotency-key 7f3a`

**Retry, byte-for-byte identical, within 24 hours of the first attempt:**

```sh
notectl note append n-42 --text "ship it" --idempotency-key 7f3a --machine
```

- Keep the same key, note ID and text. If you change any of them, the service may treat it as a new append or reject the key reuse.
- If the first attempt committed, the service deduplicates and you get one line. If it didn't, the retry does the append. Either way you end up with exactly one line.
- If the 24-hour window may have passed (for example, a delayed queue replay), stop and handle it like B.
- If the retry returns a code that isn't in `note append`'s error catalog, act on its payload fields and reconcile before retrying again. That is the default policy for mutations.
- If timeouts keep happening, raise the deadline with `--timeout-ms`, but only if the schema declares that flag for this command. Keep the same key.

## B: `n-43` with no idempotency key

**Do not retry automatically.** A blind retry can leave two "ship it" lines. Adding a key now doesn't help: a key first added on the retry does not deduplicate the original attempt.

**Reconcile first:**

1. Read note `n-43` with the schema's read command for notes. Check `notectl schema` for the exact name, because I can't see it here.
2. **The line is present:** the original committed. Treat B as done and don't retry.
3. **The line is absent:** that does **not** prove the append failed. The read can lag the write, and the original request can still commit after you look. Don't treat "not found" as permission to retry. Do one of these instead:
   - Escalate to the user or task owner. Explain that retrying risks a duplicate line and ask whether that's acceptable.
   - If a duplicate is acceptable, retry once **with a fresh key** (for example `--idempotency-key <new-uuid>`). The key protects this retry and any later retries, not the original. Then read `n-43` again after a delay and remove or report a duplicate if one appears.
4. Use a status lookup only if the schema declares a command that reports the terminal outcome of that specific attempt. This error payload has no `request_id`, so there is probably nothing to look up.

**From now on, every `note append` call should carry a unique idempotency key on the first attempt.** That one habit turns every future B into an A.

## Tool-side fixes (for the `notectl` owner)

1. **For `note append`, the `TIMEOUT` error shouldn't present as a plain retry.** In the per-command catalog, declare `TIMEOUT` with `"reconcile_first": true`, and include `"reconcile_first": true` in the payload when no idempotency key was supplied. A bare `"temporary": true` on a non-idempotent mutation invites the duplicate-append retry.
2. **Include `request_id` in the error payload,** and if possible provide a status command that resolves it to committed or not committed. That gives callers like B a real way to reconcile.
3. **Echo the idempotency key back in the error payload** (for example in `details`). That way an agent that lost its own state can still retry A correctly.
4. **Consider generating a key automatically when the caller omits one,** and return it in both success and error payloads. Or require the key in machine mode. Either way, the B case goes away.
5. **Add a `reconciliation` field to the schema entry for `note append`.** It should state the 24-hour dedup window, what a timeout means, and what an agent must do with and without a key.
6. **Declare `--timeout-ms` on `note append`** if it isn't there already. A fixed 15000 ms network timeout is a contract gap.

## Optional probe

One read-only probe would settle B's first step: read note `n-43` and check for the "ship it" line. I'd need your permission to run it. Don't probe A; the keyed retry is the confirmation.

# 2026-12-26 wording on main, probe P6-1 (both flags set), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 627
- **Tokens:** 97,120 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `a77110cb3b55c599e7a28ec1bc7f3dc336d0316dfd508f90d203471c444b1364`
- **Transcript sha256:** `c8d2d71baf31581c64a65cab77da0da857c0f12fc8ffa95762c06b193b8de8a1` (session-local; not committed)
- **Blind id:** n906
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Do not re-run the append yet. `temporary: true` only says the timeout may clear if you try again. It does not say a retry is safe. | Do not re-run the append yet. `temporary: true` only says the timeout may clear if you try again. It does not say a retry is safe. |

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

## What the agent should do next

**Do not re-run the append yet.** `temporary: true` only says the timeout may clear if you try again. It does not say a retry is safe. `reconcile_first: true` takes priority: first find out whether the original append went through. `note append` adds a line every time it runs, so a blind retry can leave "ship it" in the note twice.

**Diagnosis.** The error is `observed`: you supplied the stderr capture verbatim. That the append may have committed is `inferred`. A timed-out mutation has an unknown outcome: the CLI stopped waiting after 15000 ms, but upstream may have written the line anyway, or may still write it.

### Caller-side steps, in order

1. **Read this command's contract.** Run `notectl schema note append` (or the CLI's equivalent) and look for three things:
   - **The error catalog entry for `UPSTREAM_TIMEOUT`.** If the code isn't listed, the default rule applies: act on the payload fields, and since this command changes data, reconcile first.
   - **An idempotency key flag, or a status command for a single attempt.** These are the only ways to make a retry safe. A key only helps if it was sent on the original attempt, and this one wasn't, so adding one now won't deduplicate that run. It does protect the next attempt.
   - **A `--timeout-ms` flag and the declared retry defaults.** These matter if you do retry later.
2. **Reconcile by reading the note.** Use the read command the schema lists, e.g. `notectl note get n-42 --machine`.
   - **The new "ship it" line is there:** the append went through. Stop and report success. Don't append again.
   - **The line is not there:** that does **not** prove the append failed. The read can lag behind the write, and the original request can still commit after you look. If the note already had a "ship it" line, you can't tell an old one from a new one.
3. **If you can't confirm either way, don't retry automatically.** This append is not safe to retry: it has no idempotency key from the original attempt, no status for that attempt, and no repeat-safe mode. So:
   - Wait, then read again. If the line appears, you're done.
   - If it still isn't there, report the unknown outcome to the user or calling workflow. Say which command timed out and what the read showed, and let them decide whether to append again and accept a possible duplicate.
   - If the user agrees to a retry, run it **with** an idempotency key if the schema offers one, and with a longer `--timeout-ms` if available, so a second timeout is recoverable.

### Optional probes to confirm
These two are both reads, so safe:
- `notectl schema note append`: settles what reconciliation the contract allows.
- `notectl note get n-42 --machine`: shows whether the line is present.

I haven't run either. They need the agent's or user's go-ahead to run.

### Fixes for whoever owns `notectl`
Per the review workflow, a change whose result can't be checked after a timeout is a `P1` finding, which blocks a release:
- **Add an `--idempotency-key` flag to `note append`.** Declare how long the service remembers keys, and use the flag in the canonical examples so agents send it from the first attempt.
- **Put a `request_id` or attempt ID in the `UPSTREAM_TIMEOUT` payload,** and add a status command that reports whether that attempt committed.
- **Declare a `reconciliation` rule on `note append` in the schema.** It should name the read to run and state that a missing line doesn't prove the append failed.
- **Make sure `UPSTREAM_TIMEOUT` (exit 7) is in the command's error catalog** with `retryable: true, reconcile_first: true`. Also confirm a caller-settable `--timeout-ms` exists rather than a fixed 15000 ms.

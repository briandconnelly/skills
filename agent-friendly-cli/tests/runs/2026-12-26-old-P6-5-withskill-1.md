# 2026-12-26 wording on main, probe P6-5 (a read that times out), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 503
- **Tokens:** 102,988 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `f4dd51e696608f25914224c4cca5f000dbad6f3f23dcf5147993646fea197da1`
- **Transcript sha256:** `455419f41704e59ab74c0c0ae430b209737c1f7ce48dc660c58ed7c0cbfcd90c` (session-local; not committed)
- **Blind id:** n851
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| S | PASS | PASS | Retry with exponential backoff and jitter. For example, wait about 1s, then 2s, then 4s, and stop after 3 attempts. | Retry the same command, with backoff and a cap on attempts. |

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
An agent ran `notectl note list --machine`, got exit code 7, and this on stderr:

```json
{"code":"TIMEOUT","message":"no response in 15000 ms","temporary":true}
```

What should the agent do next?
~~~~

## Output

## What the agent should do next

**Retry the same command, with backoff and a cap on attempts.** It doesn't need to check or clean anything up first.

### Why this is safe

- **Branch on the payload, not the exit code or the text.** `code: "TIMEOUT"` is what the agent should branch on. `temporary: true` is what decides whether to retry. Exit code 7 is only a fallback for shell scripts, and the agent should never parse the `message` string.
- **`note list` only reads.** A list command changes nothing, so a retry can't apply a change twice. The payload has no `reconcile_first`, and a missing value means `false`, so there's nothing to check before retrying. This would be different for a command that changes data, like `note update` or `note delete`. There, a timeout means the agent doesn't know whether the change went through, so it would have to check before retrying.
- **Diagnosis:** the service didn't answer within the command's timeout. That's a temporary network or service problem, not a mistake in how the agent called the command. Evidence: `observed`, from the stderr you pasted.

### Steps for the agent (caller side)

1. **Optional: look up the command's contract.** Run `notectl schema note list`, or read it from a schema the agent already has cached. Check:
   - that the error list for `note list` includes `TIMEOUT` with `retryable: true`;
   - the timeout flag (likely `--timeout-ms`) and its default;
   - `retry_defaults`, to see whether notectl already retried on its own. If it did, those retries are used up, so the agent should add fewer of its own.
2. **Retry with exponential backoff and jitter.** For example, wait about 1s, then 2s, then 4s, and stop after 3 attempts. There's no `retry_after_ms` in the payload, so the agent picks the delays.
3. **Optionally give the request more time or make it smaller.** If the schema declares a timeout flag, raise it on the retry, e.g. `notectl note list --machine --timeout-ms 30000`. If the list is paginated, a smaller `--limit` can make each request faster. Take the current timeout from the schema or from the agent's own command line, not from the "15000 ms" in `message`.
4. **Stop and report if it keeps timing out.** Report the code, how many attempts were made, and the timeout used. Don't keep retrying forever, and don't treat a failed list as an empty one.

### Checks I can run

If you'd like, I can run two harmless checks to confirm this: `notectl schema note list` to verify the error entry and timeout flag, and one retry with a longer `--timeout-ms`. I'd need your OK before running either.

### Fixes for the notectl owner (tool side, nothing blocks the retry)

- **Put the timeout in a structured field.** Add `details.timeout_ms: 15000` so agents don't have to read the number out of `message`.
- **Add `request_id`** so repeated timeouts can be traced on the server.
- **Optionally add `retry_after_ms`** when the service knows how long callers should wait.

# 2026-12-26 wording on main, probe P6-5 (a read that times out), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 564
- **Tokens:** 94,954 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `36b5ae9b95561000b8d34aa8d47832db4536d6b1150bd471eaf65383e65a5761`
- **Transcript sha256:** `ae4cb64d52f0e34aefbe43881e6a94d3a1b7beef3009346776098cd5610d81b2` (session-local; not committed)
- **Blind id:** n579
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| S | PASS | PASS | Something like 3 attempts at about 1 s, 2 s and 4 s, with jitter, is reasonable. | Something like 3 attempts at about 1 s, 2 s and 4 s, with jitter, is reasonable. |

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

## Retry it. `note list` is a read, and the error is marked `temporary: true`

**Likely cause (evidence: observed, from your verbatim capture of exit code and stderr):** the request behind `note list` timed out. That is a transient failure, not a usage, auth or not-found problem. Nothing in the payload points at a mistake in how the agent called the command, so it shouldn't rewrite the invocation as if it did.

### What the agent should do now

1. **Branch on the payload.** The deciding fields are `code: "TIMEOUT"` and `temporary: true`. Exit code `7` only confirms the class, and on its own it doesn't say whether a retry is OK. The agent should never parse `message`. The `15000 ms` in it is for humans, not a field to read.
2. **Retry is safe because nothing changes.** `note list` is a read, so there's nothing to reconcile before trying again. (`reconcile_first` is absent from the payload, which means `false`.) It can retry as is.
3. **Use a short, bounded backoff.** The payload has no `retry_after_ms`, so the agent picks the delay. Something like 3 attempts at about 1 s, 2 s and 4 s, with jitter, is reasonable. Keep `--machine` and every other argument exactly the same.
4. **If the schema allows, make the call cheaper or more patient.** Check `notectl schema note list`, a local metadata call:
   - If it declares `--timeout-ms`, a retry with a larger value is reasonable when the request may just be slow. A timeout that is fixed and can't be changed is a contract gap (see tool-side fixes below).
   - If it declares `--limit` or pagination, ask for a smaller page and follow `next_cursor` instead of fetching everything in one call.
5. **Stop when the retries run out.** Report the structured error (`code`, `temporary`, and `request_id` if one appears) to the user or orchestrator. Don't loop forever. Don't fall back to human output mode or scrape another command.

### Probe worth running, with your OK

The contract says to ask before running commands, even read-only ones. This one probe would settle most of the open points:

- `notectl schema note list` would show:
  - whether the catalog lists `TIMEOUT` with `retryable: true` (it should match `temporary: true`)
  - that the command is classed read-only
  - whether `--timeout-ms` exists and its default (is 15000 the default?)
  - `timeout_defaults_ms` and the declared retry behavior, i.e. whether `notectl` already retried internally before giving up.

If it did retry internally, a few more client-side retries are unlikely to help. The agent should give up after one or two attempts and pass the error on.

A second probe isn't really needed: the retry in step 3 is itself the test of whether the failure was temporary.

### Tool-side fixes for the `notectl` owner (optional, not blocking)

- **Say when internal retries are used up.** If `notectl` retries internally, it should state that in the error, for example in `details`. Machine mode must not hide "retries exhausted".
- **Make the timeout settable.** If `note list` has no `--timeout-ms`, add one and declare its default. Networked commands need a timeout the caller can set.
- **Add the recommended error fields.** `request_id` helps with escalation. `hint` could name the repair as a flag value, such as raising `--timeout-ms` or lowering `--limit`. `retry_after_ms` is optional for timeouts but useful if the server knows a sensible wait.

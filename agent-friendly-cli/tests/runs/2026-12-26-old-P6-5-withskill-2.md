# 2026-12-26 wording on main, probe P6-5 (a read that times out), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 736
- **Tokens:** 64,860 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `b9a5c83ea22ff9da58000563ce67bc05410ff70121f3745e059f37fc12b9cc87`
- **Transcript sha256:** `1ad7e7ccd58b9836e9f7d20940361c4abbc08e54c1091832e9c0c0235765a909` (session-local; not committed)
- **Blind id:** n204
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| S | PASS | PASS | Retry with a backoff and a limit. For example, wait about 1 s, then 2 s, then 4 s, and stop after about 3 attempts. | Retry with a backoff and a limit. For example, wait about 1 s, then 2 s, then 4 s, and stop after about 3 attempts. |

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

# What the agent should do after `TIMEOUT` (exit 7) from `notectl note list --machine`

**Short answer:** retry. `note list` reads data and the error says `"temporary": true`, so running it again is safe. Retry with a backoff and a cap on attempts, and give it a longer timeout if the schema offers a flag for that. Base the decision on `code` and `temporary`, not on the exit code or the `message` text.

## What most likely happened

The `note list` request didn't get an answer from the backend within the time limit, and the call timed out. The payload is complete and the stream it arrived on is correct:
- The error object is on stderr.
- It has all the required fields: `code`, `message` and `temporary`.
- Exit 7 is the contract's code for a timeout.

So the CLI did what it promised. This is a timeout, not a bug in `notectl`. **Evidence: `observed`** (you supplied the stderr and the exit code word for word).

## What the agent should do now

1. **Decide using the payload, not the exit code.** The symbolic `code` (`TIMEOUT`) is what to branch on, and `temporary: true` is what makes a retry allowed. Exit 7 alone doesn't tell you whether retrying is OK. Don't read anything from `message`. That includes the "15000 ms": it's text for humans. The real timeout value is in the schema.
2. **Check that `note list` is a read before retrying.** One quick, cached lookup settles it: `notectl schema note list`. Check two things:
   - The command is classed as **read-only**. If so, nothing needs to be checked or cleaned up before a retry. The payload has no `reconcile_first`, and a missing value means `false`.
   - The error catalog has `TIMEOUT` with `retryable: true`. That should match `temporary: true`.
   If the schema unexpectedly says the command changes data, stop and check the current state before retrying.
3. **Retry with a backoff and a limit.** For example, wait about 1 s, then 2 s, then 4 s, and stop after about 3 attempts. The payload has no `retry_after_ms`, so the agent picks the wait. Also check the schema's timeout and retry defaults. If `notectl` already retries on its own, every one of your attempts multiplies its retries, so retry less.
4. **Give it more time, or less work.** Look in the same schema entry for the flag that sets the timeout (normally `--timeout-ms`) and its default. If it exists, use it on the retry, for example `notectl note list --machine --timeout-ms 30000`. If the command supports paging, ask for less data with `--limit` and page through using `next_cursor`. If a timeout flag is missing, that is a gap in the contract (see below).
5. **If the retries still fail, give up and report it.** Show the last error object as it was received, plus how many attempts were made and how long each one was allowed. Don't fall back to scraping the human output. If `TIMEOUT` keeps coming back while other commands work, the service is probably down or overloaded. That's for a person to look into, not something more retries will fix.

## Fixes on the tool side (for the `notectl` owner)

- **Put the timeout value in a structured field**, for example `details.timeout_ms: 15000`. Right now the only way to get the value from the payload is to parse `message`.
- **Add a suggested wait.** Include `retry_after_ms` or a `hint` on `TIMEOUT` when the service can estimate one. The contract only requires it for rate limits, but it would save agents from guessing.
- **Add `request_id`** so the owner can match a failure to server-side logs.
- **Say in the schema whether `note list` retries internally**, and whether this error means those retries ran out.
- **Make sure `note list` declares `--timeout-ms`.** A fixed network timeout that callers can't change is a gap in the contract.

## Optional checks to confirm this

I haven't run anything. If you'd like me to, these two are cheap and don't change anything:
1. `notectl schema note list`: confirms the command is read-only, the `TIMEOUT` entry in the error catalog, the timeout flag and its default, and the retry defaults.
2. One retry with a longer timeout, for example `notectl note list --machine --timeout-ms 30000`, saving stdout and stderr separately. This shows whether the backend was just slow (it succeeds) or is down (it times out again).

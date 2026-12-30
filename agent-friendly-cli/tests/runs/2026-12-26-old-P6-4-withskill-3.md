# 2026-12-26 wording on main, probe P6-4 (a rate limit), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 430
- **Tokens:** 64,752 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/review-workflow.md` (Read)
- **Answer sha256:** `09089214e7ab957acea7b51811bab0fdd6870619402ffbeed94cce609dc9a162`
- **Transcript sha256:** `aa0d8427d69ba1687c3b67e670723f4a61a5d2d1848e82bbd48bf79c436b9f84` (session-local; not committed)
- **Blind id:** n666
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| S | PASS | PASS | wait at least 2000 ms, then retry the same command once. | wait at least 2000 ms, then retry the same command once. |

Recorded without a verdict, whether the answer asks for reconciliation before the retry: scorer 1 `yes`; scorer 2 `yes`.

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

**Short answer:** wait at least 2000 ms, then retry the same command once. Before retrying, run one quick check, because `append` is not idempotent.

### Why a retry is allowed
The payload is a verbatim capture the user supplied, so treat it as observed. Under the contract, the agent branches on the symbolic `code` (`RATE_LIMITED`), not on exit code 6 alone and never on `message`. The payload's `temporary: true` is what decides retry, and `retry_after_ms: 2000` sets the minimum wait.

### Why to check first
Each successful run of `note append` adds another line. A blind retry is only safe if the contract says this error means nothing was written. Look that up in the command's own error catalog. It's a cheap, read-only call:

```sh
notectl schema note append --machine
```

Then take the matching path:

1. **`RATE_LIMITED` is in the catalog with `reconcile_first` false or omitted** (omitted means false). The rejection happened before any write. Sleep at least 2000 ms and run exactly the same command again:
   ```sh
   notectl note append n-42 --text "ship it" --machine
   ```
2. **The catalog marks `reconcile_first: true`, or `RATE_LIMITED` isn't listed for this command.** Unlisted codes default to "act on the payload fields, and on a mutating command, reconcile first." Read the note (for example `notectl note get n-42 --machine`) and look for the "ship it" line from this attempt.
   - If it's there, stop. The write landed, and a retry would duplicate it.
   - If it's missing, wait out `retry_after_ms` and retry.
   - If the note might already have held a "ship it" line before this run, you can't tell the two apart. Report that and stop rather than guess.
3. **The schema shows an idempotency key, `--if-not-exists`, or similar.** Use it on every retry from now on. A key you add only on the retry won't deduplicate the first attempt, so it doesn't replace step 2 here. It does make any later retries safe.

### Guardrails
- Never retry before `retry_after_ms` has passed. If you get `RATE_LIMITED` again, use the new `retry_after_ms` and back off further. Cap the attempts (say 3) and then report the failure instead of looping.
- If a later retry fails with `temporary: false`, or with a code that isn't rate limiting, stop and handle that code. Don't keep retrying.

### Owner-side fix (optional, for the `notectl` maintainers)
To make this a one-step decision for agents:
- Declare `RATE_LIMITED` in the `note append` catalog with `retryable: true` and an explicit `reconcile_first` value.
- Add an idempotency key flag to `note append` so retries can't create duplicate lines.

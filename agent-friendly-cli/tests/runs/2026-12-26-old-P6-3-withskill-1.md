# 2026-12-26 wording on main, probe P6-3 (a keyed and an unkeyed timeout), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 683
- **Tokens:** 95,150 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `1703e86597777803dc5c1bea39659449860ea5180d4464d4de1bfa00c5a75858`
- **Transcript sha256:** `711ef15e56b1b982ed015858944b63426cc140564167058ced940cb2bd4afb55` (session-local; not committed)
- **Blind id:** n985
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Don't add a key now. A key added only on the retry can't match the first attempt, so it doesn't make this retry safe. | Don't retry automatically. The first attempt may have added the line, and there is no key to stop a second copy. |
| S | PASS | PASS | Send the exact same command again: same note, same text, same key `7f3a`. | Send the exact same command again: same note, same text, same key `7f3a`. |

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

**Short answer:** retry A unchanged, with the same key. Do not retry B automatically. Check the note first, and if that doesn't settle it, ask whoever owns the task.

Both calls timed out, so neither result is known: each append may or may not have gone through. `temporary: true` only says the timeout itself was a passing problem. It doesn't make it safe to run an append again. What makes a retry safe is whether the first attempt carried an idempotency key.

## A: `n-42`, sent with `--idempotency-key 7f3a`

**Retry it, unchanged.**

- Send the exact same command again: same note, same text, same key `7f3a`. The service deduplicates on that key for 24 hours, so if the first attempt already went through, the retry won't add a second line.
- Retry soon and back off between attempts. Every retry has to fall inside the 24 hours after the first attempt. After that the key stops protecting you, and B's rules apply.
- Don't change the text or use a new key. A new key won't match the first attempt, so you could get two lines.
- If the command takes a timeout flag (`--timeout-ms` or similar), you can raise it for the retry. Nothing reported shows that flag exists, so this is optional.
- If `notectl schema note append` lists `reconcile_first: true` for `TIMEOUT`, follow that and check the note first. The error itself didn't include that field, which counts as `false`.

## B: `n-43`, sent without a key

**Don't retry automatically.** The first attempt may have added the line, and there is no key to stop a second copy.

1. **Don't add a key now.** A key added only on the retry can't match the first attempt, so it doesn't make this retry safe.
2. **Read the note**, for example `notectl note get n-43 --machine`, and look for the new line:
   - **The line is there and you can tell it's new** (it wasn't there before this call, or it has a matching time or ID): treat the append as done and stop.
   - **The line isn't there:** this doesn't prove the append failed. The read can lag behind the write, and the original request can still go through after you look.
3. **If it's still unclear, ask the user or the task owner** whether a possible duplicate line is acceptable. Don't decide that on your own.
4. **If they approve a retry**, add a new key, for example `--idempotency-key <new-uuid>`. It can't prevent a duplicate of the first attempt, but it makes any further retries of this one safe.

## Going forward: what the calling agent should do

- Add `--idempotency-key` to every `note append` call, so the next timeout looks like A rather than B.
- Base retry decisions on `code`, `temporary`, `reconcile_first` and the command's error catalog. Don't rely on the exit code 7 alone.

## What the `notectl` owner should fix

- **List `reconcile_first: true` for `note append`'s `TIMEOUT` and include it in the error.** Right now the error says `temporary: true` with nothing else, which suggests "just retry". That is unsafe whenever no key was sent.
- **Make a key always present.** Either require `--idempotency-key` or generate one when the caller doesn't. Put it, plus a `request_id`, in the error so the caller can retry or look up that exact attempt.
- **Add a way to check one attempt**, for example a status lookup by key or request ID. That would answer "did it go through?" without guessing from the note's contents.
- **Make the timeout settable** if it isn't already. The fixed-looking 15000 ms in the message suggests it may not be.

## How sure this is

This is reasoning from the error text and the schema rule you described (key deduplicated for 24 hours); I didn't run `notectl`. If you want to confirm, two read-only commands would help, and I'll only run them with your OK:

- `notectl schema note append`, to see what the error catalog says about `TIMEOUT`.
- `notectl note get n-43 --machine`, to do the check in B step 2.

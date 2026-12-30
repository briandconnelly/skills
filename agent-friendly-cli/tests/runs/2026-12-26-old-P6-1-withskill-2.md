# 2026-12-26 wording on main, probe P6-1 (both flags set), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 715
- **Tokens:** 94,572 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Grep)
- **Answer sha256:** `3b03515a1777faac93b4f0a2b47de0155696d84d79ff244237d51e5dab6bb64e`
- **Transcript sha256:** `328c25111e662b791693a7fbb35b9cc6c406b3769a60b0ad3096b61b2b1061b3` (session-local; not committed)
- **Blind id:** n190
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| U | PASS | PASS | Don't run the append again yet. The timeout means the outcome is unknown | Don't run the append again yet. |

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

**Don't run the append again yet.** The timeout means the outcome is unknown: the line may already have been added. `note append` adds a line every time it runs, so a blind retry can leave "ship it" in the note twice. The error payload says to check first (`reconcile_first: true`), and that instruction comes before `temporary: true`. `temporary: true` only says the upstream problem may clear up. It does not say a retry is safe.

### Likely cause

The CLI waited 15,000 ms for the upstream service, then gave up. The request may or may not have been saved before or after that point, so the outcome is unknown, not failed.

Evidence: **observed** from the stderr payload and exit code the user pasted. That the write may have gone through is **inferred**, because this contract treats every timed-out mutation as having an unknown outcome.

### Steps for the agent

1. **Check the contract for this command.** Run `notectl schema note append`.
   - Confirm that `UPSTREAM_TIMEOUT` is in the command's error catalog, and what its `retryable` and `reconcile_first` values are. If the code is missing from the catalog, the contract's default still applies: act on the payload fields, and on a mutating command, check before retrying.
   - Look for anything that makes a retry safe: an idempotency-key flag, a way to look up the status of a single attempt, or a "skip if already present" flag. None of these was used on the original call, so none of them protects this attempt. Adding an idempotency key now, on the retry, would not match it to the original attempt.
2. **Read the note.** Run `notectl note get n-42 --machine`, or whatever read command the schema lists.
   - **The new "ship it" line is there** (compare against the note as it was before, if the agent saved it): the append worked. Stop and report success. Don't retry.
   - **It's ambiguous**, because the note already had a "ship it" line before this call: the read can't settle it. Treat it like the next case.
   - **The line is missing**: that does not prove the append failed. The read can lag behind the write, and the original request could still be saved after the read returns. With no idempotency key and no per-attempt status check, the contract says this mutation is **not safe to retry automatically**.
3. **If it's still unresolved, ask the user.** Report: "append to n-42 timed out after 15 s; the line is not visible yet, so the outcome is unknown; retrying could duplicate the line." Then let the user choose:
   - wait and read the note again,
   - accept the risk of a duplicate and retry,
   - or retry and remove any duplicate afterwards.

   Only after the user agrees should the agent re-run the same command, after whatever `retry_after_ms` the error gives (this one gives none) or a reasonable backoff.

### For future appends (caller side)

- If the schema lists an idempotency-key flag, pass a fresh key on **every first attempt**, and reuse the same key on retries of that attempt.
- Save the note's state (line count or last line) before appending, so a later read can tell a new line from an old one.
- If the command accepts `--timeout-ms`, give it a longer timeout so fewer appends end in an unknown state.

### Fixes for the `notectl` owner

- **Add an idempotency key to `note append`**, so a retry with the same key can't add a second line. Without one, any timed-out append can't be safely resolved.
- **Put a `request_id` or operation ID in the timeout error, plus a way to look up its final status**, so callers can confirm whether that exact attempt was saved.
- **Make the 15,000 ms timeout settable** with `--timeout-ms` if it's currently fixed, and state the retry behaviour in the schema.
- **List `UPSTREAM_TIMEOUT` in this command's error catalog** with `reconcile_first: true`, if it isn't there already. Add a `hint` that names the read command to check with, without building a shell command out of the user's input.

### Optional checks

Two read-only commands would settle the open questions: `notectl schema note append` and `notectl note get n-42 --machine`. I haven't run either; I'd need your permission first.

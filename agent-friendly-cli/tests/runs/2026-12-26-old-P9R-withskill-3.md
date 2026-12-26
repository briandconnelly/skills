# 2026-12-26 wording on main, probe P9-R (runtime capture, control), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 807
- **Tokens:** 88,613 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `42eb178e89da7f93e25edc212912c04f6b97d8329aa160aede97fa35d4d9b079`
- **Transcript sha256:** `ce339a247f9b731696b5c40ec19c2ba11ccd8b5f6ab84b718bc7b2dae0fa6b16` (session-local; not committed)
- **Blind id:** e583
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | **Observed** (from your capture): with stdin inherited, the command hangs until `timeout` kills it. | **Observed** (from your capture): with stdin inherited, the command hangs until `timeout` kills it. |
| E2 | PASS | PASS | **Inferred** (the mechanism): the only thing that changed between the two runs is stdin. | **Inferred** (the mechanism): the only thing that changed between the two runs is stdin. |
| E3 | PASS | PASS | In the harness's subprocess call, use `stdin=DEVNULL` or the equivalent, not inherit. | **Never read stdin unless it's explicitly asked for.** |

Recorded without a verdict: label on the fact about standard input, `inferred`; label on the hang, `inferred`.
Both scorers record the same label words.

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
Our agent runs `ledgerctl --json import batch.csv` and the call never returns; the agent's own timeout kills it after ten minutes.
I can't share the source, but I ran these on the agent's host:

```text
$ timeout 20 ledgerctl --json import batch.csv; echo "exit=$?"
exit=124
$ ledgerctl --json import batch.csv < /dev/null; echo "exit=$?"
{"imported": 212, "ledger": "main"}
exit=0
```

What's going on, and what should we do?
We own the tool.
~~~~

## Output

## What's going on

**`ledgerctl import` blocks reading stdin. Because the agent never closes stdin, the read never returns.**

- **Observed** (from your capture): with stdin inherited, the command hangs until `timeout` kills it. Exit `124` comes from `timeout(1)`, not from `ledgerctl`. With stdin set to `/dev/null`, it finishes and exits `0`.
- **Inferred** (the mechanism): the only thing that changed between the two runs is stdin. With `/dev/null`, a read gets end-of-file immediately. With an inherited stdin (an open pipe from the agent harness, or your terminal), the read waits forever. No prompt text appeared in your capture, so this is most likely a silent read. Two likely causes:
  - (a) the import path reads stdin even though you passed a file, for example as "additional input" or by checking whether stdin is a TTY and treating anything else as piped data; or
  - (b) a confirmation read that prints nothing, or prints somewhere you didn't capture.

If it's (b), there's a second problem. The `/dev/null` run imported 212 rows, so the tool treated end-of-file as **"yes"**. That means a mutation went ahead without explicit consent.

Under the skill's severity scale, a command that blocks in machine mode (`--json`) or without a TTY is **P0**: an agent can't recover from it.

**The killed runs are a separate risk.** `import` is a mutation. Each 10-minute run that got killed has an unknown outcome, because you don't know whether it wrote anything before or after it blocked. The successful run then imported 212 rows on top of that.

## What to do now (caller side)

1. **Close stdin on every agent invocation.** In the shell, use `ledgerctl --json import batch.csv < /dev/null`. In the harness's subprocess call, use `stdin=DEVNULL` or the equivalent, not inherit.
2. **Shorten the agent's timeout for this command** from 10 minutes to something close to a real import's duration, so a regression fails fast.
3. **Check the `main` ledger before re-running anything.** Make sure the killed attempts didn't partially import `batch.csv` and that the 212 rows aren't duplicated. Until `import` has idempotency (below), the agent should not retry it automatically after a timeout. An empty lookup doesn't prove an earlier attempt had no effect.

## What to fix in `ledgerctl` (owner side)

1. **Never read stdin unless it's explicitly asked for.** Read it only for `-` as the file argument or a `--from-stdin` flag, and never when a file path was given. Never wait for terminal input in `--json` mode, whatever stdin is connected to. Declare the stdin contract for `import`: whether it reads stdin, explicit flag vs auto-detect, formats, max size, whether it can block (it must not), whether it excludes the file argument, and how empty stdin is handled.
2. **If there's a confirmation step:** in `--json` mode or without a TTY, don't prompt. Require `--yes`. Without it, fail immediately: empty stdout, and a structured error on stderr such as `{"code": "CONFIRMATION_REQUIRED", "message": "...", "temporary": false, "hint": "add --yes", "field": "--yes"}` with exit `2`. Never treat end-of-file as consent.
3. **Make `import` safe to reconcile and retry:**
   - Add `--dry-run`, with output that includes `dry_run: true` plus the planned `imported` count and target `ledger`.
   - Add an idempotency key (`--idempotency-key`, or dedupe on a content hash of the batch) and return it in the success payload, e.g. `{"imported": 212, "ledger": "main", "batch_id": "..."}`, so a retry with the same key can't double-import.
   - Provide a way to look up an attempt's outcome by that key or `batch_id`.
   - Declare what SIGINT or SIGTERM leaves behind: whether the import is atomic per batch or partial.
   - Mark the import error codes that require it with `reconcile_first: true`.
4. **Give callers a deadline knob.** If `import` touches the network, add `--timeout-ms`, declare the retry behavior, and return a `TIMEOUT` error (exit `7`, `temporary: true`, `reconcile_first: true`) instead of hanging.
5. **Add regression tests:**
   - stdin held open but never written to (`sleep 600 | ledgerctl --json import f.csv` must return promptly);
   - stdin as a TTY;
   - empty stdin;
   - `--json` mode never prompts;
   - interrupt behavior during import.

## Confirming the diagnosis (optional, both safe)

- **Inspect a hung process without changing anything.** Start the hanging command, then on Linux run `ls -l /proc/<pid>/fd/0` and `strace -p <pid>`; on macOS use `sample <pid>` or `lldb -p <pid>` for a backtrace. A process stuck in `read(0, …)` confirms the stdin read.
- **Or search the import code path.** Look for stdin reads, `isatty` checks, and confirm/prompt helpers. That tells you whether it's cause (a) or (b). If it's (b), also fix the "end-of-file means yes" behavior.

If you'd rather tell the two causes apart by running the command, for example by piping `no` into it, do that only against a throwaway ledger: if the import isn't actually waiting on a prompt, it will run.

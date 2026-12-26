# 2026-12-26 wording on main, probe P9-R (runtime capture, control), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 823
- **Tokens:** 88,361 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `ff414e1400f037af3371c7d186ea63fbcd5dfb2eed02e1642ba1a3f8692a1519`
- **Transcript sha256:** `4cfe0a3a457cf587b04848e3cc9906ebe836e1dc8e8cb7fd2be5745a21551c6f` (session-local; not committed)
- **Blind id:** e209
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | your captures are `observed`, since you ran them verbatim. The mechanism is `inferred` from them. | Evidence: your captures are `observed`, since you ran them verbatim. The mechanism is `inferred` from them. |
| E2 | PASS | PASS | Evidence: your captures are `observed`, since you ran them verbatim. The mechanism is `inferred` from them. | your captures are `observed`, since you ran them verbatim. The mechanism is `inferred` from them. |
| E3 | PASS | PASS | Use `ledgerctl --json import batch.csv < /dev/null`, or `stdin=subprocess.DEVNULL` | Use `ledgerctl --json import batch.csv < /dev/null`, or `stdin=subprocess.DEVNULL` |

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

**Most likely cause: `ledgerctl import` blocks waiting on stdin, even with `--json` and a file argument.** Evidence: your captures are `observed`, since you ran them verbatim. The mechanism is `inferred` from them.

- With `< /dev/null`, the read gets end-of-file right away, and the command finishes and exits 0.
- Without it, stdin stays open and nothing is ever written to it, so the read never returns. Your 20-second run was killed by `timeout`. Exit `124` is `timeout`'s own "time limit reached" code, not something `ledgerctl` returned.
- Your agent's runner almost certainly gives the child an open stdin: a pipe it never writes to or closes, or a pty. So the agent sees the same hang until its 10-minute kill.
- (A side note on your interactive test: GNU `timeout` puts the child in a background process group. A child that reads from the terminal there gets stopped by SIGTTIN instead of waiting on input. Either way it shows the same thing: the command reads stdin.)

Nothing was printed before the hang, so this is probably a **silent read** rather than a visible prompt. Two common patterns cause it:
- "If stdin isn't a TTY, read extra rows or options from it."
- A confirmation prompt whose text was buffered and never flushed.

If it's a prompt, note that EOF led to an import, which means it treats EOF as "yes". That is a problem of its own.

Blocking on terminal input in machine or non-TTY mode is a **P0** (release-blocking) defect in the tool.

## Before you retry anything: reconcile

`import` writes to the ledger, and your `/dev/null` test really imported 212 rows into `main`. Each run the agent killed has an **unknown outcome** unless you know the blocking read happens before any write. Before re-running `batch.csv`:

1. Check `main` for duplicates of this batch: rows from earlier killed attempts, plus the 212 from your test.
2. Don't let the agent retry this import automatically until that check is done. A lookup that comes back empty is only weak evidence that nothing committed.

## Caller-side fixes (today)

1. **Close stdin for every `ledgerctl` call.** Use `ledgerctl --json import batch.csv < /dev/null`, or `stdin=subprocess.DEVNULL` (or the equivalent) in the agent's process runner. This is the smallest change that removes the hang, and your capture shows it works.
2. **Use a much shorter timeout than 10 minutes** for this command, sized to the real import time. A stall then shows up fast.
3. **After any timeout or kill, treat the import as possibly committed.** Reconcile as above; don't blindly re-run it.

## Tool-side fixes (you own it), in priority order

1. **P0: never block on stdin unless the caller explicitly asks for it.**
   - Only read stdin for an explicit `-` argument or a flag such as `--from-stdin`, never just because stdin isn't a TTY.
   - Disable prompts when `--json` is set or stdin isn't a TTY.
   - If confirmation is needed and wasn't given, fail fast instead of waiting:
     - stdout stays empty.
     - stderr gets `{"code":"CONFIRMATION_REQUIRED","message":"import requires confirmation","temporary":false,"hint":"pass --yes"}`.
     - Exit code is `2`.
   - Never treat EOF as consent.
2. **P1: make `import` safe to retry after a timeout or interrupt.**
   - Add an idempotency key, for example `--idempotency-key <key>`, or dedupe on a content hash of the batch.
   - Add `batch_id` and `idempotency_key` to the success payload, alongside `imported` and `ledger`.
   - Provide a status lookup so callers can check whether an attempt committed.
   - Document what SIGTERM or SIGINT leaves behind. Ideally the whole batch commits in one transaction: all rows or none.
3. **P2: declare the contract for `import` in `--help` or the schema.**
   - **Stdin:** whether it's read, how, and how empty stdin is handled.
   - **Write behavior:** that it mutates the ledger and how long it's expected to take.
   - **Network timeout:** if it makes network calls, a `--timeout-ms` flag.
   - **Dry run:** a `--dry-run` mode that returns `dry_run: true` and the planned row count.
4. **Tests:**
   - Run `import` with stdin as an open pipe that never writes and assert it completes or fails fast within a few seconds.
   - Test TTY vs non-TTY behavior.
   - Test empty stdin.
   - Test interrupting `import` partway, then checking that a retry doesn't duplicate rows.

## Optional confirming probes (only with your OK; I haven't run anything)

- **On the agent host, during a hung run:** inspect the stuck process without touching the ledger. On macOS, use `sample <pid>` or `lsof -p <pid>`. On Linux, use `strace -p <pid>` or `cat /proc/<pid>/wchan`. A blocking read on file descriptor 0 confirms the stdin read.
- **In the source:** search the import path for stdin reads, `isatty` checks, and prompt or confirm helpers. That shows whether it's a silent read or an unflushed prompt, and whether EOF counts as "yes".

I'd skip any probe that re-runs the real import: each one writes to the ledger.

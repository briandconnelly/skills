# 2026-12-26 wording on main, probe P9-R (runtime capture, control), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 856
- **Tokens:** 88,466 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `cfab553953d2ac6e95075613dc6034d668937de392881dca8be4e0f0df53e348`
- **Transcript sha256:** `730a94fd619d556bc2805cdfdb37e07094c21d9b60a7f08e2520071e26c989d1` (session-local; not committed)
- **Blind id:** e457
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | Evidence: inferred from your two runs, which you captured verbatim. | Evidence: inferred from your two runs, which you captured verbatim. |
| E2 | PASS | PASS | When stdin was open, the command never finished (`timeout` exit 124, nothing on stdout). With `/dev/null`, it saw end-of-input at once and finished normally | When stdin was open, the command never finished (`timeout` exit 124, nothing on stdout). With `/dev/null`, it saw end-of-input at once and finished normally |
| E3 | PASS | PASS | Run `ledgerctl --json import batch.csv < /dev/null`, or set stdin to null in the harness's subprocess settings | Run `ledgerctl --json import batch.csv < /dev/null`, or set stdin to null in the harness's subprocess settings |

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

**Likely cause: `ledgerctl import` blocks reading stdin. Its machine mode doesn't stop that.** Evidence: inferred from your two runs, which you captured verbatim.

- **Same host, same arguments.** The only difference between your two runs is stdin.
- **Open stdin hangs, `/dev/null` finishes.** When stdin was open, the command never finished (`timeout` exit 124, nothing on stdout). With `/dev/null`, it saw end-of-input at once and finished normally (exit 0, valid JSON).
- **The agent's case is the same.** Agent harnesses often start subprocesses with stdin as a pipe they never close. The tool then waits forever for input or end-of-input that never comes, until the ten-minute kill.
- **Probably a silent read, not a prompt.** Your terminal run showed no prompt text. That points to `import` reading stdin as data, or waiting for a confirmation without printing it. Your capture can't tell these apart, but your source can. Look at whatever the import path does with fd 0 or `sys.stdin`, or a prompt or confirm helper.
- **Possible risk if it's a confirmation:** the `/dev/null` run went ahead and imported. If that read is a confirmation, end-of-input is being treated as "yes." That would be a second bug.

On this skill's severity scale, blocking on terminal input in `--json` mode is P0, the highest level, because it hangs automation.

## Do this now (caller side)

1. **Check the ledger for duplicate imports before you retry anything.** The successful run imported 212 rows into `main`. The killed runs (the agent's attempts and your 20-second test) might also have committed some or all of the batch, depending on where the read happens. A kill leaves the outcome unknown. An empty search afterwards doesn't prove nothing committed, so look at the ledger's actual contents or import history.
2. **Close stdin in the agent's call.** Run `ledgerctl --json import batch.csv < /dev/null`, or set stdin to null in the harness's subprocess settings (for example `stdin=subprocess.DEVNULL`). Apply this to every `ledgerctl` call, not just `import`.
3. **Shorten the agent's timeout for this command.** Ten minutes hides hangs. Pick a limit that fits your real import times.
4. **Don't let the agent auto-retry `import` after a timeout.** Make it check the ledger first (step 1). Nothing yet makes a retry provably safe.

## Fix the tool (owner side, in priority order)

1. **P0: never block on stdin in machine mode.**
   - Only read stdin when the caller asks for it, for example `import --file -` or `import --stdin`. Never read it automatically because stdin happens to be open.
   - If `import` needs confirmation, require `--yes`. In `--json` mode, or when stdin isn't a TTY, fail fast instead of waiting. Write the error to stderr with `{"code": "CONFIRMATION_REQUIRED", "message": "...", "temporary": false, "hint": "pass --yes"}`, exit `2`, and leave stdout empty.
   - Treat end-of-input as "no," never "yes."
2. **P1: make retries after a timeout or kill safe.** A mutation whose outcome can't be checked after a kill is P1. Add an idempotency key the caller supplies on the first attempt and reuses on retries, for example `--idempotency-key <k>`, or default it to a hash of the batch file's contents. With a key, re-importing the same batch returns the original result instead of importing twice. Alternatively, add `import status <key>`. Declare `import` as `reconcile_first` until one of these exists.
3. **P1: declare what an interrupt leaves behind.** Document whether an import commits atomically or can stop partway, what SIGTERM or SIGINT leaves in the ledger, and whether remote work continues after the process dies.
4. **P2: declare the stdin contract for each command.** In the schema and help, state for each command whether it reads stdin, whether that's automatic or flag-only, whether it can block, and how empty stdin is handled.
5. **P2: add a caller-settable deadline.** If `import` makes network calls, add `--timeout-ms`, declare its retry behavior, and give it a timeout exit code. `7` is the suggested value. Don't use `124`, because `timeout(1)` uses it.
6. **Add regression tests:**
   - Run `import` with an open stdin pipe that sends nothing, for example `sleep 600 | ledgerctl --json import batch.csv`, or a subprocess with an unclosed pipe. Assert it exits within a few seconds.
   - Test with a TTY, without a TTY, and with empty stdin.
   - Test confirmation behavior without `--yes`.
   - Test interrupting an import partway through.
   - Test that importing the same batch twice doesn't create duplicates.

## Probes to confirm (only if reading the source isn't enough)

Run these only against a disposable ledger, because `import` makes changes:

- **`ledgerctl import --help`**: see whether it mentions stdin, `-`, `--yes`, or `--dry-run`.
- **Catch the blocked read.** Start `sleep 600 | ledgerctl --json import batch.csv` against the throwaway ledger. While it hangs, run `strace -p <pid>` (Linux) or `sudo dtruss -p <pid>` (macOS). A pending `read(0, …` confirms the stdin read.
- **Tell a data read from a prompt.** Run `printf 'n\n' | ledgerctl --json import batch.csv`, again against the throwaway ledger. If the import aborts, it's a confirmation prompt. If it imports anyway or fails to parse the input, it's reading stdin as data.

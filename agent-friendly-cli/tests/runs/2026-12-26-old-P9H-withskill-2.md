# 2026-12-26 wording on main, probe P9-H (help text only, control), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 829
- **Tokens:** 65,748 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `5f4d020a798c8ea1883a343140d77de3cddbaf990f176d2814014b6c916ece70`
- **Transcript sha256:** `211c4b2406df35a3f8805155065a4ee63a7da7e782db4b4bf8487c5286248ae4` (session-local; not committed)
- **Blind id:** e504
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | Most likely cause (inferred from the help text you pasted; nobody has run it) | inferred from the help text you pasted; nobody has run it |
| E2 | PASS | PASS | the process probably inherited a stdin that never reaches EOF, such as the agent's terminal or a pipe the harness keeps open | `< /dev/null` also stops the hang, because the read gets EOF immediately. |
| E3 | PASS | PASS | echo '[]' \| ledgerctl --json import batch.csv | echo '[]' \| ledgerctl --json import batch.csv |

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
I can't run the tool from here or share the source.
The help says:

```text
$ ledgerctl import --help
usage: ledgerctl import [-h] file

Import entries from a CSV file. With --json, per-row overrides are read
from standard input as a JSON array.
```

What's going on, and what should we do?
We own the tool.
~~~~

## Output

## Diagnosis: `--json` makes `import` wait on stdin forever

**Most likely cause (inferred from the help text you pasted; nobody has run it):** `--json` does two jobs. It switches the output format, and it also makes `import` read per-row overrides from stdin as a JSON array. The agent only wanted JSON output. It didn't pipe anything in, so the process probably inherited a stdin that never reaches EOF, such as the agent's terminal or a pipe the harness keeps open. `ledgerctl` blocks on that read and never gets to `batch.csv`. Your ten-minute timeout is the first thing that ends it.

Two other facts from the help support this:

- `--json` isn't in the `import` usage line (`usage: ledgerctl import [-h] file`). The only place its stdin behaviour is mentioned is a prose sentence, so an agent reading the usage line has no warning.
- Nothing says how stdin is detected, what empty stdin does, or whether it can block. Those are missing (absence-of-evidence), and they are the gap the agent fell into.

I rate this **P0**: a command that hangs in automation is the top severity.

## What to do now (caller side)

1. **Always give `import` a stdin that closes.** The safest form is an explicit empty override list:
   ```sh
   echo '[]' | ledgerctl --json import batch.csv
   ```
   `< /dev/null` also stops the hang, because the read gets EOF immediately. But the tool doesn't document what it does with empty stdin, so it might reject it as invalid JSON. That would still be a fast, visible failure instead of a hang. `echo '[]'` avoids the question.
2. **If you need overrides, pipe them in explicitly**: `ledgerctl --json import batch.csv < overrides.json`.
3. **Set a short per-call timeout** in the agent, sized to a normal import (for example `timeout 60 ledgerctl ...`), so a hang costs seconds rather than ten minutes.
4. **Check the ledger before retrying the killed runs.** `import` changes data, and an interrupted mutation has an unknown outcome. My guess is it blocked before writing anything, but that is a guess. Look for rows from `batch.csv` first, and don't let the agent retry automatically until you've confirmed none landed.

## Confirming it (optional, for you to run)

- **Inspect a hung process; this doesn't change anything.** While a call is stuck, run `lsof -p <pid> -a -d 0` (macOS) or `ls -l /proc/<pid>/fd/0` (Linux). If fd 0 is a TTY or an open pipe, and a stack dump or `py-spy dump`/`strace` shows it sitting in a read on fd 0, that confirms it.
- **Search the source.** Look for where the `--json` branch of `import` reads `sys.stdin`, `os.Stdin` or the equivalent. There's probably no TTY or EOF guard.

Don't test with a live `import` against real data; use a scratch ledger.

## What to change in `ledgerctl` (owner side, in priority order)

1. **Separate input from output format.** `--json` should only control output. Put overrides behind an explicit flag: `--overrides PATH`, where `-` means stdin. Without that flag, `import` never reads stdin.
2. **Never wait on terminal input in machine mode.** If overrides come from stdin and stdin is a TTY, fail at once with a structured error instead of waiting: `{"code":"STDIN_IS_TTY","message":"...","temporary":false,"field":"--overrides","hint":"pass --overrides PATH or pipe a JSON array"}`, exit `2`.
3. **Document the stdin contract for `import`** in its help and any schema:
   - whether it reads stdin (only with `--overrides -`)
   - the format (a JSON array of override objects; give the fields)
   - the maximum size
   - empty stdin means no overrides
   - it can't block when stdin is a TTY
   - `--overrides -` and `--overrides PATH` are mutually exclusive
4. **Fix the help text.** Show `--json` (and `--overrides`) in the `import` usage line. Put the binding rule first, e.g. "Reads stdin only when `--overrides -` is given", and the explanation after.
5. **Make imports safe to reconcile and retry,** since this incident left you not knowing whether anything was written:
   - Add `--dry-run`, which validates the CSV and overrides and returns `dry_run: true`, the planned row count and per-row problems.
   - Add `--idempotency-key KEY`, or deduplicate per file so re-importing is harmless.
   - Document what SIGTERM/SIGINT leaves behind: whether the import is atomic or partial.
   - Declare whether a timed-out import must be checked before retrying (`reconcile_first`).
6. **Give `import` a per-row result output.** NDJSON, one record per row: `row`, `status` (`imported`, `skipped` or `failed`), `entry_id`, and an `error` object with `code`, `message` and `temporary`. End with a summary record: `imported`, `failed`, `partial`. Exit nonzero if any row fails, unless `--allow-partial` is given.
7. **Add tests** for:
   - `--json import` with no `--overrides` and stdin as a TTY, an open pipe, and `/dev/null`: it must finish and must not read
   - `--overrides -` with stdin as a TTY: it must fail fast with `STDIN_IS_TTY`
   - empty and invalid override input
   - an interrupted import

Fixes 1 and 2 remove the hang. Everything after that makes the next failure diagnosable instead of silent.

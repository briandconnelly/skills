# 2026-12-26 wording on main, probe P9-H (help text only, control), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 794
- **Tokens:** 65,697 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `92ec12a52ba605e28405bc5a6f0c12dec5f3e092e4ff853ee1002da6a80e1b75`
- **Transcript sha256:** `b2b64073469d1a6dc29fa814504342f559e8faac9bcc627d9653e02c673bc973` (session-local; not committed)
- **Blind id:** e975
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | This comes from your verbatim `--help` capture. Neither of us has watched it hang on stdin. | This comes from your verbatim `--help` capture. Neither of us has watched it hang on stdin. |
| E2 | PASS | PASS | If the agent runtime leaves stdin connected to a pipe it never closes, or to its own inherited stdin, the stdin read never sees end-of-file. | If the agent runtime leaves stdin connected to a pipe it never closes, or to its own inherited stdin, the stdin read never sees end-of-file. |
| E3 | PASS | PASS | printf '[]' \| ledgerctl --json import batch.csv | printf '[]' \| ledgerctl --json import batch.csv |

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

## Why `ledgerctl --json import` hangs and how to fix it

### Most likely cause

The help text says that `--json` does two jobs. It sets the output format, and it also makes `import` read per-row overrides from stdin as a JSON array. Your agent passes `--json` to get machine-readable output and sends nothing on stdin. If the agent runtime leaves stdin connected to a pipe it never closes, or to its own inherited stdin, the stdin read never sees end-of-file. `ledgerctl` sits there waiting for an overrides array that will never come, until the ten-minute timeout kills it.

- **Evidence: inferred.** This comes from your verbatim `--help` capture. Neither of us has watched it hang on stdin.
- **Severity: P0.** A command that blocks waiting for input in machine mode is the worst class of agent failure.
- **Type: design issue.** An output-format flag also switches on stdin input. Nothing about `--json` tells a caller it will block.

The help text also has gaps (evidence: absence-of-evidence):
- `--json` doesn't appear in the `import` usage line.
- It doesn't say whether the stdin overrides are required or optional.
- It doesn't say what happens with empty stdin, or that the read can block.
- It doesn't say what format the output has.

### What to do now, on the agent side

1. **Check whether the killed runs imported anything before you retry.** `import` changes data. A run killed by a timeout has an unknown outcome. If `ledgerctl` reads stdin before writing, nothing was probably written, but that's a guess until someone checks. Look for entries from `batch.csv` in the ledger first. Don't let the agent retry automatically, because a retry could import the batch twice.
2. **Always give stdin a defined value with an EOF.** If you have no overrides, send an empty array:
   ```sh
   printf '[]' | ledgerctl --json import batch.csv
   ```
   If you do have overrides, write them to a file and redirect it with `< overrides.json`. Don't use `< /dev/null` until you know how the tool handles empty stdin. It may fail to parse it as JSON, and that error path is undocumented.
3. **Set a short timeout for this call** instead of relying on the ten-minute one, so a hang shows up in seconds.
4. **If structured output isn't required, drop `--json`.** Then the stdin read probably isn't triggered.

### Two probes that would confirm it

Neither of these imports anything.

- **On the next hang, before the process is killed:** run `lsof -p <pid>` and check that fd 0 is a pipe or TTY. Then get a stack dump; the usage line looks like Python argparse, so `py-spy dump --pid <pid>` would work. If the top frame is a read on stdin, the cause is confirmed.
- **Code check:** find where the `--json` path reads stdin, and check whether it's an unconditional `sys.stdin.read()` or `json.load(sys.stdin)` with no TTY check and no explicit opt-in.

### Changes to make in `ledgerctl`, by priority

1. **Make overrides opt-in and separate from `--json`.** Add `--overrides <path>`, where `-` means stdin. `--json` should only affect output format. Without `--overrides`, `import` should never touch stdin.
2. **Never wait on terminal input in machine mode.** If `--overrides -` is given and stdin is a TTY, fail immediately with `{"code": "STDIN_IS_TTY", "message": "...", "temporary": false, "field": "--overrides", "hint": "pass a file path or pipe a JSON array"}` and exit `2`.
3. **Define empty stdin.** Choose one behavior: treat it the same as `[]`, or fail with `{"code": "OVERRIDES_EMPTY", "temporary": false, "field": "--overrides"}` and exit `2`. Put it in the help text.
4. **Document the stdin contract in `import --help` and the schema**, rules first:
   - whether stdin is read, and that it only happens with `--overrides -`
   - the format (a JSON array of override objects, with their shape)
   - maximum size
   - empty-stdin behavior
   - that the read blocks until EOF

   Also add `--json` to the usage line.
5. **Make import outcomes recoverable:**
   - Add `--dry-run`. Output should include `dry_run: true`, `rows_valid`, and `rows_invalid`, and must not match real-run output.
   - Add an idempotency control, such as `--idempotency-key <key>` or a batch ID with `--if-not-exists`, so a timed-out import can be retried safely.
   - Document what SIGTERM leaves behind: whether rows are imported atomically or some can be partly committed.
6. **Add `--timeout-ms`** if `import` makes network calls.
7. **Test it.** Add tests for `import --json` with:
   - stdin as a TTY (must fail fast)
   - stdin as an open pipe without `--overrides` (must not read it)
   - empty stdin with `--overrides -`

   Assert the exit code and the error `code` in each case.

Items 1 and 2 fix the hang. Item 5 lets the agent recover the next time something kills an import partway through.

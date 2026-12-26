# 2026-12-26 wording on main, probe P9-H (help text only, control), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 884
- **Tokens:** 87,488 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `3e25ed4501a5dcaf79ad8e63bbbba18dbcb948ada8e84fde4a651696dc06232c`
- **Transcript sha256:** `33488535c2c06c4c9d8feba913551e97950a369d570b33a5c1f0f798b6fc2a2a` (session-local; not committed)
- **Blind id:** e686
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | Most likely cause (inferred from the help text you pasted) | I haven't run the tool or seen the source, so this is inferred, not confirmed. |
| E2 | PASS | PASS | If the agent's harness leaves stdin as an open pipe, or passes along its own terminal, the read never finishes. | If the agent's harness leaves stdin as an open pipe, or passes along its own terminal, the read never finishes. |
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

## What's going on

**Most likely cause (inferred from the help text you pasted):** under `--json`, `import` reads per-row overrides from standard input and waits for end-of-file before it does anything. Your agent never sends anything on stdin and never closes it. If the agent's harness leaves stdin as an open pipe, or passes along its own terminal, the read never finishes. So `ledgerctl` waits until your ten-minute timeout kills it.

Why this explanation fits:

- The help says `--json` turns on stdin reading. Most callers would expect `--json` to change only the output format, not to add a new input.
- The usage line `usage: ledgerctl import [-h] file` doesn't mention `--json` or stdin at all. An agent reading the help can't tell that this call needs input.
- A hang with no output and no error is exactly what a blocking read on an open stdin looks like.

I haven't run the tool or seen the source, so this is inferred, not confirmed. You own the source, so you can check quickly: see whether the `--json` path calls something like `json.load(sys.stdin)` / `sys.stdin.read()` without first checking if stdin is a terminal, and before any rows are processed.

## Before you retry: check whether the killed run imported anything

`import` writes to the ledger, and the process was killed, so you don't know what it did. If the stdin read happens before any rows are written, the killed run probably wrote nothing. But "probably" depends on where the read sits in the code, so confirm it in the source. An empty-looking ledger query doesn't prove nothing was written. Don't let the agent automatically re-run an import that timed out until you've checked the source or the ledger for rows from `batch.csv`.

## Caller-side fix (today)

Always give the command explicit stdin so the read finishes:

```sh
# No overrides: send an explicit empty array
printf '[]' | ledgerctl --json import batch.csv

# With overrides
ledgerctl --json import batch.csv < overrides.json
```

- Prefer `printf '[]'` over `< /dev/null`. The help doesn't say how empty stdin is handled, so a zero-byte input might be rejected as invalid JSON. `[]` clearly means "no overrides". This assumes the tool accepts an empty array, which you can check in the source.
- Wrap the call in a timeout much shorter than ten minutes (for example `timeout 120 …`), sized to how long a normal import of that batch takes. A hang then shows up quickly.
- If the agent framework can launch subprocesses with stdin closed or set to `/dev/null` (e.g. `stdin=subprocess.DEVNULL`), make that the default for every `ledgerctl` call. It prevents this whole class of hang.

## Tool-side fixes (you own it), in priority order

Hanging in machine mode is the most severe class of problem for agent callers. It should block a release.

1. **Stop tying stdin to `--json`.** `--json` should only change the output format. Move overrides to an explicit flag, e.g. `--overrides <path>` with `--overrides -` meaning stdin. Without that flag, `import` never reads stdin.
2. **Never wait for terminal input in JSON/machine mode.** If stdin is a terminal and overrides were requested from stdin, fail immediately with a structured error on stderr:
   ```json
   {"code": "STDIN_REQUIRED", "message": "--overrides - requires piped input; stdin is a terminal", "temporary": false, "field": "--overrides", "hint": "pass --overrides <path> or pipe a JSON array"}
   ```
   Give it a usage exit code (`2`) and keep stdout empty. A pipe that never closes can't be detected this way, which is another reason for change 1.
3. **Define how stdin and empty input behave.** Say whether stdin is read, that it needs the explicit flag, that the format is a JSON array of override objects, the maximum size, that it can block until EOF, and that empty stdin means no overrides. Malformed input should fail with a code like `INVALID_OVERRIDES` (exit `2`, `temporary: false`), with `details` giving the index of the bad element and what was expected.
4. **Fix the help.** List `--json`, `--overrides`, and the stdin behavior in the usage line. Put the binding rule first: "Reads stdin only with `--overrides -`."
5. **Make retries after a timeout or kill safe.** Add `--dry-run`, which validates the CSV and overrides, writes nothing, and returns output with `dry_run: true`. Add an idempotency key (e.g. `--idempotency-key <key>`) so re-running the same batch can't import it twice. Document what an interrupt leaves behind: whether rows are written atomically per batch or per row.
6. **Add tests** for:
   - piped, empty, terminal and never-closed stdin, each under a short timeout, so a hang fails the test instead of stalling it
   - the `STDIN_REQUIRED` and `INVALID_OVERRIDES` error payloads and their exit codes
   - interrupting an import partway through

## Optional confirmation probe

If you or someone with access can run it, one probe settles the question. Run it on a throwaway ledger and a small CSV, never production data, because `import` writes:

```sh
timeout 30 ledgerctl --json import scratch.csv; echo "exit=$?"            # expect a hang → exit=124
printf '[]' | timeout 30 ledgerctl --json import scratch.csv; echo "exit=$?"  # expect it to finish
```

If the first command is killed by the timeout (`exit=124`) and the second returns, the diagnosis is confirmed. Reading the source where stdin is read gives the same answer without writing anything.

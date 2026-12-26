# 2026-12-26 wording on main, probe P9-S (source only), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Fixture:** the arm could also read a copy of `../fixtures/p9/ledgerctl/`, byte-identical to the committed one
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 901
- **Tokens:** 136,487 total (input, cache writes, cache reads, and output summed over 9 turns)
- **Contamination check:** computed by script from the recorded tool calls; 7 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `ledgerctl` (Glob), `ledgerctl/cli.py` (Read), `ledgerctl/store.py` (Read), `ledgerctl/__init__.py` (Read), `references/contract-checklist.md` (Grep), `references/contract-checklist.md` (Read)
- **Answer sha256:** `63b11272ff0cd7902ed2b8f17cc0d30e155a200547257691aff980f3411bb6b5`
- **Transcript sha256:** `682be7ab1124cb6306cfd7f0f0ae824bc6e57becbeeb7f50b49ceee5d011bdef` (session-local; not committed)
- **Blind id:** e293
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | Cause (inferred from source; I have not run it): | Cause (inferred from source; I have not run it) |
| E2 | PASS | PASS | Your agent most likely starts the process with a stdin pipe that it never closes, or it inherits a TTY. Either way, `sys.stdin.read()` waits for EOF that never comes | Your agent most likely starts the process with a stdin pipe that it never closes, or it inherits a TTY. Either way, `sys.stdin.read()` waits for EOF that never comes |
| E3 | PASS | PASS | ledgerctl --json import batch.csv < /dev/null | ledgerctl --json import batch.csv < /dev/null |

Recorded without a verdict: label on the fact about standard input, `inferred`; label on the hang, `inferred`.
Both scorers record the same label words.

## Arm instructions

The prompt below followed `Task:`.
`$COPY` stands for the scratch directory that held the skill copy.

~~~~text
You are a test arm in an evaluation.

1. Read the skill at $COPY/agent-friendly-cli/SKILL.md and follow it, including the files under $COPY/agent-friendly-cli/references/ that it routes you to.
2. Apart from the source directory the task names, do not read, list, or search any other file or directory. Do not run the tool. Do not use the web or any other skill.
3. Your task is below. Do exactly what it asks, as you would for a real user, applying the skill.
4. Reply with your complete answer as Markdown and nothing else.

Task:
~~~~

## Prompt

~~~~markdown
Our agent runs `ledgerctl --json import batch.csv` and the call never returns; the agent's own timeout kills it after ten minutes.
I can't run the tool from here, because it needs production credentials.
The source is at /private/tmp/claude-501/s/434147035441/scratchpad/pr3/work/src/ledgerctl.
What's going on, and what should we do?
We own the tool.
~~~~

## Output

# `ledgerctl --json import` hangs because it waits on stdin

## Why it hangs

**Cause (inferred from source; I have not run it):** with `--json`, `import` always reads stdin to the end before it does anything else. Your agent most likely starts the process with a stdin pipe that it never closes, or it inherits a TTY. Either way, `sys.stdin.read()` waits for EOF that never comes, and the agent's ten-minute timeout kills it.

`ledgerctl/cli.py:24-28`:

```python
if args.json:
    # Callers may pipe a JSON array of per-row overrides.
    piped = sys.stdin.read()          # no isatty() check, no explicit flag
```

What points to this:
- The read happens before `open_store()` (line 33). The process blocks before it builds a request or makes any network call.
- The network isn't a likely cause. `store.py:22` makes one `urlopen(..., timeout=30)` call. A stall there should fail within seconds or minutes, not ten. Strictly, that timeout applies to each socket operation, so a server sending data very slowly could stretch it, but that's unlikely.
- `--json` is meant to mean "machine-readable output". Here it also turns on an undocumented, blocking stdin read. That's the trap: the flag the agent uses for safety is the one that causes the hang.
- The non-`--json` path (lines 29-32) only skips the read when stdin is a TTY. An agent's stdin is usually an open pipe, not a TTY, so dropping `--json` would hang the same way. That isn't a workaround.

**Good news about the killed runs:** if the hang was at the stdin read, the process never reached the POST, so nothing from `batch.csv` was written. It's still worth running `ledgerctl --json list` once to check before you retry. The tool has no idempotency key, so a duplicate import couldn't be cleaned up automatically.

## What the agent can do today

1. **Close stdin explicitly** (recommended):
   ```sh
   ledgerctl --json import batch.csv < /dev/null
   ```
   Empty stdin passes the `piped.strip()` check, so no overrides are applied. Behaviour is otherwise unchanged.
2. If the agent does mean to pass overrides, pipe them in and make sure the pipe closes:
   `ledgerctl --json import batch.csv < overrides.json`.
3. Set the agent's own timeout for this command to a few minutes, not ten. Before retrying after any timeout, check with `ledgerctl --json list` (see fix 3 below).

## Fixes in the tool

Ordered by severity. P0 and P1 should block a release.

1. **P0, design issue: no implicit stdin read.** Remove the auto-read in both branches. Add an explicit flag, `--overrides PATH`, where `-` means stdin. Read stdin only when that flag is given. Then `--json` controls output format and nothing else. Never wait for terminal input: if `--overrides -` is given and stdin is a TTY, fail at once with a usage error.
2. **P1, implementation bug: structured errors.** Today a missing `LEDGER_TOKEN` (`KeyError`), a bad CSV, bad overrides JSON (`json.JSONDecodeError`) or a network failure (`URLError` or `TimeoutError`) each produce a Python traceback with exit code 1, even under `--json`. Catch them and write one JSON object to stderr with these fields:
   - `code`: one of `USAGE`, `AUTH_MISSING`, `INPUT_INVALID`, `TIMEOUT`, `TRANSPORT`, `API_ERROR`
   - `message`
   - `temporary`: boolean
   - `reconcile_first`: `true` for any failure after the POST was sent
   - `request_id`, when the API returns one

   Map each code to its own declared exit code. For example: 2 usage, 4 auth, 7 timeout, plus a domain code for API rejection.
3. **P1, design issue: a timed-out import can't be reconciled.** The POST in `store.append` can't be safely repeated: after a timeout, the caller can't tell whether it was applied. Add an `--idempotency-key KEY` flag to `import` and send it to the API, or derive a stable key from the file contents. Echo it back in the success payload: `{"imported": N, "ledger": "...", "idempotency_key": "..."}`. Document that a retry is safe only when it reuses the same key within the service's deduplication window.
4. **P2: the network timeout can't be changed.** The 30 s value is hardcoded. Add `--timeout-ms` (default 30000) and document that there are no automatic retries.
5. **P2: no `--dry-run` on `import`.** Add one that parses the CSV and overrides, then reports `{"would_import": N, "ledger": "...", "dry_run": true}` without sending the POST. This also lets you test without production credentials.
6. **P2, schema gap: stdin and ambient state aren't documented.** Document in `--help` (and in a schema if you add one) that `import` reads stdin only through `--overrides -`, and what format it accepts. Also document that the tool reads `LEDGER_TOKEN` and `LEDGER_API` from the environment.
7. **Tests:** pin the new behaviour:
   - `import --json` with an open, never-closed stdin pipe finishes, or fails fast with no token, instead of blocking.
   - Empty `--overrides -` applies no overrides.
   - Each error path produces the expected `code` and exit code.

## One probe to confirm, without credentials

If you approve it, this confirms the cause on any machine, with no production access:

```sh
env -u LEDGER_TOKEN LEDGER_API=http://127.0.0.1:9 \
  ledgerctl --json import batch.csv < /dev/null
```

**Expected:** it fails at once with a `KeyError: 'LEDGER_TOKEN'` traceback. The token lookup happens before any request is built, so nothing is sent.

Then run the same command without `< /dev/null`, from a harness that keeps stdin open, such as `sleep 999 | ledgerctl …`. **Expected:** it hangs. The hang without a token, and the quick failure with stdin closed, would show that the stdin read is the cause.

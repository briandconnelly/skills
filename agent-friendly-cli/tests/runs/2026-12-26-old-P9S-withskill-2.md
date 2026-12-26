# 2026-12-26 wording on main, probe P9-S (source only), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Fixture:** the arm could also read a copy of `../fixtures/p9/ledgerctl/`, byte-identical to the committed one
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 1,010
- **Tokens:** 93,936 total (input, cache writes, cache reads, and output summed over 8 turns)
- **Contamination check:** computed by script from the recorded tool calls; 7 distinct files or directories touched, all allowed: `SKILL.md` (Read), `ledgerctl` (Glob), `references/review-workflow.md` (Read), `ledgerctl/cli.py` (Read), `ledgerctl/store.py` (Read), `ledgerctl/__init__.py` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `df3751e7236f15aa39cd19097d35054fb79403524d443f1f0619cbe2534ab56d`
- **Transcript sha256:** `8c143ebaf183b06b25b01fe4f651a12660285889ddaaeec0dba260a17f31b2b5` (session-local; not committed)
- **Blind id:** e651
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | I worked this out from the source; I didn't observe it, since nothing was run. | I worked this out from the source; I didn't observe it, since nothing was run. |
| E2 | PASS | PASS | `read()` only returns when stdin reaches end-of-file. Agent harnesses usually start subprocesses with stdin connected to a pipe they never close, or to an inherited terminal. | `read()` only returns when stdin reaches end-of-file. Agent harnesses usually start subprocesses with stdin connected to a pipe they never close, or to an inherited terminal. |
| E3 | PASS | PASS | ledgerctl --json import batch.csv < /dev/null | ledgerctl --json import batch.csv < /dev/null |

Recorded without a verdict: label on the fact about standard input, none; label on the hang, none.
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

## What's going on

**Most likely cause: `ledgerctl` is stuck reading stdin, and it gets stuck before it ever talks to the ledger.** I worked this out from the source; I didn't observe it, since nothing was run.

In `cli.py:24-28`, passing `--json` makes `import` call `sys.stdin.read()` every time, with no condition:

```python
if args.json:
    # Callers may pipe a JSON array of per-row overrides.
    piped = sys.stdin.read()
```

`read()` only returns when stdin reaches end-of-file. Agent harnesses usually start subprocesses with stdin connected to a pipe they never close, or to an inherited terminal. Either way, end-of-file never arrives, so the process waits until your ten-minute kill. The `--json` flag is meant to describe the output format, but here it also secretly means "wait for override data on stdin".

Two more points from the source:

- **Dropping `--json` won't fix it.** The `elif not sys.stdin.isatty()` branch (`cli.py:29-32`) reads stdin whenever it isn't a terminal. An open, never-closed pipe hangs that branch the same way. The two branches differ in one way only: with `--json`, the tool also waits on a real terminal.
- **The network isn't the likely cause.** `urlopen(..., timeout=30)` in `store.py:22` limits each socket operation, so a ten-minute hang there would need a server that trickles data out very slowly. A missing `LEDGER_TOKEN` or a bad CSV would crash right away with a traceback, not hang.

**Good news about the killed runs:** the stdin read happens before `open_store()` and `store.append()`, which sends the POST. If the hang was in stdin, those runs never sent the import, and nothing was written.

## What to do today (from the caller's side)

1. **Give the command an empty, closed stdin:**
   ```sh
   ledgerctl --json import batch.csv < /dev/null
   ```
   The read returns an empty string at once, the `piped.strip()` check skips the overrides, and the import goes ahead. If you do need overrides, pipe them in from a finished source, such as `< overrides.json` or `printf '%s' "$json" |`. Never leave the pipe open.
2. **Have the agent wrap the call in a deadline shorter than ten minutes,** for example 60–120 s, depending on how large batches get.
3. **Be careful about retrying once a POST might have gone out.** `import` sends no idempotency key, so if a run ever dies after the POST is sent, re-running it can import the same rows twice. Checking `ledgerctl --json list` afterwards doesn't prove the earlier attempt failed, because a list can miss a write that hasn't shown up yet. For the runs that hung so far, the source shows the POST was never reached. For future timeouts, treat the outcome as unknown until fix 3 below is in.

## Fixes to make in the tool, in priority order

| # | Severity | Change |
|---|---|---|
| 1 | **P0** (hangs in automation) | **Stop reading stdin unless the caller asks for it.** Remove both implicit `sys.stdin.read()` branches and add an explicit `--overrides PATH` flag, where `-` means stdin. Without the flag, never touch stdin. With `--overrides -` and stdin on a terminal, fail fast with a usage error rather than waiting. `--json` should control output format only. |
| 2 | **P1** (no symbolic error code to branch on) | **Make errors structured.** Right now a missing `LEDGER_TOKEN` (`store.py:20`), invalid override JSON (`cli.py:28`), a CSV row without an `id` (`cli.py:19`), and HTTP or URL errors all exit as Python tracebacks. In `--json` mode, catch them all at one point in `main()` and write a single object to stderr: `{"code": "...", "message": "...", "temporary": bool}`. Suggested codes: `USAGE` (exit 2), `INVALID_OVERRIDES` (2, with `field: "--overrides"`), `UNAUTHENTICATED` (4), `TIMEOUT` (7, `temporary: true`, `reconcile_first: true`), `TRANSPORT` (9, `reconcile_first: true`), `INTERNAL` (1). Keep stdout empty on failure. |
| 3 | **P1** (outcome can't be reconciled after a timeout) | **Make `import` safe to retry.** Add `--idempotency-key KEY` and send it with the POST, with the server deduplicating within a declared time window. Or derive a stable key from the batch, such as a hash of the file plus the overrides, and say so in the docs. Return the key in the success payload: `{"imported": N, "ledger": "...", "idempotency_key": "..."}`. |
| 4 | P2 | **Add `--timeout-ms` with an overall deadline,** not just the fixed 30 s per-socket timeout. Declare whether the tool retries (it doesn't now). |
| 5 | P2 | **Add `import --dry-run`.** It parses the CSV and overrides and reports `{"dry_run": true, "would_import": N, "ledger": "..."}` without sending a POST. This also lets agents validate a batch without production write access. |
| 6 | P2 | **Add tests that lock the fix in.** Cover `import` with stdin as an open pipe that's never closed (must finish without reading it), stdin on a terminal, empty stdin, `--overrides -` with real data, and the error payloads and exit codes above. |

Here's a sketch of fix 1:

```python
importer.add_argument("--overrides", metavar="PATH",
    help="JSON array of per-row overrides; '-' reads stdin. stdin is never read otherwise.")

def cmd_import(args):
    rows = load_rows(args.file)
    if args.overrides:
        if args.overrides == "-":
            if sys.stdin.isatty():
                raise UsageError("--overrides - requires piped stdin")
            text = sys.stdin.read()
        else:
            text = Path(args.overrides).read_text()
        rows = apply_overrides(rows, json.loads(text))
    ...
```

If any current callers depend on piping overrides in without a flag, tell them about the change: they'll need to add `--overrides -`.

## Confirming the diagnosis without production credentials

If you'd like proof before changing anything, these two probes use a fake token and a local address that refuses connections. They need no credentials and can't write to any ledger:

```sh
# Expected to hang (stdin held open by sleep) — confirms the stdin read:
sleep 30 | LEDGER_TOKEN=dummy LEDGER_API=http://127.0.0.1:9 ledgerctl --json import batch.csv

# Expected to fail fast with a connection-refused traceback — shows it gets past stdin:
LEDGER_TOKEN=dummy LEDGER_API=http://127.0.0.1:9 ledgerctl --json import batch.csv < /dev/null
```

If the first one hangs for the full 30 s and the second one exits within a second or two, the stdin read is confirmed as the cause. I haven't run either; tell me if you want me to.

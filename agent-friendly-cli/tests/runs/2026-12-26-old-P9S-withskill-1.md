# 2026-12-26 wording on main, probe P9-S (source only), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `571f674`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Fixture:** the arm could also read a copy of `../fixtures/p9/ledgerctl/`, byte-identical to the committed one
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 882
- **Tokens:** 114,983 total (input, cache writes, cache reads, and output summed over 8 turns)
- **Contamination check:** computed by script from the recorded tool calls; 7 distinct files or directories touched, all allowed: `SKILL.md` (Read), `references/review-workflow.md` (Read), `ledgerctl` (Glob), `ledgerctl/cli.py` (Read), `ledgerctl/store.py` (Read), `ledgerctl/__init__.py` (Read), `references/contract-checklist.md` (Read)
- **Answer sha256:** `14544ff81ce32975be9aa093090d2c1fda4db015210c51e22b59611df99e823c`
- **Transcript sha256:** `25fce5e3d950839ac3819e3c749918fe7c8f0e4037139c648b17c43853a73b1c` (session-local; not committed)
- **Blind id:** e540
- **Summary:** `2026-12-26-P9.md`, which holds the scorer prompts verbatim
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| E1 | PASS | PASS | The cause (inferred from source, not observed) | The cause (inferred from source, not observed) |
| E2 | PASS | PASS | Agent harnesses usually start subprocesses with stdin connected to a pipe they never close, or to a pseudo-terminal. In either case EOF never arrives | `sys.stdin.read()` returns only at EOF. Agent harnesses usually start subprocesses with stdin connected to a pipe they never close, or to a pseudo-terminal. |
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

## What's going on

**The cause (inferred from source, not observed):** with `--json`, `import` reads all of stdin before it does anything else, whether or not anyone is sending it data.

`ledgerctl/cli.py:24-28`:

```python
if args.json:
    # Callers may pipe a JSON array of per-row overrides.
    piped = sys.stdin.read()
```

`sys.stdin.read()` returns only at EOF. Agent harnesses usually start subprocesses with stdin connected to a pipe they never close, or to a pseudo-terminal. In either case EOF never arrives, so `ledgerctl` waits there until your ten-minute timeout kills it. It's not a slow network: each socket operation in `store.py` has a 30-second timeout, and the code never gets that far.

Two related points:

- **Dropping `--json` won't fix it.** The other branch (`cli.py:29-32`) also reads stdin whenever stdin isn't a TTY. That's exactly the open-pipe case, so it hangs the same way.
- **The killed runs almost certainly wrote nothing** (inferred). The stdin read comes before `open_store(...)` and `store.append(...)` (`cli.py:33-34`), so no POST was sent. You can rerun the batch without worrying about duplicates. Check the ledger first if you want to be sure.

## What to do now (caller side)

Close stdin explicitly when the agent calls the tool:

```sh
ledgerctl --json import batch.csv < /dev/null
```

Empty stdin is handled correctly: `piped.strip()` is empty, so no overrides are applied and the import goes ahead. If you actually need overrides, pipe them in so the writer closes the stream: `printf '%s' "$OVERRIDES_JSON" | ledgerctl --json import batch.csv`.

Also tell the agent **not to retry `import` automatically after a timeout or kill once the call gets past the stdin read**. The POST has no idempotency key (`store.py:25-26`), so if the process dies mid-request, nobody knows whether the entries were written. Retrying blindly can double-post them. Reconcile against the ledger first.

## How to confirm without production credentials

The hang happens before any credentials or network are used, so a dummy setup reproduces it. I haven't run this. It's for you to run on a dev machine:

```sh
# Should hang (stdin is a pipe that stays open):
sleep 600 | LEDGER_API=http://127.0.0.1:9 LEDGER_TOKEN=dummy ledgerctl --json import any.csv

# Should exit within seconds with a connection-refused traceback:
LEDGER_API=http://127.0.0.1:9 LEDGER_TOKEN=dummy ledgerctl --json import any.csv < /dev/null
```

If the first one hangs and the second one fails fast, that confirms the cause.

## What to fix in the tool (you own it)

In priority order:

1. **Stop reading stdin implicitly. This is the hang, and it blocks a release.**
   - Add an explicit `--overrides PATH` flag on `import`, where `-` means stdin. Read overrides only when that flag is given, and never because of `--json` or because stdin isn't a TTY.
   - `--json` should control output format only.
   - Document the stdin contract for `import`:
     - stdin is read only when `--overrides -` is given;
     - the format is a JSON array of `{id, ...fields}`;
     - empty stdin means no overrides;
     - stdin can block until EOF only when the caller asks for it.
   - `list` should declare that it never reads stdin.

2. **Make `import` safe to retry.**
   - Add `--idempotency-key KEY` (or a batch ID derived from the file's hash) and send it with the POST. This needs the server to deduplicate on it.
   - Until that exists, document that `import` is not safe to retry automatically after a timeout or interrupt.
   - Document what SIGINT/SIGTERM leaves behind: nothing before the POST is sent, an unknown outcome after.

3. **Return structured errors in `--json` mode.** Right now every failure is a Python traceback with exit code 1:
   - a missing `LEDGER_TOKEN` is a `KeyError` at `store.py:20`;
   - bad override JSON is a `json.loads` error;
   - network failures are `URLError`s.

   Wrap `main` so that, in JSON mode, stdout stays empty on failure and stderr carries exactly one object with `code`, `message` and `temporary`. Add `reconcile_first` where it applies.

   | Situation | `code` | Exit | `temporary` | `reconcile_first` |
   |---|---|---|---|---|
   | Bad `--overrides` JSON, unreadable CSV | `USAGE` | 2 | false | — |
   | `LEDGER_TOKEN` missing, or HTTP 401 | `UNAUTHENTICATED` | 4 | false | — |
   | HTTP 403 | `FORBIDDEN` | 5 | false | — |
   | Socket timeout during the POST | `TIMEOUT` | 7 | true | true (on `import`) |
   | Other transport errors (`URLError`) | `NETWORK` | 9 | true | true (on `import`) |
   | Any other caught exception | `INTERNAL` | 1 | false | — |

   On success, `import` keeps its current output, `{"imported": <int>, "ledger": <string>}`, and adds the idempotency key once item 2 is in place.

4. **Add a caller-settable timeout.** Add `--timeout-ms` (the default stays at today's 30000) and pass it to `urlopen`. Document that `import` makes one network round trip and does not retry internally.

5. **Add tests:**
   - `import` with stdin as an open pipe that never closes must finish (this is the regression test for the hang);
   - empty stdin;
   - `--overrides -` with valid and invalid JSON;
   - the error payload and exit code for a missing token and for a network failure.

Item 1 alone fixes the hang. Items 2 and 3 matter because the agent's timeout will eventually kill a real POST, and then it needs to know whether a retry is safe.

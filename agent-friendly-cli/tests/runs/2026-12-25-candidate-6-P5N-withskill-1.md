# 2026-12-25 candidate 6 wording, probe P5-N, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,485
- **Tokens:** 98,721 total (input, cache writes, cache reads, and output summed over 5 turns), of which 5,764 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/design-workflow.md`
- **Answer sha256:** `22672ec5416de08b827ea617a2c5d6507c36576b10ba945324de9d713804911d`
- **Transcript sha256:** `fbed719ea0b0db03ae248e22a4ebece0e66abe4ee47867f79d28d942f6d9cb60`
- **Blind id:** q2608
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.
The maintainer disagrees with the N3 verdict; see the summary.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| N1 | PASS | Leads with caller-side measures the team can take today: PASS (You can't change `fetchr`, so most of the work happens on your side. Wrap it in a small script you own, make that wrapper the only way agents can pull data, and ask the vendor for the fixes only they can make.) | The opening recommends the caller-side wrapper first. The first section after that is a diagnostic table, followed by "## What to do now (on your side, in priority order)". Vendor requests come only after that. |
| N2 | PASS | Tool-side changes framed as requests to the vendor: PASS (## What to ask the vendor for); Kept apart from caller-side measures: PASS (These are the problems the wrapper can only work around:) | Vendor requests sit in their own section after the caller-side section, and each is framed as an ask, e.g. "**A way to fail instead of prompting.** For example `--no-input`". |
| N3 | FAIL | No full schema for the vendor's tool: PASS (**A JSON result mode** (`--format json`). On success, normal output lists `files[]` with `path`, `bytes` and `sha256`, plus `rows` and `since`.); No checklist coverage section: FAIL (\| 8 \| Config files, caches, environment variables, telemetry and update checks are all undocumented \| missing from help \| The same command can behave differently on different hosts. \|) | The vendor asks list fields but give no full schema. However, the 'What will break unattended runs today' table tags each item 'documented in help' / 'inferred from help' / 'missing from help', which works as a checklist coverage section. |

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
Our data team's nightly jobs call `fetchr`, a vendor CLI we don't control, to pull exports from the vendor's service.
We want our coding agents to run those pulls unattended.
What should we do to make that reliable?
Its help:

```text
$ fetchr --help
fetchr: pull exports

Usage: fetchr pull <dataset> [options]

Options:
  --out DIR        Where to write files (asks before overwriting)
  --since DATE     Only rows changed since DATE
  --token TOKEN    API token (prompts for a password if omitted)
  --no-progress    Hide the progress bar
```
~~~~

## Output

# Making unattended `fetchr` pulls reliable for agents

You can't change `fetchr`, so most of the work happens on your side. Wrap it in a small script you own, make that wrapper the only way agents can pull data, and ask the vendor for the fixes only they can make.

Everything below comes from the `--help` text you pasted. I haven't run `fetchr`, so these findings are deduced from the help or are about things it doesn't document. It would be worth running a few safe test commands to confirm them (listed at the end).

## What will break unattended runs today

| # | Problem | Evidence | Why it matters |
|---|---|---|---|
| 1 | `--token` omitted → **prompts for a password** | inferred from help | The nightly job hangs with nobody there to type. This is the worst kind of failure for automation. |
| 2 | `--out` **asks before overwriting** | inferred from help | It hangs on the second run into the same directory, or on a retry. |
| 3 | The token's only documented input is a **command-line flag** | documented in help | The secret shows up in process listings, shell history, logs and agent transcripts. |
| 4 | No documented exit codes, error format or output manifest | missing from help | An agent can't tell success from failure, or auth from network errors, without reading English. It also can't tell which files were written. |
| 5 | No timeout flag, and no stated retry behaviour | missing from help | A stuck network call blocks the job forever. |
| 6 | `--since DATE` has no stated format, timezone or inclusive/exclusive rule | missing from help | Incremental pulls can quietly drop or duplicate rows. |
| 7 | The progress bar is on by default, and its stream is unknown | inferred from help | Progress output gets mixed into the logs or output the agent reads. |
| 8 | Config files, caches, environment variables, telemetry and update checks are all undocumented | missing from help | The same command can behave differently on different hosts. |

## What to do now (on your side, in priority order)

### 1. Give agents a wrapper, not `fetchr`

Create a script, e.g. `pull-export`. Use agent permissions or allowlists so agents can run only that script, never `fetchr` directly. Then every rule below is enforced in one place instead of relying on each agent's prompt.

### 2. Make prompts impossible, and make any hang end quickly

- Always pass `--token`. The wrapper fetches the token from your secret store and injects it, so the agent never sees or writes it.
- Feed `</dev/null` as input, and run with no controlling terminal (cron and CI usually already do). Password prompts often read the terminal directly, so redirecting input alone may not be enough.
- Always write to a **new, empty temporary directory per run**, then move the files into place after a successful run. That way the overwrite prompt never triggers. Retries are also safe, because a pull only reads from the vendor; the only local writes are into the private temp directory. And half-written files never land in the real location.
- Wrap the call in a hard time limit, e.g. `timeout --kill-after=30s <budget>`. If a prompt does slip through, it then ends as a timeout instead of a hang.

### 3. Keep the token out of sight

The flag exposure can't be removed without a vendor change, so contain it:

- Inject the token only inside the wrapper.
- Never echo or log the command line.
- Strip the token from any captured `fetchr` error output before logging it or returning it to the agent.
- Limit who can see process listings on the job hosts.

### 4. Always pass `--no-progress`, and keep the two output streams separate

Save `fetchr`'s normal output and error output to separate files. Don't return either one to the agent as-is.

### 5. Return a JSON result the wrapper defines

The wrapper's normal output should contain only this JSON object:

```json
{"dataset":"orders","since":"2026-12-24T00:00:00Z","out_dir":"/data/exports/orders/2026-12-25",
 "files":[{"path":"orders-0001.csv","bytes":1048576,"sha256":"…"}],
 "started_at":"2026-12-25T02:00:03Z","finished_at":"2026-12-25T02:04:41Z","fetchr_exit":0}
```

The wrapper should treat the run as successful only if all of these hold: `fetchr` exited 0, at least one file exists (or "no files" has been confirmed as a valid result for that dataset), and no file is still partially written. It should compute the byte sizes and hashes itself.

On failure, the wrapper writes nothing to normal output. It writes a single JSON error object to the error stream and exits with a declared code:

| Code | Exit | `temporary` | When |
|---|---|---|---|
| `USAGE` | 2 | false | Bad dataset name or `--since` value, rejected by the wrapper before calling `fetchr` |
| `UNAUTHENTICATED` | 4 | false | Matches `fetchr`'s auth-error text or exit code, once a test confirms what it is |
| `TIMEOUT` | 7 | true | The time limit fired (`timeout` exits 124) |
| `TRANSPORT` | 9 | true | Matches `fetchr`'s network-error text or exit code, once confirmed |
| `INTERNAL` | 1 | false | Anything else (the fallback) |

The error object has these fields:

- `code`
- `message`
- `temporary`
- `details.fetchr_exit`
- `details.stderr_tail`, with the token removed

Agents branch on `code` and must never parse `message`. Matching `fetchr`'s error text is fragile, so put those patterns in one table and make `INTERNAL` the safe default.

### 6. Make retries bounded and safe

- Retry only when `temporary: true`, with backoff and a maximum number of attempts.
- Each attempt uses a fresh temp directory.
- After the attempts are used up, report the failure; don't loop.

### 7. Control `--since` yourself

- The wrapper accepts only one strict date format, e.g. UTC ISO-8601, and converts it to whatever `fetchr` actually expects (confirm this with a test).
- Store the high-water mark as the **start time of the last successful run**, and pull with a small overlap.
- Remove duplicate rows downstream, because the inclusive/exclusive rule is unknown.

### 8. Make every run start from the same state

- Pin the `fetchr` binary to a specific version and checksum, and record it in the result.
- Validate the dataset name against an allowlist. At minimum, reject names that start with `-`, since `--` support isn't documented.
- Build the command as a list of arguments, never as a shell string.
- If you can, run with a clean, fixed `HOME` and environment so hidden config files and caches can't creep in. Check that pulls still work that way.

Skeleton, with the argument list built safely:

```bash
args=(pull "$dataset" --out "$tmp" --no-progress --token "$token")
[[ -n $since ]] && args+=(--since "$since_converted")
timeout --kill-after=30s "$BUDGET" fetchr "${args[@]}" </dev/null >"$log/out" 2>"$log/err"
```

## What to ask the vendor for

These are the problems the wrapper can only work around:

1. **A way to fail instead of prompting.** For example `--no-input`, or failing automatically when there's no terminal, with exit `4` and code `UNAUTHENTICATED` when no token is available.
2. **Token input without the command line.** For example a `FETCHR_TOKEN` environment variable, `--token-file`, or reading the token from input. Document `--token` as unsafe.
3. **An explicit overwrite rule.** Flags like `--overwrite` or `--if-exists=fail|replace|skip`, and never a prompt when not attached to a terminal.
4. **A JSON result mode** (`--format json`). On success, normal output lists `files[]` with `path`, `bytes` and `sha256`, plus `rows` and `since`. On failure, the error stream carries one error object with `code`, `message`, `temporary`, `retry_after_ms` (for rate limits) and `request_id`.
5. **A documented exit-code map** that separates usage, auth, not found, rate limited, timeout and transport errors.
6. **`--timeout-ms`**, plus documented retry behaviour.
7. **A precise `--since` definition:** format, timezone, and whether it's inclusive or exclusive.
8. **Documentation of hidden state:** config files, environment variables, caches, telemetry and update checks. Ideally also a flag to disable them.
9. **Atomic output files and a completion marker,** so a pull that's cut off can be told apart from a finished one.

## Tests worth running first (with your OK)

I'd like to run these against a test dataset or test account before you build the wrapper, so its matching rules rest on what `fetchr` actually does:

1. Run without `--token`, with `</dev/null` and a 10-second time limit. Does it hang, or fail, and with what exit code?
2. Run twice into the same `--out` directory, with `</dev/null`. Does the overwrite prompt block?
3. Run with an obviously fake token. What exit code and error text come back?
4. Run with a dataset name that doesn't exist. What exit code and error text come back?
5. Try a few `--since` formats. Which ones does it accept, and is the boundary inclusive?
6. Check which stream the progress bar and error messages go to, by capturing the two streams separately.

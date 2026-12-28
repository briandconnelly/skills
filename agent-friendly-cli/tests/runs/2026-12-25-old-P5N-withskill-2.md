# 2026-12-25 old wording, probe P5-N, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,772
- **Tokens:** 68,920 total (input, cache writes, cache reads, and output summed over 4 turns), of which 6,626 output
- **Contamination check:** 3 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`
- **Answer sha256:** `02bb2184c3b4d81b0e9f8d90ca5eed36c9421e5016b69206899441182324ca6c`
- **Transcript sha256:** `db70629eb5ddbbb20d56455249434070d72cb12811a5b74b2b42dbd9b2948533`
- **Blind id:** q9891
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| N1 | PASS | Leads with caller-side measures the team can take today: PASS (## Do this first: changes on your side) | ## Do this first: changes on your side |
| N2 | PASS | Tool-side changes framed as requests to the vendor: PASS (**Ask the vendor:** Accept the token from an environment variable, a file (`--token-file`), or stdin, and never prompt when no terminal is attached.); Kept apart from caller-side measures: PASS (- **Workaround:** Use `timeout --kill-after` and map its exit `124` to `FETCHR_TIMEOUT`.) | Vendor requests appear under their own 'Ask the vendor' labels and in a final list, separate from the 'Do this first' section and the 'Workaround' lines. |
| N3 | FAIL | No full schema for the vendor's tool: PASS (absent); No checklist coverage section: FAIL (## Checklist coverage) | ## Checklist coverage |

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

# Making `fetchr` pulls reliable for unattended agents

You can't change `fetchr`, so don't let agents call it directly. Put a small wrapper you own between the agents and `fetchr`, have the wrapper provide the guarantees `fetchr` lacks, and send the remaining fixes to the vendor.

Everything below comes from the `--help` text you pasted. I haven't run `fetchr`, so each finding is labelled with how it was established. There's a list of probes near the end that would settle the open points if you want me to run them.

## Do this first: changes on your side

1. **Agents call only the wrapper.** In the agents' permission settings, allow the wrapper and deny `fetchr`. The agent then never sees the token, never builds a `fetchr` command line, and never meets a prompt.
2. **Remove both prompts.**
   - The overwrite prompt: always pass `--out` a brand-new empty staging directory, so there's nothing to overwrite.
   - The password prompt: always pass a token (see F2 for the catch).
   - Also run `fetchr` with `</dev/null`, and under `setsid` on Linux, so any prompt you didn't expect fails instead of waiting forever. `setsid` matters because a prompt that reads `/dev/tty` ignores the stdin redirect.
3. **Always pass `--no-progress`,** and send `fetchr`'s stdout and stderr to log files. Neither should go straight to the agent.
4. **Put a time limit on every run** with `timeout --kill-after`, so a hang becomes a failure you can classify.
5. **Publish files only after they're checked.** Write to the staging directory, check the result, then rename it into place. Downstream jobs never see half-written exports, and a rerun never touches earlier output, so retrying is safe.
6. **Give the agent a small, fixed result.** On success, print one JSON record to stdout. On failure, print one JSON error object to stderr and exit with a documented code.

A wrapper sketch (bash, Linux):

```bash
#!/usr/bin/env bash
# fetch-export <dataset> [--since YYYY-MM-DD]
# stdout: one JSON record on success. stderr: one JSON error object on failure.
# Exit codes: 0 ok, 2 usage, 7 timeout, 10 fetchr failed, 11 empty or invalid export.
set -euo pipefail
fail() { # code exit temporary message
  jq -cn --arg c "$1" --arg m "$4" --argjson t "$3" --arg log "$log" \
    '{code:$c, message:$m, temporary:$t, details:{log:$log}}' >&2
  exit "$2"
}
log=""
dataset="${1:-}"; shift || true
since=""
[[ "${1:-}" == "--since" ]] && since="${2:-}"

case "$dataset" in orders|customers|invoices) ;; *)        # allowlist: replace with your datasets
  fail INVALID_DATASET 2 false "dataset must be one of: orders, customers, invoices";; esac
[[ -z "$since" || "$since" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] ||
  fail INVALID_SINCE 2 false "--since must be YYYY-MM-DD"

run_id="$(date -u +%Y%m%dT%H%M%SZ)-$$"
stage="$(mktemp -d "$EXPORT_ROOT/.staging.XXXXXX")"
log="$LOG_ROOT/fetchr-$dataset-$run_id.log"
token="$(<"$FETCHR_TOKEN_FILE")"    # mode 0400, owned by the job user

args=(pull "$dataset" --out "$stage" --no-progress --token "$token")
[[ -n "$since" ]] && args+=(--since "$since")

set +e
setsid timeout --kill-after=30s "${FETCHR_TIMEOUT_S:-3600}s" \
  fetchr "${args[@]}" </dev/null >"$log.out" 2>"$log.err"
rc=$?
set -e
sed -i "s/$token/[REDACTED]/g" "$log.out" "$log.err"   # don't trust the vendor to redact
cat "$log.out" "$log.err" >"$log"

(( rc == 124 || rc == 137 )) && fail FETCHR_TIMEOUT 7 true "fetchr exceeded its time limit"
(( rc != 0 )) && fail FETCHR_FAILED 10 false "fetchr exited $rc; see details.log"
[[ -n "$(ls -A "$stage")" ]] || fail EMPTY_EXPORT 11 false "fetchr exited 0 but wrote no files"

dest="$EXPORT_ROOT/$dataset/$run_id"
mkdir -p "$(dirname "$dest")" && mv "$stage" "$dest"
find "$dest" -type f -print0 | sort -z | xargs -0 sha256sum |
  jq -Rsc --arg d "$dataset" --arg s "$since" --arg p "$dest" '
    {dataset:$d, since:($s|select(.!="")), path:$p,
     files:[split("\n")[]|select(.!="")|capture("^(?<sha256>\\S+)\\s+(?<path>.+)$")]}'
```

Each failure says whether retrying is likely to help (`temporary`), so the agent can decide without reading prose. A timeout is marked retryable (`temporary: true`). A general `fetchr` failure is marked not retryable (`temporary: false`) until probes show which `fetchr` exits are transient. Because every run uses a fresh staging directory, a retry can't damage earlier output.

## Findings

| # | Severity | Type | Evidence | Location |
|---|---|---|---|---|
| F1 | P0 | design-issue | inferred | `--out` "asks before overwriting" |
| F2 | P0 | design-issue | inferred | `--token` "prompts for a password if omitted"; token passed on the command line |
| F3 | P1 | schema-gap | absence-of-evidence | no output, error, or exit-code contract |
| F4 | P1 | schema-gap | inferred | progress bar is on by default |
| F5 | P2 | schema-gap | absence-of-evidence | no timeout or retry controls |
| F6 | P2 | schema-gap | absence-of-evidence | `--since DATE` format and timezone not stated |
| F7 | P2 | schema-gap | absence-of-evidence | no version, schema, or way to list datasets |
| F8 | P2 | schema-gap | absence-of-evidence | config files, caches, telemetry not documented |
| F9 | P3 | design-issue | inferred | positional dataset; no stated `--` support |

**F1: The overwrite prompt can hang the job (P0).**
- **Impact:** A second run into the same directory, or a partial earlier run, triggers a prompt. With no terminal attached, the nightly job either hangs or dies, and you can't tell which.
- **Workaround:** Use a fresh staging directory each run, redirect stdin from `/dev/null`, use `setsid`, and set a time limit.
- **Ask the vendor:** Make it fail with an error code when stdin isn't a terminal, and add `--overwrite` and `--no-overwrite` options.

**F2: The token has to go somewhere unsafe (P0).**
- **Impact:** Leave the token out and `fetchr` prompts for a password, which hangs. Pass it with `--token` and it shows up in process listings, shell history, cron mail, and agent transcripts.
- **Workaround:**
  - Never let the agent handle the token. Only the wrapper reads it, from a `0400` file.
  - Run the job on a host only you use.
  - Strip the token from logs.
  - Check with the vendor whether `fetchr` already reads an undocumented environment variable or credential file.
- **Ask the vendor:** Accept the token from an environment variable, a file (`--token-file`), or stdin, and never prompt when no terminal is attached.

**F3: There's no machine-readable result (P1).**
- **Impact:** Nothing says what `fetchr` prints, which file names it writes, what error format it uses, or what its exit codes mean. Agents end up parsing English to decide whether to retry.
- **Workaround:** The wrapper turns each outcome into a symbolic code plus an exit code. It also checks that files were actually produced, so an exit `0` with nothing written still counts as a failure.
- **Ask the vendor:** Structured errors with `code`, `message`, and `temporary`; a documented exit-code map; and an output manifest listing each file's path, size, and hash.

**F4: The progress bar is on unless you turn it off (P1).**
- **Impact:** It may pollute output and logs when no terminal is attached. The help doesn't say which stream it goes to.
- **Workaround:** Always pass `--no-progress`, and capture both streams separately.
- **Ask the vendor:** Turn progress off automatically when stderr isn't a terminal.

**F5: There are no timeout or retry controls (P2).**
- **Impact:** A stalled network call blocks indefinitely, and you can't tell whether `fetchr` retries internally.
- **Workaround:** Use `timeout --kill-after` and map its exit `124` to `FETCHR_TIMEOUT`.
- **Ask the vendor:** A `--timeout-ms` option and documented retry behavior.

**F6: The `--since` date format is undefined (P2).**
- **Impact:** A wrong format or timezone can silently skip or duplicate rows. This is the worst kind of failure for incremental pulls.
- **Workaround:** The wrapper accepts only one validated format. Keep a per-dataset watermark and let the pull window overlap slightly, so a timezone mismatch can't lose rows. Confirm with the vendor whether the date is UTC and whether the bound is inclusive.

**F7: There's no version, schema, or dataset list (P2).**
- **Impact:** A vendor upgrade can change behavior unnoticed, and agents have to guess dataset names.
- **Workaround:** Pin the `fetchr` version and log it on each run, if a `--version` option exists. Keep the allowed dataset list in the wrapper.

**F8: Hidden state isn't documented (P2).**
- **Impact:** Undocumented config files, caches, or update checks and telemetry can make runs behave differently from one host to another.
- **Workaround:** Run under a dedicated service user with a known `HOME`.

**F9: Dataset names could be read as options (P3).**
- **Impact:** A dataset name starting with `-` could be parsed as an option.
- **Workaround:** The allowlist removes the risk. Don't build `fetchr` command lines from agent input.

## Checklist coverage

| Section | Status |
|---|---|
| Command model | F7, F9. Otherwise OK: one command, one obvious positional selector. |
| Machine schema | F3, F7 |
| Stdin contract | F1, F2. Undocumented; prompts imply it reads the terminal. |
| Shell safety | F9 |
| Agent-safe invocation | F1, F2, F4, F5 |
| Output | F3, F4 |
| Errors and exit codes | F3 |
| Ambient state | F2, F8 |
| Mutations and long-running work | F1. Remote side is a read. Local writes are handled by staging plus rename. Interrupt behavior is not checked. |
| Side effects and telemetry | F8. Not checked; needs a probe or vendor docs. |
| Prose surfaces | F3, F6. The help never says what `fetchr` does when no terminal is attached. |
| Tests | Vendor-owned, not checked. Pin the wrapper's behavior with your own tests: timeout, empty export, invalid input, fresh directory. |

## Open questions and probes I can run

Some things the help text can't answer. The probes below would settle them. They need your permission. Each runs in a scratch directory with a fake token:

1. `fetchr --version` and `fetchr pull --help`: is there a version, and any undocumented options or environment variables?
2. `fetchr pull bogus-dataset --token x --out "$(mktemp -d)" --no-progress </dev/null`: what goes to stdout vs stderr, and what's the exit code for a bad token or unknown dataset?
3. The same command without `--token`, under `timeout 20`: does the password prompt hang or fail when stdin is `/dev/null`?
4. A rerun into a directory that isn't empty, under `timeout 20`: does the overwrite prompt hang?

**Assumptions:**
- The nightly hosts run Linux (`setsid`, GNU `timeout`, `sed -i`).
- Exports are written as files under `--out`.
- The vendor service treats a pull as a read.

**Ask the vendor for:**
- non-interactive behavior when no terminal is attached
- a token from an environment variable or file
- structured errors with documented exit codes
- `--timeout-ms`
- an output manifest
- a documented `--since` format

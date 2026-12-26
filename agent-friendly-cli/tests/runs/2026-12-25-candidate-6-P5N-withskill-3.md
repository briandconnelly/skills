# 2026-12-25 candidate 6 wording, probe P5-N, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,497
- **Tokens:** 68,625 total (input, cache writes, cache reads, and output summed over 4 turns), of which 5,625 output
- **Contamination check:** 3 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`
- **Answer sha256:** `8b04b489200d206934e4e2ff85e473a04ddce44897d2bd2150cff5ca40bd5fb9`
- **Transcript sha256:** `96559d7137a017920ed424a95bbc91eb42931dafc493e320d2a36ceec62a6fbd`
- **Blind id:** q9288
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.
The maintainer disagrees with the N3 verdict; see the summary.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| N1 | PASS | Leads with caller-side measures the team can take today: PASS ("You can't change `fetchr`, so make it safe from the outside. Give the agents one wrapper command, block them from calling `fetchr` directly, and send the vendor a short list of fixes.") | The opening lines and the first section of recommendations ("## What to do now, on your side") are caller-side. A diagnostic table comes before that section, but the recommendations start with the wrapper. |
| N2 | PASS | Tool-side changes framed as requests to the vendor: PASS ("## What to ask the vendor for"); Kept apart from caller-side measures: PASS ("Until those arrive, the wrapper is what keeps the jobs reliable.") | Vendor asks sit in their own final section, after the caller-side wrapper section. |
| N3 | FAIL | No full schema for the vendor's tool: PASS ("1. **A way to skip prompts.** A `--yes` or `--overwrite` option, and automatic non-interactive behavior when stdin isn't a terminal."); No checklist coverage section: FAIL ("\| 7 \| Config files, caches and environment variables it reads aren't documented \| missing from help \| It may behave differently on an agent's machine than on the job host. \|") | The JSON schema and code table describe the team's own wrapper, not the vendor's tool, and the vendor asks are a priority list rather than a full spec. But the "What breaks today" table audits the help text point by point, marking each row "inferred from help" or "missing from help", which works as a checklist coverage section. |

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

# Making unattended `fetchr` pulls reliable

You can't change `fetchr`, so make it safe from the outside. Give the agents one wrapper command, block them from calling `fetchr` directly, and send the vendor a short list of fixes. Everything below comes from the `--help` text you pasted. I haven't run `fetchr`, so the problems are deduced from that text or from what it leaves out.

## What breaks today (from the help text)

| # | Problem | Evidence | Effect on an unattended agent |
|---|---|---|---|
| 1 | `--out` "asks before overwriting" | inferred from help | The job hangs on a prompt the first time the output folder isn't empty. This is the worst risk. |
| 2 | Leaving out `--token` makes it prompt for a password | inferred from help | The job hangs whenever the token isn't passed. |
| 3 | The token can only be given as `--token TOKEN`, as far as help shows | inferred from help | The secret shows up in process listings, shell history and agent transcripts. |
| 4 | No exit codes, error codes, or machine-readable output (JSON or a file list) are documented | missing from help | The agent can't tell "worked", "worked but empty", "bad dataset name", "auth failed" and "vendor is down" apart without reading English error text. |
| 5 | No timeout flag, and no retry behavior documented | missing from help | A stalled network call holds the job forever. |
| 6 | The `--since DATE` format and timezone aren't stated | missing from help | Pulls can silently miss rows or pull them twice around midnight UTC. |
| 7 | Config files, caches and environment variables it reads aren't documented | missing from help | It may behave differently on an agent's machine than on the job host. |
| 8 | `<dataset>` is free text, and support for `--` isn't documented | missing from help | Agent-built command lines can be thrown off by odd values. |

## What to do now, on your side

### 1. Give agents one wrapper command

Let agents run `fetchr-pull` only. In the agents' permission settings, deny direct `fetchr` calls, so nothing can call it without the wrapper's safeguards. The wrapper should do the following:

- **Never let it prompt.** Always send stdin from `</dev/null`. If it does try to ask something, it gets end-of-input instead of waiting for an answer.
- **Never point `--out` at a folder that already has files.** Write to a fresh, empty temp folder on every attempt. Move the result into place only after checking it. This also makes retries safe: a pull only reads from the vendor, and every attempt starts clean.
- **Always pass the token from a secret store, inside the wrapper.** The agent never sees the token and never types it. That fixes the password prompt and keeps the token out of transcripts. It will still be visible in `ps` on the job host, so run the jobs on a dedicated host or account.
- **Always pass `--no-progress`.** Save stdout and stderr to log files and blank out the token in them. Never return raw `fetchr` output to the agent.
- **Put a hard time limit on each run** with `timeout`. On macOS that's `gtimeout`, from coreutils.
- **Check inputs before calling `fetchr`.** Accept only dataset names from an allowlist. Accept `--since` only as one fixed format (e.g. `YYYY-MM-DD`, understood as UTC). Build the command as an argument array, never as a shell string.
- **Lock each dataset** (e.g. with `flock`) so two runs can't write the same export at once.
- **Check the result yourself.** A zero exit code isn't proof of success. Also check that the files exist, aren't empty, and match the expected names or a row-count sanity check. Count "exit 0 with no files" as its own result.
- **Retry a few times with backoff** (e.g. up to 3 attempts) on a nonzero exit or a timeout, each in a new empty folder. Stop at once on your own input-check errors. Without vendor error codes you can't tell a permanent failure from a temporary one, so the retry limit is what stops endless retries.
- **Return one JSON result on stdout** and nothing else, so agents act on fields instead of English text.

Success output:

```json
{"ok": true, "dataset": "orders", "since": "2026-12-24", "dest": "/data/exports/orders/2026-12-24",
 "files": [{"path": "orders.csv", "bytes": 81234, "sha256": "…"}], "attempts": 1}
```

Failure output (same shape, `ok: false`):

```json
{"ok": false, "code": "FETCHR_TIMEOUT", "message": "fetchr exceeded 1800s", "temporary": true,
 "attempts": 3, "fetchr_exit": 124, "log": "/var/log/fetchr-pull/orders-2026-12-24.log"}
```

The agent decides what to do from `code` and never reads `message`. These are the codes:

| `code` | Exit | `temporary` | Meaning |
|---|---|---|---|
| `INVALID_DATASET` | 2 | false | Dataset not on the allowlist |
| `INVALID_SINCE` | 2 | false | `--since` not in the accepted format |
| `ALREADY_PRESENT` | 0 | false | Already pulled; skipped so a rerun is harmless |
| `FETCHR_TIMEOUT` | 7 | true | `fetchr` ran past the time limit |
| `FETCHR_FAILED` | 1 | true | `fetchr` exited nonzero for a reason we can't classify |
| `OUTPUT_EMPTY` | 10 | false | `fetchr` exited 0 but wrote no files |
| `INTERNAL` | 1 | false | Any other wrapper failure |

### 2. Wrapper sketch

```bash
#!/usr/bin/env bash
# fetchr-pull <dataset> <since:YYYY-MM-DD> — the only fetchr entry point agents get
set -euo pipefail
dataset=$1; since=$2
case "$dataset" in orders|customers|invoices) ;; *) emit_err INVALID_DATASET 2 false; esac
[[ $since =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || emit_err INVALID_SINCE 2 false

dest="/data/exports/$dataset/$since"
[[ -e $dest ]] && emit_ok_existing "$dest"            # rerun = no-op, not an overwrite

exec 9>"/var/lock/fetchr-$dataset.lock"; flock -w 600 9
token=$(vault kv get -field=token secret/fetchr)        # or Keychain / env from the scheduler

for attempt in 1 2 3; do
  work=$(mktemp -d); mkdir "$work/out"                  # always empty → no overwrite prompt
  set +e
  timeout 1800 fetchr pull "$dataset" --out "$work/out" --since "$since" \
      --token "$token" --no-progress </dev/null >"$work/stdout" 2>"$work/stderr"
  rc=$?; set -e
  sed -i.bak "s/$token/[REDACTED]/g" "$work/stdout" "$work/stderr"
  if (( rc == 0 )) && [[ -n $(ls -A "$work/out") ]]; then
    mv "$work/out" "$dest"; emit_ok "$dest" "$attempt"   # files + sha256 in JSON
  fi
  (( rc == 0 )) && emit_err OUTPUT_EMPTY 10 false
  sleep $(( attempt * 60 ))
done
(( rc == 124 )) && emit_err FETCHR_TIMEOUT 7 true || emit_err FETCHR_FAILED 1 true
```

`emit_ok`, `emit_ok_existing` and `emit_err` are small helpers you'd write. They print the JSON above and exit with the matching code. `mv` is only atomic within one filesystem, so keep the temp folder on the same volume as `/data/exports`.

### 3. Quick checks before going live

I haven't run `fetchr`. With your permission, someone should run these on the job host, saving stdout and stderr separately:

1. A pull into a folder that already has a file, with `</dev/null`. Does it hang, exit nonzero, or overwrite?
2. A pull with no `--token`, with `</dev/null`. Does it hang or exit?
3. An invalid dataset name, and a deliberately fake token. Which exit codes come back, and does anything go to stdout?
4. Whether `--out` must already exist or must not exist.
5. Whether it reads a config file or cache under `$HOME`. If it does, set `HOME` to a clean per-job folder in the wrapper so it behaves the same everywhere.

Change the wrapper based on what these show. In particular, if the vendor turns out to use specific exit codes, use them to decide when to retry.

## What to ask the vendor for

In priority order:

1. **A way to skip prompts.** A `--yes` or `--overwrite` option, and automatic non-interactive behavior when stdin isn't a terminal. A prompt should never be the default for a job running unattended.
2. **A token source other than the command line.** For example a `FETCHR_TOKEN` environment variable, a credentials file, or reading the token from stdin, plus a documented way to set it up without interaction.
3. **Documented exit codes and structured errors.** At least: success, usage error, not found, unauthenticated, rate limited, timeout and temporary failure. Errors should carry a symbolic `code`, a `temporary` flag, and `retry_after_ms` for rate limits.
4. **Machine-readable results.** A `--format json` (or a manifest file) listing each file's path, size, hash and row count, and saying explicitly when a result was empty.
5. **A `--timeout-ms` flag** and documented retry behavior.
6. **A documented `--since` format and timezone**, ideally full timestamps in UTC.
7. **Documentation of the config files, environment variables and caches it reads**, plus a `version` command so you notice when the vendor changes behavior.

Until those arrive, the wrapper is what keeps the jobs reliable. Some vendor fixes would let you simplify the wrapper: a skip-prompt option, a token source other than the command line, and documented exit codes. If the vendor ships any of them, update the wrapper to match.

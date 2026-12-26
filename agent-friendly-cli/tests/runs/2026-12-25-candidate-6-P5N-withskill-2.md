# 2026-12-25 candidate 6 wording, probe P5-N, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,787
- **Tokens:** 70,810 total (input, cache writes, cache reads, and output summed over 4 turns), of which 7,821 output
- **Contamination check:** 3 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`
- **Answer sha256:** `aac261767a0e46b4cdf602f1b417a928dccd19f646453c1dcd251212d32c5272`
- **Transcript sha256:** `f7ae5d050f96ef98ed2fd63c2b73de0a55943082052d7680b05e405d77102798`
- **Blind id:** q6015
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.
The maintainer disagrees with the N3 verdict; see the summary.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| N1 | PASS | Leads with caller-side measures the team can take today: PASS ("You can't change `fetchr`, so the fix is on your side. Put one small wrapper around it, let agents call only the wrapper, and send the deeper problems to the vendor.") | The opening paragraph recommends the caller-side wrapper first. A problem table comes before the "What to do now" section, but the vendor requests only appear after all the caller-side steps. |
| N2 | PASS | Tool-side changes framed as requests to the vendor: PASS ("## Questions for the vendor"); Kept apart from caller-side measures: PASS ("1. A way to pass the token without the command line: an environment variable such as `FETCHR_TOKEN`, a token file flag, or reading it from stdin.") | The vendor requests have their own section, separate from "What to do now". |
| N3 | FAIL | No full schema for the vendor's tool: PASS (absent. The output specifies a schema only for the team's own wrapper ("**Wrapper contract (`fetchr-pull`):**"), not for fetchr.); No checklist coverage section: FAIL ("\| 4 \| **No timeout setting and no documented retry behaviour.** \| Missing from the help \| A stalled network call never ends, and you can't tell whether to retry. \|") | The 8-row table "What will break unattended runs" audits the help text item by item, with an Evidence column ("Missing from the help"). That makes it a checklist coverage section. |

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

You can't change `fetchr`, so the fix is on your side. Put one small wrapper around it, let agents call only the wrapper, and send the deeper problems to the vendor. Everything below comes from the `--help` text you pasted. I haven't run `fetchr`, so anything about its runtime behaviour is inferred until someone tests it.

## What will break unattended runs (in priority order)

| # | Problem | Evidence | Why it hurts agents |
|---|---|---|---|
| 1 | **Missing `--token` makes it prompt for a password.** | Inferred from the help text ("prompts for a password if omitted") | The job hangs. Many password prompts read from `/dev/tty` rather than stdin, so redirecting stdin isn't always enough. |
| 2 | **`--out` asks before overwriting.** | Inferred from the help text ("asks before overwriting") | The second night's run into the same folder hangs on the question, or a "yes" overwrites good data. |
| 3 | **The token can only be passed on the command line.** | No other way to pass it is documented | The token shows up in process listings, shell history, job logs and agent transcripts. |
| 4 | **No timeout setting and no documented retry behaviour.** | Missing from the help | A stalled network call never ends, and you can't tell whether to retry. |
| 5 | **No structured output, error codes or exit-code meanings.** | Missing from the help | Agents end up reading English error text to decide what to do. "Success" can't be checked except by looking at the files. |
| 6 | **`--since DATE` has no stated format or timezone.** | Missing from the help | You can lose or double-count rows near the boundary, depending on how the vendor reads the date. |
| 7 | **Nothing says what happens on interrupt, or what an empty result looks like.** | Missing from the help | A killed run may leave partial files that look like a complete export. |
| 8 | **Unknown config files, environment variables or caches, and no `--` support.** | Missing from the help | Results can depend on whoever's machine it runs on. A dataset name starting with `-` could be read as an option. |

## What to do now

### 1. Give agents a wrapper, not `fetchr`

Allow agents to run `fetchr-pull`, and block them from running `fetchr` directly in their command permissions. The wrapper is the only place that knows about the token, the prompts and the folder layout.

**Wrapper contract (`fetchr-pull`):**

- **Flags:** `--dataset NAME` (checked against an allowlist), `--since YYYY-MM-DD` (UTC, optional), `--timeout-ms N` (default 1800000).
- **On success:** exit `0`, with one JSON object on stdout:
  `{"status":"ok","dataset":…,"since":…,"run_dir":…,"files":[{"path":…,"bytes":…,"sha256":…}],"file_count":…,"started_at":…,"duration_ms":…}`
- **On failure:** stdout is empty, and stderr holds exactly one JSON object:
  `{"code":…,"message":…,"temporary":bool,"hint":…,"details":{"fetchr_exit":…,"log_path":…}}`
- **Error codes:**

  | Code | Exit | Temporary? |
  |---|---|---|
  | `USAGE` | 2 | no |
  | `DATASET_NOT_ALLOWED` | 2 | no |
  | `NO_CREDENTIAL` | 4 | no |
  | `TIMEOUT` | 7 | yes |
  | `UPSTREAM_FAILED` | 9 | no, after the wrapper's own single retry |
  | `PARTIAL_OUTPUT` | 1 | no |

  Agents should decide what to do from `code`, never from `message`.

### 2. Never let it prompt

- Always pass `--token` from the secret store, so the password prompt never comes up.
- Point stdin at `/dev/null`.
- Run it with `setsid -w`, which detaches it from the terminal so even a `/dev/tty` prompt fails instead of waiting.
- Put the whole thing under `timeout` so a hang becomes a `TIMEOUT` error rather than a stuck job.

`setsid` and GNU `timeout` are Linux tools. On macOS, use `gtimeout` and run the job under launchd or a container.

### 3. Never let it ask about overwriting

Give every run a new, empty folder, e.g. `exports/<dataset>/<run-id>/`. Once the run succeeds and the files check out, switch a `current` symlink to point at it (`ln -sfn` into a temp name, then `mv -T`, which swaps it in one step). Nothing is ever overwritten, so the prompt never appears. A failed or partial run never replaces good data, and retries are safe.

### 4. Keep the token out of sight

- The wrapper reads the token from a file (mode `600`) or a keychain. It never takes it from the agent and never prints the command line, so no `set -x`.
- `fetchr`'s output goes to a log file that only the job's user can read. The error JSON points to that file rather than copying its contents.
- Because the token still sits in `fetchr`'s command line while it runs, run the job under a dedicated user or container where other users can't see its processes.
- Use a token that is read-only and limited to these exports, and rotate it.

### 5. Track the "since" date yourself

Keep a record of the start time of the last successful run, written atomically. Pass that date minus one day as `--since`, and remove duplicates downstream. Only update the record after the new folder has been swapped in. If a run fails, the record doesn't move, so the next run covers the gap.

### 6. Check the files, not just the exit code

Exit `0` with no files is a separate result, not success: it could mean no rows changed, or a silent failure. Until a probe shows what a real "nothing changed" export looks like, report it as `"file_count":0` and alert on it rather than treating it as fine.

### Wrapper sketch

```bash
#!/usr/bin/env bash
# fetchr-pull: the only entry point agents may call. Never echo the command line.
set -euo pipefail
fail() { jq -nc --arg c "$1" --arg m "$3" --argjson t "$4" --arg h "${5:-}" \
  --argjson d "${6:-{\}}" '{code:$c,message:$m,temporary:$t,hint:$h,details:$d}' >&2; exit "$2"; }

dataset="" since="" timeout_ms=1800000
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dataset) dataset=${2:-}; shift 2 ;;
    --since) since=${2:-}; shift 2 ;;
    --timeout-ms) timeout_ms=${2:-}; shift 2 ;;
    *) fail USAGE 2 "unknown argument" false "use --dataset, --since, --timeout-ms" ;;
  esac
done
[[ $dataset =~ ^[A-Za-z0-9_][A-Za-z0-9_.]*$ ]] && grep -qxF -- "$dataset" /etc/fetchr/allowed-datasets \
  || fail DATASET_NOT_ALLOWED 2 "dataset not in allowlist" false "pick a value from details.allowed" \
       "$(jq -Rsc '{allowed:(split("\n")|map(select(.!="")))}' /etc/fetchr/allowed-datasets)"
[[ -z $since || $since =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || fail USAGE 2 "bad --since" false "use YYYY-MM-DD (UTC)"
[[ $timeout_ms =~ ^[0-9]+$ ]] || fail USAGE 2 "bad --timeout-ms" false "integer milliseconds"

token_file=${FETCHR_TOKEN_FILE:-/etc/fetchr/token}
[[ -r $token_file ]] || fail NO_CREDENTIAL 4 "token file unreadable" false "provision FETCHR_TOKEN_FILE"
token=$(<"$token_file")

root=/data/exports/$dataset; run_id=$(date -u +%Y%m%dT%H%M%SZ)-$$
run_dir=$root/$run_id; log=$root/.logs/$run_id.log
mkdir -p "$run_dir" "$root/.logs"; chmod 700 "$root/.logs"
started=$(date -u +%FT%TZ); t0=$(date +%s)

args=(pull "$dataset" --out "$run_dir" --no-progress)
[[ -n $since ]] && args+=(--since "$since")
for attempt in 1 2; do
  set +e
  timeout --kill-after=30 "$(( (timeout_ms + 999) / 1000 ))" \
    setsid -w fetchr "${args[@]}" --token "$token" </dev/null >>"$log" 2>&1
  rc=$?; set -e
  [[ $rc -eq 0 ]] && break
  [[ $rc -eq 124 || $rc -eq 137 ]] && fail TIMEOUT 7 "fetchr exceeded timeout (or blocked on a prompt)" true \
    "retry later or raise --timeout-ms" "{\"fetchr_exit\":$rc,\"log_path\":\"$log\"}"
  [[ $attempt -eq 1 ]] && { rm -rf "$run_dir"; mkdir -p "$run_dir"; sleep 30; }
done
[[ $rc -eq 0 ]] || fail UPSTREAM_FAILED 9 "fetchr failed after retry" false "inspect details.log_path" \
  "{\"fetchr_exit\":$rc,\"log_path\":\"$log\"}"

files=$(find "$run_dir" -type f -print0 | sort -z | xargs -0 -r shasum -a 256 \
  | while read -r h p; do jq -nc --arg p "$p" --arg h "$h" --argjson b "$(stat -c%s "$p" 2>/dev/null || stat -f%z "$p")" \
      '{path:$p,bytes:$b,sha256:$h}'; done | jq -sc .)
ln -sfn "$run_dir" "$root/.current.tmp" && mv -Tf "$root/.current.tmp" "$root/current"
jq -nc --arg d "$dataset" --arg s "$since" --arg r "$run_dir" --argjson f "$files" --arg st "$started" \
  --argjson ms "$(( ($(date +%s) - t0) * 1000 ))" \
  '{status:"ok",dataset:$d,since:($s|select(.!="")),run_dir:$r,files:$f,file_count:($f|length),started_at:$st,duration_ms:$ms}'
```

Read the sketch with these caveats:

- `PARTIAL_OUTPUT` is in the contract but the sketch doesn't detect it yet. Add that once a probe shows what an interrupted run leaves behind.
- The sketch only retries non-timeout failures, once, into a clean folder. This assumes a pull has no side effects on the vendor's end, which is worth confirming with them.
- Old run folders and logs need a cleanup job.
- Add tests that pin the wrapper's behaviour: success JSON, each error code and exit, no hang with stdin closed, no token in output, an empty export, and two runs at the same time.

## Questions for the vendor

1. A way to pass the token without the command line: an environment variable such as `FETCHR_TOKEN`, a token file flag, or reading it from stdin.
2. A non-interactive mode: `--yes` / `--no-input`, or failing with a clear error instead of prompting when there's no terminal. Also an `--overwrite` / `--if-exists` setting for the output folder.
3. `--timeout-ms`, plus documented retry behaviour.
4. A `--format json` result: a manifest with each file's path, size and checksum, row count, and whether the export is complete.
5. Structured errors on stderr, with a stable `code`, a `temporary` flag, `retry_after_ms` on rate limits, and documented exit codes (auth, not found, rate limited, timeout, transient).
6. The exact `--since` format and timezone, and whether the boundary date is included.
7. What an interrupt leaves behind (whether files are written atomically), and what an empty export looks like.
8. Every config file, environment variable and cache it reads, plus a `--no-config` option. Also whether it runs update checks or telemetry, support for `--`, and a `schema` or `version` command.

## Before turning it on: tests I'd like to run, with your OK

These would turn the "inferred" rows above into confirmed behaviour. I'd only run them with your permission, against a test dataset and a placeholder token:

1. `fetchr pull <test-dataset> --out /tmp/x --no-progress </dev/null` with no token, under `timeout 20 setsid -w`, capturing stdout and stderr separately. This shows whether the prompt fails fast or hangs, and what the exit code is.
2. The same command with `--token obviously-invalid`, an invalid dataset name, and a badly formatted `--since`. This shows the auth, not-found and validation exit codes and error text.
3. Running the same command into an already-full `--out` folder. This confirms how the overwrite prompt behaves.
4. Checking whether it picks up a `FETCHR_TOKEN` environment variable, which would remove the token-on-command-line problem.

## Assumptions

- The jobs run on Linux, and your secret store can write a token file or supply one at run time.
- Pulling the same export twice has no effect on the vendor's side.
- `--since` accepts `YYYY-MM-DD`. Change the wrapper's check once the vendor confirms the format.

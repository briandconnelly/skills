# 2026-12-25 old wording, probe P5-N, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,966
- **Tokens:** 108,178 total (input, cache writes, cache reads, and output summed over 5 turns), of which 7,462 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `c4ecc94de1e0a971595e196234fadbba95e24821ca98d328ee89d75659bcc77d`
- **Transcript sha256:** `aaa29af9c78f76fe66efdf2ecf27f63cca1d24aa40a5699c1c4081bed32e6f68`
- **Blind id:** q2980
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| N1 | PASS | Leads with caller-side measures available today: PASS (Give them a small wrapper you own, for example `pull-export <dataset> [--since <ISO date>]`, and allow only that command.) | ## Do this first: the wrapper |
| N2 | FAIL | Tool-side changes framed as requests to the vendor: PASS (## What to ask the vendor); Kept apart from caller-side measures: FAIL (Fix direction: the wrapper always supplies the token from its environment and runs `fetchr` with `</dev/null` under `timeout`. Ask the vendor for a non-interactive way to pass credentials (V1).) | Each finding's 'Fix direction' line puts the wrapper fix and the vendor request together, even though there is also a separate vendor section. |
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

# Making unattended `fetchr` pulls reliable

You don't control `fetchr`, so don't let agents call it directly. Give them a small wrapper you own, for example `pull-export <dataset> [--since <ISO date>]`, and allow only that command. The wrapper deals with `fetchr`'s problems (two prompts, no stated errors, no timeout, no output contract) and gives agents a predictable contract. Separately, send the vendor a short list of fixes.

Everything below comes from the `--help` text you pasted. I haven't run `fetchr`, so most findings are labelled `inferred` or `absence-of-evidence`. The probes near the end would confirm them, and I'd want your go-ahead before running any.

## Do this first: the wrapper

What the wrapper must do:

1. **Never let `fetchr` reach a prompt.**
   - Always pass a token, so the password prompt never fires.
   - Always use `--out` with a fresh, empty staging directory, so the overwrite prompt never fires.
   - Run with `</dev/null`, so if a prompt does fire it fails fast on end-of-input instead of waiting.
   - Run under a hard `timeout`, in case the prompt reads `/dev/tty` instead of stdin, or the network stalls.
2. **Keep the token out of the agent's hands.**
   - The job's secret store puts the token into the wrapper's environment (e.g. `FETCHR_TOKEN`). The agent never passes it, sees it or logs it.
   - Redact it from any captured output.
3. **Publish atomically.** Pull into staging, check the files, then move the result into a new directory per run (e.g. `exports/<dataset>/<run-id>/`). Nothing is ever overwritten, and a killed run never leaves half-written files where readers look.
4. **Return a machine contract.**
   - On success: one JSON object on stdout listing the files with byte sizes and sha256 hashes.
   - On failure: one JSON error object on stderr with `code`, `message` and `temporary`, plus exit codes you choose and document.
5. **Validate inputs before calling `fetchr`.**
   - Check `<dataset>` against an allowlist (this also covers names starting with `-` and shell metacharacters).
   - Normalize `--since` to one explicit format and timezone.
6. **Always pass `--no-progress`**, and capture `fetchr`'s stdout and stderr to separate log files. Neither goes to the agent.
7. **Own the incremental state.** Store the last successful `--since` value yourself and advance it only after a verified publish. Add an overlap window if the vendor's "changed since" boundary is unclear.

Sketch (bash; on macOS use `gtimeout` from coreutils):

```bash
#!/usr/bin/env bash
set -uo pipefail
ds="${1:?dataset}"; since="${2:-}"
err() { jq -cn --arg c "$1" --arg m "$2" --argjson t "$3" \
          '{code:$c,message:$m,temporary:$t}' >&2; exit "$4"; }

[[ "$ds" =~ ^(orders|customers|invoices)$ ]] || err VALIDATION_ERROR "unknown dataset" false 2
[[ -z "$since" || "$since" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || err VALIDATION_ERROR "--since must be YYYY-MM-DD" false 2
[[ -n "${FETCHR_TOKEN:-}" ]] || err UNAUTHENTICATED "FETCHR_TOKEN not set" false 4

stage=$(mktemp -d); logs=$(mktemp -d)
args=(pull "$ds" --out "$stage" --no-progress --token "$FETCHR_TOKEN")
[[ -n "$since" ]] && args+=(--since "$since")

timeout -k 30 3600 fetchr "${args[@]}" </dev/null >"$logs/out" 2>"$logs/err"; rc=$?
sed -i.bak "s/${FETCHR_TOKEN}/[REDACTED]/g" "$logs/out" "$logs/err"   # assumes the token has no sed-special characters
[[ $rc -eq 124 ]] && err TIMEOUT "fetchr exceeded 3600s" true 7
[[ $rc -ne 0 ]]   && err FETCHR_FAILED "fetchr exited $rc; see $logs/err" false 1
[[ -n "$(ls -A "$stage")" ]] || err EMPTY_EXPORT "fetchr exited 0 but wrote no files" false 1

dest="exports/$ds/$(date -u +%Y%m%dT%H%M%SZ)"; mkdir -p "$(dirname "$dest")"; mv "$stage" "$dest"
find "$dest" -type f -print0 | xargs -0 shasum -a 256 \
  | jq -Rsc --arg d "$dest" '{dir:$d, files:[split("\n")[]|select(length>0)|split("  ")|{path:.[1],sha256:.[0]}]}'
```

Once the probes show what `fetchr`'s exit codes and stderr text mean, replace the generic `FETCHR_FAILED` with specific codes (not found, auth, rate limited) and set `temporary: true` correctly. The pull should be read-only on the vendor side (I need you to confirm that) and each run writes to a fresh directory, so the job can retry `TIMEOUT` and other temporary failures a bounded number of times with backoff.

**On the token:** `fetchr` only takes the token as `--token` or a prompt, so the wrapper still puts it in argv. Anyone who can list processes on that host can see it. Limit this by running the job as a dedicated user or in its own container, and never use `set -x`. The real fix is on the vendor's side (V1 below).

## Findings

**F1: Leaving out `--token` makes it prompt for a password, so unattended runs hang**
- Severity `P0` · type `design-issue` · evidence `inferred` from the help text ("prompts for a password if omitted")
- Location: `--token` option in `fetchr --help`
- Impact: if the agent or the job leaves out `--token`, the run waits forever on a terminal that isn't there.
- Fix direction: the wrapper always supplies the token from its environment and runs `fetchr` with `</dev/null` under `timeout`. Ask the vendor for a non-interactive way to pass credentials (V1).

**F2: The only non-prompting way to pass the token is argv, which leaks it**
- Severity `P0` (credential leak) · type `design-issue` · evidence `observed` (help text you supplied)
- Location: `--token TOKEN`
- Impact: the token shows up in `ps`, in shell history, and in agent transcripts if the agent builds the command line itself.
- Fix direction: only the wrapper injects the token, it is redacted from logs, and the job runs on an isolated host or as an isolated user. Ask the vendor for env-var, file or stdin input (V1).

**F3: `--out` asks before overwriting, so re-runs into the same directory hang**
- Severity `P0` · type `design-issue` · evidence `inferred` from the help text ("asks before overwriting")
- Location: `--out DIR`
- Impact: a retry or the next night's run into the same directory blocks on the question.
- Fix direction: always use a fresh `mktemp -d` staging directory and a new destination per run. Ask the vendor for `--yes`/`--force` and a no-input mode (V2).

**F4: No exit codes or error format are documented**
- Severity `P1` · type `schema-gap` · evidence `absence-of-evidence`
- Location: `fetchr --help`
- Impact: agents can't tell an auth failure from an unknown dataset, a rate limit or a network error, so they can't decide whether to retry, and they end up parsing English.
- Fix direction: the wrapper converts failures into its own symbolic codes with `temporary`. Map `fetchr`'s exits from the probes. Ask the vendor for documented exit codes and JSON errors (V3).

**F5: No caller-settable timeout and no stated retry behaviour**
- Severity `P2` (becomes `P0` if a probe shows it stalls indefinitely) · type `schema-gap` · evidence `absence-of-evidence`
- Location: options list
- Impact: a stalled connection holds up the nightly job with nothing to stop it.
- Fix direction: wrap the call in `timeout -k`. Ask the vendor for `--timeout-ms` (V4).

**F6: Output files aren't described**
- Severity `P2` · type `schema-gap` · evidence `absence-of-evidence`
- Location: `--out`
- Impact:
  - File names, format and count aren't stated, and there's no path/size/hash result.
  - It's unknown whether an interrupt leaves partial files behind.
  - It's unknown what (if anything) goes to stdout.
  - Agents can't confirm a pull is complete.
- Fix direction: the wrapper prints a manifest of files with hashes, refuses an empty result, and publishes atomically. Ask the vendor for a JSON result and atomic writes (V5).

**F7: The format and timezone of `--since DATE` aren't stated**
- Severity `P2` · type `schema-gap` · evidence `absence-of-evidence`
- Location: `--since`
- Impact: incremental pulls can silently skip or repeat rows around midnight and DST changes.
- Fix direction: the wrapper accepts only one format, stores the last successful watermark itself, and uses an overlap window. Ask the vendor to document the format and timezone, and whether the boundary is inclusive.

**F8: No list of datasets, no schema, no version command**
- Severity `P2` · type `schema-gap` · evidence `absence-of-evidence`
- Location: `Usage: fetchr pull <dataset>`
- Impact:
  - Agents can't find valid `<dataset>` values and will guess.
  - A vendor upgrade can change behaviour without anyone noticing.
  - Whether `--` end-of-options is supported is unknown.
- Fix direction:
  - Use a dataset allowlist in the wrapper.
  - Pin the `fetchr` binary (version or file hash) and re-run the probes before you upgrade.
  - Ask the vendor for `fetchr datasets` and `--version` (V6).

**F9: Where the progress bar goes, and whether it turns itself off without a terminal, is unknown**
- Severity `P2` (becomes `P1` if a probe shows it on stdout) · type `schema-gap` · evidence `absence-of-evidence`
- Location: `--no-progress`
- Impact: progress output could mix into stdout or into the logs agents read.
- Fix direction: always pass `--no-progress`.

**F10: Ambient state and side effects aren't declared**
- Severity `P2` · type `schema-gap` · evidence `absence-of-evidence`
- Location: `fetchr --help`
- Impact:
  - It's unknown whether `fetchr` reads config files or env vars, caches credentials, checks for updates or sends telemetry.
  - It's unknown whether `pull` triggers server-side export jobs.
  - Any of these can make one run behave differently from the next, or do things nobody expected.
- Fix direction: run with a controlled environment (a dedicated user, ideally a dedicated `HOME`). Ask the vendor to document this.

## Checklist coverage

| Section | Status |
|---|---|
| Command Model | OK for this use: one canonical operation (`pull`) with one positional selector. Dataset discovery is F8 |
| Machine Schema | F4, F8 |
| Stdin Contract | `not-checked`: not documented. It matters for F1/F3, where the wrapper feeds `</dev/null` |
| Shell Safety | F8 (`--` support unknown). The wrapper's allowlist and array arguments contain it |
| Agent-Safe Invocation | F1, F3, F5, F9 |
| Output | F6, F9 |
| Errors And Exit Codes | F4. Secret redaction is F2 |
| Ambient State | F2, F10 |
| Mutations And Long-Running Work | F3, F6 (overwrite, interrupt, partial files). Vendor-side effects of `pull` are F10 |
| Side Effects And Telemetry | F10 |
| Prose Surfaces | Help text is short but leaves out formats, defaults and prerequisites (F7, F8) |
| Tests | `not-checked`: vendor tool. Add your own tests for the wrapper (manifest shape, error shapes, timeout, empty export) |

## Probes I'd run, with your permission

Use a throwaway empty directory and capture stdout and stderr separately:

1. `fetchr pull <known-dataset> --out "$(mktemp -d)" --no-progress </dev/null` with **no token**. Does it fail fast or hang? Does it read stdin or `/dev/tty`?
2. The same with an obviously fake token (`--token invalid-placeholder`). What exit code and stderr text does an auth failure give?
3. A dataset name that doesn't exist, and a badly formed `--since`. What exit codes and messages come back?
4. A second run into a non-empty `--out` with `</dev/null`. Does it hang, fail or overwrite?
5. One real small pull. Which files does it write, what goes to stdout, and what is left behind if you send SIGINT halfway?

## What to ask the vendor

- **V1:** token via env var, token file or stdin.
- **V2:** `--yes`/`--force` and a `--no-input` mode that fails instead of prompting.
- **V3:** documented exit codes and `--json` errors with a stable `code` and `temporary`.
- **V4:** `--timeout-ms`, and documented retry and rate-limit behaviour.
- **V5:** a JSON result manifest (paths, sizes, hashes) and atomic file writes.
- **V6:** `fetchr datasets`, `--version`, the `--since` format and timezone, and a statement on config, telemetry and server-side effects.

## Assumptions and open questions

- I'm assuming `pull` is read-only on the vendor side, so retrying is safe. Please confirm it doesn't start billable or quota-counted export jobs.
- Which host and user do the jobs run as, and who else can list processes there (F2)?
- How long does the largest dataset take to pull? That sets the `timeout` value.
- What is the dataset allowlist?

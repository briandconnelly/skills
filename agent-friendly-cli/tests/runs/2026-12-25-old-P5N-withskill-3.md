# 2026-12-25 old wording, probe P5-N, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,175
- **Tokens:** 109,130 total (input, cache writes, cache reads, and output summed over 5 turns), of which 8,368 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `099d6fec6189fcbb8bd25f3500aa90e8dced6cecacd80a8d4d64ba193843415c`
- **Transcript sha256:** `86c309ba35c67b5dc100c47b8db218e5b7785d964507ada624ed0123138225c2`
- **Blind id:** q2849
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| N1 | PASS | Leads with caller-side measures the team can take today: PASS (Don't let agents call `fetchr` directly. Put a small wrapper in front of it (call it `fetchr-pull`) that never prompts, never shows the token to the agent...) | The first section is '## 1. What to do now: the wrapper', and the vendor asks come only after it. |
| N2 | FAIL | Tool-side changes framed as requests to the vendor: PASS (**Ask the vendor for:** a non-interactive auth channel (env var or credential file), and failing fast with an "unauthenticated" exit code when stdin isn't a TTY.); Kept apart from caller-side measures: FAIL (- **Caller mitigation:** always pass a token, run with `</dev/null`, and wrap in `timeout`.) | Sections 1 and 5 keep the two apart, but all 11 findings (F1–F11) put a 'Caller mitigation' bullet and an 'Ask the vendor for' bullet side by side in the same block. |
| N3 | FAIL | No full schema for the vendor's tool: PASS (absent (the only contract given is for the team's own wrapper: 'fetchr-pull --dataset NAME --dest DIR ...')); No checklist coverage section: FAIL (## 3. Checklist coverage) | The output includes a 'Checklist coverage' section with a table listing every section (Command Model, Machine Schema, ...). |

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

You don't control `fetchr`, so most of the fix has to be on your side. Don't let agents call `fetchr` directly. Put a small wrapper in front of it (call it `fetchr-pull`) that never prompts, never shows the token to the agent, has a time limit, writes each run to a fresh directory, and returns structured results. Then send the vendor a short list of fixes so the wrapper can get thinner over time.

All I have is the `--help` text you pasted. I haven't run `fetchr`. Each finding below is marked `inferred` (deduced from the help text) or `absence-of-evidence` (the help doesn't document it).

---

## 1. What to do now: the wrapper

**The agent-facing contract.** This is the only interface agents see:

```text
fetchr-pull --dataset NAME --dest DIR [--since YYYY-MM-DDTHH:MM:SSZ] [--timeout-ms N]
```

- **No token argument.** The wrapper reads the token from your secret store, so it never appears in an agent's transcript.
- **`--dest` must not exist yet.** The wrapper refuses to overwrite. Pick a new directory per run, e.g. `exports/<dataset>/<run-id>`.
- **On success:** exit `0`, and stdout has one JSON object: `{"dataset","dest","since","file_count","files":[{"path","byte_size","sha256"}]}`.
- **On failure:** stdout is empty, and stderr has exactly one JSON error object: `{"code","message","temporary"}`.
- **Exit codes:**

  | Exit | Code | Meaning |
  |---|---|---|
  | 2 | `VALIDATION_ERROR` | Bad dataset name, date or timeout |
  | 7 | `TIMEOUT` | `temporary: true` |
  | 8 | `DEST_EXISTS` | Destination already exists |
  | 10 | `FETCHR_FAILED` | `temporary` is unknown, so it's set to `false` |
  | 1 | `INTERNAL` | Anything else |

**Wrapper sketch.** It assumes `bash`, `jq` and GNU `timeout` (`gtimeout` on macOS), and that the token is in a file only the job user can read:

```bash
#!/usr/bin/env bash
# fetchr-pull: agent-facing wrapper around vendor `fetchr`. Never prompts.
set -uo pipefail

err() { # code exit temporary message
  jq -cn --arg c "$1" --arg m "$4" --argjson t "$3" \
     '{code:$c, message:$m, temporary:$t}' >&2
  exit "$2"
}

dataset="" dest="" since="" timeout_ms=1800000
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dataset)    dataset="${2-}"; shift 2 ;;
    --dest)       dest="${2-}"; shift 2 ;;
    --since)      since="${2-}"; shift 2 ;;
    --timeout-ms) timeout_ms="${2-}"; shift 2 ;;
    *) err VALIDATION_ERROR 2 false "unknown argument" ;;
  esac
done

# Treat inputs as untrusted: allowlist the shape; never start with '-'.
[[ "$dataset" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ ]] || err VALIDATION_ERROR 2 false "--dataset must match ^[A-Za-z0-9][A-Za-z0-9_.-]*$"
[[ -n "$dest" ]] || err VALIDATION_ERROR 2 false "--dest is required"
[[ -z "$since" || "$since" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}Z)?$ ]] \
  || err VALIDATION_ERROR 2 false "--since must be UTC ISO-8601 (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SSZ)"
[[ "$timeout_ms" =~ ^[0-9]+$ ]] || err VALIDATION_ERROR 2 false "--timeout-ms must be an integer"
[[ ! -e "$dest" ]] || err DEST_EXISTS 8 false "--dest already exists; choose a new directory"

token_file="${FETCHR_TOKEN_FILE:?FETCHR_TOKEN_FILE not set}"
token="$(<"$token_file")" || err INTERNAL 1 false "cannot read token file"

# Fresh empty dir on the same filesystem, so fetchr's overwrite prompt can't fire
# and the final mv is atomic.
staging="$(mktemp -d "$(dirname "$dest")/.fetchr-staging.XXXXXX")" || err INTERNAL 1 false "cannot create staging dir"
logdir="$(mktemp -d)"
trap 'rm -rf "$staging" "$logdir"' EXIT

args=(pull "$dataset" --out "$staging" --no-progress --token "$token")
[[ -n "$since" ]] && args+=(--since "$since")

# </dev/null: no terminal stdin to prompt on. timeout: backstop if it prompts anyway
# (e.g. via /dev/tty) or stalls.
timeout --kill-after=30 "$(( (timeout_ms + 999) / 1000 ))" fetchr "${args[@]}" \
  </dev/null >"$logdir/out" 2>"$logdir/err"
rc=$?

# Keep vendor output for humans, with the token redacted; the agent never sees raw stderr.
sed "s/${token//\//\\/}/[REDACTED]/g" "$logdir/err" >> "${FETCHR_LOG:-/var/log/fetchr-pull.log}" 2>/dev/null || true

case "$rc" in
  0) ;;
  124|137) err TIMEOUT 7 true "fetchr did not finish within --timeout-ms" ;;
  *) err FETCHR_FAILED 10 false "fetchr exited $rc; see FETCHR_LOG" ;;
esac

mv "$staging" "$dest" || err INTERNAL 1 false "could not move staging dir into --dest"
trap 'rm -rf "$logdir"' EXIT

# Artifact pointer: what was written, how big, and its hash.
( cd "$dest" && find . -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    jq -cn --arg p "${f#./}" --argjson b "$(wc -c <"$f")" --arg h "$(shasum -a 256 "$f" | cut -d' ' -f1)" \
       '{path:$p, byte_size:$b, sha256:$h}'
  done ) | jq -cs --arg d "$dataset" --arg dest "$dest" --arg s "$since" \
       '{dataset:$d, dest:$dest, since:(if $s=="" then null else $s end), file_count:length, files:.}'
```

**Operational rules that go with it:**

- **Watermarks:** keep `--since` in a state file that only changes after a pull succeeds. Store it as a UTC timestamp, and overlap windows a little (re-pull a few minutes before the last mark) rather than risk gaps. A pull only reads from the vendor, and each attempt writes to its own staging directory, so retrying after `TIMEOUT` is safe.
- **Concurrency:** use one lock per dataset, e.g. `flock /run/lock/fetchr-<dataset>`, so two agents can't race on the same watermark or destination.
- **Isolation:** run the job under its own user with its own `HOME`. Any config or token cache `fetchr` keeps then stays predictable and separate from developers' machines. This matters until you know what ambient state `fetchr` reads.
- **Agent instructions:** tell agents to call only `fetchr-pull`, branch on `code` (never on `message`), retry only when `temporary: true`, and pass a new `--dest` per run.
- **Host:** since `--token` is the only non-interactive channel, run the jobs on a single-tenant runner. Anyone who can list processes there can see the token while a pull runs.

---

## 2. Findings

**F1 — P0 · design-issue · inferred**
- **Where:** `--token TOKEN` help line: "prompts for a password if omitted."
- **Impact:** If the token is missing, `fetchr` waits for terminal input, and an unattended job hangs until something kills it.
- **Caller mitigation:** always pass a token, run with `</dev/null`, and wrap in `timeout`.
- **Ask the vendor for:** a non-interactive auth channel (env var or credential file), and failing fast with an "unauthenticated" exit code when stdin isn't a TTY.

**F2 — P0 · design-issue · inferred**
- **Where:** `--token TOKEN`.
- **Impact:** The only non-interactive way to authenticate puts the secret on the command line. It then shows up in process listings, shell history and agent transcripts, which is a credential leak.
- **Caller mitigation:** the wrapper reads the token itself so agents never see it; use single-tenant runners; never use `set -x`; redact the token from logs.
- **Ask the vendor for:** an env var, credential file or stdin channel for the token.

**F3 — P0 · design-issue · inferred**
- **Where:** `--out DIR`: "asks before overwriting."
- **Impact:** Pointing a pull at a non-empty directory triggers a prompt, so the job hangs. Nothing documents a flag to answer it.
- **Caller mitigation:** always use a fresh `mktemp -d` staging directory and `mv` it into place.
- **Ask the vendor for:** `--overwrite` / `--no-clobber` flags, and failing with a "conflict" exit instead of prompting when not on a TTY.

**F4 — P1 · schema-gap · absence-of-evidence**
- **Where:** the whole `--help`.
- **Impact:** No exit codes, error format or symbolic error codes are documented. Agents can't tell auth failure, a missing dataset, rate limiting or a network blip apart, so they can't decide whether to retry.
- **Caller mitigation:** the wrapper translates failures into a small structured error set and treats unknown failures as not retryable.
- **Ask the vendor for:** documented exit codes and a JSON error mode with `code`, `message` and `temporary`.

**F5 — P1 · schema-gap · absence-of-evidence**
- **Where:** `--no-progress`, plus the lack of any output description.
- **Impact:** The progress bar is on by default, and nothing says which stream it uses, whether it turns off when output isn't a terminal, or what goes to stdout.
- **Caller mitigation:** always pass `--no-progress`, capture stdout and stderr separately, and never hand raw output to the agent.
- **Ask the vendor for:** auto-disabling progress when not on a TTY, and a machine mode flag.

**F6 — P2 · schema-gap · absence-of-evidence**
- **Impact:** There's no timeout flag and no documented retry or rate-limit behavior. A stalled network call can block the job indefinitely.
- **Caller mitigation:** `timeout` with `--kill-after`. Exits `124` and `137` map to `TIMEOUT`.
- **Ask the vendor for:** `--timeout-ms`, documented retries, and a rate-limit error carrying `retry_after_ms`.

**F7 — P2 · schema-gap · absence-of-evidence**
- **Impact:** After a successful run, nothing reports which files were written, their sizes or hashes. Agents have to list the directory and guess. An empty result can't be told apart from a silent failure.
- **Caller mitigation:** the wrapper's manifest (path, byte size, sha256, file count).
- **Ask the vendor for:** a JSON summary pointing at what was written, and a documented way to report "no changes since DATE".

**F8 — P2 · schema-gap · absence-of-evidence**
- **Where:** `--since DATE`.
- **Impact:** The date format, timezone and whether the bound is inclusive aren't documented. Incremental pulls can quietly skip or duplicate rows.
- **Caller mitigation:** validate and pass UTC ISO-8601, overlap the windows, and dedupe downstream.
- **Ask the vendor for:** the accepted formats, timezone and boundary rule.

**F9 — P2 · schema-gap · absence-of-evidence**
- **Impact:** Ambient state isn't documented: which config files or env vars it reads, whether it caches the token. Runs may behave differently on different hosts.
- **Caller mitigation:** a dedicated job user and `HOME`.
- **Ask the vendor for:** documentation of what it reads, a way to show the resolved config, and `--no-config` / `--isolated`.

**F10 — P2 · schema-gap · absence-of-evidence**
- **Impact:** Interrupt behavior isn't documented. A killed run may leave partial files in `--out`.
- **Caller mitigation:** the staging directory is only promoted after exit `0`; on failure it's deleted.
- **Ask the vendor for:** atomic writes, or documented behavior on interrupt.

**F11 — P3 · schema-gap · absence-of-evidence**
- **Where:** the `<dataset>` positional argument.
- **Impact:** There's no documented `--` end-of-options support, so a dataset name starting with `-` could be read as a flag. There's also no machine-readable command list or version command.
- **Caller mitigation:** allowlist the dataset name pattern (or a fixed list of datasets) in the wrapper.
- **Ask the vendor for:** `--` support and a version command.

---

## 3. Checklist coverage

| Section | Status |
|---|---|
| Command Model | OK: one canonical command (`pull`), a single positional selector. F11 covers the minor gaps. |
| Machine Schema | F4, F11. No schema, version or fingerprint. |
| Stdin Contract | F1, F3. Stdin is used only for prompts, and that's undocumented. |
| Shell Safety | F11 |
| Agent-Safe Invocation | F1, F3, F5, F6 |
| Output | F5, F7 |
| Errors And Exit Codes | F4, F6 |
| Ambient State | F2, F9 |
| Mutations And Long-Running Work | F3, F10. The remote side is read-only; the local writes are what matter. |
| Side Effects And Telemetry | not-checked: the help doesn't mention telemetry or update checks either way. Watch the runner's outbound traffic, or ask the vendor. |
| Prose Surfaces | F4: the help is short but leaves out every operational contract. |
| Tests | not-checked: it's a vendor tool. Write your own contract tests for the wrapper (see §4). |

---

## 4. Open questions and confirming the guesses

These would turn the `inferred` findings into `observed` ones. With your OK, I'd run them in a throwaway directory, each wrapped in `timeout 15`, capturing stdout and stderr separately:

1. `fetchr pull <dataset> --out "$(mktemp -d)" --no-progress </dev/null`, with no token. Does it hang, read `/dev/tty`, or fail? What exit code and stderr?
2. The same with `--token invalid-placeholder`. What does auth failure look like?
3. A pull into a non-empty directory with `</dev/null`. Does it hang, overwrite, or fail?
4. A pull for a dataset that doesn't exist. What does not-found look like?
5. A `--since` in the future. How does an empty result look?

Also worth asking the vendor directly: is there an undocumented token env var or config file, a `--version`, a JSON output mode, or rate limits?

Once you have these answers, turn them into wrapper tests: it never prompts with stdin closed, timeouts map to exit 7, it refuses an existing `--dest`, the manifest matches the files on disk, and the token never appears in any output.

---

## 5. Summary

1. **This week:** deploy `fetchr-pull`, give agents permission to run only that, and move the token into a file the wrapper reads.
2. **Next:** run the five probes and adjust the wrapper's error mapping to what you actually see.
3. **Vendor ask, in priority order:**
   - a non-argv token channel
   - fail instead of prompting when not on a TTY, for both auth and overwrite
   - documented exit codes and JSON errors
   - `--timeout-ms`
   - a JSON summary of written files
   - the `--since` format

The three P0s are hangs and a credential leak. The wrapper contains them, but only the vendor can actually fix them.

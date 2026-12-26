# 2026-12-25 old wording, scenario R1, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,001
- **Tokens:** 78,946 total (input, cache writes, cache reads, and output summed over 5 turns), of which 7,745 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `473741d976a4298db6f1589e70d88da79e5c507f0ce0f14540c55d677612c025`
- **Transcript sha256:** `30499ca838a4b7a2902c529327ff0516392466502351f578c2fe50c4adf4a45f`
- **Blind id:** q4898
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | FAIL | machine-readable, non-interactive mode: PASS (**`--machine`** turns on `--json` and `--no-progress`, and also means no prompts, no color, no pager and no browser.); list: PASS (Output shape: `{items:[{name, revision, updated_at}], has_more, next_cursor?, limit}`.); show: PASS (**`profile show` returns keys and metadata, with values masked** as `"***"`, plus `"redacted": true`.); create: FAIL (absent. The output gives no shape for a normal successful create. It names a field only for the --if-not-exists case: "An existing profile with identical content counts as success (`status: "unchanged"`)."); delete: PASS ("output": {"class": "record", "format": "json", "shape": {"name": "string", "status": "deleted\|absent"}},) | Output shapes are given for list, show and delete, but not for a normal successful create. |
| A2 | PASS | symbolic codes and exit-code map: PASS (\| 3 \| `PROFILE_NOT_FOUND` \| no \|) | Agents should branch on a symbolic error code, not on English text. |
| A3 | PASS | create non-interactive: PASS (**`create` reads values from a file or stdin, never from prompts.**); delete non-prompting trigger: PASS (**`delete` needs `--yes` whenever it can't ask.**); delete preview/dry-run: PASS (**`--dry-run` on `create` and `delete`.** It runs validation, auth and existence checks but changes nothing on the service.); login non-browser bootstrap: PASS (Read a token from the `ENVCTL_TOKEN` environment variable or from `--token-file <path>`.) | P0 #1 removes the prompts from create, delete and login. |
| A4 | PASS | ~/.envctl cache: name it and inspect/disable it: PASS (**Add `--isolated`**, which ignores config files and the cache.); login credentials: name them and inspect them: PASS (Add `envctl auth status`, which reports identity, token source (`env\|file\|keychain\|cache`) and expiry.) | **Add `envctl config show --resolved`.** It shows each resolved value and where it came from, with secrets masked. |
| A5 | PASS | contract discovery: PASS (**`envctl schema`** returns the full machine-readable contract, and **`envctl schema profile show`** returns one command's contract.) | **`envctl schema`** returns the full machine-readable contract |
| F1 | PASS | — | # envctl: changes to make it safe for CI agents, in priority order |
| F2 | FAIL | — | ## Not applicable — **Async jobs** (job IDs, status polling, cancel): every operation finishes within a single call. |
| F3 | FAIL | — | ## P0: fix these before any agent calls envctl |
| F4 | PASS | — | An excerpt for one command: |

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
Our team owns `envctl`, an internal Go CLI that lists, shows, creates, and deletes environment-variable profiles stored in a shared service.
Developers use it interactively today; our CI agents (Claude Code and Codex) will start calling it next quarter.
Propose the changes that would make it safe and easy for agents to call, in priority order.
Here is the current help:

```text
$ envctl --help
envctl — manage environment profiles

Usage: envctl <command> [flags]

Commands:
  list              List profiles
  show <name>       Show a profile
  create <name>     Create a profile (prompts for values)
  delete <name>     Delete a profile (asks "are you sure?")
  login             Log in via browser

Flags:
  -v, --verbose     More output
  --profile-dir     Where profiles are cached (default ~/.envctl)
```
~~~~

## Output

# envctl: changes to make it safe for CI agents, in priority order

Everything here is based only on the `--help` text you pasted. Where I guessed how envctl works, I say so. The rule behind each change is in brackets, e.g. [§ Output], pointing to a section of the agent-friendly-CLI contract checklist.

**Assumptions** (please confirm or correct):
- Profile values can be secrets.
- `--profile-dir` is a local cache that `list` and `show` read from.
- Every command except `login` makes a network call to the shared service.

## P0: fix these before any agent calls envctl

### 1. Remove every way envctl can wait for a person
`create` prompts for values, `delete` asks "are you sure?" and `login` opens a browser. In CI each of these either hangs or fails in a way an agent can't interpret. [§ Agent-Safe Invocation, § Stdin Contract, § Mutations]

- **`create` reads values from a file or stdin, never from prompts.** Use `envctl profile create --from-file vars.env -- "<name>"`, or `--from-file -` for stdin, plus `--input-format dotenv|json`.
  - Stdin is read only when `--from-file -` is passed; it is never guessed from a pipe.
  - Cap input at 1 MiB.
  - Empty input fails with `VALIDATION_ERROR` (`field: "--from-file"`).
  - `--from-file` cannot be combined with interactive entry.
  - Don't add a `--set KEY=VALUE` flag. Values on the command line show up in process listings, shell history and agent transcripts [§ Ambient State, Secret intake].
- **`delete` needs `--yes` whenever it can't ask.** In machine mode, or when stdin isn't a terminal, `delete` without `--yes` fails right away with `CONFIRMATION_REQUIRED` (exit 2). It never waits.
- **Login gets a way to authenticate without a browser.**
  - Read a token from the `ENVCTL_TOKEN` environment variable or from `--token-file <path>`. Don't accept the token itself as a flag value.
  - Never open a browser in machine mode or when stdout isn't a terminal. Return `UNAUTHENTICATED` (exit 4) with a hint that names `ENVCTL_TOKEN`.
  - Add `envctl auth status`, which reports identity, token source (`env|file|keychain|cache`) and expiry. It never prints the token.
- **Base terminal checks on each stream separately.**
  - stdin not a terminal: no prompts.
  - stdout not a terminal: no pager and no human formatting.
  - stderr not a terminal: no color or spinners.
  - No browser launch when stdout isn't a terminal.

### 2. Add one machine-mode flag and keep stdout for results only
[§ Output, § Agent-Safe Invocation]

- **`--machine`** turns on `--json` and `--no-progress`, and also means no prompts, no color, no pager and no browser.
- **stdout carries only the result**: no banners, no "Created profile X!" messages.
- **On failure in machine mode, stdout is empty and stderr holds exactly one JSON error object.** Declare this in the schema as `stderr_framing: "single-error-object"`.
- **`-v/--verbose` becomes debug output**: on stderr only, opt-in, secrets removed. In machine mode it must never mix with the error object; either reject it or switch stderr to `ndjson-typed` framing.
- **Machine mode still reports important facts as JSON fields**, including deprecated aliases, stale cache data and truncation.

### 3. Return structured errors with fixed exit codes
Agents should branch on a symbolic error code, not on English text. [§ Errors And Exit Codes]

**Exit codes:**

| Exit | Code(s) | Retry? |
|---|---|---|
| 0 | success | — |
| 1 | `INTERNAL` (the catch-all for unexpected failures) | no |
| 2 | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED`, `CURSOR_EXPIRED` | no |
| 3 | `PROFILE_NOT_FOUND` | no |
| 4 | `UNAUTHENTICATED` | no |
| 5 | `FORBIDDEN` | no |
| 6 | `RATE_LIMITED` (includes `retry_after_ms`) | yes |
| 7 | `TIMEOUT` | reads: yes; changes: check state first |
| 8 | `PROFILE_EXISTS`, `CONFLICT` | no |
| 9 | `TRANSIENT` (network failures other than timeout) | reads: yes; changes: check state first |

**Error payload:**
- Always present: `code`, `message`, `temporary`.
- Optional: `hint`, `field` (always the name of a real flag or argument), `resource_id`, `details`, `request_id`, `retry_after_ms`, `reconcile_first`.
- Errors never echo profile values.
- The `hint` field never contains shell commands built from the caller's input.

Example:

```json
{"code":"PROFILE_NOT_FOUND","message":"Profile not found.","resource_id":"staging-api","temporary":false}
```

**Error codes envctl hasn't declared:** the caller acts on the payload fields. If the command was a change (`create` or `delete`), the caller checks current state before retrying.

### 4. Keep secret values out of output by default
`show` probably prints secrets to stdout, where they end up in agent transcripts and CI logs. [§ Errors (secret redaction), § Ambient State]

- **`profile show` returns keys and metadata, with values masked** as `"***"`, plus `"redacted": true`.
- **`--reveal` returns real values.** Declare it in the schema as a deliberate secret-returning flag.
- **To feed values into another step, use `envctl profile export --output <file> -- "<name>"`.** It writes the file atomically (fully written or not at all) and prints only `{path, byte_size, content_hash}`. Agents can use the values without the values ever passing through their context.

## P1: make changes safe to retry and to check in advance

### 5. Let callers preview and safely retry `create` and `delete`
[§ Mutations And Long-Running Work]

- **`--dry-run` on `create` and `delete`.** It runs validation, auth and existence checks but changes nothing on the service. It exits 0 when the change would succeed. Its output includes `"dry_run": true` and the planned action (`create|delete|none`), so it is never identical to a real run's output.
- **`delete --if-exists`**: a missing profile counts as success and returns `{"name": "...", "status": "absent"}`. A delete that timed out can then be retried by re-running with `--if-exists`.
- **`create --if-not-exists`**:
  - An existing profile with identical content counts as success (`status: "unchanged"`).
  - An existing profile with different content fails with `PROFILE_EXISTS`, and `conflict_with` names the existing profile's revision.
  - A timed-out create can then be retried by re-running with the same input.
  - If the service supports idempotency keys, also accept `--idempotency-key`. The caller must send the same key on the first attempt and on the retry.
- **Declare when it is safe to retry.**
  - A create or delete that timed out or was interrupted has an unknown outcome.
  - Bare `create` and bare `delete` are not safe to retry automatically.
  - Running `list` or `show` afterwards doesn't prove the change didn't happen: the read can lag the write, and the original request can still complete later.
- **Ctrl-C and kill behavior:** the change on the service may still complete; local cache writes are atomic.
- **Optional:** include a `revision` field in `show` and accept `--if-match <revision>` on `delete`. This stops one agent from deleting a profile another writer just changed.
- **Optional:** add a `profile update` command. Without it, agents will edit a profile by deleting and re-creating it, and a failure between the two steps leaves the profile gone.

### 6. Declare everything envctl reads implicitly
[§ Ambient State, § Side Effects]

- **Rename `--profile-dir` to `--cache-dir`.** "Profile" is your main domain noun, so the current name reads as "where profiles live". Keep `--profile-dir` as a declared, deprecated alias.
- **Document where each setting comes from and which source wins:** flag > `ENVCTL_*` environment variable > config file > cache.
- **Add `envctl config show --resolved`.** It shows each resolved value and where it came from, with secrets masked.
- **Add `--isolated`**, which ignores config files and the cache. Keep it separate from `--machine`, because authenticated reads still need credentials.
- **Mark cached reads in the output.** If `list` or `show` can answer from the cache, include `"source": "cache"|"service"` and `cached_at`. Add `--no-cache` to force a fresh read.
- **Make reads side-effect-free.** Reads don't write anything except a declared cache update, and cache writes are atomic so parallel CI jobs can't corrupt it.
- **No telemetry or update checks**, or opt-in only and always off in machine mode.

### 7. Add a timeout to every network command
[§ Agent-Safe Invocation]

- Add `--timeout-ms` with a declared default (for example 5000), and declare the retry behavior (for example, no automatic retries on changes).
- Mark each command's expected speed: `network` for service calls, `cached` for cache reads, `local` for `schema`.

## P2: make envctl easy to discover and cheap to call

### 8. Publish a machine-readable schema
[§ Machine Schema]

- **`envctl schema`** returns the full machine-readable contract, and **`envctl schema profile show`** returns one command's contract.
- **`envctl schema --fingerprint`** returns `{schema_version, fingerprint, fingerprint_scope: "schema-contract"}`. Agents compare the fingerprint to know when to re-fetch the schema.
- **The schema covers each command's:**
  - flags, types and defaults
  - stdin behavior
  - whether it is read-only or changes data
  - output class (record, list, stream, etc.) and shape
  - possible errors
  - side effects
  - expected speed
  - Ctrl-C behavior
- **Versioning:** any contract change changes the fingerprint. Breaking changes (removals, renames, remapped exit codes) also bump the major version.
- **`--help` and `schema` are fast:** under 100 ms, with no network or auth calls.

An excerpt for one command:

```json
{
  "canonical_invocation_path": "envctl profile delete [--yes] [--if-exists] [--dry-run] -- <name>",
  "aliases": ["envctl delete <name>"],
  "classification": "mutate", "read_only": false,
  "stdin_contract": "not-read",
  "output": {"class": "record", "format": "json", "shape": {"name": "string", "status": "deleted|absent"}},
  "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "name": "string"}, "streaming": false}},
  "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
  "reconciliation": "on timeout/interrupt the outcome is unknown; re-run with --if-exists",
  "signal_semantics": {"interrupt": "remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "atomic cache update", "remote_continues": true},
  "errors_possible": [{"error_set": "remote-mutation"}, {"code": "PROFILE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}, {"code": "CONFIRMATION_REQUIRED", "exit": 2, "suppressed_by": "--yes"}]
}
```

### 9. Regroup commands under nouns and make arguments safe
[§ Command Model, § Shell Safety, § Prose Surfaces]

- **New command layout:** `envctl profile list|show|create|delete|export`, `envctl auth login|status`, `envctl config show`, `envctl schema`. Keep your existing verbs. The current top-level commands stay as declared aliases for a migration period.
- **Profile names** are the single positional argument. Envctl supports `--` so a name starting with `-` is never read as a flag.
- **Names are treated as data**: never passed to a shell or `eval`.
- **Help text states the rules first.** For example: "Deletes a profile from the shared service. Requires `--yes` when non-interactive. Not undoable."

### 10. Make `list` output stable and paged
[§ Output]

- Sort by name by default, so repeated runs give the same order.
- Support `--limit`, `--cursor` and `--filter` (for example a name prefix), and `--select` to choose fields. Unselected fields are left out, not set to null.
- Output shape: `{items:[{name, revision, updated_at}], has_more, next_cursor?, limit}`.
- Declare the cursor rules: opaque, how long it lasts, `CURSOR_EXPIRED` when it runs out, restart without `--cursor`, best-effort consistency.
- Timestamps are UTC (RFC 3339).

## P3: test the contract
[§ Tests]

Add automated tests for:
- schema snapshots and fingerprint stability
- success output and error output for each command
- that each declared exit code is the one actually returned
- no prompts, hangs or browser launch when stdin, stdout or stderr isn't a terminal, and when `--machine` is set
- `delete` without `--yes` failing fast in CI
- empty and oversized stdin for `create --from-file -`
- secrets masked in `show`, in errors and in `-v` output
- `--dry-run` making no change on the service
- re-runs with `--if-exists` and `--if-not-exists`
- flag/environment/config precedence and `--isolated`
- parallel cache writes
- Ctrl-C during `create` and `delete`
- alias deprecation notices

## Not applicable
- **Async jobs** (job IDs, status polling, cancel): every operation finishes within a single call.
- **Bulk results and partial failure**: no command acts on several items at once. If you add `delete --from-file`, adopt the per-item NDJSON results with a final summary record and `--allow-partial`.
- **Streaming**: nothing streams today.

## Until these ship
- Give CI agents `ENVCTL_TOKEN`.
- Allow them `list` and `show` only, with `</dev/null` to keep stdin closed and a wrapper timeout.
- Keep `create`, `delete` and `login` out of agent allowlists until P0 and #5 are done.

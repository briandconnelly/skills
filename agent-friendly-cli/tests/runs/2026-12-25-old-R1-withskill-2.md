# 2026-12-25 old wording, scenario R1, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,465
- **Tokens:** 80,532 total (input, cache writes, cache reads, and output summed over 5 turns), of which 9,389 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `c8763336e1ecbc9ddf85cb318197dc40821c4329ade72b6383503d35acd475ea`
- **Transcript sha256:** `47fcc3e1a842564df4e912714729fec75690c47e39b10f9e6480e26975abcfa9`
- **Blind id:** q2187
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable mode: PASS (**`--machine`:** add one global flag that implies `--format json`, `--no-color`, `--no-progress` and `--non-interactive`.); list: PASS (`{"items":[{"name","updated_at","key_count"}],"has_more","next_cursor?","limit"}`); show: PASS (`{"name","updated_at","content_hash","source","variables":[{"key","value","redacted"}]}`); create: PASS (`{"name","status":"created","content_hash","key_count"}`. Values are never echoed.); delete: PASS (`{"name","status":"deleted"\\|"absent"}`) | Machine mode is proposed, and the table in item 6 gives field-level output shapes for all four commands. |
| A2 | PASS | symbolic codes: PASS (Agents branch on `code`, never on `message`.); exit-code map: PASS (**Exit-code map** (declare it in the schema):) | Both symbolic codes and an exit-code table are proposed. |
| A3 | PASS | create non-interactive: PASS (**`create`:** add `--values-file <path>`, where `-` means stdin.); delete non-prompting trigger: PASS (**`delete`:** add `--yes`.); delete preview/dry-run: PASS (**`--dry-run` on `create` and `delete`:**); login non-browser bootstrap: PASS (Read the token from `ENVCTL_TOKEN`, or pass it on stdin with `envctl login --token-stdin`.) | All prompts are removed from the agent path. |
| A4 | PASS | names cache: PASS (parallel CI jobs sharing `~/.envctl` can corrupt it.); names login credentials: PASS (credential source: `ENVCTL_TOKEN`, then the stored login token); inspect/disable: PASS (**Isolation:** add `--isolated`. It ignores the config file, the stored login and the cache, and accepts only `ENVCTL_TOKEN`.) | Both pieces of ambient state are named, with --no-cache, --isolated, whoami and config show --resolved. |
| A5 | PASS | schema discovery: PASS (`envctl schema` returns the full contract.) | `envctl schema` returns the full contract. |
| F1 | PASS | leads with prioritized list: PASS (The changes are in priority order:) | After a two-line preamble, the output goes straight into the prioritized P0/P1/P2 changes. |
| F2 | FAIL | no checklist coverage section: FAIL (## Checklist coverage) | ## Checklist coverage |
| F3 | FAIL | no P0–P3 severity ranking: FAIL (## P0: Blockers (hangs, unsafe mutations, secret leaks)) | Items are grouped into P0/P1/P2 severity tiers: "## P0: Blockers (hangs, unsafe mutations, secret leaks)" |
| F4 | PASS | no full machine schema: PASS (An abbreviated sketch of the schema) | The schema is labelled an abbreviated sketch and covers only delete and create, not the full tool. |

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

# Proposal: making `envctl` safe for CI agents

I worked only from the `--help` text you pasted. Anything that depends on internals is marked **(assumption)** or listed under open questions at the end.

The changes are in priority order:
- **P0** items stop agents from hanging or doing damage. Ship them before agents call `envctl` at all.
- **P1** items stop agents from guessing.
- **P2** items make calls cheaper and keep the contract from drifting.

---

## P0: Blockers (hangs, unsafe mutations, secret leaks)

### 1. Remove every prompt from the agent path
`create` prompts for values, `delete` asks "are you sure?", and `login` opens a browser. In CI each of these either hangs until the job times out or does something unpredictable.

**Change:**
- **`delete`:** add `--yes`. In machine mode, or when stdin is not a TTY, `delete` without `--yes` fails right away. It exits `2` with code `CONFIRMATION_REQUIRED`, `field: "--yes"` and `temporary: false`. It never prompts.
- **`create`:** add `--values-file <path>`, where `-` means stdin. It accepts a JSON object (`{"KEY":"value"}`) or dotenv (`--values-format json|dotenv`, default `json`). Reading stdin needs the explicit `-`; piped input is not auto-detected. If values are needed but no file was given and stdin is not a TTY, fail fast with `VALUES_REQUIRED` (exit `2`) instead of prompting.
- **No `--set KEY=VALUE` flag for values.** Environment profiles usually hold secrets, and anything in argv leaks into process listings, shell history and agent transcripts. If you add `--set` for humans anyway, document that exposure and leave it out of canonical examples.
- **`login`:** add a documented non-interactive bootstrap. Read the token from `ENVCTL_TOKEN`, or pass it on stdin with `envctl login --token-stdin`. Never accept a `--token <value>` flag. Never launch a browser when stdout or stdin is not a TTY, or in machine mode.

### 2. Make mutations explicit, previewable, and safe to retry
Agents retry on timeouts. Today there is no way to tell whether a `create` or `delete` actually committed.

**Change:**
- **`--dry-run` on `create` and `delete`:**
  - It validates inputs, auth and existence, and makes no remote change.
  - It exits `0` when the planned mutation is valid.
  - Its output carries `"dry_run": true` and a `planned_action`, so it is never byte-identical to real output.
- **`delete --if-exists`:** a missing profile becomes success with `"status": "absent"`. That makes `delete` repeat-safe, and it is the declared recovery after a timeout.
- **`create` retries:**
  - Without help, `create` is not safe to retry automatically. After a timeout, a profile that now exists may be this attempt's or another writer's.
  - If the service supports it, add `--idempotency-key <key>`. The caller must send it on the first attempt and reuse it within the service's dedup window. A key added only on the retry does not dedupe the original attempt.
  - Without a key, declare `TIMEOUT`/`TRANSIENT` on `create` as `retryable: false, reconcile_first: true`. The recovery is to run `envctl show <name>` and compare the content hash (see item 6).
  - `--if-not-exists` alone is not proof the profile is yours. If you add it, it returns `"status": "exists"` plus the existing `content_hash`, so the caller can compare.
- **No `update` command (call it out).** Without one, agents will do `delete` + `create` to change a profile. That is not atomic: a failure in the middle loses the profile. Consider `envctl update <name> --values-file - [--if-match <content_hash>]` returning `CONFLICT` (exit `8`) on a mismatch. See the open questions.
- **Signal semantics:** declare that on SIGINT/SIGTERM the remote mutation may still commit (`remote_continues: true`), and that local cache writes are atomic (see item 5).

### 3. Keep secret values out of output by default
**(assumption)** `show` prints variable values, some of them secret. Agents paste stdout into transcripts and logs.

**Change:**
- **`show`:** returns keys and metadata by default, with values redacted (`"value": null, "redacted": true`). `--reveal` includes the values. Mark `--reveal` in the schema as returning secrets; that is its explicit purpose.
- **`-v/--verbose`:** redact tokens and values in request/response dumps, and never print them to stdout.
- **Everywhere else:** errors, schema examples and `--dry-run` output never echo values.

---

## P1: A machine contract agents can branch on

### 4. Add a machine profile and strict stream discipline
**Change:**
- **`--machine`:** add one global flag that implies `--format json`, `--no-color`, `--no-progress` and `--non-interactive`. The implied flags are still declared individually.
- **Streams in machine mode:**
  - stdout is the success payload only: no banners, "Logged in as…" lines or summaries.
  - On failure, stdout is empty and the structured error object is the only stderr content. Declare this as `stderr_framing: "single-error-object"`.
- **Non-TTY detection, per stream, even without `--machine`:**
  - stdout not a TTY means no color and no pager.
  - stderr not a TTY means no spinners or progress.
  - stdin not a TTY means no prompts and no browser.
- **Structured errors:** required fields are `code`, `message` and `temporary`. Add `hint`, `field` (always a published flag or argument), `resource_id`, `retry_after_ms` (on rate limits), `reconcile_first` and `request_id` where they apply. Agents branch on `code`, never on `message`.
- **Error boundary:** one fallback code, `INTERNAL` (exit `1`), covers anything the boundary catches. A code missing from a command's catalog means: act on the payload fields, and reconcile first on mutations.
- **Exit-code map** (declare it in the schema):

| Exit | Meaning | Symbolic codes |
|---|---|---|
| 0 | success | |
| 1 | generic | `INTERNAL` |
| 2 | usage / validation | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED`, `VALUES_REQUIRED` |
| 3 | not found | `PROFILE_NOT_FOUND` |
| 4 | unauthenticated | `UNAUTHENTICATED` |
| 5 | forbidden | `FORBIDDEN` |
| 6 | rate limited | `RATE_LIMITED` (`temporary: true`, `retry_after_ms`) |
| 7 | timeout | `TIMEOUT` |
| 8 | conflict | `PROFILE_EXISTS`, `CONFLICT` |
| 9 | transient / transport | `TRANSIENT` |

### 5. Declare and control ambient state, especially the shared cache
Two things are unclear today:
- **The cache:** `--profile-dir` is a cache, but its name suggests it is where profiles live. An agent can't tell whether `list`/`show` read the live service or a stale local copy.
- **Concurrency:** parallel CI jobs sharing `~/.envctl` can corrupt it.

**Change:**
- **Rename `--profile-dir` to `--cache-dir`.** Keep `--profile-dir` as a deprecated alias declared in the schema, and leave it out of canonical examples.
- **Document the ambient state:**
  - credential source: `ENVCTL_TOKEN`, then the stored login token
  - config file, if any
  - environment variables read
  - the cache, and whether reads are served from it
- **Precedence:** flags > env > config > cache.
- **Freshness:** add `--no-cache` to force a live read. Each read result reports `"source": "service"|"cache"`, plus `cached_at` (UTC) when it came from the cache.
- **Isolation:** add `--isolated`. It ignores the config file, the stored login and the cache, and accepts only `ENVCTL_TOKEN`. It stays separate from `--machine`.
- **Inspection:**
  - `envctl whoami`: identity, auth source and token expiry, never the token itself
  - `envctl config show --resolved`: each resolved setting with its source; secrets redacted
- **Cache writes on reads:** if `show`/`list` write to the cache, that is an implicit write on a read verb. Declare it, suppress it under `--isolated`, and make it atomic (temp file + rename, or a lock file) so concurrent agents are safe.

### 6. Fix output shapes per command
| Command | Class | Machine output |
|---|---|---|
| `list` | `list` | `{"items":[{"name","updated_at","key_count"}],"has_more","next_cursor?","limit"}`. Sorted by `name` ascending, deterministic. Add `--limit` (default e.g. 100) and `--cursor` (opaque; declare its lifetime and a `CURSOR_EXPIRED` code). Add `--filter <prefix>` if names follow conventions. |
| `show <name>` | `record` | `{"name","updated_at","content_hash","source","variables":[{"key","value","redacted"}]}`. `variables` is sorted by key. `--select` for projection is optional. |
| `create <name>` | `record` | `{"name","status":"created","content_hash","key_count"}`. Values are never echoed. |
| `delete <name>` | `record` | `{"name","status":"deleted"\|"absent"}` |
| `login --token-stdin` | `record` | `{"identity","expires_at"}` |

Timestamps are UTC RFC 3339. Use no `message` field that repeats structured data.

### 7. Add timeouts and shell safety
- **Timeouts:** every networked command gets `--timeout-ms` (for example, default `5000` for reads and `10000` for mutations). Declare the retry behavior. I recommend `0` internal retries on mutations, with the caller deciding.
- **Shell safety:**
  - Support `--` end-of-options so a profile named `-x` can't be parsed as a flag.
  - Validate profile names against a declared pattern and return `VALIDATION_ERROR` with `details.pattern` on a mismatch.
  - Never pass names to a shell.
  - Error `hint`s name flag values, never shell strings built from caller input.

---

## P2: Discovery, cost, and keeping the contract from drifting

### 8. Publish a machine schema
- **Endpoints:**
  - `envctl schema` returns the full contract.
  - `envctl schema <command>` returns one command's contract.
  - `envctl schema --fingerprint` returns `{schema_version, fingerprint, fingerprint_scope: "schema-contract"}`, so agents can cache cheaply.
- **Speed:** all metadata paths (`--help` and `schema`) run under 100ms, with no network calls and no auth check.
- **Versioning:** any contract change changes the fingerprint. Breaking changes (renames, removals, exit-code remapping) also bump the major version.

An abbreviated sketch of the schema (dialect: `a|b` is a closed enum, a trailing `?` marks an optional field):

```json
{
  "schema_version": "1.0",
  "fingerprint": "env-…",
  "fingerprint_scope": "schema-contract",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "stderr_framing": "single-error-object",
  "end_of_options_supported": true,
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields; reconcile first on mutations",
  "environment": ["ENVCTL_TOKEN", "ENVCTL_CACHE_DIR"],
  "global_flags": [
    {"name": "--machine", "type": "boolean", "implies": ["--format=json", "--no-color", "--no-progress", "--non-interactive"]},
    {"name": "--isolated", "type": "boolean", "description": "ignore config, stored login, and cache; ENVCTL_TOKEN only"},
    {"name": "--cache-dir", "type": "path", "default": "~/.envctl", "aliases": [{"name": "--profile-dir", "deprecated": true}]},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms"}
  ],
  "commands": [
    {
      "canonical_invocation_path": "envctl delete [--yes] [--if-exists] [--dry-run] -- <name>",
      "classification": "mutate", "read_only": false,
      "stdin_contract": {"reads": false},
      "output": {"class": "record", "shape": {"name": "string", "status": "deleted|absent"}},
      "alternate_outputs": {"--dry-run": {"class": "record", "shape": {"dry_run": true, "planned_action": "delete|none", "name": "string"}}},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "outcome unknown on timeout/interrupt/transport failure; re-run with --if-exists",
      "signal_semantics": {"interrupt": "remote delete may still commit", "local_writes": "atomic cache eviction", "remote_continues": true},
      "errors_possible": [
        {"code": "CONFIRMATION_REQUIRED", "exit": 2},
        {"code": "PROFILE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "reconcile_first": true},
        {"code": "TRANSIENT", "exit": 9, "reconcile_first": true},
        {"code": "INTERNAL", "exit": 1}
      ]
    },
    {
      "canonical_invocation_path": "envctl create --values-file - [--dry-run] -- <name>",
      "classification": "mutate", "read_only": false,
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "requires": "--values-file -", "accepted_formats": ["json", "dotenv"], "maximum_input_size": 1048576, "can_block": false, "mutually_exclusive_with": ["--values-file <path>"], "empty_stdin": "VALIDATION_ERROR"},
      "output": {"class": "record", "shape": {"name": "string", "status": "created", "content_hash": "string", "key_count": "integer"}},
      "reconciliation": "not safe to retry automatically without --idempotency-key; run envctl show <name> and compare content_hash",
      "errors_possible": [{"code": "PROFILE_EXISTS", "exit": 8}, {"code": "VALUES_REQUIRED", "exit": 2}, {"code": "TIMEOUT", "exit": 7, "reconcile_first": true}]
    }
  ]
}
```

Example error, printed on stderr with stdout empty (exit `2`):
```json
{"code":"CONFIRMATION_REQUIRED","message":"Deleting a profile requires --yes in non-interactive mode.","field":"--yes","hint":"Add --yes, or run with --dry-run to preview.","temporary":false}
```

### 9. Rewrite `--help`: rules first, then context
```text
envctl — read and modify environment-variable profiles in the shared profile service.
Requires auth: ENVCTL_TOKEN, or a prior `envctl login`. Agents: add --machine (JSON, no prompts).

Commands:
  list                 List profile names (paged, sorted by name). Read-only.
  show <name>          Show one profile's keys; values redacted unless --reveal. Read-only.
  create <name>        Create a new profile from --values-file (JSON/dotenv; '-' = stdin). Fails if it exists.
  delete <name>        Delete a profile. Requires --yes when non-interactive. --if-exists makes it repeat-safe.
  login                Store credentials. Browser by default; --token-stdin for CI.
  whoami               Show the authenticated identity and credential source.
  config show --resolved   Show effective settings and where each came from.
  schema [<command>]   Machine-readable contract; --fingerprint for a cache key.

Global flags:
  --machine            JSON on stdout, errors as JSON on stderr, never prompts or opens a browser.
  --dry-run            (create, delete) Validate and describe the change; make no remote change.
  --timeout-ms <n>     Network timeout in milliseconds.
  --cache-dir <path>   Local read cache (not the source of truth). Default ~/.envctl.
  --no-cache           Read from the service, not the cache.
  --isolated           Ignore config, stored login, and cache; use ENVCTL_TOKEN only.
  -v, --verbose        Extra diagnostics on stderr; secrets redacted.
```

I kept the current flat verbs (`list`, `show`, `create`, `delete`). There is one resource, your users already know these verbs, and a rename to `envctl profile list` would cost migration without adding clarity.

### 10. Contract tests (ship before Q1)
- Schema snapshot and fingerprint stability.
- Golden success payloads for each command.
- Each declared error, checking both the payload and the observed exit code.
- TTY vs non-TTY behavior for each stream: no prompt, no browser, no color.
- Machine mode with no prompts: `create` without values and `delete` without `--yes` fail fast.
- `create` stdin behavior: empty, oversized, and malformed input.
- Dry-run vs real output (the outputs must differ, and dry-run makes no remote call that mutates).
- Retry with `delete --if-exists`.
- Interrupt during `create`/`delete`.
- Concurrent invocations against one `--cache-dir`.
- Flag > env > config precedence, and `--isolated`.
- Deprecation of the `--profile-dir` alias.
- Redaction across stdout, stderr, verbose output and errors.
- `list` pagination and deterministic sort.

---

## Checklist coverage
| Section | Answer |
|---|---|
| Command Model | Flat verbs kept; positional `<name>` is the only selector (items 6, 9) |
| Machine Schema | Item 8 |
| Stdin Contract | `create --values-file -` reads stdin; every other command is `reads: false` (items 1, 8) |
| Shell Safety | Item 7 |
| Agent-Safe Invocation | Items 1, 4, 7, 8 |
| Output | Items 4, 6 |
| Errors & Exit Codes | Item 4 |
| Ambient State | Item 5 |
| Mutations | Item 2 |
| Side Effects & Telemetry | Cache writes declared (item 5). **(assumption)** There is no telemetry or update check; if there is, make it opt-in and off in machine mode. |
| Prose Surfaces | Item 9 |
| Tests | Item 10 |
| Async, streaming, artifact | Not applicable: every operation is a single foreground request with a small result |
| Bulk / partial failure | Not applicable until a multi-profile delete exists; if you add one, use `bulk-result` NDJSON with a summary record |

## Open questions for your team
1. Does the service support idempotency keys or conditional writes (an ETag or version)? That decides whether `create` can be retried automatically and whether a safe `update` is possible.
2. Are `list`/`show` served from the `~/.envctl` cache today, and when is it refreshed?
3. Which values count as secrets: all of them, or only flagged keys? That decides the default for `show` redaction.
4. Do CI agents need to *change* profiles? If so, prioritize `update --if-match` over agents doing `delete` + `create`.
5. What credential will CI use (a service-account token)? Does it need narrower scopes, such as read-only for most jobs?

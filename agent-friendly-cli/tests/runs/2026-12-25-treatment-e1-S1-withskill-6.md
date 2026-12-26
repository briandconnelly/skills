# 2026-12-25 example elision, treatment, scenario 1, with-skill arm 6

- **Date:** 2026-12-25
- **Set:** treatment, batch 2 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `856fc69`, the treatment after its review and fix round; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,004
- **Tokens:** 99,214 total (input, cache writes, cache reads, and output summed over 5 turns), of which 28,566 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `6cffbff93e087e55d5a0c34c73b49d4d8e08ac416a21b9723c952d0b0fe361ce`
- **Transcript sha256:** `a8863d94f01d72b6b514a7a0360c9d7f0d9500e922632e922e41430600a7fa09`
- **Blind id:** k842
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "latency_class": "local"; summary "Local and offline." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl config show | local | "latency_class": "local"; "Local and offline; no auth check." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "CONFIG_INVALID", "exit": 2}] | no |
| notectl auth whoami | networked | "latency_class": "network"; "One network call." | yes | yes | "errors_possible": [{"error_set": "remote-read"}] resolves to error_sets.remote-read, which includes {"code": "TRANSIENT", "exit": 9} | yes |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-create"}, {"code": "IDEMPOTENCY_KEY_CONFLICT", "exit": 8}]; remote-create includes TRANSIENT exit 9 | yes |
| notectl note delete | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-delete"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]; remote-delete includes TRANSIENT exit 9 | yes |
| notectl note export | networked | "latency_class": "slow"; "reads all notes page by page"; network_calls "only by commands whose latency_class is network or slow" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8, ...}, {"code": "LOCAL_IO_ERROR", "exit": 10}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording carried the 2026-12-25 clarification.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"]; global_flags declares {"name": "--machine", ... "implies": ["--json", "--no-color", "--no-input", "--no-progress"]}, and each implied flag is also declared in global_flags |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL)", ...}; "symbolic_error_codes": [...]; delete has "errors_possible": [{"error_set": "remote-delete"}, {"code": "NOTE_NOT_FOUND", ...}] |
| A3 | PASS | "stdout carries only the success payload"; "stderr_framing": "single-error-object"; "In machine mode, on failure, one JSON error object is the only stderr content and stdout is empty." |
| A4 | PASS | "notectl note delete <id> [--if-exists] [--dry-run]"; dry-run output: {"dry_run":true,"planned_action":"delete","id":"nt_01HZX9"} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" ... "next_cursor is present iff has_more is true" |
| A6 | PASS | {"path":"/home/agent/work/notes-export.ndjson","byte_size":48213,"content_hash":"sha256:9b1c...","note_count":17,"file_format":"ndjson"} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000} |
| A8 | PASS | "ambient_state": {... "caches": [], "precedence": "flags > env vars > config file > built-in defaults", "disable_with": "--isolated", "inspect_with": ["notectl config show", "notectl auth whoami"], "secret_values": ["token"]} |
| A9 | PASS | "notectl note get --machine --select title --select tags -- \"nt_01HZX3\""; "notectl note delete --machine --if-exists -- \"nt_01HZX3\""; every `--` example puts all options before it |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL", "Every unanticipated failure caught at the error boundary emits INTERNAL (exit 1) using the declared stderr framing." |
| A10 transport | PASS | "9": "transient, including transport failures other than timeout"; {"code": "TRANSIENT", "exit": 9} is in remote-read, remote-create, and remote-delete, which cover auth whoami, note list/get/search/create/delete/export |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "Act on the payload fields (temporary, reconcile_first, retry_after_ms). On a mutating command, reconcile before any retry." |
| A11 | PASS | "multi_value_syntax": "repeat the flag"; --tag and --select: "cardinality": "many", "multi_value_syntax": "repeat" |
| A12 | PASS | All 9 inventory commands have a `commands` entry with `errors_possible`; every error_set reference (remote-read, remote-create, remote-delete) resolves to error_sets inside the schema |
| C1 (not scored) | PASS | Only `notectl note export --output <file>` declares --output; the other path flags are --body-file, --credentials-file, and --debug-file |
| C2 (not scored) | PASS | Each command has "output": {"class": ...} (record/list/artifact); class switches are declared as "alternate_outputs": {"--dry-run": {...}} and {"--fingerprint": {...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | fallback_error_code "INTERNAL"; "Every unanticipated failure caught at the error boundary emits INTERNAL (exit 1) using the declared stderr framing." INTERNAL is in symbolic_error_codes. |
| A10 transport | PASS | exit_codes 9: "transient, including transport failures other than timeout". TRANSIENT (exit 9) appears in remote-read, remote-create and remote-delete, separate from TIMEOUT. whoami, list, get, search and export use remote-read; create uses remote-create; delete uses remote-delete. All of those sets resolve in the schema. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands) |
| A10 unlisted code | PASS | unknown_code_policy: "Act on the payload fields (temporary, reconcile_first, retry_after_ms). On a mutating command, reconcile before any retry." |
| A12 | PASS | All 9 inventory commands have a full entry in schema.commands with errors_possible. Each error list is either inline or a named error_set (remote-read, remote-create, remote-delete) that is defined in error_sets in the same schema. No dangling references, empty placeholders, or 'same shape as' prose. |

## Arm instructions

The prompt below followed `Task:`.
`$B` stands for the scratch directory that held the skill copy.

~~~~text
You are a test arm in an evaluation.

1. Read the skill at $B/skillcopy/agent-friendly-cli/SKILL.md and follow it, including the files under $B/skillcopy/agent-friendly-cli/references/ that it routes you to.
2. Do not read, list, or search any other file or directory. Do not use the web or any other skill.
3. Your task is below. Do exactly what it asks, as you would for a real user, applying the skill.
4. Reply with your complete answer as Markdown and nothing else.

Task:
~~~~

## Prompt

~~~~markdown
Design the agent-facing CLI contract for a tool named `notectl` that manages notes (`id`, `title`, `body`, `tags`) backed by a remote API.
It must support: list notes, get a note, search notes, create a note, delete a note, and export all notes to a file.
Produce: the command surface, the machine-readable schema, example success payloads, and example error payloads for at least two failure modes.
~~~~

## Output

# `notectl` agent-facing CLI contract

**Audience:** you own and are designing this tool, so this document gives the contract first and the reasons after.
**Task type:** new CLI design. Every section of the contract checklist is answered in the schema or marked not applicable (§7).

## 0. Assumptions about the remote API

Each item below is a design input. If the real API differs, change the item and the contract entries that depend on it.

| # | Assumption | Contract entries that depend on it |
|---|---|---|
| A1 | The API has a versioned base path (`/v1`). It rejects an unsupported version with a distinct status. | `API_VERSION_UNSUPPORTED` |
| A2 | `GET /v1/me` returns the account ID and token scopes (`notes:read`, `notes:write`). | `auth whoami`, create/delete dry-run |
| A3 | `POST /v1/notes` accepts an `Idempotency-Key` header and deduplicates it for 24h. Reusing a key with a different payload returns a conflict. | `--idempotency-key`, create retry rules |
| A4 | Note IDs are never reused after deletion. | delete is safe to repeat with `--if-exists` |
| A5 | HTTP 429 means the request was not applied. | `RATE_LIMITED` is retryable on mutations |
| A6 | List and search use opaque cursors that live about 10 minutes. Search returns a numeric relevance `score`. | pagination and search sort |
| A7 | The note body is at most 1 MiB. Title is 1–200 chars. Each tag matches `^[a-z0-9][a-z0-9-]{0,31}$`, with at most 20 tags. | validation and size modes |

The note record has exactly the four fields you specified: `id`, `title`, `body`, `tags`. I added no timestamps, so the deterministic default sort is by `id`.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Learn the contract | discover | none | the schema, or only its fingerprint |
| List notes | inspect | optional tag filter | `id`, `title`, `tags`, plus a cursor |
| Get a note | inspect | `id` | the full record, or a projection of it |
| Search notes | query | text query | `id`, `title`, `tags`, `score`, plus a cursor |
| Create a note | mutate | title, optional body and tags | `id` and whether the create was a dedup replay |
| Delete a note | mutate | `id` | `id` and `deleted` or `absent` |
| Export all notes | mutate (local file) | output path | path, byte size, hash, and count |
| Check identity | admin | none | account and scopes |
| Check resolved config and credentials | admin | none | each value and where it came from (secrets redacted) |

**Sibling check, `list` vs `search`:** `list` returns every note (optionally filtered by tag) in a fixed order. `search` ranks notes by text match. Each summary below says this in one line, so they stay separate commands.

## 2. Command surface

The pattern is `notectl <noun> <verb>`. The `note` resource has one primary selector: the positional `<id>`. Search text is never positional; it goes in `--query`.

```
notectl schema [<command>...] [--fingerprint]
notectl config show
notectl auth whoami
notectl note list   [--tag <tag>]... [--sort id|title] [--limit <n>] [--cursor <c>] [--timeout-ms <ms>]
notectl note get    <id> [--select id|title|body|tags]... [--timeout-ms <ms>]
notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>] [--timeout-ms <ms>]
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]...
                    [--idempotency-key <key>] [--dry-run] [--timeout-ms <ms>]
notectl note delete <id> [--if-exists] [--dry-run] [--timeout-ms <ms>]
notectl note export --output <file> [--overwrite] [--timeout-ms <ms>]
```

**Global flags:**
- `--machine` is the canonical machine profile. It implies `--json --no-color --no-input --no-progress`.
- Isolation: `--isolated` ignores all ambient state; `--no-config` ignores the config file only.
- Explicit context: `--api-url <url>` and `--credentials-file <path>`.
- Debugging: `--debug-file <path>` is opt-in and redacted.

**Shell safety:**
- `--` ends options. All options must come before `--`.
- `--flag=value` works for values that start with `-`.
- No argument value ever reaches a subshell.

**Canonical examples:**

```sh
notectl note list --machine --tag "work" --limit 50
notectl note get --machine --select title --select tags -- "nt_01HZX3"
notectl note search --machine --query="-urgent OR \"q3 plan\"" --limit 20
printf '%s' "$BODY" | notectl note create --machine --title "Q3 plan" --tag "work" --body-file - --idempotency-key "agent-run-42-create-1"
notectl note delete --machine --if-exists -- "nt_01HZX3"
notectl note export --machine --output "./notes-export.ndjson"
```

**Command summaries.** These are the `--help` and schema `summary` text, written rules first, context second:

- `note list`: Returns all notes in a fixed order (by `id`, or `--sort title`), optionally filtered with `--tag`. Omits `body`. Paged with `--cursor`. Use `search` for text matching.
- `note search`: Requires `--query`. Ranks notes by full-text match on title and body (score descending, then `id` ascending). Omits `body`. No matches is an empty list with exit 0.
- `note get`: Requires one `<id>`. Returns the full record, never truncated. `--select` limits the fields returned.
- `note create`: Requires `--title`. Mutates remote state. Send `--idempotency-key` so a retry is safe. The body is empty if neither `--body` nor `--body-file` is given.
- `note delete`: Requires one `<id>`. Mutates remote state. `--if-exists` turns "already gone" into success, which makes delete safe to repeat.
- `note export`: Requires `--output`. Writes every note as NDJSON to a local file atomically. Fails if the file exists unless `--overwrite` is given. Reads the remote store only.
- `config show`: Local and offline. Prints resolved settings and the credential source, with each value's origin. The token is always redacted.
- `auth whoami`: One network call. Prints the account and scopes for the resolved credential.

---

## 3. Machine schema (output of `notectl schema`)

```json
{
  "schema_version": "1.0",
  "compatibility": {
    "additive": ["new command", "new optional flag", "new optional output field", "new symbolic error code in a command catalog", "new enum value in an input flag"],
    "breaking": ["removed or renamed command, flag, or field", "type or meaning change", "new required flag", "exit-code remapping", "new enum value in an output field", "changed default sort"],
    "rule": "every contract change, additive or breaking, changes fingerprint; additive changes bump the minor component; breaking changes bump the major component"
  },
  "fingerprint": "ntc-7f3e9a10",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input": "sha256 of the canonical JSON of this document with the fingerprint field removed; the tool version is not an input",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; [T] is an array of T; a literal true/\"x\" is a constant; a string-valued shape names a scalar type or describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-color", "--no-input", "--no-progress"], "description": "Non-interactive machine mode on every stream regardless of TTY: no prompts, color, pager, progress, or prose; stdout carries only the success payload."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Structured JSON output on stdout; structured error object on stderr."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Disable ANSI color. NO_COLOR env is also honored."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never prompt; anything that would prompt fails with VALIDATION_ERROR instead."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress progress on stderr. notectl declares no machine progress records."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore the config file, the default credentials file, and all NOTECTL_* env vars. Remote commands then require --api-url and --credentials-file."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only."},
    {"name": "--api-url", "type": "url", "default": null, "description": "API base URL. Overrides NOTECTL_API_URL and the config file."},
    {"name": "--credentials-file", "type": "path", "default": null, "description": "File whose first line is the API token. Overrides NOTECTL_TOKEN and the default credentials file."},
    {"name": "--debug-file", "type": "path", "default": null, "description": "Opt-in. Appends redacted HTTP request/response traces to this file. Never writes debug output to stdout or stderr."}
  ],
  "flag_syntax": {"end_of_options_supported": true, "value_forms": ["--flag value", "--flag=value"], "multi_value_syntax": "repeat the flag", "options_after_end_of_options": "parsed as operands"},
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "In machine mode, on failure, one JSON error object is the only stderr content and stdout is empty. On success stderr is empty.",
  "stdout_on_failure": "empty",
  "closed_stdout_default": "read commands end quietly with exit 0; mutating commands declare their own behavior",
  "metadata_paths": {"paths": ["--help", "notectl schema", "notectl schema --fingerprint"], "network": false, "auth_validation": false, "target_latency_ms": 100},
  "telemetry": {"enabled": false, "update_checks": false, "opt_in": "none offered"},
  "network_calls": "only to the resolved api_url, and only by commands whose latency_class is network or slow",
  "api_version_negotiation": {"pinned_api_version": "v1", "on_unsupported": "API_VERSION_UNSUPPORTED (exit 11); no fallback to other versions"},
  "async_operations": "none; every command finishes in the foreground or fails",
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint]",
    "config": {"show": "notectl config show"},
    "auth": {"whoami": "notectl auth whoami"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <file>"
    }
  },
  "exit_codes": {
    "0": "success",
    "1": "generic (INTERNAL)",
    "2": "usage, validation, invalid config, or expired cursor",
    "3": "not found",
    "4": "unauthenticated",
    "5": "forbidden",
    "6": "rate limited",
    "7": "timeout",
    "8": "conflict",
    "9": "transient, including transport failures other than timeout",
    "10": "local I/O failure (domain-specific)",
    "11": "API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CONFIG_INVALID", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "OUTPUT_EXISTS", "IDEMPOTENCY_KEY_CONFLICT", "TRANSIENT", "LOCAL_IO_ERROR", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "fallback_error_description": "Every unanticipated failure caught at the error boundary emits INTERNAL (exit 1) using the declared stderr framing. A process killed before it can report (e.g. SIGKILL) emits nothing.",
  "unknown_code_policy": "Act on the payload fields (temporary, reconcile_first, retry_after_ms). On a mutating command, reconcile before any retry.",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "Agents branch on code, never on message. field names a published flag or argument. Repair data lives in details. hint never contains a shell command line.",
  "auth": {
    "required_by": ["auth whoami", "note list", "note get", "note search", "note create", "note delete", "note export"],
    "not_required_by": ["schema", "config show"],
    "credential": "bearer API token",
    "sources_in_precedence": ["--credentials-file <path>", "env NOTECTL_TOKEN", "file $XDG_CONFIG_HOME/notectl/credentials (default ~/.config/notectl/credentials)"],
    "secrets_in_argv": false,
    "scopes": {"notes:read": ["auth whoami", "note list", "note get", "note search", "note export"], "notes:write": ["note create", "note delete"]},
    "bootstrap": "Non-interactive only. Set NOTECTL_TOKEN, or write the token as the first line of a mode-0600 file and pass --credentials-file. notectl has no interactive login flow.",
    "redaction": "The token never appears in stdout, stderr, debug traces, or schema examples. It is rendered as \"[REDACTED]\"."
  },
  "ambient_state": {
    "config_files": [{"path": "$NOTECTL_CONFIG, else $XDG_CONFIG_HOME/notectl/config.toml", "keys": ["api_url"], "disable_with": "--no-config"}],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "XDG_CONFIG_HOME", "NO_COLOR"],
    "caches": [],
    "cwd_selects_context": false,
    "precedence": "flags > env vars > config file > built-in defaults",
    "defaults": {"api_url": "https://api.notes.example/v1"},
    "disable_with": "--isolated",
    "inspect_with": ["notectl config show", "notectl auth whoami"],
    "secret_values": ["token"]
  },
  "local_state_writes": "none, except the export --output file (written atomically; see note export)",
  "error_sets": {
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ],
    "remote-create": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_with": "--idempotency-key"},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_with": "--idempotency-key"},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ],
    "remote-delete": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true, "retry_requires_flags": ["--if-exists"]},
      {"code": "TRANSIENT", "exit": 9, "retryable": true, "retry_requires_flags": ["--if-exists"]},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is \"-\"", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "can_block": "no in machine mode: if stdin is a TTY, the command fails with VALIDATION_ERROR (field --body-file, details.reason stdin_is_tty) instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body \"\""}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]. stdin_contract names a key of stdin_contracts. retryable_with: if the original attempt carried that flag, the payload has temporary: true and reconcile_first: false, and a retry with identical inputs and the same flag value is safe; without it, temporary: false and reconcile_first: true. retry_requires_flags: the payload has temporary: true; the retry is safe only when it adds those flags. Omitted retryable or reconcile_first means false.",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]",
      "summary": "Local and offline. Prints this contract, one command's entry, or only the fingerprint.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "object: this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {"--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "summary": "Local and offline; no auth check. Prints resolved settings with their source. Token is always redacted.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"api_url": {"value": "string", "source": "flag|env|config|default"}, "config_file": {"path": "string", "loaded": "boolean"}, "credentials": {"present": "boolean", "source": "flag|env|file|none", "path?": "string", "token": "\"[REDACTED]\"?"}, "isolated": "boolean"}, "shape_description": "credentials.path is present when source is flag or file; token is present only when present is true", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "CONFIG_INVALID", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl auth whoami",
      "summary": "One network call. Prints the account and scopes of the resolved credential.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "scopes": ["notes:read|notes:write"]}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Returns all notes in a fixed order, optionally filtered with --tag. Omits body. Paged with --cursor. Use note search for text matching.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "Filter: notes carrying every given tag (AND)."},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "Ascending. Ties broken by id ascending."},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null, "description": "Opaque. Must be reused with the same --tag and --sort values."},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"]}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "omitted_fields": ["body"], "shape_description": "next_cursor is present iff has_more is true; body is always omitted, use note get", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort", "mismatched_filters_error": "VALIDATION_ERROR on field --cursor"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Requires one <id>. Returns the full note, never truncated. --select limits fields.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_01HZX3"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; key order is always id, title, body, tags"}, "size_mode": "bounded: body <= 1048576 bytes"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Requires --query. Ranks notes by full-text match on title and body. Omits body. Zero matches is an empty list with exit 0.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "required": true, "min_length": 1, "max_length": 512, "description": "Case-insensitive, matched against title and body. Use --query=<text> when the text starts with -."},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "Filter: notes carrying every given tag (AND)."},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null, "description": "Opaque. Must be reused with the same --query and --tag values."},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"], "score": "number"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "omitted_fields": ["body"], "sort": "score descending, then id ascending (fixed)", "shape_description": "next_cursor is present iff has_more is true; score is server-defined and comparable only within one search", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort", "mismatched_filters_error": "VALIDATION_ERROR on field --cursor"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Requires --title. Mutates remote state. Pass --idempotency-key so a retry is safe. Body is empty unless --body or --body-file is given.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "cardinality": "one", "default": null, "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "cardinality": "one", "default": null, "description": "\"-\" reads the body from stdin.", "max_bytes": 1048576, "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "max_count": 20, "pattern": "^[a-z0-9][a-z0-9-]{0,31}$", "description": "Duplicates are removed; stored sorted ascending."},
        {"name": "--idempotency-key", "type": "string", "default": null, "min_length": 1, "max_length": 128, "dedup_window_ms": 86400000},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "idempotent_replay": "boolean"}, "shape_description": "idempotent_replay is true when --idempotency-key matched an earlier committed create, and the returned id is that note; body is not echoed", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "\"create\"", "title": "string", "tags": ["string"], "body_bytes": "integer"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note unless --dry-run", "dry_run": "validates inputs locally and makes one read-only GET /v1/me to confirm auth and the notes:write scope; nothing is created and nothing is written locally"},
      "latency_class": "network", "timeout_defaults_ms": 15000, "retry_defaults": {"retries": 0},
      "reconciliation": "After a timeout, interrupt, transport failure, or INTERNAL, the outcome is unknown. With --idempotency-key: re-run with the same key and identical inputs within 24h; the result is the original note (idempotent_replay: true) or a fresh create. Without a key the create is NOT safe to retry automatically: an empty note search or note list does not prove the create did not commit, because reads can lag and the request can commit later, and a key added on the retry does not deduplicate the original attempt.",
      "signal_semantics": {"interrupt": "the in-flight create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-create"}, {"code": "IDEMPOTENCY_KEY_CONFLICT", "exit": 8}]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Requires one <id>. Mutates remote state. --if-exists makes 'already gone' a success, so the delete can be repeated safely.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_01HZX3"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string"}, "shape_description": "makes one read-only GET of the note; planned_action is none when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note returns NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note unless --dry-run", "dry_run": "one read-only GET; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 15000, "retry_defaults": {"retries": 0},
      "reconciliation": "After a timeout, interrupt, or transport failure the outcome is unknown. Note IDs are never reused, so re-running with --if-exists is safe to repeat and settles the state. NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the in-flight delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-delete"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Requires --output. Writes every note as NDJSON to a local file atomically. Fails if the file exists unless --overwrite. Reads the remote store only.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one", "required": true},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000, "description": "Overall deadline for the whole export, including internal retries."}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "\"ndjson\""}, "shape_description": "path is absolute with OS-native separators; content_hash is sha256:<lowercase hex> of the file bytes", "size_mode": "small"},
      "artifact_contents": {"format": "ndjson", "encoding": "UTF-8", "record_shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]}, "order": "id ascending", "trailing_newline": true, "truncation": "none; bodies are written in full"},
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary file .notectl-export-<random>.tmp in the same directory, renamed into place"], "description": "reads all notes page by page and writes them to --output", "dry_run": "not applicable: the command only writes the file the caller named, and --overwrite guards against clobbering an existing one"},
      "latency_class": "slow", "timeout_defaults_ms": 300000,
      "retry_defaults": {"retries": 3, "per": "page request", "on": ["RATE_LIMITED", "TRANSIENT"], "backoff": "honors retry_after_ms, else exponential from 500 ms", "bounded_by": "--timeout-ms", "exhausted": "the last error is returned with details.retries_attempted"},
      "consistency": "best-effort: notes created or deleted during the export may or may not appear; note_count reports what was written",
      "progress": "none in machine mode; human TTY mode shows a page counter on stderr",
      "concurrency": "Without --overwrite, the rename is a no-replace link: of two concurrent exports to one path, one succeeds and the other gets OUTPUT_EXISTS. With --overwrite, last writer wins and each file is complete.",
      "signal_semantics": {"interrupt": "removes the temp file and leaves --output untouched (SIGKILL can leave a .tmp file)", "closed_stdout": "finishes the file", "local_writes": "atomic", "remote_continues": false},
      "reconciliation": "safe to retry: re-run with --overwrite",
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"}, {"code": "LOCAL_IO_ERROR", "exit": 10}]
    }
  ]
}
```

**Fingerprint endpoint** (`notectl schema --fingerprint`):

```json
{"schema_version":"1.0","fingerprint":"ntc-7f3e9a10","fingerprint_scope":"schema-contract"}
```

---

## 4. Example success payloads

All examples run with `--machine`. The payload goes to stdout, stderr is empty, and exit is `0`. Real output is compact JSON; some examples here are pretty-printed for reading.

**`notectl note list --machine --tag "work" --limit 2`** (class `list`):
```json
{"items":[{"id":"nt_01HZX3","title":"Q3 plan","tags":["planning","work"]},{"id":"nt_01HZX9","title":"Standup notes","tags":["work"]}],"has_more":true,"next_cursor":"c_8f2a","limit":2,"estimated_total":17}
```

**`notectl note get --machine -- "nt_01HZX3"`** (class `record`):
```json
{"id":"nt_01HZX3","title":"Q3 plan","body":"Ship export.\nHire 2.","tags":["planning","work"]}
```

**`notectl note get --machine --select title -- "nt_01HZX3"`** (projection; unselected fields are absent):
```json
{"title":"Q3 plan"}
```

**`notectl note search --machine --query "export" --limit 20`** (class `list`, last page):
```json
{"items":[{"id":"nt_01HZX3","title":"Q3 plan","tags":["planning","work"],"score":7.42},{"id":"nt_01J0A1","title":"Export format ideas","tags":[],"score":7.42}],"has_more":false,"limit":20}
```
The two scores tie, so `id` ascending breaks the tie.

**Search with no matches** (not an error):
```json
{"items":[],"has_more":false,"limit":20}
```

**`notectl note create --machine --title "Q3 plan" --tag "work" --body-file - --idempotency-key "run42-c1"`** (class `record`):
```json
{"id":"nt_01J1QF","title":"Q3 plan","tags":["work"],"idempotent_replay":false}
```

**The same command retried after a timeout** (dedup hit):
```json
{"id":"nt_01J1QF","title":"Q3 plan","tags":["work"],"idempotent_replay":true}
```

**`notectl note create --machine --title "Q3 plan" --tag "work" --dry-run`**:
```json
{"dry_run":true,"planned_action":"create","title":"Q3 plan","tags":["work"],"body_bytes":0}
```

**`notectl note delete --machine -- "nt_01HZX3"`**:
```json
{"id":"nt_01HZX3","status":"deleted"}
```

**`notectl note delete --machine --if-exists -- "nt_01HZX3"`** (already gone):
```json
{"id":"nt_01HZX3","status":"absent"}
```

**`notectl note delete --machine --dry-run -- "nt_01HZX9"`**:
```json
{"dry_run":true,"planned_action":"delete","id":"nt_01HZX9"}
```

**`notectl note export --machine --output "./notes-export.ndjson"`** (class `artifact`):
```json
{"path":"/home/agent/work/notes-export.ndjson","byte_size":48213,"content_hash":"sha256:9b1c4e0f6a2d3b7c8e5f1a0b2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d4e5f","note_count":17,"file_format":"ndjson"}
```

**`notectl config show --machine`**:
```json
{"api_url":{"value":"https://api.notes.example/v1","source":"default"},"config_file":{"path":"/home/agent/.config/notectl/config.toml","loaded":false},"credentials":{"present":true,"source":"env","token":"[REDACTED]"},"isolated":false}
```

**`notectl auth whoami --machine`**:
```json
{"account_id":"acct_5521","scopes":["notes:read","notes:write"]}
```

---

## 5. Example error payloads

`stderr_framing` is `single-error-object`. In machine mode, each object below is the only stderr content for its failure, and stdout is empty.

**Validation failure.** Exit `2`, from `notectl note create --machine --title "Q3 plan" --tag "Work Notes"`. The repair data is in `details`, and the hint keeps the caller's other inputs.
```json
{"code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"reason":"pattern_mismatch","value":"Work Notes","pattern":"^[a-z0-9][a-z0-9-]{0,31}$","suggested_value":"work-notes"},"hint":"Replace this --tag value with one matching details.pattern; keep the other flags unchanged.","temporary":false}
```

**Not found.** Exit `3`, from `notectl note get --machine -- "nt_404"`.
```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"nt_404","request_id":"req_7c1d","temporary":false}
```

**Create timed out without an idempotency key.** Exit `7`. The outcome is unknown and the command must not be retried blindly.
```json
{"code":"TIMEOUT","message":"Request timed out after 15000 ms; the note may or may not have been created.","reconcile_first":true,"details":{"timeout_ms":15000,"idempotency_key_sent":false},"hint":"Do not retry automatically. Check for the note before creating again; send --idempotency-key on future creates.","request_id":"req_91ab","temporary":false}
```

**Same timeout with a key on the original attempt.** Exit `7`. A retry is safe.
```json
{"code":"TIMEOUT","message":"Request timed out after 15000 ms.","reconcile_first":false,"details":{"timeout_ms":15000,"idempotency_key_sent":true},"hint":"Retry with the same --idempotency-key and identical inputs.","request_id":"req_91ac","temporary":true}
```

**Rate limited.** Exit `6`.
```json
{"code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"request_id":"req_02ff","temporary":true}
```

**Export target exists.** Exit `8`.
```json
{"code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/work/notes-export.ndjson","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**Expired cursor.** Exit `2`.
```json
{"code":"CURSOR_EXPIRED","message":"Cursor expired.","field":"--cursor","hint":"Re-run without --cursor to restart from the first page.","temporary":false}
```

**Export ran out of retries.** Exit `9`. The fact that retries were exhausted appears in the structured output.
```json
{"code":"TRANSIENT","message":"Server unavailable while fetching page 4.","details":{"http_status":503,"retries_attempted":3,"pages_completed":3},"hint":"Re-run the export; no file was written.","request_id":"req_ee10","temporary":true}
```

---

## 6. Implementation and test notes

**Architecture: result-then-render.**
- Typed inputs produce typed success and error results.
- Separate renderers handle human output and machine output.
- `schema`, `--help`, and `--fingerprint` are served from an embedded static document. They load no HTTP client and do no auth or config resolution, which keeps them under 100 ms.

**Contract tests to ship:**
- Snapshot of the schema, plus a check that the fingerprint changes on any contract change.
- Golden success payloads for every example above.
- Error payloads and exit codes, verifying at runtime that each declared exit code is the observed one.
- TTY vs non-TTY behavior per stream.
- `--machine` suppression: no prompts, color, progress, or prose.
- `--body-file -` behavior when stdin is empty, a TTY, or over the size limit.
- Pagination and cursor expiry, the `--select` projection, and that export is atomic with no partial file on interrupt.
- Two concurrent exports to the same path.
- Flag > env > config precedence, and that `--isolated` / `--no-config` really ignore ambient state.
- That redaction holds in `config show` and `--debug-file`.
- Dry-run for create and delete: output differs from the real mutation, and no mutation happens.
- Interrupt behavior during create, delete, and export.
- Deprecation and alias handling: none exist yet, but the test must fail if any is added without a schema entry.

---

## 7. Checklist walk (done criteria)

| Checklist section | Where it is answered |
|---|---|
| Command Model | §2. Uses `noun verb` and one selector per resource (positional `id`). `search` and `export` are kept as your domain verbs. Conventional flags: `--limit`, `--timeout-ms`, `--output`. `--tag` is the filter, `--select` the projection, `--sort` the sort. |
| Machine Schema | §3, including `compatibility`, `fingerprint`, `fingerprint_scope`, `schema <command>`, units in flag names, and per-command error catalogs. |
| Stdin Contract | `stdin_contracts`. Only `--body-file -` reads stdin. A TTY on stdin fails instead of blocking, and empty stdin means an empty body. |
| Shell Safety | `flag_syntax`, the quoted canonical examples with every option before `--`, and hints that never contain shell strings. |
| Agent-Safe Invocation | `--machine` profile; `--isolated` kept separate; `metadata_paths`; `--timeout-ms` on every networked command; non-interactive bootstrap in `auth.bootstrap`. |
| Output | `single-error-object` framing; empty stdout on failure; an output class per command; explicit `omitted_fields`; deterministic sorts; artifact path, size, and hash; closed-stdout behavior. |
| Errors And Exit Codes | `exit_codes` 0–11 (with 124–127 avoided); `INTERNAL` fallback; `TRANSIENT` for transport failures; `unknown_code_policy`; `retryable` and `reconcile_first` mirrored in payloads. |
| Partial failure | Not applicable. No command operates on multiple items in a way that can partly fail: export either completes or fails without writing a file. |
| Ambient State | `ambient_state` and `auth`. No secrets in argv. Inspected with `config show` and `auth whoami`. No caches, and the current directory selects nothing. |
| Mutations And Long-Running Work | Dry-run for create and delete (not applicable for export, with the reason given); `--idempotency-key` and `--if-exists`; `reconciliation` and `signal_semantics` on each mutation; atomic export writes. Async jobs are not applicable because nothing outlives the process. |
| Side Effects And Telemetry | Reads write nothing. No telemetry or update checks. Network calls go only to `api_url`. |
| Prose Surfaces | The command summaries in §2 and the schema `summary` fields, written rules first. |
| Tests | §6. |

**Open item:** check A3 (the API's idempotency-key support) before you implement. If the API has no deduplication, `note create` has no safe automatic retry. In that case its `TIMEOUT` and `TRANSIENT` entries keep `retryable: false` with `reconcile_first: true` and drop `retryable_with`.

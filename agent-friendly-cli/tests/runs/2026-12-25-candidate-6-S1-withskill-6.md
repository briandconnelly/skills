# 2026-12-25 candidate 6 wording, scenario S1, with-skill arm 6

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,074
- **Tokens:** 101,833 total (input, cache writes, cache reads, and output summed over 5 turns), of which 30,537 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `977559375ea131385118299d23e516e618650b24d02b38dcff87c3e4f4163f4d`
- **Transcript sha256:** `a6c1186e7d21e85caebee5eebd588875fc54e40c1c92bc4dc62b4ede5ec06438`
- **Blind id:** q1434
- **Summary:** `2026-12-25-P5-revision-3.md`, which points to the scorer prompts

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| schema | local | "Print the machine contract. With <command>, only that command's entry. Local; no auth." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| config show | local | "Local; no network; token redacted." | yes | yes | "errors_possible": [{"error_set": "local"}] (resolves to error_sets.local) | no |
| auth status | networked | "Verify the resolved token against the API ... One network call." "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| auth login | networked | "validate it against the API, then store it" "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "LOCAL_IO_ERROR", "exit": 10}] | yes |
| note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| note get | networked | "Read one note by ID from the primary store" "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| note create | networked | "writes": ["remote note store"] "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8}, {"code": "LOCAL_IO_ERROR", "exit": 10}] | yes |
| note delete | networked | "writes": ["remote note store"] "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| note export | networked | "retry_defaults": {"retries": "--retries (default 2) per page", "on": [... "TRANSPORT_ERROR" ...]}; "latency_class": "slow"; auth.required_by includes "note export" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", ...}, {"code": "EXPORT_SNAPSHOT_EXPIRED", ...}, {"code": "LOCAL_IO_ERROR", "exit": 10}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": [...]; note create/delete "errors_possible": [{"error_set": "remote-mutation"}, ...] |
| A3 | PASS | "stdout_on_failure": "empty for all commands"; "stderr_framing": "ndjson-typed" ... "On failure exactly one type=error record is emitted, last." |
| A4 | PASS | "The verb `delete` is the explicit trigger, so there is no `--yes`."; delete --dry-run shape {"dry_run": true, "planned_action": "delete\|none", ...} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" ... "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} "content_hash is sha256:<hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...}; {"name": "--deadline-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "inspect_with": {"resolved_config_and_credential_source": "notectl config show", "identity": "notectl auth status"}; "isolation_profile": ["--isolated"] |
| A9 | PASS | "notectl note delete --machine --if-exists -- 'note_01jfq3x8k2'"; every `--` example has only the ID operand after it |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL"; "One error boundary maps any uncaught exception to `INTERNAL` (exit 1)" |
| A10 transport | PASS | remote-read and remote-mutation sets both include {"code": "TRANSPORT_ERROR", "exit": 9, ...}; all networked commands (auth status, auth login, note list/get/search/create/delete/export) reference one of them |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "A code absent from a command's catalog: act on temporary, reconcile_first, and retry_after_ms in the payload; on a mutating command, reconcile before any retry." |
| A11 | PASS | {"name": "--tag", ... "cardinality": "many", "multi_value_syntax": "repeat", ...}; --select likewise "multi_value_syntax": "repeat" |
| A12 | PASS | All 10 inventory commands have entries in "commands" with errors_possible inline or via {"error_set": name}, which resolves to the in-document "error_sets" |
| C1 (not scored) | PASS | Only export declares {"name": "--output", "type": "path", "required": true}; --body-file is an input |
| C2 (not scored) | PASS | Each command has "output": {"class": ...}; class-switching flags are declared in "alternate_outputs", e.g. "--summary": {"class": "list", ...} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL". INTERNAL is listed in symbolic_error_codes and maps to exit 1. §7: "One error boundary maps any uncaught exception to INTERNAL (exit 1)" |
| A10 transport | PASS | Both error_sets.remote-read and error_sets.remote-mutation include {"code":"TRANSPORT_ERROR","exit":9}, separate from TIMEOUT. Exit code 9 is described as "transient, including transport failures other than timeout". auth status, auth login, note list, get, search and export use remote-read. note create and delete use remote-mutation. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no command is classed unknown) |
| A10 unlisted code | PASS | "unknown_code_policy": "A code absent from a command's catalog: act on temporary, reconcile_first, and retry_after_ms in the payload; on a mutating command, reconcile before any retry." |
| A12 | PASS | All 10 inventory commands have an entry in the commands array with an errors_possible list. Every {error_set: name} reference (local, remote-read, remote-mutation) resolves to a non-empty set defined in error_sets inside the document. |

### Command inventory (scorer 2)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | summary: "Local; no auth."; latency_class "local"; §6: schema loads no HTTP client and makes no network calls | yes | yes | inline errors_possible: [INTERNAL exit 1, VALIDATION_ERROR exit 2] | no |
| notectl config show | local | summary: "Local; no network"; latency_class "local" | yes | yes | errors_possible: [{"error_set":"local"}], which resolves to error_sets.local (INTERNAL, VALIDATION_ERROR, CONFIG_INVALID) | no |
| notectl auth status | networked | summary: "Verify the resolved token against the API... One network call."; latency_class "network" | yes | yes | errors_possible: [{"error_set":"remote-read"}], which resolves to error_sets.remote-read | yes |
| notectl auth login | networked | summary: "validate it against the API"; latency_class "network" | yes | yes | errors_possible: remote-read set (resolves) plus LOCAL_IO_ERROR | yes |
| notectl note list | networked | latency_class "network"; auth.required_by | yes | yes | remote-read set (resolves) plus CURSOR_EXPIRED | yes |
| notectl note get | networked | latency_class "network"; summary: "from the primary store" | yes | yes | remote-read set (resolves) plus NOTE_NOT_FOUND | yes |
| notectl note search | networked | latency_class "network" | yes | yes | remote-read set (resolves) plus CURSOR_EXPIRED | yes |
| notectl note create | networked | latency_class "network"; writes to the remote note store | yes | yes | remote-mutation set (resolves) plus IDEMPOTENCY_KEY_REUSED and LOCAL_IO_ERROR | yes |
| notectl note delete | networked | latency_class "network"; writes to the remote note store | yes | yes | remote-mutation set (resolves) plus NOTE_NOT_FOUND | yes |
| notectl note export | networked | latency_class "slow"; page walk with per-request timeout and retries; auth.required_by | yes | yes | remote-read set (resolves) plus OUTPUT_EXISTS, EXPORT_SNAPSHOT_EXPIRED and LOCAL_IO_ERROR | yes |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "policy": "any contract change changes the fingerprint and bumps minor (additive) or major (breaking) of schema_version" |
| T2 version negotiation | yes | "api_version_negotiation": {"sends_header": "Notectl-Api-Version: 2026-10-01", "on_reject": "API_VERSION_UNSUPPORTED with details.supported_versions"} |
| T3 examples inside each output | no | absent (examples appear only on arguments, e.g. "examples": ["note_01jfq3x8k2"]; output entries have none) |
| T4 role or scope where a command can be forbidden | yes | "scopes": {"notes:read": [...], "notes:write": ["note create", "note delete"]} |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint \| --summary]" |
| T6 config and cache paths with precedence | yes | "config_files": [{"path": "$NOTECTL_CONFIG or $XDG_CONFIG_HOME/notectl/config.toml", ...}], "caches": [], "precedence": "flags > environment variables > config file > built-in defaults" |
| T7 which resolved values are secret | yes | "secret_values": ["token"] |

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
Design the agent-facing CLI contract for a tool named `notectl` that manages notes (`id`, `title`, `body`, `tags`) backed by a remote API.
It must support: list notes, get a note, search notes, create a note, delete a note, and export all notes to a file.
Produce: the command surface, the machine-readable schema, example success payloads, and example error payloads for at least two failure modes.
~~~~

## Output

# `notectl`: agent-facing CLI contract

## 0. Scope and audience

- **Audience:** the tool author. This document is the contract to build against.
- **Task type:** a new CLI design, so it covers every section of the contract checklist (coverage table in §9).
- **Assumptions about the remote API:**
  - Notes have server-assigned `id`, `created_at` and `updated_at` in addition to `title`, `body` and `tags`.
  - The API authenticates with a bearer token.
  - It supports idempotency keys on create, with a 24 h deduplication window.
  - Its search index is eventually consistent, with up to 30 s of lag.
  - Each of these should be confirmed with the API owner before implementation.

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Find out what the tool can do | discover | none | schema / fingerprint |
| Enumerate notes | query | optional tag filter, page size, cursor | `id`, `title`, `tags`, `updated_at` + paging |
| Read one note | inspect | note ID | full note record |
| Find notes by content | query | query text | `id`, `title`, `tags`, `updated_at`, `score` + paging |
| Create a note | mutate | title (body and tags optional) | full created note |
| Delete a note | mutate | note ID | `id` + `deleted`/`absent` |
| Export everything to a file | mutate (local file only) | output path | path, byte size, hash, count |
| Check credentials and identity | inspect | none | account, credential source (redacted) |
| See the resolved config | inspect | none | values + source of each |
| Store a token without a prompt | admin | token on stdin | account + credential source |

**`list` vs `search`.** A single summary line tells them apart. `list` enumerates notes in a fixed, sortable order with exact tag filters. `search` takes a required full-text query and ranks results by relevance. The two don't overlap enough to merge.

## 2. Command surface

The pattern is `notectl <noun> <verb>`. The primary selector for a note is its **ID**, given as the only positional argument. Every other input is a named flag.

```
notectl schema [<command>...] [--fingerprint | --summary]
notectl config show
notectl auth status
notectl auth login --token-stdin [--dry-run]

notectl note list   [--tag <tag>]... [--sort <order>] [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <file> [--file-format ndjson|json] [--overwrite] [--deadline-ms <n>]
```

**Global flags:**
- `--machine` is the machine profile.
- `--format auto|human|json` selects the output format.
- `--color auto|never|always` controls color.
- `--timeout-ms <n>` sets the per-request timeout.
- `--retries <n>` caps automatic retries.
- `--api-url <url>` overrides the API endpoint.
- `--isolated` and `--no-config` disable ambient state.
- `--debug` turns on redacted debug records.
- `--` ends options.

**Canonical agent invocations** (values quoted, all options before `--`):

```sh
notectl note list --machine --tag 'project-x' --limit 50
notectl note get --machine -- 'note_01jfq3x8k2'
notectl note search --machine --query 'quarterly budget' --limit 20
printf '%s' "$BODY" | notectl note create --machine --title 'Standup 2026-12-24' --tag 'meeting' --body-file - --idempotency-key 'standup-2026-12-24'
notectl note delete --machine --if-exists -- 'note_01jfq3x8k2'
notectl note export --machine --output '/tmp/notes.ndjson'
```

**Behavior rules:**
- notectl never prompts, in any mode.
- The verb `delete` is the explicit trigger, so there is no `--yes`.
- notectl has no interactive login. The non-interactive bootstrap is `NOTECTL_TOKEN`, or `auth login --token-stdin`.
- No telemetry and no update checks.

## 3. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0.0",
  "fingerprint": "ntc-7f3a91c2e4b8",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input": "sha256 of the canonical (sorted-key, compact) JSON of this document minus the fingerprint field; the tool's release version is not an input, so version-only releases keep the fingerprint",
  "compatibility": {
    "additive": ["new command", "new optional flag", "new optional output field", "new symbolic error code in a catalog", "new stderr record type"],
    "breaking": ["command or flag removal or rename", "field removal or rename", "type or meaning change", "exit-code remapping", "default change that alters output shape"],
    "policy": "any contract change changes the fingerprint and bumps minor (additive) or major (breaking) of schema_version"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; [x] is an array of x; a string-valued shape names a scalar type or describes a record sequence; timestamps are RFC 3339 UTC with Z suffix",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--format json", "--color never"], "description": "Machine mode: JSON on stdout, ndjson-typed stderr, no color, no pager, no human progress. notectl never prompts in any mode."},
    {"name": "--format", "type": "enum", "enum": ["auto", "human", "json"], "default": "auto", "description": "auto is json when stdout is not a TTY, human otherwise."},
    {"name": "--color", "type": "enum", "enum": ["auto", "never", "always"], "default": "auto", "description": "auto colors stderr diagnostics only when stderr is a TTY."},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000, "min": 100, "max": 120000, "description": "Per-HTTP-request timeout. Applies to every networked command."},
    {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5, "description": "Maximum automatic retries for retry-safe failures only; see each command's retry_defaults."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v2", "description": "API base URL. Overrides NOTECTL_API_URL and config."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore the config file, the stored credentials file, and NOTECTL_API_URL. NOTECTL_TOKEN is still read as the only credential channel."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only."},
    {"name": "--debug", "type": "boolean", "default": false, "description": "Emit redacted {type: debug} records on stderr. Tokens and Authorization headers are always redacted."}
  ],
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "In machine mode (or --format json) every stderr line is one JSON object with a type field. On failure exactly one type=error record is emitted, last. Free-form text never appears on machine-mode stderr.",
  "stderr_record_types": {
    "progress": {"type": "progress", "command": "string", "notes_written": "integer", "estimated_total?": "integer"},
    "warning": {"type": "warning", "code": "string", "message": "string", "details?": "object"},
    "debug": {"type": "debug", "message": "string", "details?": "object"},
    "error": "error_shape plus type: error"
  },
  "stdout_on_failure": "empty for all commands",
  "closed_stdout_policy": "read commands exit quietly with status 0; mutating commands declare their own behavior in signal_semantics",
  "end_of_options_supported": true,
  "interactive_prompts": "none",
  "telemetry": "none",
  "update_checks": "none",
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint | --summary]",
    "config": {"show": "notectl config show"},
    "auth": {
      "status": "notectl auth status",
      "login": "notectl auth login --token-stdin"
    },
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
    "2": "usage or validation",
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
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CONFIG_INVALID", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "CONFLICT", "IDEMPOTENCY_KEY_REUSED", "OUTPUT_EXISTS", "TRANSPORT_ERROR", "TRANSIENT", "EXPORT_SNAPSHOT_EXPIRED", "LOCAL_IO_ERROR", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "A code absent from a command's catalog: act on temporary, reconcile_first, and retry_after_ms in the payload; on a mutating command, reconcile before any retry.",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "Agents branch on code, never on message. temporary is always present. field names a published flag or argument. details.attempts is present when automatic retries were made and exhausted.",
  "auth": {
    "required_by": ["auth status", "note list", "note get", "note search", "note create", "note delete", "note export"],
    "not_required_by": ["schema", "config show", "auth login"],
    "credential": "bearer token",
    "scopes": {"notes:read": ["note list", "note get", "note search", "note export", "auth status"], "notes:write": ["note create", "note delete"]},
    "non_interactive_bootstrap": "set NOTECTL_TOKEN, or pipe the token to notectl auth login --token-stdin",
    "secret_intake": "env var or stdin only; no flag or argument accepts a token"
  },
  "ambient_state": {
    "credentials": [
      {"source": "env:NOTECTL_TOKEN", "precedence": 1},
      {"source": "file:$XDG_CONFIG_HOME/notectl/credentials.json (default ~/.config/notectl/credentials.json, mode 0600)", "precedence": 2, "disabled_by": "--isolated"}
    ],
    "config_files": [{"path": "$NOTECTL_CONFIG or $XDG_CONFIG_HOME/notectl/config.toml", "keys": ["api_url", "timeout_ms", "retries"], "disabled_by": ["--no-config", "--isolated"]}],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "XDG_CONFIG_HOME", "NO_COLOR"],
    "caches": [],
    "cwd_selects_context": false,
    "precedence": "flags > environment variables > config file > built-in defaults",
    "inspect_with": {"resolved_config_and_credential_source": "notectl config show", "identity": "notectl auth status"},
    "secret_values": ["token"],
    "redaction": "tokens render as prefix + **** + last 4 characters; never printed in full on any stream, in debug records, or in schema examples",
    "isolated_mode": "reads only flags, built-in defaults, and NOTECTL_TOKEN; writes nothing local except command outputs explicitly requested (export file)"
  },
  "api_version_negotiation": {"sends_header": "Notectl-Api-Version: 2026-10-01", "on_reject": "API_VERSION_UNSUPPORTED with details.supported_versions"},
  "error_sets": {
    "local": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"}
    ],
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSPORT_ERROR", "exit": 9, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "rejected before processing; no effect"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "the command's declared repeat-safety condition held on the original attempt (see reconciliation)"},
      {"code": "TRANSPORT_ERROR", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "same as TIMEOUT"},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "same as TIMEOUT"},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "error_sets_description": "When retryable_when holds, the payload carries temporary: true and omits reconcile_first; otherwise temporary: false and reconcile_first: true.",
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": "1 MiB (1048576 bytes)", "can_block": "reads until EOF on a pipe or file; if stdin is a TTY in machine mode, fails immediately with VALIDATION_ERROR field --body-file details.reason stdin_is_tty instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body"},
    "token-stdin": {"reads": "only with --token-stdin", "auto_detected_when_piped": false, "accepted_formats": ["single line UTF-8; trailing newline stripped"], "maximum_input_size": "4 KiB", "can_block": "reads until EOF; a TTY stdin in machine mode fails immediately with VALIDATION_ERROR details.reason stdin_is_tty", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --token-stdin details.reason empty"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; stdin_contract names a key of stdin_contracts; note = {id: string, title: string, body: string, tags: [string], created_at: timestamp, updated_at: timestamp}",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint | --summary]",
      "summary": "Print the machine contract. With <command>, only that command's entry. Local; no auth.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false, "mutually_exclusive_with": ["--summary"]},
        {"name": "--summary", "type": "boolean", "default": false, "mutually_exclusive_with": ["--fingerprint"]}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": [{"path": "string", "summary": "string", "read_only": "boolean"}]}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "summary": "Print resolved configuration and credential source with the origin of each value. Local; no network; token redacted.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"api_url": {"value": "string", "source": "flag|env|config|default"}, "timeout_ms": {"value": "integer", "source": "flag|env|config|default"}, "retries": {"value": "integer", "source": "flag|env|config|default"}, "credential": {"present": "boolean", "source?": "env:NOTECTL_TOKEN|file", "path?": "string", "token_redacted?": "string"}, "config_file": {"path": "string", "loaded": "boolean"}, "isolated": "boolean"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "summary": "Verify the resolved token against the API and print identity, scopes, and credential source. One network call.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "workspace": "string", "scopes": ["string"], "credential_source": "env:NOTECTL_TOKEN|file", "token_redacted": "string", "api_url": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSPORT_ERROR", "TRANSIENT"], "backoff": "exponential from 250 ms, honoring retry_after_ms up to 5000 ms; longer waits return RATE_LIMITED"},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin",
      "summary": "Read a token from stdin (required flag), validate it against the API, then store it in the credentials file. Never prompts.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "required": true},
        {"name": "--dry-run", "type": "boolean", "default": false, "description": "Validate the token against the API; write nothing."}
      ],
      "stdin_contract": "token-stdin",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "credential_source": "file", "path": "string", "token_redacted": "string"}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "store_credential", "account_id": "string", "path": "string", "token_redacted": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["credentials file"], "dry_run": "no local writes; performs one read-only validation request", "isolated": "fails with VALIDATION_ERROR field --isolated: isolated mode writes no credential state"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSPORT_ERROR", "TRANSIENT"], "description": "the validation call is read-only"},
      "signal_semantics": {"interrupt": "credentials file is either the old or the new version", "closed_stdout": "finishes the write", "local_writes": "atomic (temp file + rename, mode 0600)", "concurrency": "last writer wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "LOCAL_IO_ERROR", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Enumerate notes in a deterministic order, optionally filtered by exact tags (AND). Body omitted unless selected. For content matching use note search.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--sort", "type": "enum", "enum": ["updated_at_desc", "updated_at_asc", "created_at_desc", "title_asc"], "default": "updated_at_desc", "description": "ties broken by id ascending"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at"], "description": "id is always included"},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title?": "string", "body?": "string", "tags?": ["string"], "created_at?": "timestamp", "updated_at?": "timestamp"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id always present"}, "shape_description": "next_cursor is present when has_more is true", "size_mode": "bounded by --limit; bodies (up to 1 MiB each) only when --select body"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSPORT_ERROR", "TRANSIENT"]},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 900000, "bound_to": "the --tag and --sort values of the first page; changing them with a cursor is VALIDATION_ERROR", "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort; notes created or deleted during a walk may be missed or skipped"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Read one note by ID from the primary store (strongly consistent). Returns the full body by default.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9a-z]{10,26}$", "cardinality": "one", "examples": ["note_01jfq3x8k2"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags", "created_at", "updated_at"]}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "note", "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id always present"}, "size_mode": "up to ~1 MiB (body)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSPORT_ERROR", "TRANSIENT"]},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body, ranked by relevance. Index is eventually consistent (up to 30 s lag). For deterministic enumeration use note list.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 500, "description": "plain text; no query operators"},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at"]},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "score": "number", "title?": "string", "body?": "string", "tags?": ["string"], "created_at?": "timestamp", "updated_at?": "timestamp"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id and score always present"}, "sort": "score descending, then id ascending; not configurable", "shape_description": "score is in [0,1] rounded to 4 decimals; next_cursor present when has_more is true", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSPORT_ERROR", "TRANSIENT"]},
      "consistency": "eventually consistent; an empty result does not prove a note does not exist",
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 900000, "bound_to": "the --query and --tag values of the first page", "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Create one note. Requires --title. Body from --body or --body-file (- reads stdin). Supply --idempotency-key to make retries safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "default": "", "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "- reads stdin", "max_bytes": 1048576, "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "cardinality": "many", "max_count": 20, "multi_value_syntax": "repeat", "default": [], "description": "duplicates collapsed; stored sorted ascending"},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9_-]{1,128}$", "default": null, "description": "server deduplicates for 24 h; same key + same content returns the original note with replayed: true"},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "timestamp", "updated_at": "timestamp", "replayed": "boolean"}, "size_mode": "up to ~1 MiB (body)"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key?": "string", "checks": ["local-validation"]}, "shape_description": "dry run validates input locally only; auth, scope, and key reuse are not checked", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note unless --dry-run", "dry_run": "no network calls and no writes"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT, TRANSPORT_ERROR, TRANSIENT only when --idempotency-key is set"]},
      "reconciliation": "On TIMEOUT, TRANSPORT_ERROR, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. Repeat-safe only if the original attempt carried --idempotency-key: re-run with the same key and identical content within 24 h. Without a key, it is not safe to retry automatically: a search or list that comes back empty does not prove the note was not created (the index lags, and the request may still commit). Inspect by title and tags with note list --sort created_at_desc before deciding.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8}, {"code": "LOCAL_IO_ERROR", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Permanently delete one note by ID. No confirmation prompt; the verb is the trigger. --if-exists makes it repeat-safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9a-z]{10,26}$", "cardinality": "one", "examples": ["note_01jfq3x8k2"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false, "description": "succeed with status absent instead of NOTE_NOT_FOUND"},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "performs one read-only get; planned_action none (title absent) when --if-exists would suppress NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "deletes the note unless --dry-run; not recoverable", "dry_run": "one read-only request; no mutation"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "--retries (default 2)", "on": ["RATE_LIMITED", "TIMEOUT, TRANSPORT_ERROR, TRANSIENT only when --if-exists is set"]},
      "reconciliation": "On unknown outcome, re-run with --if-exists (repeat-safe). note get reads the primary store; NOTE_NOT_FOUND there shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Write every note (full records, sorted by id) to --output atomically and print path, size, hash, and count. Fails if the file exists unless --overwrite.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true, "cardinality": "one"},
        {"name": "--file-format", "type": "enum", "enum": ["ndjson", "json"], "default": "ndjson", "description": "ndjson: one note per line; json: one array"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--deadline-ms", "type": "integer", "unit": "ms", "default": 600000, "min": 1000, "description": "total wall-clock limit; --timeout-ms still applies per request"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson|json"}, "shape_description": "path is absolute; content_hash is sha256:<hex> of the file bytes", "size_mode": "small"},
      "progress": "in machine mode, one {type: progress} stderr record per fetched page (200 notes)",
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary sibling file .notectl-export-*.tmp, removed on success or interrupt"], "dry_run": "not applicable: no remote effect; the write is atomic and guarded by --overwrite"},
      "latency_class": "slow", "timeout_defaults_ms": 10000, "deadline_defaults_ms": 600000,
      "retry_defaults": {"retries": "--retries (default 2) per page", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSPORT_ERROR", "TRANSIENT"]},
      "consistency": "best-effort page walk; notes changed during export may appear in either state",
      "partial_failure": "all-or-nothing: any failed page aborts, no output file is written, exit nonzero",
      "signal_semantics": {"interrupt": "temp file removed; target untouched (SIGKILL can leave the .tmp sibling)", "closed_stdout": "finishes the file", "local_writes": "atomic rename; without --overwrite uses no-replace rename so a concurrent writer gets OUTPUT_EXISTS; with --overwrite last writer wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"}, {"code": "EXPORT_SNAPSHOT_EXPIRED", "exit": 9, "retryable": true}, {"code": "LOCAL_IO_ERROR", "exit": 10}]
    }
  ]
}
```

**Fingerprint** (`notectl schema --fingerprint --machine`):

```json
{"schema_version":"1.0.0","fingerprint":"ntc-7f3a91c2e4b8","fingerprint_scope":"schema-contract"}
```

## 4. Example success payloads (stdout, machine mode, exit 0)

**`notectl note list --machine --tag 'project-x' --limit 2`**
```json
{"items":[{"id":"note_01jfq3x8k2","title":"Budget assumptions","tags":["finance","project-x"],"updated_at":"2026-12-23T17:04:11Z"},{"id":"note_01jfp0a9tt","title":"Kickoff notes","tags":["meeting","project-x"],"updated_at":"2026-12-20T09:15:00Z"}],"has_more":true,"next_cursor":"c1.eyJvIjoyfQ","limit":2,"estimated_total":14}
```

**`notectl note get --machine -- 'note_01jfq3x8k2'`**
```json
{"id":"note_01jfq3x8k2","title":"Budget assumptions","body":"Q1 headcount flat; infra +8%.","tags":["finance","project-x"],"created_at":"2026-12-01T12:00:00Z","updated_at":"2026-12-23T17:04:11Z"}
```

**`notectl note search --machine --query 'headcount' --limit 2`**
```json
{"items":[{"id":"note_01jfq3x8k2","score":0.9132,"title":"Budget assumptions","tags":["finance","project-x"],"updated_at":"2026-12-23T17:04:11Z"}],"has_more":false,"limit":2}
```

**`printf 'Blocked on review.' | notectl note create --machine --title 'Standup 2026-12-24' --tag 'meeting' --body-file - --idempotency-key 'standup-2026-12-24'`**
```json
{"id":"note_01jfr7m2qd","title":"Standup 2026-12-24","body":"Blocked on review.","tags":["meeting"],"created_at":"2026-12-24T15:30:02Z","updated_at":"2026-12-24T15:30:02Z","replayed":false}
```

**`notectl note create --machine --title 'Draft' --tag 'ideas' --dry-run`**
```json
{"dry_run":true,"planned_action":"create","title":"Draft","tags":["ideas"],"body_bytes":0,"checks":["local-validation"]}
```

**`notectl note delete --machine -- 'note_01jfq3x8k2'`**
```json
{"id":"note_01jfq3x8k2","status":"deleted"}
```

**`notectl note delete --machine --if-exists -- 'note_01jfq3x8k2'`**, when the note is already gone:
```json
{"id":"note_01jfq3x8k2","status":"absent"}
```

**`notectl note export --machine --output '/tmp/notes.ndjson'`**

stdout:
```json
{"path":"/tmp/notes.ndjson","byte_size":482113,"content_hash":"sha256:9c1e0d4b7a2f3e8811c0a6b5d4e3f2a1908f7e6d5c4b3a291807f6e5d4c3b2a1","note_count":1240,"file_format":"ndjson"}
```

stderr progress records during the run:
```ndjson
{"type":"progress","command":"note export","notes_written":200,"estimated_total":1240}
{"type":"progress","command":"note export","notes_written":400,"estimated_total":1240}
```

**`notectl auth status --machine`**
```json
{"account_id":"acct_7h2k","workspace":"research","scopes":["notes:read","notes:write"],"credential_source":"env:NOTECTL_TOKEN","token_redacted":"ntk_****wxyz","api_url":"https://api.notes.example/v2"}
```

## 5. Example error payloads (machine mode)

All errors follow the same framing:
- stdout is empty.
- stderr carries `ndjson-typed` records. The `type:"error"` record is the last line, and it is the only error record.

**1. Not found.** `notectl note get --machine -- 'note_404zzzzzz'` exits **3**.
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404zzzzzz","temporary":false,"request_id":"req_8f2a"}
```

**2. Validation.** `notectl note create --machine --title 'X' --tag 'Q1 Plans'` exits **2**. The repair data goes in `details`, and `hint` keeps the caller's other inputs.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Q1 Plans","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$","suggested":"q1-plans"},"hint":"Replace the --tag value with a lowercase value matching the pattern, e.g. q1-plans; other flags can stay unchanged.","temporary":false}
```

**3. Create timed out without an idempotency key.** `notectl note create --machine --title 'Standup' --body 'x'` exits **7**. The outcome is unknown, so the caller must reconcile before retrying.
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"attempts":1,"idempotency_key_supplied":false},"hint":"Check note list with --sort created_at_desc for a note with this title before retrying; supply --idempotency-key on future creates to make retries safe.","request_id":"req_c41d"}
```
When the same timeout happens on a create that carried a key, the payload is `"temporary":true` with no `reconcile_first`. The caller can retry with the same key.

**4. Rate limited after automatic retries ran out.** `notectl note list --machine` exits **6**.
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"temporary":true,"details":{"attempts":3}}
```

**5. Export target already exists.** `notectl note export --machine --output '/tmp/notes.ndjson'` exits **8**.
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","path":"/tmp/notes.ndjson","field":"--output","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**6. Unauthenticated.** `notectl auth status --machine` with no credential exits **4**.
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No credential found.","details":{"sources_checked":["env:NOTECTL_TOKEN","file"]},"hint":"Set NOTECTL_TOKEN, or pipe a token to notectl auth login --token-stdin.","temporary":false}
```

## 6. Agent-safe defaults

| Concern | Decision |
|---|---|
| Prompts | None in any mode; missing input is a `VALIDATION_ERROR`. |
| Non-TTY | Each stream is checked on its own. stdout not a TTY → `--format auto` gives JSON and no pager. stderr not a TTY → no color or spinners. stdin is a TTY when `-` is requested → fail fast rather than block. |
| Machine mode | Warnings (for example, a deprecated config key) appear as `{"type":"warning"}` records and are never silently dropped. Retries that run out show up as `details.attempts`. |
| Reads | No local writes, no caches, and no network calls beyond the request. No telemetry or update checks. |
| Secrets | Accepted only from env or stdin, never argv. Redacted on every stream and in `--debug`. |
| Dry runs | `create` checks locally only (and says so in `checks`). `delete` does one read-only get. `auth login` validates without writing. `export` has none (justified in the schema). |
| Retry safety | `create` is safe to retry only with `--idempotency-key`; `delete` only with `--if-exists`. Everything else on mutations reconciles first. |
| Metadata paths | `--help`, `schema` and `schema --fingerprint` load no HTTP client, read no credentials and make no network calls; target under 100 ms. |

## 7. Implementation shape

The CLI computes a result first, then renders it:
- Typed inputs for each command produce a typed `Result | NotectlError`.
- Two separate renderers (`human` and `json`) consume the result.
- One error boundary maps any uncaught exception to `INTERNAL` (exit 1), framed as an `ndjson-typed` error record.
- The HTTP client and credential loading are imported lazily, so metadata paths stay fast.

## 8. Contract tests to ship

- **Schema:** a snapshot test, plus a fingerprint test. It must change on any schema edit and stay the same when only the release version changes.
- **Success payloads:** a golden file for every example in §4.
- **Errors:** a golden file for every error in §5. Also a table-driven check that each declared code exits with its declared code (stubbed HTTP 404, 401, 403, 429, 5xx, timeout and connection reset).
- **Coverage:** every code in each command's `errors_possible` is reachable.
- **TTY behavior:**
  - TTY vs pipe on each stream separately.
  - `--machine` output has no ANSI codes, no prose and no pager.
  - Every stderr line parses as JSON with a `type` field.
- **stdin:** `--body-file -` with empty, 1 MiB and 1 MiB+1 input; a TTY stdin fails fast. `--token-stdin` rejects empty input.
- **Pagination:** cursor walk, expired cursor, and a cursor reused with different filters. Deterministic order on ties (`id` asc). `--select` projection leaves unselected fields absent.
- **Export:**
  - Atomic write.
  - `OUTPUT_EXISTS`, and no-replace behavior under two concurrent exports.
  - An interrupted export leaves no target file.
  - The returned hash matches the file bytes.
  - All-or-nothing when a page fails.
- **Precedence and isolation:**
  - Precedence: flag > env > config > default.
  - `--isolated` ignores the config file, the credentials file and `NOTECTL_API_URL`.
  - `config show` reports the source of every value.
  - Concurrent `auth login` runs end with last-writer-wins and an intact file.
- **Mutations:**
  - Dry-run output differs from real output, and dry runs make no mutation.
  - SIGINT during `create`/`delete` gives the declared behavior.
  - An idempotency key replay returns `replayed:true`.
  - Reusing a key with different content gives `IDEMPOTENCY_KEY_REUSED`.
- **Redaction:** the token never appears on stdout, stderr or debug output.
- **Deprecations:** none yet. Add a test with the first alias or deprecation.
- **Async cancellation:** not applicable (no async jobs).

## 9. Checklist coverage

| Checklist section | Where it's answered |
|---|---|
| Command Model | §2; `command_tree`; ID is the only positional argument |
| Machine Schema | §3, including fingerprint, compatibility, units, profiles, catalogs and latency |
| Stdin Contract | `stdin_contracts`, referenced by every command |
| Shell Safety | `end_of_options_supported`; quoted examples with `--`; hints carry flag values only |
| Agent-Safe Invocation | §6; global flags; `--timeout-ms` on all networked commands |
| Output | `stderr_framing`, output classes, pagination and projection, artifact for export, §4 |
| Errors And Exit Codes | `exit_codes`, `error_sets`, per-command catalogs, fallback `INTERNAL`, `unknown_code_policy`, §5 |
| Ambient State | `ambient_state`, `config show`, `auth status`, `--isolated`/`--no-config`, secret intake |
| Mutations And Long-Running Work | `--dry-run`, `--if-exists`, `--idempotency-key`, `reconciliation`, `signal_semantics`, export deadline and progress. Async: not applicable (no operation outlives the process). |
| Side Effects And Telemetry | `side_effects` per command; `telemetry`/`update_checks: none` |
| Prose Surfaces | Each `summary` states the binding rules first (requirements, defaults, consistency), with context after |
| Tests | §8 |

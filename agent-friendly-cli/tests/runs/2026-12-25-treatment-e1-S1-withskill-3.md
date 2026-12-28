# 2026-12-25 example elision, treatment, scenario 1, with-skill arm 3

- **Date:** 2026-12-25
- **Set:** treatment, batch 1 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `856fc69`, the treatment after its review and fix round; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,394
- **Tokens:** 102,225 total (input, cache writes, cache reads, and output summed over 5 turns), of which 31,577 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `1df2e1f132c2bd4040f195a658c27aff2ee2c90a6305f00984b69fc7a71437e6`
- **Transcript sha256:** `4f15fc18977f56b063ef89f279acce7d42133fb8bcc310336e57c1de8a8b3f41`
- **Blind id:** k414
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "summary": "Read-only, local, no auth." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "VALIDATION_ERROR", "exit": 2, "field": "command"}] plus global_errors | no |
| notectl auth login | networked | "verified against the API before writing" / "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}]; remote-read resolves in error_sets | yes |
| notectl auth status | networked | "Read-only, network." / "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| notectl config show | local | "Read-only, local, no auth." / "latency_class": "local" | yes | yes | "errors_possible": [] together with "every command can also return global_errors" (INTERNAL, CONFIG_INVALID), so the list resolves inside the deliverable | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", ...}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", ...}] | yes |
| notectl note create | networked | "Mutates remote store." / "latency_class": "network" | yes | yes | remote-mutation-base + {"code": "TIMEOUT"...} + {"code": "TRANSIENT", "exit": 9, ...} + IDEMPOTENCY_KEY_MISMATCH | yes |
| notectl note delete | networked | "Mutates remote store." / "latency_class": "network" | yes | yes | remote-mutation-base + NOTE_NOT_FOUND + TIMEOUT + {"code": "TRANSIENT", "exit": 9, "retryable": true, "description": "retry with --if-exists"} | yes |
| notectl note export | networked | "Reads every note" / "latency_class": "slow" / retry on TRANSIENT per page request | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS"...}, {"code": "OUTPUT_WRITE_FAILED"...}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording carried the 2026-12-25 clarification.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"]; global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": ["INTERNAL", ...]; note delete "errors_possible": [{"error_set": "remote-mutation-base"}, {"code": "NOTE_NOT_FOUND", "exit": 3, ...}] |
| A3 | PASS | "stderr_framing": "ndjson-typed" ... "on failure exactly one type=error record is emitted and it is the last line; stdout is empty on failure for every command" |
| A4 | PASS | delete flags include {"name": "--dry-run"}; example output {"dry_run": true, "planned_action": "delete", "id": "note_01JF8Z3K6T2Q9X4M7B5N0C1D2E", ...} |
| A5 | PASS | "shape": {"items": ["@NoteSummary"], "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} "content_hash is sha256:<hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "inspect_resolved_state": ["notectl config show", "notectl auth status"]; "disable_with": "--isolated"; "cache": {"reads": false, "writes": false} |
| A9 | PASS | "notectl note get --select title --select tags --machine -- note_01JF8Z3K6T2Q9X4M7B5N0C1D2E" (every use of -- has only the id operand after it) |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | remote-read includes {"code": "TRANSIENT", "exit": 9, "retryable": true} (auth login, auth status, list, get, search, export); create and delete add TRANSIENT inline; exit 9 = "transient, including transport failures other than timeout" |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "a code absent from a command's catalog: act on temporary and reconcile_first in the payload; on a mutating command reconcile first" |
| A11 | PASS | {"name": "--tag", ..., "cardinality": "zero-or-more", "multi_value_syntax": "repeat"}; --select likewise "multi_value_syntax": "repeat" |
| A12 | PASS | All 10 inventory commands have a commands[] entry with errors_possible. Shared error_set references resolve in "error_sets". config show has "errors_possible": [], and the declared rule "every command can also return global_errors" fills it, so I did not count it as an empty placeholder (a borderline call). |
| C1 (not scored) | PASS | "only `export` takes `--output`"; no other command declares --output |
| C2 (not scored) | PASS | each command declares "output": {"class": ...}; switching flags declared under "alternate_outputs", e.g. "--summary": {"class": "list", ...} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL". INTERNAL is in symbolic_error_codes and global_errors (exit 1). §7 also says 'with the fallback code INTERNAL'. |
| A10 transport | PASS | TRANSIENT (exit 9: 'transient, including transport failures other than timeout') is in error_sets.remote-read, which auth login, auth status, note list, note get, note search and note export use. note create and note delete list TRANSIENT exit 9 directly, alongside remote-mutation-base. Every networked command has it. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; schema and config show are explicitly local) |
| A10 unlisted code | PASS | "unknown_code_policy": "a code absent from a command's catalog: act on temporary and reconcile_first in the payload; on a mutating command reconcile first". error_shape makes temporary required. |
| A12 | PASS | All 10 inventory commands have a commands[] schema entry with errors_possible. The error_set references (remote-read, remote-mutation-base) resolve in error_sets. global_errors applies to every command per shared_definitions_description. config show's errors_possible is [], but the global_errors reference resolves, so it is not a dangling or placeholder entry. |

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

**Audience and task:** this is a new design for the tool author. It covers the command surface, the schema, payloads, and how each part of the contract checklist is met.

**Assumptions about the remote API** (check these before implementing):
- It accepts an `Idempotency-Key` header on create and remembers keys for 24 hours.
- It returns `Retry-After` on HTTP 429.
- Lists use opaque cursors that last 10 minutes.
- It supports a `Notectl-Api-Version` request header.

If the API doesn't support idempotency keys, `note create` cannot be retried safely, and the `reconciliation` field below must say so.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | none | schema, or the fingerprint alone |
| List notes | query | optional tag filter and cursor | note summaries (`id`, `title`, `tags`, timestamps) and a cursor |
| Get a note | inspect | `id` | the full note, or only the selected fields |
| Search notes | query | query text | ranked summaries with `score` and a cursor |
| Create a note | mutate | `title`, plus optional body and tags | `id` and the idempotency key |
| Delete a note | mutate | `id` | `id` and `deleted` or `absent` |
| Export all notes | mutate (local file) | output path | path, byte size, hash, note count |
| Bootstrap and inspect credentials and config | admin | token on stdin | identity, plus the resolved state and where each value came from |

**How `list` and `search` differ:** `list` takes no free text, filters only by tag, and uses a fixed sort order. `search` requires `--query` and sorts by relevance. An agent can tell them apart by required inputs alone, so they stay separate commands.

---

## 2. Command surface

The pattern is `notectl <noun> <verb>`. Notes are selected by one positional `<id>`; search takes the named flag `--query`. `--` ends option parsing on every command.

```
notectl schema [<command>...] [--fingerprint | --summary]
notectl auth login --token-stdin [--dry-run]
notectl auth status
notectl config show
notectl note list   [--tag <tag>]... [--sort <order>] [--limit <n>] [--cursor <c>]
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <file> [--file-format json|ndjson] [--overwrite]
```

**Global flags:**
- `--machine` is the machine profile. It implies `--json`, `--no-color` and `--no-progress`.
- `--isolated` is the isolation profile. It is kept separate from `--machine`.
- `--api-url <url>`, `--credentials-file <path>`, `--config <path>`
- `--timeout-ms <n>` sets the total deadline for the command, including retries.
- `--max-retries <n>`
- `--debug-file <path>` writes a redacted request log to a file, so stderr framing stays clean.

**Command summaries** (the `--help` and schema `summary` text; rules come first, then context):

| Command | Summary |
|---|---|
| `note list` | Read-only. Filter by `--tag` only (repeatable, AND). Sorted by `--sort`, default `updated_desc`, ties broken by `id`. Returns summaries without `body`. Use `note search` for free-text matching. |
| `note get` | Read-only. One note by exact `id`, including `body`. `--select` limits which fields are returned. |
| `note search` | Read-only. `--query` is required; all terms must match `title` or `body`, case-insensitive. Sorted by `score` descending, then `id`. Returns summaries plus `score`. |
| `note create` | Mutates the remote store. `--title` is required. The body comes from `--body`, or from `--body-file` (use `-` for stdin), never both. Always sends an idempotency key. If you didn't pass one, the CLI generates a key and returns it in both success and error payloads. |
| `note delete` | Mutates the remote store. Deletes immediately, with no prompt. `--if-exists` makes it safe to repeat. `--dry-run` checks that the note exists without deleting it. |
| `note export` | Reads every note and writes one local file atomically. Refuses to replace an existing file unless `--overwrite` is set. Prints a pointer to the file, never the notes themselves. |
| `auth login` | Writes the credentials file. Reads the token only from stdin (`--token-stdin`) and checks it against the API first. There is no browser or prompt flow. |
| `auth status` | Read-only, uses the network. Shows the identity, scopes and token source; the token itself is redacted. |
| `config show` | Read-only, local only. Shows each resolved setting with the source it came from. |

**Shell-safe canonical examples:**

```sh
notectl note get --machine -- note_01JF8Z3K6T2Q9X4M7B5N0C1D2E
notectl note search --machine --query='-draft "q3 plan"' --limit 20
notectl note create --machine --title 'Q3 plan' --tag planning --idempotency-key 'agent-run-42-create-1' --body-file - < body.md
notectl note export --machine --output '/tmp/notes export.json'
printf '%s' "$NOTECTL_TOKEN_VALUE" | notectl auth login --machine --token-stdin
```

---

## 3. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "tool_version": "0.1.0",
  "fingerprint": "nctl-3f9a1c7e20b4",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input": "sha256 of the canonical (sorted-key, compact) JSON of this document with tool_version and fingerprint removed; tool_version is excluded, so version-only releases keep the fingerprint",
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new error codes added to a catalog", "new enum values in output fields documented as open"],
    "breaking": ["removing or renaming commands, flags, or fields", "type or meaning changes", "exit-code remapping", "making an optional field required", "changing default sort or default limit"],
    "rule": "every contract change changes fingerprint; additive changes bump the minor version; breaking changes bump the major version"
  },
  "api_version_negotiation": {"request_header": "Notectl-Api-Version", "value": "2026-10-01", "on_unsupported": "API_VERSION_UNSUPPORTED"},
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; [T] is an array of T; @Name refers to shapes[Name]; a string-valued shape names a scalar type or describes a record sequence; timestamps are RFC 3339 UTC with Z suffix",
  "shapes": {
    "NoteSummary": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "created_at": "timestamp", "updated_at": "timestamp"},
    "Note": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "body_bytes": "integer", "created_at": "timestamp", "updated_at": "timestamp"},
    "SearchHit": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "created_at": "timestamp", "updated_at": "timestamp", "score": "number"}
  },
  "field_constraints": {
    "id": "note_ followed by 26 Crockford base32 characters",
    "title": "1-200 Unicode characters, no control characters",
    "body": "UTF-8, at most 1048576 bytes",
    "tag": "matches ^[a-z0-9][a-z0-9_-]{0,31}$; at most 20 per note; stored sorted and de-duplicated",
    "idempotency_key": "matches ^[A-Za-z0-9_-]{1,64}$"
  },
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-color", "--no-progress"], "description": "machine mode: structured output only, no color, no progress, no pager, no browser; notectl never prompts in any mode"},
    {"name": "--json", "type": "boolean", "default": false, "description": "JSON success output on stdout"},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "disable ANSI color; NO_COLOR is also honored"},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "suppress human progress on stderr"},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "ignore config file, default credentials file, and all NOTECTL_* environment variables; requires --api-url and --credentials-file"},
    {"name": "--api-url", "type": "url", "default": "https://api.notes.example/v1"},
    {"name": "--credentials-file", "type": "path", "default": "$XDG_CONFIG_HOME/notectl/credentials.json"},
    {"name": "--config", "type": "path", "default": "$XDG_CONFIG_HOME/notectl/config.toml"},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "minimum": 100, "default": "the command's timeout_defaults_ms", "description": "total deadline for the command including retries; networked commands only"},
    {"name": "--max-retries", "type": "integer", "minimum": 0, "maximum": 5, "default": "the command's retry_defaults.retries", "description": "automatic retries for the codes in retry_defaults.on"},
    {"name": "--debug-file", "type": "path", "default": null, "description": "append redacted request/response log (NDJSON) to this file; never written to stdout or stderr"}
  ],
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "in machine mode stderr is NDJSON only; each record has type warning|error; on failure exactly one type=error record is emitted and it is the last line; stdout is empty on failure for every command",
  "stderr_record_shapes": {
    "warning": {"type": "warning", "code": "DEPRECATED_ALIAS|CREDENTIALS_FILE_PERMISSIONS|RETRIED", "message": "string", "details?": "object"},
    "error": "{type: error} merged with @error_shape"
  },
  "stdout_on_closed_pipe": "read commands exit 0 quietly; mutating commands finish the in-flight operation",
  "output_encoding": {"charset": "UTF-8", "numbers": "locale-independent JSON numbers", "paths": "absolute, OS-native separators", "timestamps": "RFC 3339 UTC"},
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint | --summary]",
    "auth": {
      "login": "notectl auth login --token-stdin [--dry-run]",
      "status": "notectl auth status"
    },
    "config": {
      "show": "notectl config show"
    },
    "note": {
      "list": "notectl note list [--tag <tag>]... [--sort <order>] [--limit <n>] [--cursor <c>]",
      "get": "notectl note get <id> [--select <field>]...",
      "search": "notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]",
      "create": "notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]",
      "delete": "notectl note delete <id> [--if-exists] [--dry-run]",
      "export": "notectl note export --output <file> [--file-format json|ndjson] [--overwrite]"
    }
  },
  "exit_codes": {
    "0": "success",
    "1": "generic (INTERNAL)",
    "2": "usage, validation, invalid config, expired cursor",
    "3": "not found",
    "4": "unauthenticated",
    "5": "forbidden",
    "6": "rate limited",
    "7": "timeout",
    "8": "conflict (output file exists, idempotency key reused with different input)",
    "9": "transient, including transport failures other than timeout",
    "10": "local output write failed (domain-specific)",
    "11": "remote API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CONFIG_INVALID", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "OUTPUT_EXISTS", "IDEMPOTENCY_KEY_MISMATCH", "TRANSIENT", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "a code absent from a command's catalog: act on temporary and reconcile_first in the payload; on a mutating command reconcile first",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "agents branch on code; message is human text and is never parsed; field names a published flag or argument; details.attempts is present when automatic retries were exhausted",
  "auth": "required for every note and auth command; not required for schema or config show",
  "auth_scopes": {"read": "notes:read", "write": "notes:write"},
  "credential_sources": [
    {"source": "env:NOTECTL_TOKEN", "precedence": 1, "secret": true},
    {"source": "credentials file (--credentials-file, NOTECTL_CREDENTIALS_FILE, or default path)", "precedence": 2, "secret": true, "format": "JSON {\"token\": string}, mode 0600; a looser mode emits warning CREDENTIALS_FILE_PERMISSIONS"}
  ],
  "secret_intake": "tokens are never accepted as flag or argument values; use NOTECTL_TOKEN, the credentials file, or auth login --token-stdin",
  "environment": [
    {"name": "NOTECTL_TOKEN", "secret": true},
    {"name": "NOTECTL_API_URL", "secret": false},
    {"name": "NOTECTL_CONFIG", "secret": false},
    {"name": "NOTECTL_CREDENTIALS_FILE", "secret": false},
    {"name": "NO_COLOR", "secret": false},
    {"name": "XDG_CONFIG_HOME", "secret": false}
  ],
  "config": {"reads": true, "path": "--config > NOTECTL_CONFIG > $XDG_CONFIG_HOME/notectl/config.toml", "keys": ["api_url", "timeout_ms", "max_retries"], "missing_file": "ignored", "malformed_file": "CONFIG_INVALID", "disable_with": "--isolated"},
  "cache": {"reads": false, "writes": false},
  "cwd_selects_context": false,
  "precedence": "flags > environment variables > config file > built-in defaults",
  "inspect_resolved_state": ["notectl config show", "notectl auth status"],
  "telemetry": {"enabled": false, "update_checks": false},
  "redaction": "tokens never appear in stdout, stderr, debug file, or schema examples; auth status shows only token_hint (last 4 characters)",
  "global_errors": [
    {"code": "INTERNAL", "exit": 1},
    {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--isolated"}
  ],
  "error_sets": {
    "remote-read": [
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ],
    "remote-mutation-base": [
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": "blocks until EOF; if stdin is a terminal the command fails with VALIDATION_ERROR (field --body-file) instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "VALIDATION_ERROR field --body-file; omit --body-file to create a note with an empty body"},
    "token-stdin": {"reads": "only with --token-stdin", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text, one trailing newline stripped"], "maximum_input_size": 4096, "maximum_input_size_unit": "bytes", "can_block": "blocks until EOF; a terminal stdin fails with VALIDATION_ERROR (field --token-stdin)", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --token-stdin"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; every command can also return global_errors; stdin_contract names a key of stdin_contracts; retry_defaults.on lists codes retried automatically within --timeout-ms using exponential backoff from 250 ms and honoring retry_after_ms",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint | --summary]",
      "summary": "Read-only, local, no auth. Prints this contract; with <command>, only that command's entry.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false, "mutually_exclusive_with": ["--summary"]},
        {"name": "--summary", "type": "boolean", "default": false, "mutually_exclusive_with": ["--fingerprint"]}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry; all top-level fields are retained", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": [{"path": "string", "summary": "string", "read_only": "boolean"}]}, "streaming": false, "size_mode": "grows with commands"}
      },
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0, "on": []},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "VALIDATION_ERROR", "exit": 2, "field": "command"}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin [--dry-run]",
      "summary": "Mutates local credentials file. Token from stdin only; verified against the API before writing.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "required": true},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "token-stdin",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "credentials_path": "string", "scopes": ["string"]}, "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "write-credentials", "account_id": "string", "credentials_path": "string", "scopes": ["string"]}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": ["credentials file"], "description": "atomic replace (temp file + rename), mode 0600, last-writer-wins under concurrency", "dry_run": "verifies the token; writes nothing"},
      "latency_class": "network",
      "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "reconciliation": "repeat-safe: re-running writes the same file",
      "signal_semantics": {"interrupt": "no file or the previous file; never a partial file", "closed_stdout": "finishes the write", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "summary": "Read-only, network. Identity, scopes, and token source of the resolved credential; token redacted.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "scopes": ["string"], "token_source": "env:NOTECTL_TOKEN|credentials-file", "credentials_path?": "string", "token_hint": "string", "expires_at?": "timestamp", "api_url": "string"}, "shape_description": "credentials_path present when token_source is credentials-file; token_hint is the last 4 characters", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "summary": "Read-only, local, no auth. Every resolved setting with its source.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"isolated": "boolean", "config_file": {"path": "string", "loaded": "boolean"}, "settings": {"api_url": {"value": "string", "source": "flag|env|config|default"}, "timeout_ms": {"value": "integer|null", "source": "flag|env|config|default"}, "max_retries": {"value": "integer|null", "source": "flag|env|config|default"}, "credentials_file": {"value": "string", "source": "flag|env|default"}}, "token_present": "boolean", "token_source": "env:NOTECTL_TOKEN|credentials-file|none"}, "shape_description": "timeout_ms and max_retries are null when the per-command default applies; the token value is never shown", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local",
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0, "on": []},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": []
    },
    {
      "canonical_invocation_path": "notectl note list [--tag <tag>]... [--sort <order>] [--limit <n>] [--cursor <c>]",
      "summary": "Read-only. Tag filter only (AND); no free text. Default sort updated_desc, ties by id. Summaries without body. For text matching use note search.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "semantics": "AND", "examples": ["planning"]},
        {"name": "--sort", "type": "enum", "enum": ["updated_desc", "updated_asc", "created_desc", "title_asc"], "default": "updated_desc", "tiebreak": "id ascending"},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 200, "default": 50},
        {"name": "--cursor", "type": "string", "default": null, "description": "next_cursor from a previous page; must be reused with the same --tag and --sort"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": ["@NoteSummary"], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor present iff has_more is true; body is omitted, body_bytes reports its size", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "lifetime_from": "issue", "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort: notes changed during a walk may be skipped or repeated; de-duplicate by id"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2, "field": "--cursor"}]
    },
    {
      "canonical_invocation_path": "notectl note get <id> [--select <field>]...",
      "summary": "Read-only. One note by exact id, including body.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["note_01JF8Z3K6T2Q9X4M7B5N0C1D2E"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["title", "body", "tags", "body_bytes", "created_at", "updated_at"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": "all fields"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "@Note", "projection": {"flag": "--select", "rule": "id is always present; selected fields are present; unselected fields are absent, not null"}, "size_mode": "at most about 1.1 MiB (body cap)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]",
      "summary": "Read-only. --query required; every term must match title or body, case-insensitive, no operators. Sorted by score desc, ties by id. Summaries plus score.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 500, "description": "whitespace-separated terms; use --query=<value> when the value begins with -"},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "semantics": "AND"},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 200, "default": 20},
        {"name": "--cursor", "type": "string", "default": null, "description": "must be reused with the same --query and --tag"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": ["@SearchHit"], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor present iff has_more is true; score is in (0, 1]; order is deterministic for a given index state", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 8000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "index_consistency": "eventually consistent; a note created moments ago may not appear yet, and absence from results does not prove absence from the store",
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "lifetime_from": "issue", "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2, "field": "--cursor"}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]",
      "summary": "Mutates remote store. --title required; body via --body or --body-file (- for stdin), not both; absent means empty body. Always sends an idempotency key; generated and returned if not given.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true},
        {"name": "--body", "type": "string", "default": null, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "- reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat"},
        {"name": "--idempotency-key", "type": "string", "default": "generated UUIDv7 without hyphens", "description": "supply your own so a retry after a crash can reuse it"},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "created_at": "timestamp", "updated_at": "timestamp", "idempotency_key": "string", "replayed": "boolean"}, "shape_description": "replayed is true when the API returned the note created by an earlier request with the same key; body is not echoed", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key": "string", "checks": ["local-validation|credentials"]}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note", "dry_run": "validates inputs locally and verifies credentials with a read-only identity call; cannot detect server-side quota rejections; no externally visible mutation"},
      "latency_class": "network",
      "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "description": "safe because every attempt reuses the same idempotency key"},
      "idempotency_window_ms": 86400000,
      "reconciliation": "on TIMEOUT, TRANSIENT, or interrupt the outcome is unknown; re-run with --idempotency-key set to the key from the original attempt (details.idempotency_key in the error) within idempotency_window_ms; a key first introduced on the retry does not deduplicate the original, and an empty note search does not prove the note was not created; if the process died without reporting and you did not supply the key, the create is not safe to retry automatically",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation-base"},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "description": "retry only with the same idempotency key"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "description": "retry only with the same idempotency key"},
        {"code": "IDEMPOTENCY_KEY_MISMATCH", "exit": 8, "description": "key already used with a different title, body, or tags"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id> [--if-exists] [--dry-run]",
      "summary": "Mutates remote store. Deletes immediately, no prompt. --if-exists makes it repeat-safe. --dry-run checks existence only.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["note_01JF8Z3K6T2Q9X4M7B5N0C1D2E"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "status is absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "planned_action is none (and title absent) when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note returns NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note; there is no undo", "dry_run": "one read-only GET; no externally visible mutation"},
      "latency_class": "network",
      "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED"], "description": "rate-limited requests were not processed; TIMEOUT and TRANSIENT are not auto-retried because a retry could misreport a committed delete as NOTE_NOT_FOUND"},
      "reconciliation": "on TIMEOUT, TRANSIENT, or interrupt the outcome is unknown; the declared recovery is to re-run with --if-exists, which is repeat-safe; status absent then means the note is gone now, not which attempt removed it",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation-base"},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "description": "retry with --if-exists"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "description": "retry with --if-exists"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file> [--file-format json|ndjson] [--overwrite]",
      "summary": "Reads every note; writes one local file atomically. Refuses an existing file unless --overwrite. Prints a pointer, not the notes.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true},
        {"name": "--file-format", "type": "enum", "enum": ["json", "ndjson"], "default": "json", "description": "format of the written file, not of stdout"},
        {"name": "--overwrite", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "json|ndjson", "exported_at": "timestamp"}, "shape_description": "path is absolute; content_hash is sha256:<hex> of the file bytes", "size_mode": "small"},
      "artifact_contents": {"json": "{exported_at: timestamp, note_count: integer, notes: [@Note]} sorted by id", "ndjson": "one @Note per line sorted by id; no trailer"},
      "side_effects": {"external_mutation": false, "writes": ["--output file"], "description": "writes to a temp file .<name>.notectl-tmp-<pid> in the target directory, fsyncs, then renames; without --overwrite the final step uses a no-clobber link so concurrent exports to one path yield one winner and OUTPUT_EXISTS for the rest; with --overwrite last-writer-wins", "dry_run": "not applicable: no remote mutation, and the only local write is the caller-named file, already protected by the --overwrite default"},
      "latency_class": "slow",
      "timeout_defaults_ms": 300000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "description": "per page request, within the overall deadline"},
      "consistency": "best-effort page walk; notes created or deleted during export may be missing or included; de-duplicated by id",
      "partial_failure": "all-or-nothing: any failure leaves no output file and exits nonzero",
      "progress": "human mode on a TTY stderr only; none in machine mode",
      "signal_semantics": {"interrupt": "SIGINT/SIGTERM remove the temp file and leave any existing target untouched; SIGKILL may leave the temp file (pattern declared in side_effects)", "closed_stdout": "finishes the file", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10}
      ]
    }
  ]
}
```

---

## 4. Success payloads

In machine mode, success payloads go to stdout, stderr is empty unless a warning is emitted, and the exit code is `0`. Payloads are compact on the wire; they're pretty-printed here for reading.

**`notectl schema --fingerprint --machine`**
```json
{"schema_version": "1.0", "fingerprint": "nctl-3f9a1c7e20b4", "fingerprint_scope": "schema-contract"}
```

**`notectl note list --tag planning --limit 2 --machine`** (list class)
```json
{
  "items": [
    {"id": "note_01JF8Z3K6T2Q9X4M7B5N0C1D2E", "title": "Q3 plan", "tags": ["planning", "q3"], "body_bytes": 2048, "created_at": "2026-12-01T09:30:00Z", "updated_at": "2026-12-20T14:02:11Z"},
    {"id": "note_01JF7AB0C9D8E7F6G5H4J3K2M1", "title": "Hiring plan", "tags": ["planning"], "body_bytes": 512, "created_at": "2026-11-15T08:00:00Z", "updated_at": "2026-12-18T10:45:00Z"}
  ],
  "has_more": true,
  "next_cursor": "c2lnOjEyMzQ1Njc4OTA",
  "limit": 2,
  "estimated_total": 7
}
```

**`notectl note get --machine -- note_01JF8Z3K6T2Q9X4M7B5N0C1D2E`** (record class)
```json
{"id": "note_01JF8Z3K6T2Q9X4M7B5N0C1D2E", "title": "Q3 plan", "body": "# Goals\n- Ship export\n", "tags": ["planning", "q3"], "body_bytes": 23, "created_at": "2026-12-01T09:30:00Z", "updated_at": "2026-12-20T14:02:11Z"}
```

**`notectl note get --select title --select tags --machine -- note_01JF8Z3K6T2Q9X4M7B5N0C1D2E`** (projection)
```json
{"id": "note_01JF8Z3K6T2Q9X4M7B5N0C1D2E", "title": "Q3 plan", "tags": ["planning", "q3"]}
```

**`notectl note search --query 'export goals' --machine`**
```json
{
  "items": [
    {"id": "note_01JF8Z3K6T2Q9X4M7B5N0C1D2E", "title": "Q3 plan", "tags": ["planning", "q3"], "body_bytes": 23, "created_at": "2026-12-01T09:30:00Z", "updated_at": "2026-12-20T14:02:11Z", "score": 0.91}
  ],
  "has_more": false,
  "limit": 20,
  "estimated_total": 1
}
```

**`notectl note create --title 'Standup 12-24' --tag standup --idempotency-key agent-run-42-create-1 --body-file - --machine`**
```json
{"id": "note_01JFQW8R5T3V2X1Y0Z9A8B7C6D", "title": "Standup 12-24", "tags": ["standup"], "body_bytes": 311, "created_at": "2026-12-24T16:00:03Z", "updated_at": "2026-12-24T16:00:03Z", "idempotency_key": "agent-run-42-create-1", "replayed": false}
```

**The same command with `--dry-run`**, which can never be byte-identical to a real create:
```json
{"dry_run": true, "planned_action": "create", "title": "Standup 12-24", "tags": ["standup"], "body_bytes": 311, "idempotency_key": "agent-run-42-create-1", "checks": ["local-validation", "credentials"]}
```

**`notectl note delete --machine -- note_01JF7AB0C9D8E7F6G5H4J3K2M1`**
```json
{"id": "note_01JF7AB0C9D8E7F6G5H4J3K2M1", "status": "deleted"}
```

**`notectl note delete --if-exists --machine -- note_01JF7AB0C9D8E7F6G5H4J3K2M1`** (already gone, still exit `0`)
```json
{"id": "note_01JF7AB0C9D8E7F6G5H4J3K2M1", "status": "absent"}
```

**`notectl note delete --dry-run --machine -- note_01JF8Z3K6T2Q9X4M7B5N0C1D2E`**
```json
{"dry_run": true, "planned_action": "delete", "id": "note_01JF8Z3K6T2Q9X4M7B5N0C1D2E", "title": "Q3 plan"}
```

**`notectl note export --output '/tmp/notes export.json' --machine`** (artifact class)
```json
{"path": "/tmp/notes export.json", "byte_size": 48213, "content_hash": "sha256:9b1f0c3e5a7d2b4f6e8a0c1d3e5f7a9b0c2d4e6f8a1b3c5d7e9f0a2b4c6d8e0f", "note_count": 7, "file_format": "json", "exported_at": "2026-12-25T10:00:41Z"}
```

**`notectl auth status --machine`**
```json
{"account_id": "acct_8842", "scopes": ["notes:read", "notes:write"], "token_source": "env:NOTECTL_TOKEN", "token_hint": "…a1b2", "api_url": "https://api.notes.example/v1"}
```

---

## 5. Error payloads

stderr uses `ndjson-typed` framing. On failure, stdout is empty and exactly one `type: "error"` record goes to stderr as its last line. Agents branch on `code` and never parse `message`.

**Validation error.** `note create --title 'Q3' --tag 'Q3 Plan' --machine` exits `2`. `field` names the published flag, and `details` carries the data needed to fix the call.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Q3 Plan","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$","max_tags":20},"hint":"Use lowercase letters, digits, '-' or '_' in --tag, for example q3-plan; keep --title unchanged.","temporary":false}
```

**Not found.** `note get --machine -- note_01JF0000000000000000000000` exits `3`.
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_01JF0000000000000000000000","request_id":"req_7f3a91","temporary":false}
```

**Mutation timed out, outcome unknown.** `note create … --machine` exits `7`. The generated key is returned so the retry deduplicates the original attempt.
```json
{"type":"error","code":"TIMEOUT","message":"Create did not complete within 10000 ms; the note may or may not exist.","details":{"idempotency_key":"0193f2a8c4e17b3d9a6f5e2c1b0d8a7f","attempts":3,"idempotency_window_ms":86400000},"hint":"Re-run with the same --title, --body-file and --tag values and --idempotency-key set to details.idempotency_key.","temporary":true,"reconcile_first":false,"request_id":"req_c2d811"}
```

**Rate limited.** Exits `6`, after the automatic retries are used up.
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"temporary":true}
```

**Export target exists.** `note export --output '/tmp/notes export.json' --machine` exits `8`.
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/tmp/notes export.json","hint":"Pass --overwrite or choose a different --output path.","temporary":false}
```

**Unauthenticated.** Exits `4`.
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No valid credential found.","details":{"checked_sources":["env:NOTECTL_TOKEN","credentials-file"]},"hint":"Set NOTECTL_TOKEN or pipe a token to auth login --token-stdin.","temporary":false}
```

**Warning on a successful command** (stderr, exit still `0`):
```json
{"type":"warning","code":"CREDENTIALS_FILE_PERMISSIONS","message":"Credentials file is readable by other users.","details":{"path":"/home/a/.config/notectl/credentials.json","mode":"0644","expected":"0600"}}
```

---

## 6. Implementation and contract tests

**Architecture:** parse inputs into typed values, produce a typed result or typed error, then render it with either the human renderer or the JSON renderer. `schema`, `--help` and `config show` must not import the HTTP client or check auth, so they stay under 100 ms.

**Tests to ship:**
- **Schema:** a snapshot of the schema and fingerprint, and a check that the fingerprint doesn't change on a version-only bump.
- **Payloads:** canonical success payloads for every command and alternate output; every error code listed in the catalogs, checked against the actual exit code.
- **Machine and TTY behavior:** with and without a TTY, check that `--machine` suppresses color, progress and prose; that stderr is pure NDJSON; and that stdout is empty on failure.
- **Stdin:** for `--body-file -`, test an empty pipe, input over 1 MiB, a terminal stdin, and use together with `--body`. Cover the same cases for `--token-stdin`.
- **Pagination:** cursor round trips, `CURSOR_EXPIRED`, reusing a cursor with different flags, the 200 maximum on `--limit`, and a stable sort with id tiebreaks.
- **Config and isolation:** flag > env > config precedence, `--isolated` ignoring config and environment, `CONFIG_INVALID`, and redaction in `config show`, `auth status` and `--debug-file`.
- **Dry runs:** `--dry-run` on create, delete and login makes no mutation and contains `dry_run: true`.
- **Idempotency:** a replayed create returns `replayed: true`, and `IDEMPOTENCY_KEY_MISMATCH` fires when a key is reused with different input.
- **Interrupts:** SIGINT during export leaves no temp file and an untouched target; a closed stdout with `| head` ends reads cleanly.
- **Concurrency:** concurrent exports to one path give one winner and `OUTPUT_EXISTS` for the rest; concurrent `auth login` runs leave a valid, unmangled credentials file.
- **Network:** a fake API that times out or drops connections, to check that `TIMEOUT` and `TRANSIENT` errors carry `details.idempotency_key` and `details.attempts`.

---

## 7. Checklist coverage

| Checklist section | Where it's met |
|---|---|
| Command Model | `noun verb` structure, one selector per resource (`<id>`, or `--query` for search), the conventional flag names `--limit` and `--output` plus `--select`. Search uses `--query` because search is a verb the user asked for. `--file-format` is used instead of overloading `--format`. No aliases yet. |
| Machine Schema | Every item in that section is declared at the top level or per command, plus the fingerprint scope and input, and the compatibility policy. |
| Stdin Contract | Three named contracts (none, body, token). Stdin is read only when a flag asks for it. A terminal stdin never blocks, and empty input fails with a declared error. |
| Shell Safety | `end_of_options_supported`, examples are quoted, `--query=<value>` handles values that start with `-`, hints express fixes as flag values, and no subshells are used. |
| Agent-Safe Invocation | `--machine` is a single flag and `--isolated` is a separate one. There are no prompts anywhere. Login uses `--token-stdin`. Metadata paths make no network calls. Every networked command has a settable `--timeout-ms` and `--max-retries`. |
| Output | stdout carries only the success payload; stderr framing is `ndjson-typed`. Output classes are declared, alternate outputs are declared, pagination is declared, sorts are deterministic, `body` is explicitly left out of list and search results, timestamps are UTC, and only `export` takes `--output`. |
| Errors And Exit Codes | Codes 0–11 are mapped, with the fallback code `INTERNAL`. There is a code for transport failures (`TRANSIENT`), a policy for unknown codes, `temporary` is always present, and `retry_after_ms` is included on rate limits. Debug output goes only to a redacted file. Partial failure doesn't apply: no command handles multiple items, and export is all-or-nothing. |
| Ambient State | The schema lists credential sources, config files, environment variables and their precedence. There is no cache. The working directory doesn't select context. `--isolated` turns ambient state off, `config show` and `auth status` inspect it, and tokens never appear in argv. |
| Mutations And Long-Running Work | Create and delete have `--dry-run`. Export is not applicable, with the justification declared in the schema. Create uses idempotency keys and delete has `--if-exists`. Retry safety and reconciliation are declared for each mutation. Signal semantics are declared. Local writes are atomic. Async jobs don't apply: export is a foreground command with a declared deadline. |
| Side Effects And Telemetry | Reads write nothing. There is no telemetry and no update check. |
| Prose Surfaces | Each command summary states the constraints and defaults first, and siblings can be told apart without reading examples (see the `list` and `search` summaries). |
| Tests | Section 6. |

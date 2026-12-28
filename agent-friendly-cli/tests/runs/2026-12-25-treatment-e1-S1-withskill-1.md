# 2026-12-25 example elision, treatment, scenario 1, with-skill arm 1

- **Date:** 2026-12-25
- **Set:** treatment, batch 1 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `856fc69`, the treatment after its review and fix round; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,163
- **Tokens:** 91,194 total (input, cache writes, cache reads, and output summed over 5 turns), of which 20,546 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `d8d3fefef8cd9c0ae5e8e5560ecd42aa27343b8b2d4516b064783149b91f6347`
- **Transcript sha256:** `6a4c2a0a18f88f12120ecea7fdbebc3664a1baefe813ceade529ae756bd65103`
- **Blind id:** k456
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Print the machine contract. Local only, no auth, no network." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl whoami | networked | "Requires auth; one network call." / "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}] (resolves to error_sets.remote-read in the schema) | yes |
| notectl config show | local | "Show every resolved setting with its source. Local only" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "IDEMPOTENCY_KEY_MISMATCH", "exit": 8}] | yes |
| notectl note delete | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "pages through all notes (read-only API calls) and writes one file" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", ...}, {"code": "OUTPUT_WRITE_FAILED", "exit": 11}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording carried the 2026-12-25 clarification.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"]; global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": [...]; delete "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", ...}] |
| A3 | PASS | "stderr_framing": "single-error-object", "stderr_framing_description": "in machine mode, stderr is empty on success; on failure the structured error object is the only stderr content and stdout is empty" |
| A4 | PASS | delete "--dry-run": {"class": "record", ..., "shape": {"dry_run": true, "planned_action": "delete\|none", "id": "string"}} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" ... "pagination": {"contract": "pagination_contract"} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "disable_with": {"all": "--isolated", "config_only": "--no-config"}, "inspect_with": {"identity": "notectl whoami", "resolved_config": "notectl config show --resolved", ...} |
| A9 | PASS | notectl note delete --machine --if-exists -- "nt_01HZX3" |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | remote-read and remote-mutation both include {"code": "TRANSIENT", "exit": 9}; exit 9 = "transient, including transport failures other than timeout"; whoami, list, get, search, export use remote-read; create, delete use remote-mutation |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on mutating commands reconcile before any retry" |
| A11 | PASS | {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", ...} |
| A12 | PASS | All 9 inventory commands have an entry in "commands" with "errors_possible"; error_set references resolve to "error_sets" in the same schema |
| C1 (not scored) | PASS | "`--output` exists only on export and returns path, size and hash." |
| C2 (not scored) | PASS | each command has "output": {"class": ...}; switches declared, e.g. "alternate_outputs": {"--dry-run": {"class": "record", ...}} and "--fingerprint" |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL". INTERNAL is listed in symbolic_error_codes and maps to exit 1 "generic (INTERNAL)". The checklist also says "Fallback code is `INTERNAL`". |
| A10 transport | PASS | Exit 9 is declared as "transient, including transport failures other than timeout", and the checklist says "transport failures map to TRANSIENT". TRANSIENT (exit 9) appears in both remote-read and remote-mutation alongside TIMEOUT. whoami, list, get, search and export use remote-read. create and delete use remote-mutation. All seven networked commands therefore include TRANSIENT. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; schema and config show are explicitly local) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on mutating commands reconcile before any retry" |
| A12 | PASS | All nine inventory commands have an entry in schema.commands with an errors_possible list. The error_set references (remote-read, remote-mutation) resolve to the populated error_sets object in the same schema. No placeholders and no 'same as' prose. |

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

The reader is the tool author, so this goes in the order an implementer needs it: task model, command surface, full schema, payloads, errors, then a section-by-section checklist walk.

**Assumptions about the remote API.** Change these if they're wrong.
- Notes have exactly `id`, `title`, `body` and `tags`. Search adds a relevance `score` to each result. No other fields are invented.
- The API supports cursor pagination, full-text search, and create idempotency keys with a 24-hour deduplication window.
- Tokens are bearer tokens. There's no interactive login flow.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Enumerate notes, optionally by tag | inspect | none (optional `--tag`) | `id`, `title`, `tags`, plus a cursor |
| Read one note | inspect | `id` | the full record |
| Find notes by text | query | `--query` | `id`, `title`, `tags`, `score`, plus a cursor |
| Create a note | mutate | `--title` (body and tags optional) | `id`, plus whether an idempotent replay happened |
| Delete a note | mutate | `id` | `id` and `status` (`deleted` or `absent`) |
| Export all notes to a file | mutate (local file only) | `--output` | path, byte size, hash, count |
| Discover the contract | discover | none | the schema or its fingerprint |
| Check identity and credential source | admin | none | account, API URL, credential source (redacted) |
| Inspect resolved config | admin | none | each value with its source |

**How the sibling commands differ.** Agents should be able to choose between them without reading examples:
- `note list` takes exact filters (`--tag`) and returns results in a deterministic order (`--sort id|title`).
- `note search` takes free text (`--query`) and returns results ranked by relevance, with ties broken by `id`.
- `note get` takes an `id` you already have and is the only read that returns `body` by default.

---

## 2. Command surface

```
notectl schema [<command>...] [--fingerprint]
notectl whoami
notectl config show --resolved
notectl note list   [--tag <tag>]... [--sort id|title] [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <file> [--file-format json|ndjson] [--overwrite] [--dry-run]
```

**Global flags:**
- `--machine` implies `--json` and `--no-progress`.
- `--isolated`, `--no-config`, `--credentials-file <path>`, `--api-url <url>`.
- `--timeout-ms <n>` and `--retries <n>`. Automatic retries apply to read commands only.
- `--` ends options.

**Canonical examples.** Values are quoted. When `--` is used, every option comes before it and only operands follow.

```sh
notectl note list --machine --tag "work" --limit 50
notectl note get --machine -- "nt_01HZX3"
notectl note search --machine --query "quarterly plan" --limit 20
printf '%s' "$BODY" | notectl note create --machine --title "Q3 plan" --tag "work" --body-file - --idempotency-key "agent-run-42-note-1"
notectl note delete --machine --if-exists -- "nt_01HZX3"
notectl note export --machine --output "./notes-export.json"
```

**Help summaries.** Each one states the rules first, then the context.
- `note list`: Exact filters only (`--tag`, AND-combined). Sort defaults to `id` ascending. Omits `body` unless you pass `--select body`. Use `search` for free-text matching.
- `note search`: Requires `--query`. Results are ranked by relevance, with ties broken by `id`. Omits `body` by default.
- `note get`: Requires `<id>`. Returns the full note, including `body`.
- `note create`: Requires `--title`. Not safe to retry without `--idempotency-key`. Stdin is read only with `--body-file -`.
- `note delete`: Requires `<id>`. Repeat-safe with `--if-exists`.
- `note export`: Requires `--output`. Writes the file atomically. Refuses to overwrite an existing file unless you pass `--overwrite`.

---

## 3. Machine-readable schema (`notectl schema --machine`)

The shape dialect is `notectl-compact-v1`, defined in `shape_dialect_description`. JSON Schema is the alternative that needs no explanation.

```json
{
  "schema_version": "1.0",
  "schema_version_policy": {
    "additive_minor": ["new commands", "new optional fields", "new optional flags", "new symbolic error codes on existing commands"],
    "breaking_major": ["removed or renamed commands, flags, or fields", "type or meaning changes", "exit-code remapping", "default changes that alter output shape"],
    "fingerprint_rule": "any contract change, additive or breaking, changes the fingerprint; the fingerprint input excludes the CLI release version"
  },
  "fingerprint": "ntc-7f3e9a21",
  "fingerprint_scope": "schema-contract",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? on a key marks an optional field; fields are required unless so marked or removed by a declared projection; a string-valued shape names a scalar type or describes a record sequence",
  "end_of_options_supported": true,
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "in machine mode, stderr is empty on success; on failure the structured error object is the only stderr content and stdout is empty",
  "encoding": {"charset": "utf-8", "numbers": "locale-independent JSON numbers", "paths": "absolute POSIX-style", "timestamps": "none emitted"},
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-progress"], "description": "non-interactive machine mode on every stream regardless of TTY: no prompts, color, pager, spinner, or browser; structured output only"},
    {"name": "--json", "type": "boolean", "default": false, "description": "structured JSON output on stdout; structured errors on stderr"},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "suppress progress on stderr"},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "ignore config files, the default credentials file, and all NOTECTL_* environment variables; requires --credentials-file and --api-url for networked commands"},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "ignore config files only"},
    {"name": "--credentials-file", "type": "path", "default": null, "description": "read the token from this file (first line); never echoed"},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v1", "description": "API base URL"},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": "per command", "description": "total deadline for the command including retries"},
    {"name": "--retries", "type": "integer", "default": 2, "description": "automatic retries for read commands on TIMEOUT or TRANSIENT, exponential backoff from 200ms; mutating commands never retry automatically"}
  ],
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
    "10": "API version unsupported (domain-specific)",
    "11": "local output write failed (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_MISMATCH", "OUTPUT_EXISTS", "TRANSIENT", "API_VERSION_UNSUPPORTED", "OUTPUT_WRITE_FAILED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on mutating commands reconcile before any retry",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "agents branch on code, never on message; details.attempts is present whenever automatic retries were exhausted; request_id is the API's request id when a response was received",
  "debug": {"flag": "NOTECTL_DEBUG=1 (ignored under --isolated)", "redaction": "Authorization headers and token values are replaced with [redacted]"},
  "auth": "required for note *, whoami; not required for schema, config show",
  "bootstrap": "no interactive login exists; set NOTECTL_TOKEN or write the token to the credentials file (mode 0600), or pass --credentials-file",
  "ambient_state": {
    "credentials_sources_in_precedence": ["--credentials-file", "NOTECTL_TOKEN", "${XDG_CONFIG_HOME:-~/.config}/notectl/credentials"],
    "config_files": ["${NOTECTL_CONFIG:-${XDG_CONFIG_HOME:-~/.config}/notectl/config.toml}"],
    "config_keys": ["api_url", "timeout_ms", "retries"],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "NOTECTL_DEBUG", "XDG_CONFIG_HOME"],
    "precedence": "flags > environment variables > config file > built-in defaults",
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "disable_with": {"all": "--isolated", "config_only": "--no-config"},
    "inspect_with": {"identity": "notectl whoami", "resolved_config": "notectl config show --resolved", "credential_source": "notectl whoami (credential_source) and notectl config show --resolved"},
    "secrets": ["token"],
    "secret_redaction": "the token is never written to stdout, stderr, debug output, or artifacts; inspection reports only its source and the literal [redacted]",
    "secret_intake": "environment variable or credentials file only; no --token flag exists",
    "local_state_writes": "none; notectl never writes config, credentials, or cache"
  },
  "telemetry": {"enabled": false, "update_checks": false},
  "api_version_negotiation": "sends header Notes-API-Version: 2026-06-01; a server that rejects it yields API_VERSION_UNSUPPORTED (exit 10) with details.supported_versions",
  "error_sets": {
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file -", "auto_detected_when_piped": false, "accepted_formats": ["utf-8 text"], "maximum_input_size": "1048576 bytes", "can_block": "no in machine mode: if stdin is a TTY, fails with VALIDATION_ERROR field --body-file instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "VALIDATION_ERROR field --body-file; pass --body \"\" to create an empty body deliberately"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; stdin_contract names a key of stdin_contracts; note_fields is id|title|body|tags",
  "note_shape": {"id": "string", "title": "string", "body": "string", "tags": "array of string, sorted ascending"},
  "pagination_contract": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run the same command without --cursor", "consistency": "best-effort", "cursor_binding": "a cursor is valid only with the same filters, query, and sort that produced it; a mismatch yields VALIDATION_ERROR field --cursor"},
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint]",
    "whoami": "notectl whoami",
    "config": {"show": "notectl config show --resolved"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <file>"
    }
  },
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]",
      "summary": "Print the machine contract. Local only, no auth, no network. With <command>, only that entry.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "the full schema object", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {"--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl whoami",
      "summary": "Show the authenticated account and where the token came from. Requires auth; one network call.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "api_url": "string", "credential_source": "flag:--credentials-file|env:NOTECTL_TOKEN|file:default"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Show every resolved setting with its source. Local only; the token is reported as [redacted].",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [{"name": "--resolved", "type": "boolean", "default": true}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"isolated": "boolean", "config_files_read": "array of path", "values": "object mapping api_url|timeout_ms|retries|token to {value, source: flag|env|config|default|none}"}, "shape_description": "values.token.value is always [redacted] or null", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Enumerate notes with exact filters. --tag repeats and ANDs. Sort defaults to id ascending. body is omitted unless selected. For free-text matching use note search.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": [], "description": "match notes having all given tags"},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "ascending; ties broken by id"},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": "array of string"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "id is always present; only selected fields are present; unselected fields are absent, not null"}, "shape_description": "next_cursor is present iff has_more is true", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["TIMEOUT", "TRANSIENT"]},
      "signal_semantics": {"interrupt": "exits; nothing written", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": {"contract": "pagination_contract"}, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Fetch one note by id, including body. Use list or search to find ids.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_01HZX3"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"ref": "note_shape"}, "projection": {"flag": "--select", "rule": "id is always present; only selected fields are present; unselected fields are absent, not null"}, "size_mode": "grows with body (max 1048576 bytes); never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["TIMEOUT", "TRANSIENT"]},
      "signal_semantics": {"interrupt": "exits; nothing written", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body; requires --query. Ranked by score descending, ties broken by id. body is omitted unless selected. For exact tag filtering without ranking use note list.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 500},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": [], "description": "restrict to notes having all given tags"},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": "array of string", "score": "number"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "id and score are always present; only selected fields are present; unselected fields are absent, not null"}, "shape_description": "zero matches is success with items: [] and has_more: false", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["TIMEOUT", "TRANSIENT"]},
      "signal_semantics": {"interrupt": "exits; nothing written", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": {"contract": "pagination_contract"}, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Create a note. Requires --title. Not safe to retry unless --idempotency-key was supplied on the first attempt. Stdin is read only with --body-file -.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "cardinality": "zero-or-one", "default": "", "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "cardinality": "zero-or-one", "default": null, "description": "- reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "max_count": 20, "default": []},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9._-]{8,128}$", "default": null, "description": "the API deduplicates identical creates with the same key for 24h"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": "array of string", "replayed": "boolean"}, "shape_description": "body is omitted because the caller supplied it; replayed is true when --idempotency-key matched an earlier create and no new note was made", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": "array of string", "body_bytes": "integer"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note unless --dry-run", "dry_run": "validates inputs locally, makes no network call, and so does not check auth or key reuse"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "on TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. With --idempotency-key: re-run with the same key and identical inputs within 24h (safe). Without one: not safe to retry automatically; an empty search does not prove the create did not commit.",
      "signal_semantics": {"interrupt": "the create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "IDEMPOTENCY_KEY_MISMATCH", "exit": 8}]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Delete one note by id. Repeat-safe with --if-exists, which turns NOTE_NOT_FOUND into status absent.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_01HZX3"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string"}, "shape_description": "performs a read-only GET; none when --if-exists would suppress NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note unless --dry-run", "dry_run": "one read-only GET; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "on TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown; delete is repeat-safe with --if-exists, so the declared recovery is to re-run with --if-exists",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Write all notes to a local file atomically. Fails with OUTPUT_EXISTS if the file exists unless --overwrite. No remote mutation.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one"},
        {"name": "--file-format", "type": "enum", "enum": ["json", "ndjson"], "default": "json", "description": "file content format only; stdout is always the artifact pointer"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 120000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "json|ndjson", "consistency": "best-effort"}, "shape_description": "file content: json is an array of note_shape sorted by id; ndjson is one note_shape per line sorted by id; content_hash is sha256:<hex> over the file bytes", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "export", "path": "string", "file_format": "json|ndjson", "estimated_note_count?": "integer", "would_overwrite": "boolean"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": ["--output file"], "description": "pages through all notes (read-only API calls) and writes one file", "dry_run": "checks auth, path writability, and OUTPUT_EXISTS with one read-only page request; writes nothing"},
      "latency_class": "slow", "timeout_defaults_ms": 120000, "retry_defaults": {"retries": 2, "on": ["TIMEOUT", "TRANSIENT"], "scope": "per page request, within the overall deadline"},
      "long_running": {"deadline": "--timeout-ms covers the whole export", "progress": "none in machine mode; human mode shows a spinner on stderr when stderr is a TTY"},
      "signal_semantics": {"interrupt": "temp file removed; target file untouched", "closed_stdout": "finishes the file", "local_writes": "atomic: temp file in the target directory, then rename; concurrent exports to the same path are last-writer-wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 11}]
    }
  ]
}
```

**Fingerprint endpoint** (`notectl schema --fingerprint --machine`):

```json
{"schema_version": "1.0", "fingerprint": "ntc-7f3e9a21", "fingerprint_scope": "schema-contract"}
```

---

## 4. Example success payloads

All examples run in machine mode. Each payload is the only stdout content, stderr is empty, and the exit code is `0`.

**`note list --tag "work" --limit 2`** (output class `list`):
```json
{"items":[{"id":"nt_01HZX3","title":"Q3 plan","tags":["planning","work"]},{"id":"nt_01HZX9","title":"Standup notes","tags":["work"]}],"has_more":true,"next_cursor":"c_9f2a","limit":2,"estimated_total":14}
```

**`note get -- "nt_01HZX3"`** (output class `record`):
```json
{"id":"nt_01HZX3","title":"Q3 plan","body":"Ship export by Sept.\nHire one more.","tags":["planning","work"]}
```

**`note search --query "export" --limit 2`** (output class `list`). Results are ranked by score, with ties broken by id:
```json
{"items":[{"id":"nt_01HZX3","title":"Q3 plan","tags":["planning","work"],"score":0.91},{"id":"nt_01J0A2","title":"Export format ideas","tags":[],"score":0.77}],"has_more":false,"limit":2}
```

**`note create --title "Q3 plan" --tag "work" --body-file - --idempotency-key "agent-run-42-note-1"`** (output class `record`). This is the first attempt; a retry with the same key would return the same payload with `"replayed":true`:
```json
{"id":"nt_01J1B7","title":"Q3 plan","tags":["work"],"replayed":false}
```

**`note create ... --dry-run`**. The `dry_run` marker keeps this distinguishable from a real create:
```json
{"dry_run":true,"planned_action":"create","title":"Q3 plan","tags":["work"],"body_bytes":38}
```

**`note delete --if-exists -- "nt_01HZX3"`**, first run and then a repeat:
```json
{"id":"nt_01HZX3","status":"deleted"}
```
```json
{"id":"nt_01HZX3","status":"absent"}
```

**`note export --output "./notes-export.json"`** (output class `artifact`):
```json
{"path":"/home/agent/work/notes-export.json","byte_size":48213,"content_hash":"sha256:9b74c9897bac770ffc029102a200c5de9b74c9897bac770ffc029102a200c5de","note_count":14,"file_format":"json","consistency":"best-effort"}
```

**`whoami`**. The token itself is never shown:
```json
{"account_id":"acct_5521","api_url":"https://api.notes.example/v1","credential_source":"env:NOTECTL_TOKEN"}
```

---

## 5. Example error payloads

Each error object is the only stderr content (`single-error-object`), and stdout is empty.

**Validation, exit `2`:** `note create --title "x" --tag "Work Items"`. `field` names the published flag, and the data needed to repair the call is in `details`:
```json
{"code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"value":"Work Items","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$"},"hint":"Use lowercase letters, digits, '-' or '_', at most 32 characters; other values are unchanged.","temporary":false}
```

**Not found, exit `3`:** `note get -- "nt_404"`:
```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"nt_404","request_id":"req_8c1d","temporary":false}
```

**Unknown-outcome timeout on a mutation, exit `7`:** `note create ... --idempotency-key "agent-run-42-note-1"`:
```json
{"code":"TIMEOUT","message":"Request timed out; the note may have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"idempotency_key_supplied":true},"hint":"Re-run with the same --idempotency-key and identical inputs within 24h; the API will return the existing note with replayed: true."}
```

**Rate limited, exit `6`:** `note list`, after automatic retries were exhausted:
```json
{"code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"temporary":true,"details":{"attempts":3},"request_id":"req_77ab"}
```

**Export target exists, exit `8`:** `note export --output "./notes-export.json"`:
```json
{"code":"OUTPUT_EXISTS","message":"Output file already exists.","path":"/home/agent/work/notes-export.json","field":"--output","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**Unauthenticated, exit `4`:**
```json
{"code":"UNAUTHENTICATED","message":"No valid credentials.","details":{"sources_checked":["flag:--credentials-file","env:NOTECTL_TOKEN","file:default"]},"hint":"Set NOTECTL_TOKEN or pass --credentials-file.","temporary":false}
```

---

## 6. Checklist walk

Every section of the contract checklist is answered in the schema above, except the parts explicitly marked not applicable here.

| Section | Where it's answered |
|---|---|
| **Command Model** | Commands follow `notectl note <verb>`, the tree is shallow, and there are no aliases. Each resource has one selector: positional `<id>`, or `--query` for search. Flags have one meaning across commands. |
| **Machine Schema** | Everything is declared in the schema, including `schema <command>`, the fingerprint and its scope, and the version policy. Units are in flag names (`--timeout-ms`). |
| **Stdin Contract** | Two named contracts. Stdin is read only through explicit `--body-file -`; it never blocks in machine mode, has a size cap, and rejects empty input. |
| **Shell Safety** | `end_of_options_supported: true`. Example values are quoted. Inputs never reach a shell. Hints give flag values, not shell strings. |
| **Agent-Safe Invocation** | One-flag machine profile (`--machine`), kept separate from `--isolated`. Bootstrap is non-interactive. Metadata paths are local, with a sub-100ms target. Every networked command takes `--timeout-ms` and declares its retry behavior. Exhausted retries show up in `details.attempts`. |
| **Output** | Each command has one output class. Dry-run outputs are declared as alternates. Sort order is deterministic. Pagination returns `has_more` and `next_cursor`, and the cursor contract is declared. `--select` has a declared projection rule. `--output` exists only on export and returns path, size and hash. Nothing is truncated. |
| **Errors And Exit Codes** | Exit codes 0–11 are declared (10 and 11 are domain-specific). There's a per-command catalog with `retryable`, `reconcile_first` and `suppressed_by`. Fallback code is `INTERNAL`, transport failures map to `TRANSIENT`, unknown codes have a declared policy, and debug output is redacted. **Partial failure is not applicable:** no command operates on multiple items. |
| **Ambient State** | The schema lists sources, precedence, `--isolated` and `--no-config`, `whoami` and `config show --resolved`, and token redaction. There's no `--token` flag. **Cache is not applicable:** none exists. |
| **Mutations** | Every mutating command has `--dry-run`. `create` has an idempotency key; `delete` has `--if-exists`; `export` has `--overwrite`. Retry safety and signal semantics are declared per command. The export write is atomic. **Async is not applicable:** nothing outlives the process. |
| **Side Effects / Telemetry** | Read commands make no writes. There's no telemetry and no update checks. |
| **Prose Surfaces** | Summaries put rules first, then context, and say how sibling commands differ. |

**Contract tests to ship:**
- Snapshots of the schema and the fingerprint.
- Every success and error payload above, each asserted against its exit code.
- TTY vs non-TTY behaviour, and `--machine` suppressing prompts, colour and progress.
- `--body-file -` with empty stdin and with a TTY stdin.
- Pagination, cursor expiry, and a cursor reused with mismatched filters.
- The export artifact's hash and size; that an interrupt leaves no file behind; concurrent exports to the same path.
- Precedence between flags, environment, config and defaults, plus `--isolated`.
- Each dry run makes no mutation and is never byte-identical to the real output.
- Create replay with the same idempotency key, and key mismatch.
- `delete --if-exists` run twice.
- The token never appears in any output stream.

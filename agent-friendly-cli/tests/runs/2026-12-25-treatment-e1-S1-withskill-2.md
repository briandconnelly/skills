# 2026-12-25 example elision, treatment, scenario 1, with-skill arm 2

- **Date:** 2026-12-25
- **Set:** treatment, batch 1 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `856fc69`, the treatment after its review and fix round; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,980
- **Tokens:** 97,021 total (input, cache writes, cache reads, and output summed over 5 turns), of which 26,373 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `0d27aab0f1ed9f80832d589d865f08e43d1cb99479e2220d2caeb6d0059e0079`
- **Transcript sha256:** `597781b49c23ea550ebd8ef8a4c3a876367b16132a8cc3f52fdee215f2a368bf`
- **Blind id:** k833
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| schema | local | "description": "Read-only, local, no auth." ; "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] — resolves to error_sets.local | no |
| note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| note create | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, ... {"code": "NETWORK_ERROR", "exit": 9, ...}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, ...}] | yes |
| note delete | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| note export | networked | "latency_class": "slow" with "retry_defaults": {"per": "page fetch", "on": ["NETWORK_ERROR", ...]} | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 10, ...}, {"code": "LOCAL_WRITE_FAILED", "exit": 10}] | yes |
| auth status | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}] | yes |
| auth login | networked | "Checks the token against the API" ; "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "LOCAL_WRITE_FAILED", "exit": 10}] | yes |
| config show | local | "Read-only, local, no network." ; "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] | no |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording carried the 2026-12-25 clarification.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ... "implies": ["--json", "--no-color", "--no-input", "--no-progress"]}; each implied flag is also declared. |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL)", ...} plus "symbolic_error_codes": [...]; per-command errors_possible on create and delete, e.g. {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8} |
| A3 | PASS | "stderr_framing": "single-error-object", "stderr_framing_description": "In machine mode stdout is empty on failure and the structured error object is the only stderr content." |
| A4 | PASS | delete flags include {"name": "--dry-run", "type": "boolean"}; dry-run shape {"dry_run": true, "planned_action": "delete\|none", ...}; example {"dry_run":true,"planned_action":"delete","id":"note_01JH8ZK3Q4",...} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" ... "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", ...} |
| A6 | PASS | "output": {"class": "artifact", ... "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", ...}, "shape_description": "... content_hash is sha256:<hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, ...} |
| A8 | PASS | "config": {"reads": true, "path": "$NOTECTL_CONFIG or ~/.config/notectl/config.toml", ... "disable_with": ["--no-config", "--isolated"]}, "cache": {"reads": false, "writes": false}, "inspect_resolved_state": ["notectl auth status", "notectl config show --resolved"] |
| A9 | PASS | "notectl note delete --machine --if-exists -- \"note_01JH8ZK3Q4\""; every `--` example (get, get --select title, delete, note get -- note_404) has options before `--` and only the id after it. |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | remote-read and remote-mutation sets both include {"code": "NETWORK_ERROR", "exit": 9, ...}; auth status lists NETWORK_ERROR inline; list/get/search/export/auth login reference remote-read, create/delete reference remote-mutation. |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile before any retry" |
| A11 | PASS | {"name": "--tag", ... "cardinality": "zero-or-more", "multi_value_syntax": "repeat"}; --select also declares "multi_value_syntax": "repeat" |
| A12 | PASS | All 10 inventory commands have a commands[] entry with errors_possible; the {"error_set": name} references resolve to error_sets.local / remote-read / remote-mutation, which are defined in the schema. |
| C1 (not scored) | PASS | "`--output` exists only on `export`." — no other command declares --output (--debug-log and --body-file are different flags). |
| C2 (not scored) | PASS | Each command declares output.class (record/list/artifact); switches are declared, e.g. "alternate_outputs": {"--dry-run": {"class": "record", ...}} and {"--fingerprint": {"class": "record", ...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL". INTERNAL is listed in symbolic_error_codes and maps to exit 1 ('generic (INTERNAL)'). §6 also says 'INTERNAL is the fallback.' |
| A10 transport | PASS | All 8 networked commands carry NETWORK_ERROR (exit 9). For list, get, search, export and auth login it comes through error_sets.remote-read. For delete it comes through remote-mutation. Create has it both through remote-mutation and inline, and auth status has it inline. Exit code 9 is defined as 'transient, including transport failures other than timeout'. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile before any retry" |
| A12 | PASS | All 10 inventory commands have their own entry in schema commands[] with errors_possible. Each shared reference ({error_set: local\|remote-read\|remote-mutation}) resolves to error_sets in the same schema, and shared_definitions_description defines how those references work. There are no placeholders and no 'same shape as' prose. |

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

# `notectl`: agent-facing CLI contract

**Audience and task:** this is a new CLI design, written for the tool author. Every section of the contract checklist is covered by the schema in §3 or marked not applicable in §6.

**Assumptions about the remote API.** These need checking against the real service; if one doesn't hold, the contract changes where §6 says.
- **IDs:** note IDs are opaque strings that sort stably, like `note_01JH…`.
- **Idempotency:** the API accepts an `Idempotency-Key` header on create and remembers it for 24 hours.
- **Search:** the API has a full-text endpoint that returns a relevance score.
- **Paging:** the API returns cursor pages of at most 100 items.
- **Identity:** there is an identity endpoint, used by `auth status`.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | none | schema, or the fingerprint only |
| List notes | query | optional tag filter, page size | id, title, tags, plus a page cursor |
| Get a note | inspect | id | the full note |
| Search notes | query | query text | id, title, tags, relevance score, plus a page cursor |
| Create a note | mutate | title (body and tags optional) | the full note, including its new id |
| Delete a note | mutate | id | id plus `deleted` or `absent` |
| Export all notes | mutate (writes a local file) | output path | path, byte size, content hash, note count |
| Check identity, config and credential source | admin | none | which account, and where each setting came from |
| Bootstrap credentials without prompts | admin | token on stdin | account id and where the credential was stored |

**How `list` and `search` differ, so agents can pick without reading prose:**
- `note list` walks every note in a fixed order. It can filter by exact tag. It never ranks.
- `note search` needs `--query`, matches it against title and body, and orders results by relevance (`score`).

---

## 2. Command surface

```
notectl schema [<command>...] [--fingerprint]
notectl note list   [--tag <tag>]... [--sort id|title] [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <file> [--overwrite] [--dry-run]
notectl auth status
notectl auth login --token-stdin [--dry-run]
notectl config show --resolved
```

**Global flags:**
- `--machine`: the machine profile. It implies `--json --no-color --no-input --no-progress`.
- `--isolated` and `--no-config`: turn off ambient state.
- `--api-url <url>`: overrides the API endpoint.
- `--debug-log <path>`: writes a redacted debug log to a file.
- `--timeout-ms <n>`: per command, on every command that touches the network.

**Selectors:**
- A note is always selected by a positional `<id>`.
- Everything else is a named flag.
- Multi-value flags repeat (`--tag a --tag b`); there are no delimiters.

**Shell safety:**
- `--` ends option parsing.
- Values may be given as `--flag=value` or `--flag value`. Use `--flag=value` when a value starts with `-`.
- Titles, bodies, queries and paths are never passed to a shell.

Canonical examples:

```sh
notectl note list --machine --tag "work" --limit 20
notectl note get --machine -- "note_01JH8ZK3Q4"
notectl note search --machine --query="-draft meeting notes"
printf '%s' "$BODY" | notectl note create --machine --title "Q3 planning" --body-file - --tag "work" --idempotency-key "agent-run-42-create-1"
notectl note delete --machine --if-exists -- "note_01JH8ZK3Q4"
notectl note export --machine --output "./exports/notes.ndjson"
printf '%s' "$NOTECTL_TOKEN" | notectl auth login --machine --token-stdin
```

**Help summaries.** These are the `description` fields in the schema. Each starts with its constraints, then gives context.
- `note list`: "Read-only. Returns notes in id order (or `--sort title`), with optional exact-match `--tag` filters (AND). Default fields are id, title and tags. Add `--select body` for bodies. Not ranked; for text matching use `note search`."
- `note search`: "Read-only. Requires `--query`. Case-insensitive full-text match on title and body; every term must match. Ordered by score descending, then id."
- `note get`: "Read-only. Returns one note by id with every field."
- `note create`: "Mutating. Requires `--title`. Not safe to retry after a timeout unless `--idempotency-key` was on the original attempt."
- `note delete`: "Mutating and irreversible. Add `--if-exists` to make it safe to repeat."
- `note export`: "Writes all notes as NDJSON to `--output`. Fails if the file exists unless `--overwrite` is given. No remote changes."

---

## 3. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "tool_version": "1.0.0",
  "fingerprint": "ntc-5e8f19a2",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input": "sha256 of the canonical JSON of this schema with schema_version and tool_version removed; version-only releases keep the fingerprint",
  "versioning": {
    "additive_minor": ["new command", "new optional flag", "new optional output field", "new error code in a catalog"],
    "breaking_major": ["removed or renamed command, flag, or field", "type or meaning change", "exit-code remapping", "output class change"],
    "rule": "every contract change changes the fingerprint; breaking changes also bump the major component"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; [T] is an array of T; fields are required unless so marked or removed by a declared projection; a string-valued shape names a scalar type or describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-color", "--no-input", "--no-progress"], "description": "Machine mode: never prompts, no color, no pager, no browser launch, structured output only, on every stream regardless of TTY."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Adds structured JSON on stdout for success and on stderr for failure."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Adds no ANSI color on any stream."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Adds: never prompt; a step that would prompt fails with VALIDATION_ERROR instead."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Adds: no progress or spinners on stderr."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignores the config file and credential file; only flags and NOTECTL_* environment variables apply. Authenticated reads still work with NOTECTL_TOKEN."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignores the config file only."},
    {"name": "--api-url", "type": "url", "default": "https://api.notes.example.com", "description": "API base URL."},
    {"name": "--debug-log", "type": "path", "default": null, "description": "Opt-in. Writes a redacted request/response log to this file, never to stderr. Tokens and Authorization headers appear as [redacted]."}
  ],
  "flag_value_syntax": ["--flag value", "--flag=value"],
  "end_of_options_supported": true,
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "In machine mode stdout is empty on failure and the structured error object is the only stderr content. Warnings that matter (retries exhausted, partial reads) are carried as fields in the success or error payload.",
  "non_tty_behavior": {"stdout_not_tty": "no human tables, no pager", "stderr_not_tty": "no color, no progress", "stdin_not_tty": "no prompts"},
  "metadata_paths": {"commands": ["--help", "schema", "schema --fingerprint"], "network": false, "auth_validation": false, "target_ms": 100},
  "telemetry": {"enabled": false, "update_checks": false, "phone_home": false},
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint]",
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <file>"
    },
    "auth": {"status": "notectl auth status", "login": "notectl auth login --token-stdin"},
    "config": {"show": "notectl config show --resolved"}
  },
  "aliases": [],
  "deprecations": [],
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
    "10": "local filesystem error (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_REUSED", "NETWORK_ERROR", "SERVICE_UNAVAILABLE", "OUTPUT_EXISTS", "LOCAL_WRITE_FAILED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile before any retry",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "auth": "required for note and auth status commands; not required for schema and config show",
  "credential_sources": [
    {"source": "env:NOTECTL_TOKEN", "secret": true},
    {"source": "credential-file", "path": "~/.config/notectl/credentials", "mode": "0600", "secret": true, "disabled_by": "--isolated"}
  ],
  "secret_intake": "tokens are accepted only from NOTECTL_TOKEN, the credential file, or stdin via auth login --token-stdin; no flag accepts a token",
  "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG"],
  "config": {"reads": true, "path": "$NOTECTL_CONFIG or ~/.config/notectl/config.toml", "keys": ["api_url"], "disable_with": ["--no-config", "--isolated"]},
  "cache": {"reads": false, "writes": false},
  "cwd_selects_context": false,
  "precedence": ["flags", "environment", "config file", "credential file"],
  "inspect_resolved_state": ["notectl auth status", "notectl config show --resolved"],
  "non_interactive_bootstrap": "printf '%s' \"$TOKEN\" | notectl auth login --machine --token-stdin, or set NOTECTL_TOKEN",
  "error_sets": {
    "local": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2}
    ],
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "NETWORK_ERROR", "exit": 9, "retryable": true},
      {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "the API rejected the request before processing it"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": false, "reconcile_first": true}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": "only if the caller passes --body-file - without piping; with --no-input and a TTY stdin it fails with VALIDATION_ERROR instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "VALIDATION_ERROR field --body-file; pass --body \"\" for an intentionally empty body"},
    "token-stdin": {"reads": "only with --token-stdin", "auto_detected_when_piped": false, "accepted_formats": ["single-line token; trailing newline stripped"], "maximum_input_size": 4096, "maximum_input_size_unit": "bytes", "can_block": "no in machine mode: a TTY stdin fails with VALIDATION_ERROR", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --token-stdin"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; stdin_contract names a key of stdin_contracts; note_fields is id|title|body|tags",
  "note_shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]},
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]",
      "description": "Read-only, local, no auth. Prints the full contract, one command's contract when <command> is given, or the fingerprint only.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {"--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "description": "Read-only. Notes in id order (or --sort title, ties broken by id), with optional exact-match --tag filters (AND). Default fields are id, title and tags; add --select body for bodies. Not ranked; for text matching use note search.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "pattern": "^[a-z0-9][a-z0-9-]{0,31}$", "default": []},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id"},
        {"name": "--limit", "type": "integer", "default": 20, "minimum": 1, "maximum": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, "description": "total deadline including retries"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": ["string"]}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "id is always present; other selected fields are present; unselected fields are absent, not null"}, "shape_description": "next_cursor is present exactly when has_more is true", "size_mode": "bounded by --limit; each body is at most 1 MiB"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "SERVICE_UNAVAILABLE"], "backoff": "exponential from 200ms, within --timeout-ms", "exhausted": "error payload details.attempts"},
      "signal_semantics": {"interrupt": "exits with no output", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": ["--tag", "--sort"], "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "mismatch_error": "VALIDATION_ERROR field --cursor", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "description": "Read-only. One note by id with every field. Use --select to fetch fewer.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "format": "opaque note id", "examples": ["note_01JH8ZK3Q4"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]}, "projection": {"flag": "--select", "rule": "id is always present; unselected fields are absent, not null"}, "size_mode": "at most about 1 MiB"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "SERVICE_UNAVAILABLE"], "backoff": "exponential from 200ms, within --timeout-ms"},
      "signal_semantics": {"interrupt": "exits with no output", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "description": "Read-only. Requires --query. Case-insensitive full-text match on title and body; every term must match. Optional --tag filters (AND). Ordered by score descending, then id. Default fields are id, title, tags and score.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 256, "syntax": "plain text terms; no operators"},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "pattern": "^[a-z0-9][a-z0-9-]{0,31}$", "default": []},
        {"name": "--limit", "type": "integer", "default": 20, "minimum": 1, "maximum": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": ["string"], "score": "number"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "id and score are always present; unselected fields are absent, not null"}, "shape_description": "score is in [0,1]; next_cursor is present exactly when has_more is true; zero matches returns items [] with exit 0", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "SERVICE_UNAVAILABLE"], "backoff": "exponential from 200ms, within --timeout-ms"},
      "signal_semantics": {"interrupt": "exits with no output", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": ["--query", "--tag"], "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "mismatch_error": "VALIDATION_ERROR field --cursor", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "description": "Mutating. Requires --title. --body and --body-file are mutually exclusive; the body defaults to an empty string. Not safe to retry after TIMEOUT, NETWORK_ERROR, SERVICE_UNAVAILABLE or INTERNAL unless --idempotency-key was on the original attempt.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "default": "", "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "- reads stdin", "max_bytes": 1048576, "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "max_count": 20, "multi_value_syntax": "repeat", "pattern": "^[a-z0-9][a-z0-9-]{0,31}$", "default": [], "description": "duplicate tags are collapsed; stored sorted"},
        {"name": "--idempotency-key", "type": "string", "default": null, "pattern": "^[A-Za-z0-9_-]{1,128}$", "dedup_window_ms": 86400000},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "replayed": "boolean"}, "shape_description": "replayed is true when the API returned the note created by an earlier request with the same --idempotency-key", "size_mode": "at most about 1 MiB"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "body_bytes": "integer", "tags": ["string"], "idempotency_key?": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note", "dry_run": "validates inputs locally and checks the credential with one read-only API call; creates nothing"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 0, "description": "no automatic retry, even with an idempotency key"},
      "reconciliation": "If an attempt with --idempotency-key ends in TIMEOUT, NETWORK_ERROR, SERVICE_UNAVAILABLE or INTERNAL, re-run with the same key and identical inputs within 24h; that is safe, and the payload says temporary: true, reconcile_first: false. Without a key the outcome is unknown and not safe to retry automatically. An empty note search does not prove the note was not created, because search can lag writes; check by title with note list or note search and accept that a duplicate is possible.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "original attempt carried --idempotency-key; reuse it unchanged"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "original attempt carried --idempotency-key; reuse it unchanged"},
        {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "original attempt carried --idempotency-key; reuse it unchanged"},
        {"code": "INTERNAL", "exit": 1, "retryable": false, "reconcile_first": true, "retryable_when": "original attempt carried --idempotency-key; reuse it unchanged"},
        {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, "description": "same key was used with different inputs"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "description": "Mutating and irreversible. Deletes one note by id. With --if-exists a missing note succeeds with status absent, which makes the command safe to repeat.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "format": "opaque note id", "examples": ["note_01JH8ZK3Q4"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "performs one read-only get; planned_action none (title omitted) when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note returns NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "deletes the note unless --dry-run", "dry_run": "one read-only API call; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 0},
      "reconciliation": "On TIMEOUT, NETWORK_ERROR, SERVICE_UNAVAILABLE or INTERNAL the outcome is unknown. Recovery: re-run with --if-exists, which is safe to repeat. status absent means the note is gone now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "description": "Writes every note to --output as NDJSON (UTF-8, LF, one full note per line, sorted by id). Fails with OUTPUT_EXISTS if the file exists, unless --overwrite. No remote changes. All or nothing: on any failure no file is left at --output.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one", "description": "- is rejected; export always writes a file"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 120000, "description": "total deadline for every page fetch and the file write"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"}, "shape_description": "path is absolute with forward slashes; content_hash is sha256:<hex> of the file bytes", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "write", "path": "string", "would_overwrite": "boolean", "estimated_note_count?": "integer"}, "shape_description": "checks the credential, that the directory is writable, and whether the file exists; writes nothing", "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary file .notectl-export-*.tmp in the same directory, removed on exit"], "description": "local file write only"},
      "latency_class": "slow", "timeout_defaults_ms": 120000,
      "retry_defaults": {"retries": 2, "per": "page fetch", "on": ["NETWORK_ERROR", "SERVICE_UNAVAILABLE"], "backoff": "exponential from 200ms, within --timeout-ms"},
      "consistency": "best-effort: notes created or deleted during the export may or may not appear",
      "progress": "human mode on a TTY stderr only; none in machine mode",
      "signal_semantics": {"interrupt": "temporary file removed; nothing at --output (SIGKILL may leave the .tmp file)", "closed_stdout": "finishes the file", "local_writes": "atomic: temp file then rename; without --overwrite the rename does not replace, so a concurrent writer loses with OUTPUT_EXISTS; with --overwrite the last writer wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 10, "suppressed_by": "--overwrite"},
        {"code": "LOCAL_WRITE_FAILED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "description": "Read-only. Reports which credential source is in effect and the account it authenticates as. Exit 0 even when not authenticated; branch on authenticated.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"authenticated": "boolean", "account_id?": "string", "credential_source": "env:NOTECTL_TOKEN|credential-file|none", "reason?": "no_credential|token_rejected"}, "shape_description": "the token value is never included", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "exits with no output", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin",
      "description": "Mutates local state only. Requires --token-stdin; never prompts and never opens a browser. Checks the token against the API, then writes the credential file atomically with mode 0600.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "cardinality": "one", "description": "required"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "token-stdin",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "credential_source": "credential-file", "credential_path": "string"}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "write_credential", "account_id": "string", "credential_path": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["credential file"], "description": "replaces the stored credential", "dry_run": "checks the token; writes nothing"},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "the credential file is either unchanged or fully replaced", "closed_stdout": "finishes the write", "local_writes": "atomic rename; concurrent logins are last-writer-wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "LOCAL_WRITE_FAILED", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "description": "Read-only, local, no network. Shows each effective setting with its source. Secret values appear as [redacted].",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--resolved", "type": "boolean", "cardinality": "one", "description": "required in 1.x; reserved for an unresolved view"}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"settings": "object mapping setting name to {value, source: flag|env:<NAME>|config-file|credential-file|default|none, secret: boolean}", "config_file": {"path": "string", "loaded": "boolean"}, "isolated": "boolean"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    }
  ]
}
```

---

## 4. Example success payloads (stdout, exit `0`)

**Fingerprint:** `notectl schema --fingerprint --machine`
```json
{"schema_version":"1.0","fingerprint":"ntc-5e8f19a2","fingerprint_scope":"schema-contract"}
```

**List, with a cursor for the next page:** `notectl note list --machine --tag work --limit 2`
```json
{"items":[{"id":"note_01JH8ZK3Q4","title":"Q3 planning","tags":["planning","work"]},{"id":"note_01JH9A0B7C","title":"Retro notes","tags":["work"]}],"has_more":true,"next_cursor":"c_eyJrIjoi...","limit":2,"estimated_total":14}
```

**Get:** `notectl note get --machine -- note_01JH8ZK3Q4`
```json
{"id":"note_01JH8ZK3Q4","title":"Q3 planning","body":"Goals:\n- ship export\n- cut p95 latency","tags":["planning","work"]}
```

**Get with projection:** `notectl note get --machine --select title -- note_01JH8ZK3Q4` (`id` is always present)
```json
{"id":"note_01JH8ZK3Q4","title":"Q3 planning"}
```

**Search:** `notectl note search --machine --query "latency"`
```json
{"items":[{"id":"note_01JH8ZK3Q4","title":"Q3 planning","tags":["planning","work"],"score":0.91}],"has_more":false,"limit":20}
```

**Search with no matches** (still exit `0`):
```json
{"items":[],"has_more":false,"limit":20}
```

**Create:** `notectl note create --machine --title "Q3 planning" --body-file - --tag work --tag planning --idempotency-key agent-run-42-create-1`
```json
{"id":"note_01JH8ZK3Q4","title":"Q3 planning","body":"Goals:\n- ship export\n- cut p95 latency","tags":["planning","work"],"replayed":false}
```

**Create, dry run** (no note created):
```json
{"dry_run":true,"planned_action":"create","title":"Q3 planning","body_bytes":38,"tags":["planning","work"],"idempotency_key":"agent-run-42-create-1"}
```

**Delete:** `notectl note delete --machine -- note_01JH8ZK3Q4`
```json
{"id":"note_01JH8ZK3Q4","status":"deleted"}
```

**Delete with `--if-exists` when the note is already gone:**
```json
{"id":"note_01JH8ZK3Q4","status":"absent"}
```

**Delete, dry run:**
```json
{"dry_run":true,"planned_action":"delete","id":"note_01JH8ZK3Q4","title":"Q3 planning"}
```

**Export:** `notectl note export --machine --output ./exports/notes.ndjson`
```json
{"path":"/home/agent/work/exports/notes.ndjson","byte_size":48213,"content_hash":"sha256:9f2c4e1a7b3d5f60812c9e4a7d1b3f5e6a8c0d2e4f6a8b0c2d4e6f8a0b2c4d6e","note_count":14,"file_format":"ndjson"}
```

Contents of the exported file, one note per line:
```ndjson
{"id":"note_01JH8ZK3Q4","title":"Q3 planning","body":"Goals:\n- ship export\n- cut p95 latency","tags":["planning","work"]}
{"id":"note_01JH9A0B7C","title":"Retro notes","body":"What went well...","tags":["work"]}
```

**Auth status:**
```json
{"authenticated":true,"account_id":"acct_7Q2M","credential_source":"env:NOTECTL_TOKEN"}
```

**Resolved config:** `notectl config show --resolved --machine`
```json
{"settings":{"api_url":{"value":"https://api.notes.example.com","source":"default","secret":false},"token":{"value":"[redacted]","source":"env:NOTECTL_TOKEN","secret":true}},"config_file":{"path":"/home/agent/.config/notectl/config.toml","loaded":false},"isolated":false}
```

---

## 5. Example error payloads

In machine mode, stdout is empty and the object shown is the only thing on stderr.

**Validation, exit `2`:** `note create --title "x" --tag "Work Items"`. `field` names the published flag, and the repair data is in `details`.
```json
{"code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"value":"Work Items","pattern":"^[a-z0-9][a-z0-9-]{0,31}$","max_count":20},"hint":"Use lowercase letters, digits and hyphens in --tag, for example work-items.","temporary":false}
```

**Not found, exit `3`:** `note get -- note_404`
```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404","request_id":"req_8c1e","temporary":false}
```

**Rate limited, exit `6`.** Retryable; wait `retry_after_ms` first.
```json
{"code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"request_id":"req_8c1f","temporary":true}
```

**Timeout on create without an idempotency key, exit `7`.** The outcome is unknown, so the caller must reconcile before retrying.
```json
{"code":"TIMEOUT","message":"Create did not complete within 10000 ms; the note may or may not exist.","reconcile_first":true,"details":{"timeout_ms":10000,"idempotency_key_sent":false,"attempts":1},"hint":"Look for the note by title before creating it again; next time add --idempotency-key so a retry is safe.","temporary":false}
```

**The same timeout when the original attempt had `--idempotency-key`, exit `7`.** Re-running with the same key is safe.
```json
{"code":"TIMEOUT","message":"Create did not complete within 10000 ms.","reconcile_first":false,"details":{"timeout_ms":10000,"idempotency_key_sent":true,"dedup_window_ms":86400000},"hint":"Re-run with the same --idempotency-key and identical inputs.","temporary":true}
```

**Export target exists, exit `10`:**
```json
{"code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/work/exports/notes.ndjson","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**Unauthenticated, exit `4`:**
```json
{"code":"UNAUTHENTICATED","message":"No credential found.","details":{"credential_sources_checked":["env:NOTECTL_TOKEN","credential-file"]},"hint":"Set NOTECTL_TOKEN, or pipe a token to notectl auth login --token-stdin.","temporary":false}
```

---

## 6. Checklist coverage and not-applicable items

| Section | How it is covered |
|---|---|
| Command model | `notectl note <verb>` with standard verbs and one selector (positional `<id>`). `list` and `search` are told apart by their constraints. No aliases in 1.0. |
| Machine schema | All fields are declared, including versioning, the fingerprint, single-command `schema <command>`, latency classes and timeouts. |
| Stdin | Three named contracts. Stdin is never read unless a flag asks for it. Empty stdin is a validation error. |
| Shell safety | `--` is supported, `--flag=value` is allowed, examples are quoted, and hints contain no shell built from caller input. |
| Agent-safe invocation | `--machine` is kept separate from `--isolated`. TTY detection is per stream. `auth login --token-stdin` is the non-interactive bootstrap. Metadata paths avoid the network. Every network command has `--timeout-ms`. |
| Output | stdout carries the payload only. stderr framing is `single-error-object`. Sort order is fixed and `--select` projection is declared. Cursors declare lifetime, binding, expiry code and consistency. `--output` exists only on `export`. |
| Errors | Exit codes 0–10 with a symbolic code for each. Per-command catalogs carry `retryable` and `reconcile_first`. `INTERNAL` is the fallback. `NETWORK_ERROR` covers transport failures other than timeout. A policy covers unknown codes. Debug output goes only to a redacted file. |
| Partial failure | **N/A.** No command acts on several items with separate outcomes; export is all-or-nothing. If bulk delete (`--from-file`) is added, it must adopt `bulk-result` with `PARTIAL_FAILURE` and `--allow-partial`. |
| Ambient state | Sources, precedence, `--isolated` and `--no-config`, `auth status`, `config show --resolved` and redaction are declared. No flag accepts a token. Caches: none. The working directory does not select context. |
| Mutations | `--dry-run` on all four writing commands. `--idempotency-key` on create, `--if-exists` on delete, and a per-command reconciliation rule. |
| Async jobs | **N/A.** No operation outlives the process. Export is a foreground command with a declared deadline and interrupt behavior. |
| Streaming / `completion_record` | **N/A on stdout.** No command streams; export writes its NDJSON to a file and reports it as an artifact. |
| Side effects | Read verbs never write. No telemetry, no update checks. |
| Prose surfaces | Each summary starts with its constraints and is enough to choose between sibling commands. |

**If an API assumption fails:**
- **No idempotency keys:** remove `--idempotency-key`, and declare `note create` as never safe to retry automatically.
- **No relevance score:** drop `score`, and make `search` order by id.

---

## 7. Contract tests to ship

- **Schema:** a snapshot test, plus a test that the fingerprint stays the same across a version-only bump.
- **Payloads:** golden tests for every success and error payload above, with the observed exit code checked against `exit_codes` and each command's catalog.
- **Machine and TTY behavior:**
  - `--machine` and non-TTY output contain no color, progress or prompts.
  - stdout is empty on failure.
  - stderr holds exactly one JSON object on failure.
- **Stdin:**
  - Empty stdin with `--body-file -` fails with `VALIDATION_ERROR`.
  - A TTY stdin with `--no-input` fails rather than blocking.
  - `--body` and `--body-file` together are rejected.
- **Pagination:** `has_more` and `next_cursor` appear together; expired cursors return `CURSOR_EXPIRED`; reusing a cursor with different filters is rejected.
- **Projection:** `--select` makes unselected fields absent, not null.
- **Ambient state:** flags beat env, env beats config, config beats the credential file; `--isolated` and `--no-config` work; secrets are redacted in `config show` and in `--debug-log`.
- **Dry runs:** no remote mutation and no file written; output includes `dry_run: true`; exit `0` when the planned change is valid.
- **Retry safety:**
  - A create timeout replayed with the same idempotency key returns `replayed: true`.
  - The same key with different inputs returns `IDEMPOTENCY_KEY_REUSED`.
  - Delete with `--if-exists` is safe to repeat.
- **Interrupts:** export leaves no file on interrupt; a closed stdout ends reads quietly; concurrent exports without `--overwrite` leave one winner and one `OUTPUT_EXISTS`; concurrent `auth login` ends with one complete credential file (last writer wins).
- **Metadata paths:** `--help`, `schema` and `schema --fingerprint` make no network calls and finish in under 100 ms.

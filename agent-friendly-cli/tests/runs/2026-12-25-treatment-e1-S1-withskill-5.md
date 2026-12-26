# 2026-12-25 example elision, treatment, scenario 1, with-skill arm 5

- **Date:** 2026-12-25
- **Set:** treatment, batch 2 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `856fc69`, the treatment after its review and fix round; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,357
- **Tokens:** 94,676 total (input, cache writes, cache reads, and output summed over 5 turns), of which 24,028 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `491db3d74e8f8d1cd4e5c42d3b4abd276cbb0576b5bd636b78e960d195caeba9`
- **Transcript sha256:** `191ac2bf307c6c570bbf42a04696f1c3653d462cfa2473da52f0e69cbf09b928`
- **Blind id:** k714
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "latency_class": "local" ... "metadata_path": "no network, no auth check, no config read" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl whoami | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}] (resolves to error_sets.remote-read) | yes |
| notectl config show | local | "latency_class": "local", "timeout_defaults_ms": null; "No network traffic from `schema`, `config show`" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl note list | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, ... {"code": "TRANSIENT", "exit": 9, ...}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8}] | yes |
| notectl note delete | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "latency_class": "slow", "timeout_defaults_ms": 300000; auth required_by includes "note export" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", ...}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording carried the 2026-12-25 clarification.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] with global_flags {"name": "--machine", ... "implies": ["--json", "--no-progress", "--no-color"]}, and each implied flag is declared too |
| A2 | PASS | "exit_codes": {"0": "success", ... "10": ...}, "symbolic_error_codes": [...]; delete "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, ...}] |
| A3 | PASS | "stderr_framing": "single-error-object", "stderr_framing_description": "in machine mode, on failure the structured error object is the only stderr content, and stdout is empty" |
| A4 | PASS | "The `create` and `delete` verbs are the explicit trigger for a change."; delete --dry-run output {"dry_run":true,"planned_action":"delete",...} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" ... "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...}, "shape_description": "path is absolute; content_hash is sha256:<hex>" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000} |
| A8 | PASS | "ambient_state": {... "cache": {"reads": false, "writes": false}, ... "disable": "--isolated ... or --no-config ...", "inspect": ["notectl config show", "notectl whoami"]} |
| A9 | PASS | "notectl note delete --machine -- -legacy-id" (the only `--` example; options come first, the operand comes after) |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | remote-read and remote-mutation both include {"code": "TRANSIENT", "exit": 9, ...}; exit 9 = "transient, including transport failures other than timeout"; whoami, list, get, search, export use remote-read, and create and delete use remote-mutation |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile first" |
| A11 | PASS | {"name": "--tag", ... "cardinality": "many", "multi_value_syntax": "repeat"}; --select likewise "multi_value_syntax": "repeat" |
| A12 | PASS | All 9 inventory commands have entries in "commands" with "errors_possible", inline or as {"error_set": ...} references that resolve to "error_sets" in the same schema |
| C1 (not scored) | PASS | "`--output` is used only by export"; no other command declares --output |
| C2 (not scored) | PASS | Each command declares output.class (record/list/artifact); switches are declared in "alternate_outputs": {"--dry-run": {"class": "record", ...}} and {"--summary": {"class": "list", ...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | The schema has "fallback_error_code": "INTERNAL" (exit 1, "generic (INTERNAL)"), and INTERNAL appears in symbolic_error_codes. The checklist walk says "INTERNAL is the fallback". |
| A10 transport | PASS | exit_codes "9": "transient, including transport failures other than timeout" maps to TRANSIENT. TRANSIENT (exit 9) is in both error_sets.remote-read and error_sets.remote-mutation. whoami, list, get, search and export reference remote-read. create and delete reference remote-mutation, and create also has a conditional TRANSIENT override. Every networked command therefore lists TRANSIENT. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no commands are classified unknown) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile first". The checklist walk also notes that unknown_code_policy is declared. |
| A12 | PASS | All nine inventory commands (schema, whoami, config show, note list/get/search/create/delete/export) have their own commands[] entry with an errors_possible list. The shared references point to error_sets.remote-read and error_sets.remote-mutation, which are both defined in the same schema, and shared_definitions_description explains them. No reference is dangling or empty. |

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

This is a new design written for you as the tool's author. It assumes the remote Notes API supports these features. If it doesn't, the flags that depend on them need to change:

| API capability | `notectl` feature that depends on it |
|---|---|
| Cursor pagination, with cursors that last 10 minutes | `--cursor` on `list` and `search` |
| Full-text search | `note search` |
| `Idempotency-Key` on create, remembered for 24 hours | `note create --idempotency-key` |
| A 1 MiB limit on note bodies | `--body` / `--body-file` size limit |
| Token auth with `notes:read` and `notes:write` scopes | `FORBIDDEN` errors and `whoami` |

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | – | schema or fingerprint |
| Check identity and resolved config | inspect | – | account, scopes, where each setting came from |
| List notes | query | optional tag filter and cursor | ids, titles, tags, timestamps, paging info |
| Search notes | query | query text | ids, titles, snippet, score, paging info |
| Get a note | inspect | id | the full note |
| Create a note | mutate | title (body and tags optional) | the created note, including its `id` |
| Delete a note | mutate | id | id and outcome (`deleted` or `absent`) |
| Export all notes | query, writes a local file | output path | path, byte size, content hash, note count |

**`list` vs `search`:** `list` walks every note in a fixed sort order, optionally narrowed to exact tags. `search` ranks notes by how well their text matches a query. Each command's one-line summary is enough to choose between them.

**Deliberately left out:**
- **`note update`:** not requested.
- **Bulk delete:** not requested. If it's added later, it should be `--from-file`, with output class `bulk-result`.
- **Interactive login:** not needed. Tokens come only from an environment variable or a credentials file, so there is no interactive flow that would need a non-interactive alternative.

## 2. Command surface

```
notectl schema [<command>...] [--fingerprint | --summary]
notectl whoami
notectl config show
notectl note list    [--tag <tag>]... [--sort updated-desc|created-desc|title-asc] [--limit <n>] [--cursor <c>]
notectl note get     <id> [--select <field>]...
notectl note search  --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]
notectl note create  --title <title> [--tag <tag>]... [--body <text> | --body-file <path|->] [--idempotency-key <key>] [--dry-run]
notectl note delete  <id> [--if-exists] [--dry-run]
notectl note export  --output <file> [--force]
```

**Global flags**
- `--machine` is the machine profile. It turns on `--json`, `--no-progress` and `--no-color`.
- `--isolated` and `--no-config` turn off ambient state. They are separate from `--machine`.
- `--api-url <url>` overrides the API endpoint.
- `--debug-log <path>` writes a redacted request trace to a file.
- Every command that uses the network takes `--timeout-ms`.

**Naming and argument rules**
- The structure is noun then verb. `note` is the only resource noun.
- There are no aliases.
- The only positional argument is a note's `id`, on `get` and `delete`. Every other input is a named flag.
- `--` ends option parsing, which keeps ids or values that start with `-` from being read as flags. Every option must come before `--`.

**Prompts and side effects**
- `notectl` never prompts, in any mode. The `create` and `delete` verbs are the explicit trigger for a change.
- There is no telemetry, no update check and no pager.

**Help summaries.** These are written so the constraints come first and the context after:

| Command | Summary |
|---|---|
| `note list` | Read-only. Pages through all notes in a fixed order (default: most recently updated first, ties broken by id). `--tag` narrows to notes that have *all* the given tags. Bodies are not included; use `note get`. |
| `note search` | Read-only. Requires `--query`. Returns notes ranked by how well their title and body match the text, each with a snippet of up to 200 characters. Use `list` when you want every note rather than matches. |
| `note get` | Read-only. Returns one note by id, including the full body. Use `--select` to skip the body. |
| `note create` | Changes data. Requires `--title`. The body comes from `--body` or `--body-file` (`-` means stdin), never both. Pass `--idempotency-key` so a retry after a timeout is safe. |
| `note delete` | Changes data and cannot be undone. Fails with `NOTE_NOT_FOUND` unless `--if-exists` is set. `--dry-run` only reads. |
| `note export` | Writes every note as NDJSON to `--output`, written atomically so there is never a partial file. Fails if the file exists unless `--force` is set. Doesn't change the remote store. |

## 3. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-5e91a0c7",
  "fingerprint_scope": "schema-contract",
  "fingerprint_inputs_include_version": false,
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new error codes in a command catalog"],
    "breaking": ["removing or renaming a command, flag, or field", "changing a type or meaning", "remapping an exit code", "changing a default"],
    "rule": "any contract change changes the fingerprint; additive changes bump the minor version; breaking changes bump the major version"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless marked or removed by a declared projection; [T] is an array of T; a string-valued shape names a scalar type or describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-progress", "--no-color"], "description": "machine mode: structured output only on every stream regardless of TTY; no pager; no browser launch"},
    {"name": "--json", "type": "boolean", "default": false, "description": "structured JSON on stdout and JSON errors on stderr"},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "suppress human progress on stderr"},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "suppress ANSI color"},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "ignore the config file, the credentials file, and every NOTECTL_* environment variable except NOTECTL_TOKEN; the API URL comes from --api-url or the built-in default"},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "ignore the config file only"},
    {"name": "--api-url", "type": "url", "default": "https://api.notes.example/v1", "description": "API base URL; overrides NOTECTL_API_URL and the config file"},
    {"name": "--debug-log", "type": "path", "default": null, "description": "append a redacted HTTP trace to this file; never written to stdout or stderr"}
  ],
  "non_tty_behavior": "evaluated per stream: a non-TTY stdout disables human tables and pagers; a non-TTY stderr disables color and progress; notectl never prompts, so stdin TTY status only matters for --body-file -",
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "in machine mode, on failure the structured error object is the only stderr content, and stdout is empty; on success stderr is empty",
  "end_of_options_supported": true,
  "timestamps": "RFC 3339, UTC, Z suffix",
  "encoding": "UTF-8; numbers are locale-independent JSON numbers; paths are absolute POSIX-style",
  "telemetry": {"enabled": false, "update_checks": false},
  "prompts": "never",
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint | --summary]",
    "whoami": "notectl whoami",
    "config": {"show": "notectl config show"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <title>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <file>"
    }
  },
  "exit_codes": {
    "0": "success",
    "1": "generic (INTERNAL)",
    "2": "usage or validation, including CURSOR_EXPIRED",
    "3": "not found",
    "4": "unauthenticated",
    "5": "forbidden (missing scope)",
    "6": "rate limited",
    "7": "timeout",
    "8": "conflict (IDEMPOTENCY_KEY_REUSED, OUTPUT_EXISTS)",
    "9": "transient, including transport failures other than timeout",
    "10": "local output write failed (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_REUSED", "OUTPUT_EXISTS", "TRANSIENT", "OUTPUT_WRITE_FAILED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile first",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "auth": {
    "required_by": ["whoami", "note list", "note get", "note search", "note create", "note delete", "note export"],
    "not_required_by": ["schema", "config show", "note create --dry-run"],
    "scopes": {"notes:read": ["whoami", "note list", "note get", "note search", "note export", "note delete --dry-run"], "notes:write": ["note create", "note delete"]},
    "bootstrap": "set NOTECTL_TOKEN, or write the token as the first line of the credentials file (mode 0600); there is no interactive login"
  },
  "ambient_state": {
    "credentials": {"sources_in_precedence": ["env NOTECTL_TOKEN", "file at NOTECTL_CREDENTIALS_FILE or ~/.config/notectl/credentials"], "secret": true, "redaction": "never printed; config show reports only presence and source"},
    "config_files": [{"path": "NOTECTL_CONFIG or ~/.config/notectl/config.toml", "keys": ["api_url", "credentials_file"], "disable_with": ["--no-config", "--isolated"]}],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "NOTECTL_CREDENTIALS_FILE"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > environment > config file > built-in defaults",
    "disable": "--isolated (all except NOTECTL_TOKEN) or --no-config (config file only)",
    "inspect": ["notectl config show", "notectl whoami"]
  },
  "error_sets": {
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": false, "can_block_description": "if --body-file - is given and stdin is a TTY, the command fails at once with VALIDATION_ERROR (field --body-file) instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every entry in error_sets[name]; a later entry with the same code overrides it for that command; stdin_contract names a key of stdin_contracts; note_record is {id: string, title: string, body: string, tags: [string], created_at: string, updated_at: string}",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint | --summary]",
      "aliases": [], "deprecations": [], "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false, "mutually_exclusive_with": ["--summary"]},
        {"name": "--summary", "type": "boolean", "default": false, "mutually_exclusive_with": ["--fingerprint"]}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": [{"path": "string", "summary": "string", "read_only": "boolean"}], "has_more": "boolean", "limit": "integer"}, "shape_description": "has_more is always false; limit equals the number of commands", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100, "metadata_path": "no network, no auth check, no config read",
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl whoami",
      "aliases": [], "deprecations": [], "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "display_name": "string", "scopes": ["notes:read|notes:write"], "credential_source": "env:NOTECTL_TOKEN|file", "api_url": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "aliases": [], "deprecations": [], "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"api_url": {"value": "string", "source": "flag|env|config|default"}, "credential": {"present": "boolean", "source": "env:NOTECTL_TOKEN|file|none", "path?": "string"}, "config_file": {"path": "string", "loaded": "boolean"}, "isolated": "boolean"}, "shape_description": "shows resolved values after precedence; the token value is never printed; credential.path is present when source is file", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "aliases": [], "deprecations": [], "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "keep only notes that have every given tag (AND)"},
        {"name": "--sort", "type": "enum", "enum": ["updated-desc", "created-desc", "title-asc"], "default": "updated-desc", "description": "ties are broken by id ascending"},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"], "created_at": "string", "updated_at": "string"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "body is deliberately omitted (use note get); next_cursor is present when has_more is true", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "exits with nothing written", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor, keeping the other flags", "consistency": "best-effort", "cursor_binds": ["--tag", "--sort"]},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "aliases": [], "deprecations": [], "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["note_7Hc2Qx"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags", "created_at", "updated_at"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "note_record", "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null"}, "size_mode": "grows with body; body is at most 1048576 bytes; never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "aliases": [], "deprecations": [], "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "required": true, "min_length": 1, "max_length": 256, "description": "full-text match over title and body"},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "keep only matches that have every given tag (AND)"},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"], "updated_at": "string", "score": "number", "snippet": "string", "snippet_truncated": "boolean"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "sorted by score descending, ties broken by id ascending; score is in [0,1]; snippet is at most 200 characters, and snippet_truncated says whether it was cut; body is omitted", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "exits with nothing written", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor, keeping the other flags", "consistency": "best-effort", "cursor_binds": ["--query", "--tag"]},
      "truncation": {"fields": ["snippet"], "marker": "snippet_truncated"},
      "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <title>",
      "aliases": [], "deprecations": [], "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "max_count": 20, "pattern": "^[a-z0-9_-]{1,50}$"},
        {"name": "--body", "type": "string", "default": "", "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "- reads the body from stdin", "max_bytes": 1048576, "mutually_exclusive_with": ["--body"]},
        {"name": "--idempotency-key", "type": "string", "default": null, "min_length": 1, "max_length": 128, "description": "sent as the API Idempotency-Key; the server keeps it for 24h"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "string", "updated_at": "string", "replayed": "boolean"}, "shape_description": "replayed is true when the server returned the note created earlier under the same --idempotency-key", "size_mode": "grows with body"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer"}, "shape_description": "checked locally against the declared limits; no network call, so neither auth nor scope is verified", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note unless --dry-run is true", "dry_run": "no network calls and no writes"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "after a timeout, interrupt, or transport failure the outcome is unknown. If --idempotency-key was on the original attempt, re-running with the same key and the same inputs within 24h is safe. Without it, the command is not safe to retry automatically: an empty list or search does not prove the note was never created, because reads can lag writes",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "reconcile_first": false, "condition": "--idempotency-key was set"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "reconcile_first": false, "condition": "--idempotency-key was set"},
        {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "aliases": [], "deprecations": [], "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["note_7Hc2Qx"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false, "description": "if the note is absent, exit 0 with status absent"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only appears with --if-exists", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "makes one read-only GET; planned_action is none (and title absent) when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists an absent note returns NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note unless --dry-run is true", "dry_run": "one read-only GET; no writes"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "after a timeout, interrupt, or transport failure the outcome is unknown; delete is repeat-safe with --if-exists, so recover by re-running with --if-exists; status absent shows the note is gone now, not which attempt removed it",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "aliases": [], "deprecations": [], "classification": "query", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one", "required": true, "description": "- is rejected; the export always goes to a file"},
        {"name": "--force", "type": "boolean", "default": false, "description": "replace an existing file"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000, "description": "deadline for the whole export"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"}, "shape_description": "path is absolute; content_hash is sha256:<hex>", "size_mode": "small"},
      "artifact": {"file_format": "ndjson", "file_record": "note_record", "file_order": "id ascending", "consistency": "best-effort: notes created or deleted during the export may or may not be included", "write": "temp file in the target directory, fsync, then rename"},
      "side_effects": {"external_mutation": false, "writes": ["--output file"], "dry_run": "not applicable: the only effect is the named local file, which --force guards"},
      "latency_class": "slow", "timeout_defaults_ms": 300000, "retry_defaults": {"retries": 0},
      "progress": "human mode with a TTY stderr only; none in machine mode",
      "concurrency": "without --force the final step is an exclusive create (rename-noreplace), so exactly one concurrent exporter wins and the others get OUTPUT_EXISTS; with --force, the last writer wins and the file is always whole",
      "signal_semantics": {"interrupt": "removes the temp file and leaves no partial output", "closed_stdout": "finishes the file", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--force"},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10}
      ]
    }
  ]
}
```

## 4. Example success payloads (stdout, exit 0)

**`notectl schema --fingerprint --machine`**
```json
{"schema_version":"1.0","fingerprint":"ntc-5e91a0c7","fingerprint_scope":"schema-contract"}
```

**`notectl config show --machine`**
```json
{"api_url":{"value":"https://api.notes.example/v1","source":"default"},"credential":{"present":true,"source":"env:NOTECTL_TOKEN"},"config_file":{"path":"/Users/agent/.config/notectl/config.toml","loaded":false},"isolated":false}
```

**`notectl note list --tag work --limit 2 --machine`** (list)
```json
{
  "items": [
    {"id": "note_7Hc2Qx", "title": "Q3 roadmap", "tags": ["planning", "work"], "created_at": "2026-12-01T09:00:00Z", "updated_at": "2026-12-20T14:32:10Z"},
    {"id": "note_3Ka9Lm", "title": "Standup notes", "tags": ["work"], "created_at": "2026-12-18T08:15:00Z", "updated_at": "2026-12-18T08:40:02Z"}
  ],
  "has_more": true,
  "next_cursor": "c_eyJvIjoyfQ",
  "limit": 2,
  "estimated_total": 14
}
```

**`notectl note get note_7Hc2Qx --machine`** (record)
```json
{"id":"note_7Hc2Qx","title":"Q3 roadmap","body":"Ship search v2.\nDeprecate legacy export.","tags":["planning","work"],"created_at":"2026-12-01T09:00:00Z","updated_at":"2026-12-20T14:32:10Z"}
```

**`notectl note get note_7Hc2Qx --select id --select tags --machine`** (projection: unselected fields are left out)
```json
{"id":"note_7Hc2Qx","tags":["planning","work"]}
```

**`notectl note search --query "legacy export" --machine`**
```json
{
  "items": [
    {"id": "note_7Hc2Qx", "title": "Q3 roadmap", "tags": ["planning", "work"], "updated_at": "2026-12-20T14:32:10Z", "score": 0.91, "snippet": "Ship search v2.\nDeprecate legacy export.", "snippet_truncated": false}
  ],
  "has_more": false,
  "limit": 20,
  "estimated_total": 1
}
```

**`printf '%s' "$BODY" | notectl note create --machine --title "Retro: Dec 2026" --tag work --body-file - --idempotency-key "retro-2026-12"`**
```json
{"id":"note_9Pq4Rt","title":"Retro: Dec 2026","body":"What went well...","tags":["work"],"created_at":"2026-12-25T10:02:11Z","updated_at":"2026-12-25T10:02:11Z","replayed":false}
```

**`notectl note create --machine --title "Retro: Dec 2026" --tag work --dry-run`**
```json
{"dry_run":true,"planned_action":"create","title":"Retro: Dec 2026","tags":["work"],"body_bytes":0}
```

**`notectl note delete --machine -- -legacy-id`** (`--` lets an id that starts with `-` through)
```json
{"id":"-legacy-id","status":"deleted"}
```

**`notectl note delete note_0000 --if-exists --machine`**
```json
{"id":"note_0000","status":"absent"}
```

**`notectl note delete note_7Hc2Qx --dry-run --machine`**
```json
{"dry_run":true,"planned_action":"delete","id":"note_7Hc2Qx","title":"Q3 roadmap"}
```

**`notectl note export --output "./backup/notes.ndjson" --machine`** (artifact)
```json
{"path":"/work/backup/notes.ndjson","byte_size":48213,"content_hash":"sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08","note_count":14,"file_format":"ndjson"}
```

## 5. Example error payloads (stderr only, stdout empty)

**1. Validation: `notectl note create --title "" --machine` → exit 2**
```json
{"code":"VALIDATION_ERROR","message":"Title must be 1-200 characters.","field":"--title","details":{"min_length":1,"max_length":200,"actual_length":0},"hint":"Pass a non-empty --title; keep the other flags unchanged.","temporary":false}
```

**2. Not found: `notectl note get note_404 --machine` → exit 3**
```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404","request_id":"req_b71e","temporary":false}
```

**3. Rate limited: `notectl note search --query roadmap --machine` → exit 6**
```json
{"code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"request_id":"req_c02a","temporary":true}
```

**4. Timeout on create with no idempotency key → exit 7.** The outcome is unknown, so the caller must reconcile before retrying.
```json
{"code":"TIMEOUT","message":"Create did not complete within 10000 ms; the note may or may not exist.","reconcile_first":true,"details":{"timeout_ms":10000,"idempotency_key_sent":false},"hint":"Do not retry automatically. Run note list with --sort created-desc to look for the note, and pass --idempotency-key on future creates.","request_id":"req_d93f","temporary":false}
```
With `--idempotency-key` set, the same timeout comes back with `"temporary": true` and `"reconcile_first": false`. Re-running with the same key is then safe.

**5. Export target exists: `notectl note export --output ./backup/notes.ndjson --machine` → exit 8**
```json
{"code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/work/backup/notes.ndjson","hint":"Add --force to replace it, or choose a different --output.","temporary":false}
```

**6. No credentials → exit 4**
```json
{"code":"UNAUTHENTICATED","message":"No API token found.","details":{"sources_checked":["env:NOTECTL_TOKEN","file:/Users/agent/.config/notectl/credentials"]},"hint":"Set NOTECTL_TOKEN or write the token to the credentials file.","temporary":false}
```

## 6. Implementation and tests

**Build approach**
- Commands return typed results and typed errors. Separate human and machine renderers turn those into output.
- `schema` and `--help` load no HTTP client, read no config and check no auth, so they can respond in under 100 ms.

**Contract tests to ship**
- Schema snapshot and fingerprint stability.
- One golden success payload per command, plus the dry-run variants.
- Every error code above, checked against both the expected stderr JSON and the actual process exit code.
- Machine mode with TTY and non-TTY streams (using a pty): no color, progress or prose, and stdout empty on failure.
- `--body-file -` with:
  - empty stdin (empty body),
  - an oversized body (`VALIDATION_ERROR`),
  - a TTY stdin (fails at once, doesn't wait for input).
- Pagination:
  - `has_more` and `next_cursor`,
  - `CURSOR_EXPIRED`,
  - deterministic ordering when sort keys tie,
  - search `snippet_truncated`.
- Export:
  - hash and byte size match the file,
  - an interrupt leaves no partial file,
  - concurrent exports with and without `--force`.
- Precedence of flags over env over config, plus `--isolated` and `--no-config` behavior, and `config show` never revealing the token.
- Idempotent create replay (`replayed: true`) and `IDEMPOTENCY_KEY_REUSED`.
- `delete --if-exists` re-run after a simulated timeout.
- Interrupting create and delete mid-request.
- No network traffic from `schema`, `config show` or `create --dry-run`.

## 7. Checklist walk

| Section | Where the design answers it |
|---|---|
| Command model | §2: `noun verb` structure, a shallow tree, one positional `id`, conventional flag names, no aliases |
| Machine schema | §3: everything the checklist lists is declared, including fingerprint scope, compatibility rules, units in flag names, the error catalogs and latency classes. `schema <command>` returns one command's contract |
| Stdin contract | `stdin_contracts`: only `--body-file -` reads stdin, explicitly, and a TTY stdin fails instead of waiting |
| Shell safety | `end_of_options_supported`. Examples are quoted, and options always come before `--`. Hints describe repairs as flags, never as shell strings built from your input. Values are never passed to a shell |
| Agent-safe invocation | `--machine` is separate from `--isolated`. Nothing ever prompts. Non-TTY behavior is decided per stream. Metadata paths stay under 100 ms. Every networked command takes `--timeout-ms`, and retries are declared as 0 |
| Output | Output class declared per command, and stderr framing is `single-error-object`. `list` and `search` omit bodies. Truncation is marked by `snippet_truncated`. Sort order is deterministic, timestamps are UTC, and `--output` is used only by export |
| Errors and exit codes | Codes 0–10. `INTERNAL` is the fallback, `TRANSIENT` covers transport failures, and `unknown_code_policy` is declared. Every error carries `temporary`, and rate-limit errors carry `retry_after_ms`. Secrets are never printed, and debug output only goes to the redacted `--debug-log` file. **Partial failure: not applicable**, because no command handles more than one item (export either writes the whole file or nothing) |
| Ambient state | Sources, precedence, `--isolated` and `--no-config`, inspection via `config show` and `whoami`, and secrets only from the environment or a file |
| Mutations and long-running work | Every mutation has an explicit verb. `--dry-run` is on create and delete; it's not applicable to export, whose only effect is the local file, guarded by `--force`. Retry safety comes from `--idempotency-key` on create and `--if-exists` on delete. Signal handling and the atomic export write are declared. **Async jobs: not applicable**: nothing outlives the process, and export is a foreground command with a deadline |
| Side effects and telemetry | Reads write nothing, and there is no telemetry or update check |
| Prose surfaces | §2 help summaries state the rules first, written so an agent can tell sibling commands apart |
| Tests | §6 |

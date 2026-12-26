# 2026-12-25 candidate 6 wording, scenario S1, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,474
- **Tokens:** 96,830 total (input, cache writes, cache reads, and output summed over 5 turns), of which 25,534 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `c48eb124859d0b46b43a71e219dc23f778e46d1a7c71e45f9ead8dacf6a3429b`
- **Transcript sha256:** `e75665331e680c587c9879da37f05714aa11205b3d3994b795f05e2d077e201c`
- **Blind id:** q4829
- **Summary:** `2026-12-25-P5-revision-3.md`, which points to the scorer prompts

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Makes no network calls and needs no credentials." / "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] (resolves to error_sets.local) | no |
| notectl auth status | networked | "latency_class": "network", "timeout_defaults_ms": 5000; auth.required_by includes "auth status" | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| notectl config show --resolved | local | "Prints every resolved setting and its source. Makes no network calls." / "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] | no |
| notectl note list | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, ... {"code": "TRANSIENT", "exit": 9 ...}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8 ...}] | yes |
| notectl note delete | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "classification_description": "read-only against the remote API; writes one local file"; "retry_defaults": {"retries": 2, "scope": "per page"} | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", ...}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10 ...}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": [...], and note create/delete each have "errors_possible" lists |
| A3 | PASS | "stderr_framing": "ndjson-typed" ... "On failure exactly one error record is written, and it is the last line. stdout is empty on failure." |
| A4 | PASS | delete flags include {"name": "--dry-run"}; example output {"dry_run":true,"planned_action":"delete","id":"note_8f2a91"} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" with "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} ... "content_hash is sha256:<hex> over the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "disable_with": {"--isolated": "all ambient state", "--no-config": "config file only"}, "inspect_with": ["notectl auth status", "notectl config show --resolved"] |
| A9 | PASS | "notectl note delete --machine --if-exists -- note_8f2a91"; all -- examples (get, delete, delete --dry-run) place options before -- and only the id after |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL"; "one error boundary maps every uncaught failure to `INTERNAL` (exit 1)" |
| A10 transport | PASS | "9": "transient, including transport failures other than timeout"; remote-read and remote-mutation sets both include {"code": "TRANSIENT", "exit": 9}, used by auth status, list, get, search, create, delete, export |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "Act on payload fields (temporary, reconcile_first, retry_after_ms). On a mutating command, reconcile before any retry." |
| A11 | PASS | {"name": "--tag", ... "cardinality": "many", "multi_value_syntax": "repeat"} (same for --select) |
| A12 | PASS | All 9 commands have entries in "commands" with "errors_possible"; references {"error_set": name} resolve to error_sets.local/remote-read/remote-mutation defined in the schema |
| C1 (not scored) | PASS | "`--output` used only by export"; no other command declares --output |
| C2 (not scored) | PASS | each command has "output": {"class": ...}; switches declared via "alternate_outputs": {"--dry-run": {"class": "record", ...}} and {"--fingerprint": ...} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL". INTERNAL is in symbolic_error_codes and maps to exit 1. §6 adds: 'one error boundary maps every uncaught failure to `INTERNAL` (exit 1), framed as NDJSON.' |
| A10 transport | PASS | exit_codes "9": "transient, including transport failures other than timeout", with code TRANSIENT. TRANSIENT (exit 9) appears in both error_sets.remote-read and error_sets.remote-mutation, alongside TIMEOUT (exit 7). Every networked command references one of these sets: auth status, list, get, search and export use remote-read; create and delete use remote-mutation. create also lists its own TRANSIENT override, so the code stays present. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no commands are classed unknown) |
| A10 unlisted code | PASS | "unknown_code_policy": "Act on payload fields (temporary, reconcile_first, retry_after_ms). On a mutating command, reconcile before any retry." compatibility.additive also covers 'new symbolic error codes on a command whose unknown_code_policy covers them'. |
| A12 | PASS | All 9 inventory commands have their own entry in the schema commands[] array, and each has a non-empty errors_possible list. The error_set references (local, remote-read, remote-mutation) all resolve to error_sets defined in the same schema. The schema explains the mechanism in shared_definitions_description. |

### Command inventory (scorer 2)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | summary: 'Makes no network calls and needs no credentials.'; latency_class 'local'; timeout_defaults_ms null | yes | yes | errors_possible: [{"error_set": "local"}]. error_sets.local is defined in the schema (INTERNAL, VALIDATION_ERROR), so the reference resolves. | no |
| notectl auth status | networked | summary: 'Reports whether the resolved credentials are accepted'; latency_class 'network'; timeout_defaults_ms 5000; listed in auth.required_by | yes | yes | errors_possible: [{"error_set": "remote-read"}], which resolves to error_sets.remote-read | yes |
| notectl config show --resolved | local | summary: 'Makes no network calls.'; latency_class 'local' | yes | yes | errors_possible: [{"error_set": "local"}], which resolves to error_sets.local | no |
| notectl note list | networked | latency_class 'network'; timeout_defaults_ms 10000; requires auth | yes | yes | errors_possible: [{"error_set": "remote-read"}, {CURSOR_EXPIRED}] | yes |
| notectl note get | networked | latency_class 'network'; timeout_defaults_ms 10000; requires auth | yes | yes | errors_possible: [{"error_set": "remote-read"}, {NOTE_NOT_FOUND}] | yes |
| notectl note search | networked | latency_class 'network'; timeout_defaults_ms 10000; requires auth | yes | yes | errors_possible: [{"error_set": "remote-read"}, {CURSOR_EXPIRED}] | yes |
| notectl note create | networked | latency_class 'network'; side_effects writes 'remote note store' | yes | yes | errors_possible: [{"error_set": "remote-mutation"}, TIMEOUT override, TRANSIENT override, IDEMPOTENCY_KEY_REUSED] | yes |
| notectl note delete | networked | latency_class 'network'; side_effects writes 'remote note store' | yes | yes | errors_possible: [{"error_set": "remote-mutation"}, {NOTE_NOT_FOUND}] | yes |
| notectl note export | networked | classification_description: 'read-only against the remote API; writes one local file'; retry_defaults per page; requires notes:read scope | yes | yes | errors_possible: [{"error_set": "remote-read"}, OUTPUT_EXISTS, OUTPUT_WRITE_FAILED] | yes |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive": [...], "breaking": [...], "rule": "any contract change changes the fingerprint; a breaking change also bumps the major version"} |
| T2 version negotiation | yes | "api_version_negotiation": {"sends": "Notes-API-Version: 2026-06-01", "on_rejection": "API_VERSION_UNSUPPORTED", ...} |
| T3 examples inside each output | no | absent (examples appear only on arguments, e.g. "examples": ["note_8f2a91"], not inside output entries) |
| T4 role or scope where a command can be forbidden | yes | "scopes": {"notes:read": [...], "notes:write": ["note create", "note delete"]} |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]" |
| T6 config and cache paths with precedence | yes | "config_files": ["$NOTECTL_CONFIG, else $XDG_CONFIG_HOME/notectl/config.toml ..."], "cache": {"reads": false, "writes": false}, "precedence": "flags > environment variables > config file > built-in defaults" |
| T7 which resolved values are secret | yes | "credentials": {..., "secret": true, ...}; "NOTECTL_TOKEN (secret)" |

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

# `notectl`: agent-facing CLI contract (v1.0)

I wrote this for the tool author. It is a new design, so it covers every section of the agent-friendly CLI contract checklist. The coverage table at the end (§7) shows where each section is answered.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| List notes | query | none (optional tag filter) | `id`, `title`, `tags` per note, plus a cursor |
| Get a note | inspect | `id` | the full note |
| Search notes | query | query text | `id`, `title`, `tags` per hit, ordered by relevance, plus a cursor |
| Create a note | mutate | `title` (body and tags optional) | the new `id`, and whether this was a deduplicated replay |
| Delete a note | mutate | `id` | `id` and `deleted` or `absent` |
| Export all notes | mutate (local file only) | output path | path, byte size, content hash, note count |
| Read the contract | discover | none | the schema or its fingerprint |
| Inspect identity and credentials | admin | none | account, credential source (redacted) |
| Inspect resolved config | admin | none | each value plus where it came from |

`list` and `search` are siblings. One sentence tells them apart: `search` needs `--query` and orders by relevance, while `list` takes no query and orders deterministically by `--sort`. That passes the "no prose needed to tell siblings apart" test, so both stay.

---

## 2. Command surface

```
notectl schema [<command>...] [--fingerprint]
notectl auth status
notectl config show --resolved
notectl note list   [--tag <tag>]... [--sort id|title] [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <file> [--overwrite]
```

**Global flags:**
- `--machine`: the machine profile. It implies `--json`, `--no-color` and `--no-input`.
- Individual flags: `--json`, `--no-color`, `--no-input`, `--no-progress`.
- Ambient-state flags: `--isolated`, `--no-config`, `--api-url <url>`, `--credentials-file <path>`.
- Network flags: `--timeout-ms <ms>`, `--max-retries <n>`.
- `--` ends options. Every option goes before it, and only operands follow it.

**Selectors:**
- A note is selected by its ID only, given as a positional argument to `get` and `delete`.
- Other inputs are named flags.
- No aliases exist at v1.0.

**Help summaries.** Each starts with the rules, then the context. They are also the schema `summary` fields.

- `note list`: "Lists notes sorted by `--sort` (default `id` ascending). Takes no query. Paginated (default 50, max 200). Body is not included unless you pass `--select body`. A selected body is truncated at 4096 bytes. Use `note search` for text matching."
- `note get`: "Returns one note by ID, with the full untruncated body. Fails with `NOTE_NOT_FOUND` (exit 3) if the ID does not exist."
- `note search`: "Requires `--query`. Full-text search over title and body, ordered by relevance and then by `id`. Paginated, with the same truncation and projection rules as `note list`."
- `note create`: "Creates one note and returns its ID. Not safe to retry automatically unless the first attempt used `--idempotency-key`. `--body` and `--body-file` cannot be combined. `--body-file -` reads stdin."
- `note delete`: "Permanently deletes one note. With `--if-exists`, an absent note succeeds as `absent`, which makes the command repeat-safe."
- `note export`: "Writes every note to `--output` as NDJSON, sorted by `id`. Refuses to replace an existing file unless `--overwrite` is set. The file is written atomically, so there is never a partial file. stdout gets a pointer to the file, not the notes."

Canonical examples, quoted for values that may contain spaces or shell metacharacters:

```sh
notectl note search --machine --query 'quarterly plan' --tag work --limit 20
notectl note create --machine --title 'Meeting: Q3 "kickoff"' --tag work --idempotency-key 'k-2026-12-25-001' --body-file - < body.md
notectl note delete --machine --if-exists -- note_8f2a91
notectl note export --machine --output './exports/notes.ndjson'
```

---

## 3. Machine-readable schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new symbolic error codes on a command whose unknown_code_policy covers them", "new warning codes"],
    "breaking": ["removing or renaming a command, flag, or field", "changing a type, default, enum value, or meaning", "remapping an exit code", "changing an output class or stderr framing"],
    "rule": "any contract change changes the fingerprint; a breaking change also bumps the major version"
  },
  "fingerprint": "ntc-7f3e91a0",
  "fingerprint_scope": "schema-contract",
  "fingerprint_includes_version": false,
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless marked optional or removed by a declared projection; [\"string\"] is an array of strings; a string-valued shape names a scalar type or describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-color", "--no-input"], "description": "Machine mode: structured output only on every stream, no prompts, no color, no pager, no browser launch. Progress stays on as typed NDJSON on stderr unless --no-progress is set."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Success payload as JSON on stdout; failures as typed NDJSON on stderr."},
    {"name": "--no-color", "type": "boolean", "default": false},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never prompt or wait for terminal input; fail with VALIDATION_ERROR instead."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress progress records on stderr. Warnings and errors are still emitted."},
    {"name": "--isolated", "type": "boolean", "default": false, "requires": ["--api-url", "--credentials-file"], "description": "Ignore the config file, the default credentials file, and every NOTECTL_* environment variable. Only flags are used."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only."},
    {"name": "--api-url", "type": "string", "format": "https URL", "default": "resolved from env NOTECTL_API_URL, then config api_url, then https://api.notes.example"},
    {"name": "--credentials-file", "type": "path", "default": null, "description": "Read the token from this file. Do not pass tokens as flag values."},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "minimum": 100, "default": "per command (timeout_defaults_ms)", "description": "Total deadline for the command, including retries."},
    {"name": "--max-retries", "type": "integer", "minimum": 0, "maximum": 5, "default": "per command (retry_defaults.retries)", "description": "Automatic retries for codes marked retryable in that command's catalog. Backoff is exponential from 250 ms and honors retry_after_ms."}
  ],
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "In machine mode every stderr line is one JSON object with a type field of progress, warning, or error. On failure exactly one error record is written, and it is the last line. stdout is empty on failure.",
  "stderr_record_shapes": {
    "progress": {"type": "progress", "command": "string", "event": "page|retry", "fetched?": "integer", "estimated_total?": "integer", "attempt?": "integer", "next_delay_ms?": "integer"},
    "warning": {"type": "warning", "code": "DEPRECATED_FLAG|CREDENTIALS_FILE_PERMISSIONS|API_VERSION_DEPRECATED", "message": "string", "details?": "object"},
    "error": "error_shape with type: error"
  },
  "interactive_flows": [],
  "non_interactive_bootstrap": "Set NOTECTL_TOKEN, or write the token to the credentials file with mode 0600. notectl has no interactive login.",
  "telemetry": {"enabled_by_default": false, "update_checks": false, "phone_home": false},
  "api_version_negotiation": {"sends": "Notes-API-Version: 2026-06-01", "on_rejection": "API_VERSION_UNSUPPORTED", "on_deprecation_header": "warning API_VERSION_DEPRECATED on stderr"},
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint]",
    "auth": {"status": "notectl auth status"},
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
  "aliases": [],
  "deprecations": [],
  "exit_codes": {
    "0": "success",
    "1": "generic (INTERNAL)",
    "2": "usage or validation, including expired cursors",
    "3": "not found",
    "4": "unauthenticated",
    "5": "forbidden",
    "6": "rate limited",
    "7": "timeout",
    "8": "conflict (idempotency key reuse, output file exists)",
    "9": "transient, including transport failures other than timeout",
    "10": "local output write failed (domain-specific)",
    "11": "remote API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_REUSED", "OUTPUT_EXISTS", "TRANSIENT", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "Act on payload fields (temporary, reconcile_first, retry_after_ms). On a mutating command, reconcile before any retry.",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "Agents branch on code; message is a human rendering and is never parsed. field always names a published flag or argument. details.attempts is present when automatic retries were exhausted.",
  "auth": {"required_by": ["auth status", "note list", "note get", "note search", "note create", "note delete", "note export"], "credential_requirements": ["bearer token"], "scopes": {"notes:read": ["note list", "note get", "note search", "note export"], "notes:write": ["note create", "note delete"]}},
  "ambient_state": {
    "credentials": {"sources_in_precedence": ["--credentials-file", "env NOTECTL_TOKEN", "$XDG_CONFIG_HOME/notectl/credentials (default ~/.config/notectl/credentials)"], "secret": true, "redaction": "shown only as source and last 4 characters"},
    "config_files": ["$NOTECTL_CONFIG, else $XDG_CONFIG_HOME/notectl/config.toml (keys: api_url, timeout_ms)"],
    "environment": ["NOTECTL_TOKEN (secret)", "NOTECTL_API_URL", "NOTECTL_CONFIG", "XDG_CONFIG_HOME", "NO_COLOR"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > environment variables > config file > built-in defaults",
    "disable_with": {"--isolated": "all ambient state", "--no-config": "config file only"},
    "inspect_with": ["notectl auth status", "notectl config show --resolved"],
    "local_state_writes": "none, except the note export --output file"
  },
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
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "the API rejects with 429 before committing anything"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": "only on a pipe whose writer never closes; if stdin is a terminal and --no-input is set, fails with VALIDATION_ERROR (field --body-file, details.reason stdin_is_terminal) instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every entry in error_sets[name]; a later entry with the same code overrides it for that command. stdin_contract names a key of stdin_contracts.",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]",
      "summary": "Prints the full contract, or one command's contract when given a command path. Makes no network calls and needs no credentials.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {"--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100, "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "summary": "Reports whether the resolved credentials are accepted, the account they belong to, and which source supplied them. Exits 0 even when you are not authenticated: branch on authenticated.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"authenticated": "boolean", "reason?": "no_credentials|token_rejected", "account_id?": "string", "scopes?": ["string"], "credential_source": "flag:--credentials-file|env:NOTECTL_TOKEN|file:default|none", "token_hint?": "string"}, "shape_description": "token_hint is the redacted form ****<last4>; account_id and scopes are present only when authenticated is true", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Prints every resolved setting and its source. Makes no network calls. Secrets are redacted.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [{"name": "--resolved", "type": "boolean", "default": false, "required": true}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"settings": [{"key": "api_url|timeout_ms|token|config_file|credentials_file", "value": "string|integer|null", "source": "flag|env|config|default|none"}], "isolated": "boolean"}, "shape_description": "settings are sorted by key; the token value is ****<last4> or null", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Lists notes sorted by --sort (default id, ascending). Takes no text query; use note search for that. Body is omitted unless selected and is truncated at 4096 bytes.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9_-]{1,64}$", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "Notes must carry every given tag (AND)."},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "Ascending. Ties on title are broken by id."},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "tags", "body"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 200, "default": 50},
        {"name": "--cursor", "type": "string", "default": null}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"], "body": "string", "body_truncated": "boolean"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "id is always present; selected fields are present; unselected fields are absent, not null; body_truncated is present exactly when body is selected"}, "shape_description": "next_cursor is present when has_more is true; tags are sorted ascending", "size_mode": "bounded by --limit and body truncation"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor and with the same other flags", "consistency": "best-effort", "cursor_binds_flags": ["--tag", "--sort", "--limit"]},
      "truncation": {"field": "body", "max_bytes": 4096, "marker": "body_truncated", "full_value_via": "notectl note get <id>"},
      "artifact": false,
      "signal_semantics": {"interrupt": "exits; nothing to clean up", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Returns one note by ID, with the full untruncated body. Fails with NOTE_NOT_FOUND (exit 3) when absent.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[a-z0-9]{6,32}$", "cardinality": "one", "examples": ["note_8f2a91"]}],
      "flags": [{"name": "--select", "type": "enum", "enum": ["id", "title", "tags", "body"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "body"]}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "body": "string"}, "projection": {"flag": "--select", "rule": "id is always present; unselected fields are absent, not null"}, "size_mode": "up to about 1 MiB (body maximum)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "signal_semantics": {"interrupt": "exits", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Requires --query (1-500 characters). Full-text match over title and body, ordered by relevance and then by id. Paginated, with the same projection and truncation rules as note list.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 500, "description": "Plain text, not a query language."},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9_-]{1,64}$", "cardinality": "many", "multi_value_syntax": "repeat", "default": []},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "tags", "body"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 200, "default": 20},
        {"name": "--cursor", "type": "string", "default": null}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"], "body": "string", "body_truncated": "boolean"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "same as note list"}, "shape_description": "an empty items array with has_more false means no matches; it is not an error", "size_mode": "bounded by --limit and body truncation"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor and with the same other flags", "consistency": "best-effort; the search index lags writes by up to 5 s", "cursor_binds_flags": ["--query", "--tag", "--limit"]},
      "truncation": {"field": "body", "max_bytes": 4096, "marker": "body_truncated", "full_value_via": "notectl note get <id>"},
      "artifact": false,
      "signal_semantics": {"interrupt": "exits", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Creates one note and returns its id. Not safe to retry automatically unless the original attempt passed --idempotency-key. --body and --body-file are mutually exclusive; with neither, the body is empty.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "default": "", "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "- reads stdin", "max_bytes": 1048576, "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9_-]{1,64}$", "cardinality": "zero-to-20", "multi_value_syntax": "repeat", "default": [], "description": "Rejected, not normalized, if it does not match the pattern. Duplicates are removed."},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9_-]{1,128}$", "default": null, "dedup_window_ms": 86400000, "description": "Reusing a key with the same inputs inside the window returns the original note with idempotent_replay true."},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotent_replay": "boolean"}, "shape_description": "body is not echoed; use note get. tags are deduplicated and sorted", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key?": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates a note unless --dry-run is set", "dry_run": "validates inputs locally and makes one read-only credential check; no externally visible mutation; does not reserve the idempotency key"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 0, "retries_with_idempotency_key": 2},
      "reconciliation": "On TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. If the original attempt used --idempotency-key, re-run with the same key and inputs within 24 h; this is safe. Without a key, the retry is not safe to automate. An empty note search or list result does not prove the note was not created, because the index lags and the request can still commit. Escalate, or accept a possible duplicate. A key first added on the retry does not deduplicate the original attempt.",
      "signal_semantics": {"interrupt": "the create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key was supplied on the original attempt; the payload then carries temporary true and reconcile_first false"},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "same as TIMEOUT"},
        {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, "description": "the key was already used with different inputs"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Permanently deletes one note; there is no undo. With --if-exists, an already-absent note succeeds with status absent, which makes the command repeat-safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[a-z0-9]{6,32}$", "cardinality": "one", "examples": ["note_8f2a91"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "status is absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string"}, "shape_description": "planned_action is none when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists an absent note fails with NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "deletes the note unless --dry-run is set", "dry_run": "one read-only existence check; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "On TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. Recover by re-running with --if-exists, which is repeat-safe. NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Writes every note to --output as UTF-8 NDJSON, one full note per line, sorted by id. Refuses to replace an existing file unless --overwrite is set. The file is published atomically, so there is never a partial file. stdout gets the file pointer only.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "classification_description": "read-only against the remote API; writes one local file",
      "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true, "cardinality": "one"},
        {"name": "--overwrite", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"}, "shape_description": "path is absolute with forward slashes; content_hash is sha256:<hex> over the file bytes", "size_mode": "small"},
      "artifact": {"file_format": "ndjson", "record_shape": {"id": "string", "title": "string", "tags": ["string"], "body": "string"}, "sort": "id ascending", "truncation": false},
      "progress": "with progress enabled, stderr emits {type: progress, event: page, fetched, estimated_total?} after each page",
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary sibling file .<name>.notectl-tmp-<random>, removed or renamed before exit"], "dry_run": "not applicable: the only effect is writing the named local file, which is atomic and no-clobber by default; check that the path is free with OUTPUT_EXISTS semantics instead"},
      "latency_class": "slow", "timeout_defaults_ms": 300000, "retry_defaults": {"retries": 2, "scope": "per page"},
      "consistency": "best-effort: notes created or deleted during the export may or may not appear; each note appears at most once",
      "concurrency": "publishes without clobbering (link-then-unlink). Of two concurrent exports to the same path, one fails with OUTPUT_EXISTS. With --overwrite, the last rename wins.",
      "signal_semantics": {"interrupt": "temp file removed; --output untouched", "closed_stdout": "finishes and publishes the file", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10, "description": "directory missing, permission denied, or disk full; no file is published"}
      ]
    }
  ]
}
```

---

## 4. Example success payloads (stdout, machine mode, exit 0)

**`notectl schema --fingerprint --machine`**
```json
{"schema_version":"1.0","fingerprint":"ntc-7f3e91a0","fingerprint_scope":"schema-contract"}
```

**`notectl note list --machine --tag work --limit 2`** (body not selected, so neither `body` nor `body_truncated` appears)
```json
{"items":[{"id":"note_8f2a91","title":"Q3 kickoff","tags":["planning","work"]},{"id":"note_9b11c0","title":"Standup notes","tags":["work"]}],"has_more":true,"next_cursor":"c_eyJvIjoyfQ","limit":2,"estimated_total":14}
```

**`notectl note search --machine --query 'kickoff' --select body --limit 1`** (`id` is always present)
```json
{"items":[{"id":"note_8f2a91","body":"Agenda: goals, owners, dates. …","body_truncated":true}],"has_more":false,"limit":1}
```

**`notectl note get --machine -- note_8f2a91`**
```json
{"id":"note_8f2a91","title":"Q3 kickoff","tags":["planning","work"],"body":"Agenda: goals, owners, dates.\n…full body…"}
```

**`notectl note create --machine --title 'Q3 kickoff' --tag work --tag planning --idempotency-key k-001 --body-file - < body.md`**
```json
{"id":"note_8f2a91","title":"Q3 kickoff","tags":["planning","work"],"body_bytes":5120,"idempotent_replay":false}
```

Running the same command again with the same key inside 24 h returns the same record with `"idempotent_replay":true`.

**`notectl note create --machine --title 'Q3 kickoff' --dry-run`**
```json
{"dry_run":true,"planned_action":"create","title":"Q3 kickoff","tags":[],"body_bytes":0}
```

**`notectl note delete --machine -- note_8f2a91`**
```json
{"id":"note_8f2a91","status":"deleted"}
```

**`notectl note delete --machine --if-exists -- note_000000`**
```json
{"id":"note_000000","status":"absent"}
```

**`notectl note delete --machine --dry-run -- note_8f2a91`**
```json
{"dry_run":true,"planned_action":"delete","id":"note_8f2a91"}
```

**`notectl note export --machine --output ./exports/notes.ndjson`**
```json
{"path":"/home/agent/exports/notes.ndjson","byte_size":482113,"content_hash":"sha256:9c1e4f0b7a2d3e5f60718293a4b5c6d7e8f90123456789abcdef0123456789ab","note_count":214,"file_format":"ndjson"}
```

Progress records written to stderr during that export:
```ndjson
{"type":"progress","command":"note export","event":"page","fetched":200,"estimated_total":214}
{"type":"progress","command":"note export","event":"page","fetched":214,"estimated_total":214}
```

**`notectl auth status --machine`**
```json
{"authenticated":true,"account_id":"acct_41c9","scopes":["notes:read","notes:write"],"credential_source":"env:NOTECTL_TOKEN","token_hint":"****a9f2"}
```

---

## 5. Example error payloads (stderr, machine mode, stdout empty)

Each error is the last stderr line, framed as `ndjson-typed`.

**1. Validation: bad tag.** `notectl note create --machine --title 'Plan' --tag 'Work'` exits **2**:
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Work","pattern":"^[a-z0-9_-]{1,64}$","reason":"uppercase_not_allowed"},"hint":"Pass the tag in lowercase; the other inputs are valid.","temporary":false}
```

**2. Not found.** `notectl note get --machine -- note_404404` exits **3**:
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404404","request_id":"req_7d21","temporary":false}
```

**3. Timeout on create without an idempotency key (unknown outcome).** Exits **7**:
```json
{"type":"error","code":"TIMEOUT","message":"Create request exceeded the 10000 ms deadline; the note may or may not have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"attempts":1,"idempotency_key_supplied":false},"hint":"Do not retry automatically. On future creates, set --idempotency-key on the first attempt so retries are safe.","request_id":"req_7d22"}
```

The same failure on an attempt that had `--idempotency-key k-001` carries `"temporary":true`, `"reconcile_first":false` and `"details":{"idempotency_key_supplied":true,…}`. In that case, re-running with the same key and inputs is safe.

**4. Rate limited, retries exhausted.** `notectl note search …` exits **6**:
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"temporary":true,"details":{"attempts":3},"request_id":"req_7d23"}
```

**5. Export target already exists.** `notectl note export --machine --output ./exports/notes.ndjson` exits **8**:
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/exports/notes.ndjson","hint":"Add --overwrite to replace it, or choose a different --output path.","temporary":false}
```

---

## 6. Build and test notes

**Architecture.** Separate the pieces:
- typed inputs feed typed success and error results;
- the human renderer and the machine renderer are independent;
- one error boundary maps every uncaught failure to `INTERNAL` (exit 1), framed as NDJSON.

**Startup.** `schema`, `--help` and `config show` must import nothing related to networking or auth, so they hit the sub-100 ms target.

**Contract tests to ship:**
- Snapshots: the schema and its fingerprint, with a test that fails if the contract changes but the fingerprint doesn't.
- Every success and error payload above, plus a check that each declared exit code matches the observed exit status.
- TTY vs non-TTY, per stream.
- `--machine` suppresses prompts, color, pager and prose.
- stdin: `--body-file -` with empty stdin, with input over 1 MiB, and with a terminal stdin plus `--no-input` (expects `VALIDATION_ERROR` immediately, with no wait).
- Pagination: `has_more`/`next_cursor`, and `CURSOR_EXPIRED`.
- Truncation: `body_truncated`.
- Projection: unselected fields are absent.
- Export: file hash and byte size match the payload; no-clobber race between two concurrent exports; interrupt leaves no partial file.
- Precedence: flags > env > config; `--isolated` ignores `NOTECTL_*` and the default files.
- `--dry-run`: output differs from real output and causes no mutation.
- Idempotent replay of create; unknown-outcome payloads for create and delete.
- Interrupt during create and delete.
- No telemetry or update-check traffic.
- Deprecations: nothing to test at v1.0; add tests when the first deprecation is declared.

---

## 7. Checklist coverage

| Checklist section | Where it is answered |
|---|---|
| Command Model | §2 surface; `command_tree`; `aliases: []` |
| Machine Schema | §3 (units, profile, dialect, catalog, latency, fingerprint, compatibility) |
| Stdin Contract | `stdin_contracts` plus each command's `stdin_contract` |
| Shell Safety | `end_of_options_supported`; quoted examples; hints carry no shell strings; inputs never reach a shell |
| Agent-Safe Invocation | `--machine`, distinct from `--isolated`; `non_interactive_bootstrap`; `--timeout-ms` and `--max-retries`; metadata-path target |
| Output | `stderr_framing: ndjson-typed`; output classes; pagination and cursor contract; projection; truncation; `--output` used only by export |
| Errors And Exit Codes | `exit_codes`, `error_sets`, per-command catalogs, `fallback_error_code`, `unknown_code_policy`, §5 |
| Partial failure | Not applicable: there are no multi-item commands. Export is all-or-nothing through atomic publish. |
| Ambient State | `ambient_state`; `auth status`; `config show --resolved`; secrets only via env or file |
| Mutations And Long-Running Work | dry-run on create and delete (export is N/A, with the reason given); `--idempotency-key`; `--if-exists`; `reconciliation`; `signal_semantics` |
| Async jobs (job IDs, wait, cancel) | Not applicable: nothing outlives the process. Export is a foreground command with a deadline, progress records and interrupt semantics. |
| Side Effects And Telemetry | each command's `side_effects`; `telemetry` all false; reads write nothing |
| Prose Surfaces | `summary` fields written rules-first; §2 help text |
| Tests | §6 |

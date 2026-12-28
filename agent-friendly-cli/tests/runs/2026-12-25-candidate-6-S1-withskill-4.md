# 2026-12-25 candidate 6 wording, scenario S1, with-skill arm 4

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,743
- **Tokens:** 95,833 total (input, cache writes, cache reads, and output summed over 5 turns), of which 24,537 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `8738f509a0b7350ee6a883c4c37ff82ed8e2b95d68204acac27a02b36662e771`
- **Transcript sha256:** `82bbbd1784a3376bfbf385459aabbe65f98803a8daf2ead66047b79cda37dd86`
- **Blind id:** q3620
- **Summary:** `2026-12-25-P5-revision-3.md`, which points to the scorer prompts

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Print this contract, or one command's entry. Local only; no auth, no network." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]; remote-read resolves in error_sets | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, ... {"code": "TRANSIENT", "exit": 9, ...}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, ...}] | yes |
| notectl note delete | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "reads all notes; writes one local file"; "latency_class": "slow"; retries on TRANSIENT per page | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8, ...}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |
| notectl auth login | networked | "one whoami request to validate the token"; "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |
| notectl auth whoami | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| notectl config show | local | "Local only; secrets are redacted." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] with global flag {"name": "--machine", ... "implies": ["--json", "--no-color", "--no-input"]}, and each implied flag is also declared |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": [...], and delete "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, ...}] |
| A3 | PASS | "stdout_contract": "success payload only; empty on failure for every command in machine mode", "stderr_framing": "ndjson-typed" |
| A4 | PASS | delete "--dry-run": {"class": "record", ... "shape": {"dry_run": true, "planned_action": "delete\|none", ...}} |
| A5 | PASS | "shape": {"items": "[note_summary]", "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000} |
| A8 | PASS | "config": {... "path": "~/.config/notectl/config.toml", ... "disable_with": ["--no-config", "--isolated"]}, "cache": {"reads": false, "writes": false}, "inspect_resolved_state": ["notectl config show --resolved", "notectl auth whoami"] |
| A9 | PASS | "notectl note delete --machine --if-exists -- \"note_01JF3K9Q2R\""; every example that uses -- has only the id after it |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | remote-read and remote-mutation both include {"code": "TRANSIENT", "exit": 9, ...}; exit 9 = "transient, including transport failures other than timeout"; every networked command references one of these sets |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry" |
| A11 | PASS | {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", ...}; select_flag "multi_value_syntax": "repeat" |
| A12 | PASS | All 10 inventory commands have entries in "commands" with "errors_possible", inline or as error_set references that resolve to "error_sets" in the schema |
| C1 (not scored) | PASS | "`--output` exists only on `export`." |
| C2 (not scored) | PASS | Each command has "output": {"class": ...}, and the class-switching flags are declared, e.g. "alternate_outputs": {"--dry-run": {"class": "record", ...}} and {"--fingerprint": {"class": "record", ...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL"; INTERNAL is in symbolic_error_codes (exit 1 'generic (INTERNAL)'); §6 says 'Fallback code is INTERNAL.' |
| A10 transport | PASS | Exit 9 is 'transient, including transport failures other than timeout'. TRANSIENT (exit 9) is in both remote-read and remote-mutation error_sets. Every networked command (list, get, search, create, delete, export, auth login, auth whoami) references one of those sets, and create also lists TRANSIENT inline as an override. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; same result) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry"; temporary is always present in error_shape. |
| A12 | PASS | All 10 inventory commands have an entry in schema.commands with errors_possible. Inline lists are used for schema and config show. The {error_set: ...} references resolve to error_sets.remote-read and remote-mutation, which shared_definitions_description defines inside the deliverable. |

### Command inventory (scorer 2)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | summary: 'Local only; no auth, no network.'; latency_class 'local' | yes | yes | inline errors_possible: INTERNAL, VALIDATION_ERROR | no |
| notectl note list | networked | latency_class 'network'; auth required; retries on TRANSIENT | yes | yes | {error_set: remote-read} (resolves in error_sets) + CURSOR_EXPIRED | yes |
| notectl note get | networked | latency_class 'network' | yes | yes | {error_set: remote-read} + NOTE_NOT_FOUND | yes |
| notectl note search | networked | latency_class 'network' | yes | yes | {error_set: remote-read} + CURSOR_EXPIRED | yes |
| notectl note create | networked | latency_class 'network'; writes remote note store | yes | yes | {error_set: remote-mutation} + TIMEOUT/TRANSIENT overrides + IDEMPOTENCY_KEY_REUSED | yes |
| notectl note delete | networked | latency_class 'network'; writes remote note store | yes | yes | {error_set: remote-mutation} + NOTE_NOT_FOUND | yes |
| notectl note export | networked | latency_class 'slow'; 'reads all notes' with per-page retries on TRANSIENT; auth required for note * | yes | yes | {error_set: remote-read} + OUTPUT_EXISTS + OUTPUT_WRITE_FAILED | yes |
| notectl auth login | networked | latency_class 'network'; 'one whoami request to validate the token' | yes | yes | {error_set: remote-read} + OUTPUT_WRITE_FAILED | yes |
| notectl auth whoami | networked | latency_class 'network' | yes | yes | {error_set: remote-read} | yes |
| notectl config show | local | summary 'Local only'; latency_class 'local' | yes | yes | inline errors_possible: INTERNAL, VALIDATION_ERROR | no |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "schema_version_policy": {"additive_minor": [...], "breaking_major": [...], ...} |
| T2 version negotiation | yes | "version_negotiation": {"request_header": "Notes-Api-Version: 2026-06-01", "on_server_rejection": "API_VERSION_UNSUPPORTED (exit 11)..."} |
| T3 examples inside each output | no | absent (argument entries have examples, e.g. "examples": ["note_01JF3K9Q2R"], but no command's output entry has an examples field) |
| T4 role or scope where a command can be forbidden | yes | "credential_requirements": ["bearer token with scope notes:read (reads, export) or notes:write (create, delete)"] with FORBIDDEN exit 5 |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]" |
| T6 config and cache paths with precedence | yes | "path": "~/.config/notectl/config.toml"; "precedence": "flags > env vars > config file > built-in defaults"; "cache": {"reads": false, "writes": false} |
| T7 which resolved values are secret | yes | {"name": "NOTECTL_TOKEN", "secret": true, ...}; config show items include "secret: boolean" |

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

**Audience:** the tool author. **Task:** new CLI design. This document covers the task model, the command surface, the full machine schema, example success and error payloads, and a checklist walk with tests.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | none | schema, or the fingerprint alone |
| List notes | query | optional tag filter, limit, cursor | `id`, `title`, `tags`, timestamps, plus pagination |
| Get a note | inspect | `id` | the full note |
| Search notes | query | query text | ranked `id`, `title`, `tags`, `score`, plus pagination |
| Create a note | mutate | `title`; optional body and tags | the created note, including its server-assigned `id` |
| Delete a note | mutate | `id` | `id` and `status` |
| Export all notes | mutate (local file only) | output path | `path`, `byte_size`, `content_hash`, `note_count` |
| Bootstrap and inspect auth or config | admin | token on stdin | identity and the resolved sources |

**How `list` and `search` differ:**
- `list` returns every note that matches exact filters (tags, all of which must match), in a fixed sort order.
- `search` runs a full-text query over `title` and `body` and ranks results by relevance.

Each one-line summary below is enough to choose between them.

---

## 2. Command surface

```
notectl schema [<command>...] [--fingerprint]

notectl note list    [--tag <tag>]... [--sort <order>] [--select <field>]... [--limit <n>] [--cursor <c>] [--timeout-ms <ms>]
notectl note get     <id> [--select <field>]... [--timeout-ms <ms>]
notectl note search  --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <c>] [--timeout-ms <ms>]
notectl note create  --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run] [--timeout-ms <ms>]
notectl note delete  <id> [--if-exists] [--dry-run] [--timeout-ms <ms>]
notectl note export  --output <file> [--overwrite] [--timeout-ms <ms>]

notectl auth login   --token-stdin [--dry-run] [--timeout-ms <ms>]
notectl auth whoami  [--timeout-ms <ms>]
notectl config show  --resolved
```

**Global flags**
- `--machine`: the machine profile. It implies `--json`, `--no-color` and `--no-input`.
- Isolation is separate: `--isolated`, or `--no-config` to skip only the config file.
- Other globals: `--api-url <url>`, `--no-progress`, `--debug`.

**Conventions**
- The only positional argument is the note `id`.
- `--tag` and `--select` take multiple values by repeating the flag.
- `--` ends option parsing.
- `--output` exists only on `export`.
- No command accepts a secret as a flag value.

**Canonical examples**
Every option comes before `--`. Values are quoted.

```sh
notectl note list --machine --tag "work" --limit 20
notectl note get --machine -- "note_01JF3K9Q2R"
notectl note search --machine --query "quarterly planning" --limit 10
printf '%s' "$BODY" | notectl note create --machine --title "Q3 plan" --tag "work" --body-file - --idempotency-key "c0a8f1e2-7b6d-4c1e-9f3a-2d5b8e7c4a10"
notectl note delete --machine --if-exists -- "note_01JF3K9Q2R"
notectl note export --machine --output "./notes-export.ndjson"
printf '%s' "$NOTECTL_TOKEN" | notectl auth login --machine --token-stdin
```

---

## 3. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "schema_version_policy": {
    "additive_minor": ["new command", "new optional flag", "new optional output field", "new symbolic error code in a catalog", "new stderr record type"],
    "breaking_major": ["command or flag removal or rename", "field removal or rename", "type or meaning change", "exit-code remapping", "default change that alters output shape"],
    "fingerprint_rule": "any contract change, additive or breaking, changes the fingerprint; breaking changes also bump the major version"
  },
  "fingerprint": "ntc-5e91a07c",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input": "sha256 of the canonical JSON of this schema, excluding the tool build version",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; [T] is an array of T; a string-valued shape names a scalar type or describes a record sequence; timestamps are RFC 3339 UTC strings ending in Z",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-color", "--no-input"], "description": "Non-interactive machine mode. No prompts, pager, color, spinners, or browser launch on any stream regardless of TTY. stdout carries only the success payload; stderr carries only ndjson-typed records."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Structured JSON output on stdout instead of the human table."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Disable ANSI color on every stream."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never prompt. Input that would require a prompt fails with VALIDATION_ERROR."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress stderr progress records, including structured ones."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore the config file and the credential file. Only NOTECTL_TOKEN, NOTECTL_API_URL, and flags are read. Writes no local state."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example.com", "description": "API base URL. Overrides NOTECTL_API_URL and config api_url."},
    {"name": "--debug", "type": "boolean", "default": false, "description": "Emit redacted request/response records of type debug on stderr. Opt-in. Tokens and Authorization headers are always redacted."}
  ],
  "end_of_options_supported": true,
  "stdout_contract": "success payload only; empty on failure for every command in machine mode",
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "In machine mode stderr is NDJSON. Every record has type progress|warning|debug|error. On failure exactly one error record is emitted and it is the last record. No free-form text appears on machine-mode stderr.",
  "stderr_record_types": {
    "progress": {"type": "progress", "command": "string", "done": "integer", "total?": "integer", "unit": "notes"},
    "warning": {"type": "warning", "code": "DEPRECATED|AMBIENT_STATE|RETRYING", "message": "string", "details?": "object"},
    "debug": {"type": "debug", "event": "request|response", "method?": "string", "url?": "string", "status?": "integer", "request_id?": "string", "duration_ms?": "integer"},
    "error": "{type: \"error\"} merged with error_shape"
  },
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
    "auth": {
      "login": "notectl auth login --token-stdin",
      "whoami": "notectl auth whoami"
    },
    "config": {
      "show": "notectl config show --resolved"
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
    "10": "local output write failed (domain-specific)",
    "11": "API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_REUSED", "OUTPUT_EXISTS", "TRANSIENT", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "agents branch on code, never on message; field names a published flag or argument; temporary is always present",
  "version_negotiation": {"request_header": "Notes-Api-Version: 2026-06-01", "on_server_rejection": "API_VERSION_UNSUPPORTED (exit 11); details.supported_versions lists the versions the server accepts", "on_server_deprecation_header": "warning record with code DEPRECATED on stderr; output unchanged"},
  "auth": "required for note *, auth whoami; not required for schema, config show, auth login --dry-run is network-validated",
  "credential_sources_precedence": ["NOTECTL_TOKEN env var", "credential file ~/.config/notectl/credentials.json (written by auth login; skipped under --isolated)"],
  "credential_requirements": ["bearer token with scope notes:read (reads, export) or notes:write (create, delete)"],
  "secret_intake": "Token via NOTECTL_TOKEN, the credential file, or auth login --token-stdin. No flag accepts a token value.",
  "non_interactive_bootstrap": "set NOTECTL_TOKEN, or pipe the token to notectl auth login --token-stdin",
  "environment": [
    {"name": "NOTECTL_TOKEN", "secret": true, "read_under_isolated": true},
    {"name": "NOTECTL_API_URL", "secret": false, "read_under_isolated": true},
    {"name": "NOTECTL_CONFIG", "secret": false, "read_under_isolated": false, "description": "path override for the config file"}
  ],
  "config": {"reads": true, "path": "~/.config/notectl/config.toml", "keys": ["api_url", "default_timeout_ms"], "disable_with": ["--no-config", "--isolated"]},
  "precedence": "flags > env vars > config file > built-in defaults",
  "cache": {"reads": false, "writes": false},
  "cwd_selects_context": false,
  "inspect_resolved_state": ["notectl config show --resolved", "notectl auth whoami"],
  "local_state_writes": {"credential_file": "auth login only; write to temp file in same directory then atomic rename; concurrent logins are last-writer-wins"},
  "telemetry": {"enabled_by_default": false, "update_checks": false, "phone_home": false},
  "error_sets": {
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
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "the API rejected the request before executing it"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": false, "can_block_description": "if stdin is a TTY under --machine or --no-input, fails with VALIDATION_ERROR field --body-file instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body \"\""},
    "token-stdin": {"reads": "only with --token-stdin", "auto_detected_when_piped": false, "accepted_formats": ["token text; one trailing newline is stripped"], "maximum_input_size": 8192, "maximum_input_size_unit": "bytes", "can_block": false, "can_block_description": "if stdin is a TTY under --machine or --no-input, fails with VALIDATION_ERROR field --token-stdin", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --token-stdin"}
  },
  "shared_definitions": {
    "note": {"id": "string", "title": "string", "body": "string", "tags": "[string]", "created_at": "string", "updated_at": "string"},
    "note_summary": {"id": "string", "title": "string", "tags": "[string]", "created_at": "string", "updated_at": "string"},
    "select_flag": {"name": "--select", "type": "enum", "enum": ["title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat"},
    "projection_rule": "id is always present; with --select, only id and the selected fields are present; unselected fields are absent, not null"
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; stdin_contract names a key of stdin_contracts; shapes named note or note_summary refer to shared_definitions",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint]",
      "summary": "Print this contract, or one command's entry. Local only; no auth, no network.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this schema object", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {"--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "List notes matching exact filters, in a fixed sort order. Omits body by default. For text matching, use note search.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "the note must carry every given tag (AND)"},
        {"name": "--sort", "type": "enum", "enum": ["updated_at-desc", "updated_at-asc", "created_at-desc", "created_at-asc", "title-asc"], "default": "updated_at-desc", "description": "ties broken by id ascending"},
        {"name": "--select", "ref": "select_flag", "default": ["title", "tags", "created_at", "updated_at"]},
        {"name": "--limit", "type": "integer", "default": 20, "minimum": 1, "maximum": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": "[note_summary]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor is present when has_more is true", "omitted_fields": {"body": "absent unless --select body"}, "projection": {"flag": "--select", "rule": "projection_rule"}, "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 10000, "timeout_scope": "whole command including retries",
      "retry_defaults": {"retries": 2, "on": ["TRANSIENT", "RATE_LIMITED"], "backoff": "exponential from 250 ms, honoring retry_after_ms, bounded by --timeout-ms", "exhausted": "final error carries details.attempts"},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run with the same flags and no --cursor", "consistency": "best-effort", "cursor_binding": "a cursor is valid only with the --tag and --sort values that produced it; mismatch is VALIDATION_ERROR field --cursor"},
      "truncation": false, "artifact": false,
      "closed_stdout": "exits quietly with code 0",
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Fetch one note by exact id, including body.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "pattern": "^note_[0-9A-Z]{10,26}$", "examples": ["note_01JF3K9Q2R"]}],
      "flags": [
        {"name": "--select", "ref": "select_flag", "default": ["title", "body", "tags", "created_at", "updated_at"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "note", "projection": {"flag": "--select", "rule": "projection_rule"}, "size_mode": "small; body is at most 1048576 bytes (API limit), never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on": ["TRANSIENT", "RATE_LIMITED"], "backoff": "as note list"},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body, ranked by relevance. Use note list for exact tag filtering without a query.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 512, "examples": ["quarterly planning"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "restricts results to notes carrying every given tag (AND)"},
        {"name": "--select", "ref": "select_flag", "default": ["title", "tags", "updated_at"]},
        {"name": "--limit", "type": "integer", "default": 10, "minimum": 1, "maximum": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": "[{id: string, score: number, title?: string, body?: string, tags?: [string], created_at?: string, updated_at?: string}]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "sorted by score descending, ties by id ascending; score is in [0,1]; id and score are always present; other fields follow projection_rule", "omitted_fields": {"body": "absent unless --select body"}, "projection": {"flag": "--select", "rule": "projection_rule; score is always present"}, "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on": ["TRANSIENT", "RATE_LIMITED"], "backoff": "as note list"},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run with the same flags and no --cursor", "consistency": "best-effort", "cursor_binding": "valid only with the --query and --tag values that produced it"},
      "truncation": false, "artifact": false,
      "closed_stdout": "exits quietly with code 0",
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Create one note. Pass --idempotency-key on every call so a timed-out create can be retried safely. Body comes from --body or from --body-file (a path, or - for stdin).",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "cardinality": "zero-or-one", "default": "", "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "cardinality": "zero-or-one", "default": null, "description": "- reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "max_count": 20},
        {"name": "--idempotency-key", "type": "string", "cardinality": "zero-or-one", "default": null, "max_length": 128, "description": "caller-chosen unique key; the API deduplicates on it for 24 hours"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": "[string]", "created_at": "string", "updated_at": "string", "idempotent_replay": "boolean"}, "shape_description": "idempotent_replay is true when the key matched an earlier successful create and the original note is returned", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": "[string]", "body_bytes": "integer", "idempotency_key?": "string"}, "shape_description": "validated against the API's validate endpoint; no note is created", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates a note unless --dry-run", "dry_run": "calls the validation endpoint only; no externally visible mutation; no local writes"},
      "latency_class": "network",
      "timeout_defaults_ms": 15000,
      "retry_defaults": {"retries": 0, "with_idempotency_key": {"retries": 2, "on": ["TRANSIENT", "TIMEOUT", "RATE_LIMITED"], "same_key_reused": true}},
      "reconciliation": "Without --idempotency-key, a TIMEOUT, TRANSIENT, or interrupt leaves the outcome unknown and the create is NOT safe to retry automatically. An empty note list or search does not prove the create failed, and adding a key on the retry does not deduplicate the original attempt. With a key, re-run with the identical key and inputs within 24 hours; idempotent_replay tells you whether the original committed.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "when_idempotency_key_supplied": {"retryable": true, "reconcile_first": false}},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "when_idempotency_key_supplied": {"retryable": true, "reconcile_first": false}},
        {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, "description": "the key was used earlier with different inputs"}
      ],
      "errors_override_note": "the TIMEOUT and TRANSIENT entries here override the remote-mutation entries"
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Permanently delete one note by exact id. With --if-exists, an already-absent note succeeds, which makes delete repeat-safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "pattern": "^note_[0-9A-Z]{10,26}$", "examples": ["note_01JF3K9Q2R"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "status is absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "reads the note to confirm it exists; planned_action is none when --if-exists would suppress NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note unless --dry-run", "dry_run": "one read request; no externally visible mutation"},
      "latency_class": "network",
      "timeout_defaults_ms": 15000,
      "retry_defaults": {"retries": 0},
      "reconciliation": "On TIMEOUT, TRANSIENT, or interrupt the outcome is unknown. The declared recovery is to re-run with --if-exists, which is repeat-safe. NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Write every note to a local NDJSON file and print a pointer to it (path, size, hash). Refuses to replace an existing file unless --overwrite is given. Makes no remote changes.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000, "description": "deadline for the whole export, including internal paging and retries"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"}, "shape_description": "path is the absolute path, POSIX-style on POSIX systems; content_hash is sha256:<hex> of the file bytes", "size_mode": "small"},
      "artifact_contents": {"format": "ndjson", "encoding": "UTF-8", "record_shape": "note", "order": "id ascending", "completion_record": null, "completeness": "the file exists only if the export completed; its presence implies completion"},
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary file <output>.notectl-tmp-<random> in the same directory, renamed into place on success"], "description": "reads all notes; writes one local file", "dry_run": "not applicable: there are no remote effects, and the only local effect is the named file, which --overwrite already guards"},
      "latency_class": "slow",
      "timeout_defaults_ms": 300000,
      "retry_defaults": {"retries": 3, "on": ["TRANSIENT", "RATE_LIMITED", "CURSOR_EXPIRED"], "scope": "per page", "cursor_expired_handling": "restarts the walk once from the beginning; a second expiry fails as TRANSIENT"},
      "consistency": "best-effort: notes created or deleted during the export may or may not appear",
      "progress": {"stderr_record": "progress", "interval": "every 500 notes or 2000 ms", "suppressed_by": "--no-progress"},
      "signal_semantics": {"interrupt": "deletes the temporary file; leaves no partial --output file and leaves any existing --output file untouched", "closed_stdout": "finishes the file", "local_writes": "atomic (temp file + rename)", "remote_continues": false},
      "concurrency": "concurrent exports to the same --output are last-writer-wins; each rename is atomic",
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin",
      "summary": "Validate a token read from stdin and store it in the credential file. This is the non-interactive bootstrap. Not available under --isolated.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "cardinality": "one", "description": "required; the only token intake on this command"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "token-stdin",
      "output": {"class": "record", "format": "json", "shape": {"user_id": "string", "workspace_id": "string", "scopes": "[string]", "credential_path": "string"}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "store-credential", "user_id": "string", "workspace_id": "string", "scopes": "[string]", "credential_path": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["~/.config/notectl/credentials.json (mode 0600)"], "description": "one whoami request to validate the token, then an atomic credential write", "dry_run": "validates the token; writes nothing"},
      "latency_class": "network",
      "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "the credential file is either the old version or the new one, never partial", "closed_stdout": "finishes the write", "local_writes": "atomic; concurrent logins last-writer-wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl auth whoami",
      "summary": "Show the identity, scopes, and token source the next note command would use.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"user_id": "string", "workspace_id": "string", "scopes": "[string]", "token_source": "env:NOTECTL_TOKEN|credential-file", "api_url": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on": ["TRANSIENT", "RATE_LIMITED"]},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Show each effective setting and where it came from. Local only; secrets are redacted.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--resolved", "type": "boolean", "cardinality": "one"}],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": "[{key: string, value: string|integer|null, source: flag|env|config-file|credential-file|default, secret: boolean}]", "has_more": "boolean", "limit": "integer"}, "shape_description": "items sorted by key; a secret value is the literal string \"[redacted]\" when set and null otherwise; has_more is always false", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local",
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    }
  ]
}
```

---

## 4. Example success payloads

All of these are stdout from runs with `--machine`, and each exits `0`.

**Fingerprint** (`notectl schema --fingerprint`)
```json
{"schema_version":"1.0","fingerprint":"ntc-5e91a07c","fingerprint_scope":"schema-contract"}
```

**List** (`notectl note list --tag "work" --limit 2`). Body is left out by default.
```json
{"items":[{"id":"note_01JF3K9Q2R","title":"Q3 plan","tags":["planning","work"],"created_at":"2026-12-01T09:14:02Z","updated_at":"2026-12-20T16:40:11Z"},{"id":"note_01JE7XW4MB","title":"Standup notes","tags":["work"],"created_at":"2026-11-28T08:00:00Z","updated_at":"2026-12-19T08:05:43Z"}],"has_more":true,"next_cursor":"c_9f2a71","limit":2,"estimated_total":37}
```

**Get** (`notectl note get -- "note_01JF3K9Q2R"`)
```json
{"id":"note_01JF3K9Q2R","title":"Q3 plan","body":"Goals:\n1. Ship export\n2. Cut p95 latency","tags":["planning","work"],"created_at":"2026-12-01T09:14:02Z","updated_at":"2026-12-20T16:40:11Z"}
```

**Get with projection** (`notectl note get --select title -- "note_01JF3K9Q2R"`)
```json
{"id":"note_01JF3K9Q2R","title":"Q3 plan"}
```

**Search** (`notectl note search --query "quarterly planning" --limit 2`)
```json
{"items":[{"id":"note_01JF3K9Q2R","score":0.91,"title":"Q3 plan","tags":["planning","work"],"updated_at":"2026-12-20T16:40:11Z"},{"id":"note_01JA0P3ZTN","score":0.42,"title":"Planning retro","tags":["work"],"updated_at":"2026-10-03T12:00:00Z"}],"has_more":false,"limit":2}
```

**Create** (`... note create --title "Q3 plan" --tag "work" --body-file - --idempotency-key "c0a8f1e2-..."`)
```json
{"id":"note_01JG0B6V8S","title":"Q3 plan","body":"Goals: ...","tags":["work"],"created_at":"2026-12-25T10:02:17Z","updated_at":"2026-12-25T10:02:17Z","idempotent_replay":false}
```

**Create, dry run** (`... --dry-run`). The `dry_run` marker means this can never be mistaken for real output.
```json
{"dry_run":true,"planned_action":"create","title":"Q3 plan","tags":["work"],"body_bytes":412,"idempotency_key":"c0a8f1e2-7b6d-4c1e-9f3a-2d5b8e7c4a10"}
```

**Delete** (`notectl note delete -- "note_01JG0B6V8S"`)
```json
{"id":"note_01JG0B6V8S","status":"deleted"}
```

**Delete, note already absent** (`notectl note delete --if-exists -- "note_01JG0B6V8S"`)
```json
{"id":"note_01JG0B6V8S","status":"absent"}
```

**Export** (`notectl note export --output "./notes-export.ndjson"`)

stdout:
```json
{"path":"/home/agent/work/notes-export.ndjson","byte_size":482113,"content_hash":"sha256:9b1d0c5e2f7a4e6b8c3d1f0a9e8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b","note_count":1342,"file_format":"ndjson"}
```

stderr while it runs (ndjson-typed progress records, not human rendering):
```ndjson
{"type":"progress","command":"note export","done":500,"unit":"notes"}
{"type":"progress","command":"note export","done":1000,"unit":"notes"}
```

---

## 5. Example error payloads

In machine mode, stdout is empty on failure. stderr is NDJSON, and the `type:"error"` record is its last line.

**1. Not found.** `notectl note get --machine -- "note_01JZZZZZZZ"` exits `3`.
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_01JZZZZZZZ","request_id":"req_7c1e2a","temporary":false}
```

**2. Validation.** `notectl note create --machine --title "x" --tag "Work Items"` exits `2`. The repair data is in `details`, and `hint` repeats the caller's inputs without building a shell string.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"value":"Work Items","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$","max_count":20},"hint":"Use lowercase letters, digits, '-' or '_', max 32 chars, e.g. work-items.","temporary":false}
```

**3. Create timed out, outcome unknown, no idempotency key.** Exits `7`. The agent must not retry blindly.
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may have been created.","reconcile_first":true,"details":{"timeout_ms":15000,"attempts":1,"idempotency_key_supplied":false},"request_id":"req_a90f3d","temporary":false}
```

The same timeout when `--idempotency-key` was supplied. It is safe to re-run with the identical key and inputs.
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out after retries.","details":{"timeout_ms":15000,"attempts":3,"idempotency_key_supplied":true},"request_id":"req_a90f3e","temporary":true}
```

**4. Rate limited.** `notectl note search --machine --query "x"` exits `6`. The CLI's own retries ran out, and a warning record comes before the error.
```ndjson
{"type":"warning","code":"RETRYING","message":"Rate limited; retrying.","details":{"attempt":1,"retry_after_ms":2000}}
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"temporary":true}
```

**5. Export target already exists.** `notectl note export --machine --output "./notes-export.ndjson"` exits `8`.
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/work/notes-export.ndjson","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**6. Unauthenticated.** Exits `4`. The recovery is the documented non-interactive bootstrap.
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No valid credentials.","details":{"token_sources_checked":["env:NOTECTL_TOKEN","credential-file"]},"hint":"Set NOTECTL_TOKEN or pipe a token to notectl auth login --token-stdin.","temporary":false}
```

---

## 6. Checklist walk

| Section | Where it is answered |
|---|---|
| Command Model | §2. Uses `noun verb` and one positional (`id`). Verbs are `list`, `get`, `search`, `create`, `delete`, `export`; `search` is the user's own word. Conventional flags. No aliases in v1.0. |
| Machine Schema | §3 has every required item: version policy, fingerprint plus scope plus input, single-command view (`schema <command>`), units in `--timeout-ms`, shape dialect, exit and symbolic codes, catalogs with `retryable`/`reconcile_first`/`suppressed_by`, latency classes, retry defaults, version negotiation. |
| Stdin Contract | `stdin_contracts`. Stdin is never auto-detected. It is read only with `--body-file -` or `--token-stdin`, has size caps, and fails instead of blocking on a TTY. Empty-stdin behavior is declared for each case. |
| Shell Safety | `end_of_options_supported: true`. Examples are quoted and put options before `--`. `hint` values never contain caller-built shell strings. Values are never passed to a subshell. |
| Agent-Safe Invocation | `--machine` is separate from `--isolated`. Non-TTY rules are evaluated per stream. Bootstrap is via env var or `--token-stdin`. `schema` and `config show` are local with a sub-100 ms target. Every networked command has `--timeout-ms` and declared retries. |
| Output | stdout is payload only. stderr is `ndjson-typed`. Each command has one output class; alternate outputs are declared. Cursors declare opacity, lifetime, the expiry code and the restart action. Default sorts are deterministic. `--select` projection is declared. Timestamps are UTC. `--output` exists only on export, and its result carries the path, size and hash. Fields left out by default (`body`) are explicit. A closed stdout is declared. |
| Errors And Exit Codes | Codes 0–11, skipping 124–127. Fallback code is `INTERNAL`. `TRANSIENT` covers transport failures. An unknown-code policy is declared. `--debug` is opt-in and redacted. Partial failure does not apply: there are no multi-item mutations, and export is all-or-nothing through an atomic rename. |
| Ambient State | Env vars, config file and credential file are listed. Precedence is declared; there is no cache. The working directory does not select context. Inspection: `config show --resolved` and `auth whoami`. Secrets come only from env, file or stdin, never argv. `--isolated` keeps env vars, and the schema says so. |
| Mutations | `create` and `delete` have `--dry-run`. Export's dry run is marked not applicable, with a reason. `create` uses `--idempotency-key` and is declared not safe to retry without one. `delete` is repeat-safe with `--if-exists`. Signal semantics are declared per command. Local writes are atomic and last-writer-wins. Async is not applicable: nothing outlives the process. |
| Side Effects / Telemetry | Reads make no writes. No telemetry, no update checks. The only network calls are the declared API calls. |
| Prose Surfaces | Each `summary` puts the rules first: a constraint or prerequisite, then context. Sibling summaries (list vs search, delete `--if-exists`) are written so an agent can tell them apart. |

---

## 7. Implementation and tests

**Architecture.** Typed inputs produce a typed result or a typed error, which then goes to either the human renderer or the machine renderer. The `schema` and `config show` paths load no HTTP client, auth or plugins.

**Contract tests to ship:**
- Schema snapshot, plus a fingerprint-change test whenever the schema changes.
- Golden files for every payload in §4 and §5.
- Each declared exit code checked against the observed process exit.
- TTY versus non-TTY on each stream separately.
- `--machine` producing no prompts, color or prose.
- `--body-file -` with empty input, oversized input, and a TTY attached.
- Pagination and `CURSOR_EXPIRED`.
- Export:
  - atomicity under SIGINT
  - `OUTPUT_EXISTS`
  - content-hash correctness
  - progress records, and their suppression with `--no-progress`
- Precedence of flags over env over config, and the `--isolated` and `--no-config` behavior.
- Dry-run output never matching real output.
- `create` idempotency replay and `IDEMPOTENCY_KEY_REUSED`.
- `delete --if-exists` repeat-safety.
- SIGINT during `create` and `delete`.
- Concurrent `auth login` and concurrent exports to the same path.
- Secret redaction in `--debug`, in `config show`, and in errors.
- Deprecation warning records, tested with a server deprecation header.

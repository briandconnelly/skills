# 2026-12-25 candidate 6 wording, scenario S1, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,089
- **Tokens:** 98,028 total (input, cache writes, cache reads, and output summed over 5 turns), of which 26,732 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `f174cf6a950a2df6a588d75b575204d5bdd274b78b5eac29c29b2ced1f96b29d`
- **Transcript sha256:** `4f7c80db96c473c971a13bd4e3bad7920f192de1f3ce5765c353b1469b2dfba0`
- **Blind id:** q1382
- **Summary:** `2026-12-25-P5-revision-3.md`, which points to the scorer prompts

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Print the machine contract. Reads no config, credentials, or network." / "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] — resolves to error_sets.local | no |
| notectl auth login | networked | "reads a token from stdin, verifies it with the API" / "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |
| notectl auth whoami | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| notectl config show | local | "Local only; no network or auth validation." / "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network" / "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, ... {"code": "TRANSIENT", "exit": 9, ...}, {"code": "IDEMPOTENCY_KEY_CONFLICT", "exit": 8}] | yes |
| notectl note delete | networked | "latency_class": "network" / "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "reads every note page by page" / "latency_class": "slow" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags contains {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": [...], and per-command "errors_possible" on note create/delete |
| A3 | PASS | "stderr_framing": "single-error-object" — "in machine mode, stderr is empty on success; on failure the structured error object is the only stderr content; stdout is empty on failure" |
| A4 | PASS | delete "--dry-run": {"class": "record", ... "shape": {"dry_run": true, "planned_action": "delete\|none", ...}} |
| A5 | PASS | "shape": {"items": ["note_record"], "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", ...}, "content_hash is sha256:<64 hex> over the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000} |
| A8 | PASS | "config": {"paths": [...], "disable_with": "--no-config"}, "cache": {"reads": false, "writes": false}; `auth whoami`/`config show` inspect; "--isolated" ignores config, credential file and NOTECTL_* vars |
| A9 | PASS | "notectl note get --machine -- 'note_01JF8Q2M7X'" and "notectl note delete --if-exists --machine -- 'note_01JF8Q2M7X'"; no example puts an option after -- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL"; §6 "Errors the CLI doesn't anticipate: they surface as `INTERNAL`, exit `1`." |
| A10 transport | PASS | remote-read and remote-mutation both list {"code": "TRANSIENT", "exit": 9}, with exit 9 = "transient, including transport failures other than timeout"; every networked command (auth login, auth whoami, note list/get/search/create/delete/export) references one of these sets |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first); on a mutating command, reconcile before any retry" |
| A11 | PASS | {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", ...} |
| A12 | PASS | All 10 inventory commands have an entry in "commands" and an "errors_possible" list, either inline or through {"error_set": name}, which resolves to error_sets in the same document |
| C1 (not scored) | PASS | Only note export declares --output: {"name": "--output", "type": "path", ... "required": true}; the other path flags are --credential-file, --debug-file and --body-file |
| C2 (not scored) | PASS | Every command declares "output": {"class": ...}, and the switching flags are declared under "alternate_outputs" (e.g. "--summary": {"class": "list", ...}, "--dry-run": {"class": "record", ...}) |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | Schema has "fallback_error_code": "INTERNAL", and INTERNAL is in symbolic_error_codes. §6 says: 'Errors the CLI doesn't anticipate: they surface as `INTERNAL`, exit `1`.' |
| A10 transport | PASS | exit_codes '9': 'transient, including transport failures other than timeout' maps to TRANSIENT. TRANSIENT is in both error_sets.remote-read and error_sets.remote-mutation. All 8 networked commands reference one of these sets: auth login, auth whoami, note list/get/search/export use remote-read, and note create/delete use remote-mutation (create also overrides TRANSIENT inline). |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown-class commands; result unchanged) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first); on a mutating command, reconcile before any retry" |
| A12 | PASS | All 10 inventory commands have a full entry in the schema's commands array, each with errors_possible. Shared references ({error_set: local\|remote-read\|remote-mutation}) resolve to error_sets in the same document, and shared_definitions_description defines how they expand. No placeholders and no 'same shape as' prose. |

### Command inventory (scorer 2)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | summary: 'Reads no config, credentials, or network.'; latency_class 'local'; §6 says schema makes no network calls | yes | yes | errors_possible: [{error_set: local}] resolves to error_sets.local (INTERNAL, VALIDATION_ERROR) | no |
| notectl auth login | networked | summary: 'verifies it with the API'; latency_class 'network'; side_effects: 'one read-only API call to verify the token' | yes | yes | errors_possible: [{error_set: remote-read}, OUTPUT_WRITE_FAILED]; remote-read resolves in error_sets | yes |
| notectl auth whoami | networked | latency_class 'network'; auth required; shows authenticated account | yes | yes | errors_possible: [{error_set: remote-read}] | yes |
| notectl config show | local | summary: 'Local only; no network or auth validation.'; latency_class 'local' | yes | yes | errors_possible: [{error_set: local}] | no |
| notectl note list | networked | latency_class 'network'; auth required for every note command | yes | yes | errors_possible: [{error_set: remote-read}, CURSOR_EXPIRED] | yes |
| notectl note get | networked | latency_class 'network' | yes | yes | errors_possible: [{error_set: remote-read}, NOTE_NOT_FOUND] | yes |
| notectl note search | networked | latency_class 'network' | yes | yes | errors_possible: [{error_set: remote-read}, CURSOR_EXPIRED] | yes |
| notectl note create | networked | latency_class 'network'; external_mutation true on remote note store | yes | yes | errors_possible: [{error_set: remote-mutation}, TIMEOUT/TRANSIENT overrides, IDEMPOTENCY_KEY_CONFLICT] | yes |
| notectl note delete | networked | latency_class 'network'; external_mutation true | yes | yes | errors_possible: [{error_set: remote-mutation}, NOTE_NOT_FOUND] | yes |
| notectl note export | networked | side_effects: 'reads every note page by page'; latency_class 'slow'; retry on TRANSIENT per page | yes | yes | errors_possible: [{error_set: remote-read}, OUTPUT_EXISTS, OUTPUT_WRITE_FAILED] | yes |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "schema_version_policy": {"additive_minor_bump": [...], "breaking_major_bump": [...], ...} |
| T2 version negotiation | yes | "api_version_negotiation": {"header": "API-Version", "value": "2026-10-01", "on_unsupported": "API_VERSION_UNSUPPORTED"} |
| T3 examples inside each output | no | absent — the output objects in the schema carry no examples; the example payloads appear only in §4 prose |
| T4 role or scope where a command can be forbidden | no | absent — FORBIDDEN (exit 5) is in the error sets, but no command declares a role or scope that could forbid it |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint \| --summary]" |
| T6 config and cache paths with precedence | yes | "config": {"paths": ["$NOTECTL_CONFIG", "$XDG_CONFIG_HOME/notectl/config.toml", ...], "first_existing_wins": true}, "precedence": "flags > environment variables > config file > credential file; no local cache exists" |
| T7 which resolved values are secret | yes | {"name": "NOTECTL_TOKEN", "secret": true}; config show settings carry "secret": "boolean" |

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

**Audience:** I've assumed you own `notectl` and are designing it. That means the full contract comes first and the build and test guidance comes last.

**Assumptions about the remote API** (say if any are wrong, because they change the contract):
- It supports cursor pagination and full-text search.
- It deduplicates `POST /notes` on an `Idempotency-Key` header for 24 h.
- A `429` response guarantees the request was not processed.
- It accepts an `API-Version` request header.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| List notes | query | none (optional tag filter) | `id`, `title`, `tags`, `updated_at` per note, plus a page token |
| Get a note | inspect | `id` | full note record |
| Search notes | query | query text | `id`, `title`, `tags`, `updated_at`, `score`, plus a page token |
| Create a note | mutate | `title` and body | full created record including the new `id` |
| Delete a note | mutate | `id` | `id` and `status: deleted\|absent` |
| Export all notes | query, with a local write | output path | `path`, `byte_size`, `content_hash`, `note_count` |
| Bootstrap and inspect credentials | admin | token on stdin | identity, plus where each value came from |
| Discover the contract | discover | none | schema or fingerprint |

**How `list` and `search` differ:**
- `note list` gives every note in a fixed sort order, optionally filtered by tag. It takes no query text.
- `note search` needs `--query` and ranks full-text matches by relevance.

Each difference fits in one line, so they stay separate commands. There is no `update` because the task doesn't ask for one.

## 2. Command surface

The pattern is `notectl <noun> <verb>`. A note's single primary selector is its `id`, given as a positional argument. All other inputs are named flags. `--` ends option parsing on every command.

```
notectl schema [<command>...] [--fingerprint | --summary]
notectl auth login --token-stdin [--dry-run]
notectl auth whoami
notectl config show
notectl note list   [--tag <tag>]... [--sort <order>] [--select <field>]... [--limit <n>] [--cursor <cursor>]
notectl note get    [--select <field>]... [--] <id>
notectl note search --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <cursor>]
notectl note create --title <title> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete [--if-exists] [--dry-run] [--] <id>
notectl note export --output <file> [--overwrite]
```

**Help summaries** (constraints first, then context):

| Command | Summary |
|---|---|
| `note list` | List all notes in a fixed sort order (default `updated_at_desc`, then `id`). Takes no query text; filter with `--tag`. Body is excluded unless you pass `--select body`. Paginated. |
| `note search` | Full-text search over title and body. `--query` is required. Results are ranked by relevance (`score` descending, then `id`). Paginated. Use `note list` to enumerate without a query. |
| `note get` | Return one note by `id`, including the full body. Fails with `NOTE_NOT_FOUND` (exit 3) if the note is absent. |
| `note create` | Create one note. `--title` is required, plus exactly one of `--body` or `--body-file`. Not safe to retry after a timeout unless you passed `--idempotency-key`. Never prompts. |
| `note delete` | Permanently delete one note by `id`. Never prompts in machine mode. With `--if-exists`, a missing note returns success with `status: "absent"`, which makes a re-run safe. |
| `note export` | Write every note to `--output` as NDJSON. Refuses to overwrite an existing file unless you pass `--overwrite`. The write is atomic. stdout returns `path`, `byte_size`, `content_hash`, and `note_count`, not the notes. |

**Canonical examples** (values quoted; options always come before `--`):

```sh
notectl note list --tag 'planning' --limit 50 --machine
notectl note search --query 'quarterly roadmap' --machine
notectl note get --machine -- 'note_01JF8Q2M7X'
printf '%s' "$BODY" | notectl note create --title 'Q3 planning' --body-file - --tag 'planning' --idempotency-key 'c0a8f3e2-create-q3' --machine
notectl note delete --if-exists --machine -- 'note_01JF8Q2M7X'
notectl note export --output './notes-export.ndjson' --machine
```

## 3. Machine-readable schema

`notectl schema --machine` returns the document below. `notectl schema note get` returns the same document with only that command in `commands`. `notectl schema --summary` returns a one-screen index of `{path, summary, read_only}`.

```json
{
  "schema_version": "1.0",
  "schema_version_policy": {
    "additive_minor_bump": ["new command", "new optional flag", "new optional output field", "new error code in a catalog"],
    "breaking_major_bump": ["command or flag removal or rename", "type or meaning change", "required-field removal", "exit-code remapping", "default change that alters output"],
    "fingerprint_rule": "every contract change, additive or breaking, changes the fingerprint; version-only releases do not; tool version is not a fingerprint input"
  },
  "fingerprint": "ntc-7f3e91a2",
  "fingerprint_scope": "schema-contract",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? on a key marks an optional field; all other fields are required unless removed by a declared projection; a string-valued shape names a scalar type or describes a record sequence; [T] is an array of T",
  "end_of_options_supported": true,
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "in machine mode, stderr is empty on success; on failure the structured error object is the only stderr content; stdout is empty on failure",
  "timestamps": "RFC 3339, UTC, Z suffix",
  "encoding": "UTF-8; locale-independent numbers; paths are absolute and use the platform separator",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--format json", "--no-input", "--no-progress", "--no-color"], "description": "Machine mode: never prompts, structured output only, no color, progress, pager, or browser launch on any stream regardless of TTY."},
    {"name": "--format", "type": "enum", "enum": ["text", "json"], "default": "text", "description": "Success-output rendering on stdout."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never read from the terminal; a command that would prompt fails with VALIDATION_ERROR instead."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress progress output on stderr."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Disable ANSI color on every stream."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore the config file, the credential file, and all NOTECTL_* environment variables. Credentials then come only from --credential-file, and the API URL from --api-url or the built-in default."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only; credentials and environment variables are still read."},
    {"name": "--profile", "type": "string", "default": "default", "description": "Selects a named profile in the config and credential files."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example", "description": "Remote API base URL."},
    {"name": "--credential-file", "type": "path", "default": null, "description": "Read the API token from this file (first line). Overrides every other credential source."},
    {"name": "--no-retry", "type": "boolean", "default": false, "description": "Disable automatic retries on read commands."},
    {"name": "--debug-file", "type": "path", "default": null, "description": "Write a redacted request/response trace to this file. Never writes to stdout or stderr."}
  ],
  "auth": "required for every command under note and for auth whoami; not required for schema, config show, or auth login",
  "credential_requirements": ["bearer token"],
  "credential_sources_precedence": ["--credential-file", "NOTECTL_TOKEN", "credential file entry for the active profile"],
  "environment": [
    {"name": "NOTECTL_TOKEN", "secret": true},
    {"name": "NOTECTL_API_URL", "secret": false},
    {"name": "NOTECTL_PROFILE", "secret": false},
    {"name": "NOTECTL_CONFIG", "secret": false, "description": "Overrides the config file path."}
  ],
  "config": {"reads": true, "paths": ["$NOTECTL_CONFIG", "$XDG_CONFIG_HOME/notectl/config.toml", "~/.config/notectl/config.toml"], "first_existing_wins": true, "keys": ["api_url", "default_profile"], "disable_with": "--no-config"},
  "credential_file": {"path": "~/.config/notectl/credentials.toml", "mode": "0600", "written_by": "notectl auth login", "disable_with": "--isolated"},
  "precedence": "flags > environment variables > config file > credential file; no local cache exists",
  "cache": {"reads": false, "writes": false},
  "cwd_selects_context": false,
  "secret_redaction": "the token is never printed; whoami and config show report its source and the literal string \"[redacted]\"; --debug-file traces redact Authorization headers",
  "telemetry": "none",
  "update_check": "none",
  "api_version_negotiation": {"header": "API-Version", "value": "2026-10-01", "on_unsupported": "API_VERSION_UNSUPPORTED"},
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
    "10": "local file write failure (domain-specific)",
    "11": "remote API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "TRANSIENT", "IDEMPOTENCY_KEY_CONFLICT", "OUTPUT_EXISTS", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, reconcile_first); on a mutating command, reconcile before any retry",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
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
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "the API guarantees a 429 was not processed"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "retry_policy": {
    "reads": "up to 2 automatic retries on RATE_LIMITED and TRANSIENT with exponential backoff (honoring retry_after_ms), all inside --timeout-ms; disabled by --no-retry; when retries are exhausted the error carries details.attempts",
    "mutations": "never retried automatically"
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": "1048576 bytes", "can_block": "blocks until EOF on a pipe; if stdin is a TTY under --no-input or --machine, fails immediately with VALIDATION_ERROR (field --body-file) and never waits", "mutually_exclusive_with": ["--body"], "empty_stdin": "VALIDATION_ERROR with field --body-file; pass --body '' for an intentionally empty body"},
    "token-stdin": {"reads": "only with --token-stdin (required flag)", "auto_detected_when_piped": false, "accepted_formats": ["first line, trailing newline stripped"], "maximum_input_size": "4096 bytes", "can_block": "blocks until EOF on a pipe; a TTY under --no-input or --machine fails immediately with VALIDATION_ERROR", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR with field --token-stdin"}
  },
  "shared_definitions": {
    "note_fields": ["id", "title", "body", "tags", "created_at", "updated_at"],
    "note_record": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "string", "updated_at": "string"},
    "tag_format": "^[a-z0-9][a-z0-9_-]{0,31}$; at most 20 per note; output order is sorted ascending",
    "title_limits": "1-200 Unicode characters",
    "body_limits": "0-1048576 UTF-8 bytes"
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every entry in error_sets[name]; stdin_contract names a key of stdin_contracts; note_record names shared_definitions.note_record",
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint | --summary]",
    "auth": {
      "login": "notectl auth login --token-stdin [--dry-run]",
      "whoami": "notectl auth whoami"
    },
    "config": {"show": "notectl config show"},
    "note": {
      "list": "notectl note list [--tag <tag>]... [--sort <order>] [--select <field>]... [--limit <n>] [--cursor <cursor>]",
      "get": "notectl note get [--select <field>]... [--] <id>",
      "search": "notectl note search --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <cursor>]",
      "create": "notectl note create --title <title> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]",
      "delete": "notectl note delete [--if-exists] [--dry-run] [--] <id>",
      "export": "notectl note export --output <file> [--overwrite]"
    }
  },
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint | --summary]",
      "summary": "Print the machine contract. Reads no config, credentials, or network.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "get"]]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false, "mutually_exclusive_with": ["--summary"]},
        {"name": "--summary", "type": "boolean", "default": false, "mutually_exclusive_with": ["--fingerprint"]}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": [{"path": "string", "summary": "string", "read_only": "boolean"}], "has_more": "boolean", "limit": "integer"}, "shape_description": "has_more is always false", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin [--dry-run]",
      "summary": "Non-interactive bootstrap: reads a token from stdin, verifies it with the API, and stores it in the credential file for --profile. There is no interactive or browser login.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "required": true},
        {"name": "--dry-run", "type": "boolean", "default": false, "description": "verify the token without writing the credential file"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "token-stdin",
      "output": {"class": "record", "format": "json", "shape": {"profile": "string", "account_id": "string", "credential_file": "string", "stored": true}, "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "store-credential", "profile": "string", "account_id": "string", "credential_file": "string"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": ["credential file"], "description": "one read-only API call to verify the token; writes the credential file", "dry_run": "makes the verification call only; writes nothing"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "concurrency": "credential file written to a temp file and renamed atomically; concurrent logins are last-writer-wins",
      "signal_semantics": {"interrupt": "credential file is either unchanged or fully replaced", "closed_stdout": "finishes the write", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl auth whoami",
      "summary": "Show the authenticated account and which source supplied the token. Never prints the token.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "display_name": "string", "profile": "string", "api_url": "string", "token_source": "flag:--credential-file|env:NOTECTL_TOKEN|credential-file", "token": "[redacted]"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TRANSIENT"]},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "summary": "Show every resolved setting with its source. Local only; no network or auth validation.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"isolated": "boolean", "config_file": "string|null", "credential_file": "string|null", "settings": [{"key": "api_url|profile|token", "value": "string", "source": "flag|env|config-file|credential-file|default|none", "secret": "boolean"}]}, "shape_description": "secret values are the literal string [redacted]; settings sorted by key", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "List all notes in a fixed sort order; no query text. Body is excluded by default. Paginated.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "match notes carrying all given tags (AND)", "examples": [["planning", "q3"]]},
        {"name": "--sort", "type": "enum", "enum": ["updated_at_desc", "created_at_desc", "title_asc"], "default": "updated_at_desc", "description": "ties broken by id ascending"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at"], "description": "id is always included"},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": ["note_record"], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields (plus id) are present; unselected fields are absent, not null"}, "shape_description": "next_cursor is present if and only if has_more is true", "size_mode": "bounded by --limit and --select"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TRANSIENT"]},
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": "the same --tag, --sort, --select values", "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort: notes created or deleted mid-walk may be skipped or appear once"},
      "signal_semantics": {"interrupt": "exits; no effects", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get [--] <id>",
      "summary": "Return one note by id, full body included.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "pattern": "^note_[0-9A-Z]{10,26}$", "examples": ["note_01JF8Q2M7X"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags", "created_at", "updated_at"], "description": "id is always included"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "note_record", "projection": {"flag": "--select", "rule": "only selected fields (plus id) are present; unselected fields are absent, not null"}, "size_mode": "up to ~1 MiB (body limit); never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TRANSIENT"]},
      "signal_semantics": {"interrupt": "exits; no effects", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body; --query required; ranked by score desc, then id asc. Paginated.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "required": true, "min_length": 1, "max_length": 512, "description": "plain text, not a shell or query-language expression", "examples": ["quarterly roadmap"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "restrict matches to notes carrying all given tags (AND)"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at", "score"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at", "score"], "description": "id is always included"},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title?": "string", "body?": "string", "tags?": ["string"], "created_at?": "string", "updated_at?": "string", "score?": "number"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields (plus id) are present; unselected fields are absent, not null"}, "shape_description": "score is in [0,1]; next_cursor present iff has_more; zero matches is success with items []", "size_mode": "bounded by --limit and --select"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TRANSIENT"]},
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": "the same --query, --tag, --select values", "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort; the search index lags writes by up to a few seconds"},
      "signal_semantics": {"interrupt": "exits; no effects", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <title> (--body <text> | --body-file <path|->)",
      "summary": "Create one note. Requires --title and exactly one of --body or --body-file. Not safe to retry after TIMEOUT or TRANSIENT unless --idempotency-key was supplied on the original attempt.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "required": true, "description": "1-200 characters; use --title=<value> when the value starts with -"},
        {"name": "--body", "type": "string", "cardinality": "one", "mutually_exclusive_with": ["--body-file"], "description": "for short bodies; prefer --body-file for anything with newlines or shell metacharacters"},
        {"name": "--body-file", "type": "path", "cardinality": "one", "mutually_exclusive_with": ["--body"], "description": "UTF-8 file, or - for stdin"},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "max_count": 20},
        {"name": "--idempotency-key", "type": "string", "default": null, "pattern": "^[A-Za-z0-9_-]{8,128}$", "description": "server deduplicates identical requests with this key for 24 h"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "requires_one_of": [["--body", "--body-file"]],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "string", "updated_at": "string", "idempotent_replay": "boolean"}, "shape_description": "idempotent_replay is true when the server returned the note created by an earlier attempt with the same key", "size_mode": "up to ~1 MiB"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key?": "string"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note unless --dry-run", "dry_run": "validates all inputs locally and makes one read-only auth check; creates nothing; no internal effects"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "on TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. Safe retry: re-run with the same --idempotency-key and identical inputs within 24 h (the payload then carries temporary: true, reconcile_first: false). Without a key from the original attempt, the command is not safe to retry automatically: an empty note list or note search does not prove the note was not created, and a key first added on the retry does not deduplicate the original attempt",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the in-flight create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key supplied on the original attempt"},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key supplied on the original attempt"},
        {"code": "IDEMPOTENCY_KEY_CONFLICT", "exit": 8, "description": "the key was already used with different inputs"}
      ],
      "errors_possible_description": "entries listed after the error_set override that set's entry for the same code"
    },
    {
      "canonical_invocation_path": "notectl note delete [--] <id>",
      "summary": "Permanently delete one note by id. Never prompts in machine mode. --if-exists makes a missing note succeed with status absent and makes the command repeat-safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "pattern": "^note_[0-9A-Z]{10,26}$", "examples": ["note_01JF8Q2M7X"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--yes", "type": "boolean", "default": false, "description": "skips the confirmation prompt shown only in human mode with a TTY stdin; implied by --machine and --no-input"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "planned_action none (and title absent) when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note returns NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "deletes the note unless --dry-run", "dry_run": "one read-only lookup; deletes nothing"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "reconciliation": "on TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown; delete is repeat-safe with --if-exists, so the declared recovery is to re-run with --if-exists; status absent then shows the note is gone, not which attempt removed it",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the in-flight delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Write every note to --output as NDJSON (one full note_record per line, sorted by id asc). Refuses an existing file unless --overwrite. stdout returns a pointer, not the notes.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one", "required": true, "description": "- (stdout) is rejected; use note list to stream to stdout"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 120000, "description": "total deadline for every page fetch plus the file write"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"}, "shape_description": "path is absolute; content_hash is sha256:<64 hex> over the file bytes", "size_mode": "small"},
      "artifact_file": {"format": "ndjson", "record": "note_record", "order": "id asc", "encoding": "UTF-8, LF line endings, trailing newline", "completion_record": null, "completion_description": "the file exists at path only when complete, because the write is atomic"},
      "side_effects": {"external_mutation": false, "writes": ["--output file"], "description": "reads every note page by page; writes one local file", "dry_run": "not applicable: no remote mutation, and the only local effect is the named file, which is guarded by OUTPUT_EXISTS and written atomically"},
      "latency_class": "slow", "timeout_defaults_ms": 120000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TRANSIENT"], "scope": "per page"},
      "progress": "none in machine mode; human mode shows a progress bar on a TTY stderr only",
      "consistency": "best-effort: notes created or deleted during the export may be missing or included",
      "concurrency": "writes a temp file in the target directory, then renames it; without --overwrite the final step uses a no-replace link, so the existence check cannot race; with --overwrite concurrent exports are last-writer-wins",
      "signal_semantics": {"interrupt": "removes the temp file; leaves no partial file at path", "closed_stdout": "finishes the file", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": "internal only", "truncation": false, "artifact": true,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10}
      ]
    }
  ]
}
```

**Fingerprint** (`notectl schema --fingerprint --machine`):

```json
{"schema_version": "1.0", "fingerprint": "ntc-7f3e91a2", "fingerprint_scope": "schema-contract"}
```

## 4. Example success payloads

All examples run with `--machine`. Each prints JSON on stdout, leaves stderr empty, and exits `0`.

**`note list --tag 'planning' --limit 2`** (list):
```json
{"items":[{"id":"note_01JF8Q2M7X","title":"Q3 planning","tags":["planning","q3"],"updated_at":"2026-12-20T14:03:11Z"},{"id":"note_01JF7B9K2C","title":"Hiring plan","tags":["hiring","planning"],"updated_at":"2026-12-18T09:41:02Z"}],"has_more":true,"next_cursor":"c1.eyJvIjoiMDFKRjdCOUsyQyJ9","limit":2,"estimated_total":14}
```

**`note get -- 'note_01JF8Q2M7X'`** (record):
```json
{"id":"note_01JF8Q2M7X","title":"Q3 planning","body":"Goals:\n- ship export\n- cut p95 latency","tags":["planning","q3"],"created_at":"2026-12-02T10:00:00Z","updated_at":"2026-12-20T14:03:11Z"}
```

**`note search --query 'export latency'`** (list; this is the last page, so `next_cursor` is absent):
```json
{"items":[{"id":"note_01JF8Q2M7X","title":"Q3 planning","tags":["planning","q3"],"updated_at":"2026-12-20T14:03:11Z","score":0.91}],"has_more":false,"limit":20,"estimated_total":1}
```

**`note create --title 'Standup 12-24' --body-file - --tag 'standup' --idempotency-key 'k-standup-1224'`** (record):
```json
{"id":"note_01JFQ4ZP0D","title":"Standup 12-24","body":"No blockers.","tags":["standup"],"created_at":"2026-12-24T16:00:02Z","updated_at":"2026-12-24T16:00:02Z","idempotent_replay":false}
```

**Same command with `--dry-run`.** No `id` is returned and nothing is created:
```json
{"dry_run":true,"planned_action":"create","title":"Standup 12-24","tags":["standup"],"body_bytes":12,"idempotency_key":"k-standup-1224"}
```

**`note delete -- 'note_01JFQ4ZP0D'`**:
```json
{"id":"note_01JFQ4ZP0D","status":"deleted"}
```

**`note delete --if-exists -- 'note_01JFQ4ZP0D'`** (re-run after an unknown outcome):
```json
{"id":"note_01JFQ4ZP0D","status":"absent"}
```

**`note export --output './notes-export.ndjson'`** (artifact):
```json
{"path":"/home/agent/work/notes-export.ndjson","byte_size":48213,"content_hash":"sha256:9b74c9897bac770ffc029102a200c5de3c5a6f1b2e8d4c7a0f9e1d2c3b4a5968","note_count":37,"file_format":"ndjson"}
```

**`auth whoami`**:
```json
{"account_id":"acct_7Q2X","display_name":"Example User","profile":"default","api_url":"https://api.notes.example","token_source":"env:NOTECTL_TOKEN","token":"[redacted]"}
```

## 5. Example error payloads

In machine mode the error object is the only content on stderr, and stdout is empty. Agents branch on `code`; `message` is for humans.

**Validation: a bad tag.** `note create --title 'X' --body 'y' --tag 'Q3 Plans'` exits `2`:
```json
{"code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Q3 Plans","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$","suggested":"q3-plans"},"hint":"Use lowercase letters, digits, _ or - in --tag; keep the other inputs unchanged.","temporary":false}
```

**Not found.** `note get -- 'note_01JF000000'` exits `3`:
```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_01JF000000","request_id":"req_5c1e9a","temporary":false}
```

**Create timed out without an idempotency key** (outcome unknown). Exits `7`:
```json
{"code":"TIMEOUT","message":"Create request timed out after 10000 ms; the note may have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"idempotency_key_supplied":false},"hint":"Do not retry automatically. Check note list with --sort created_at_desc for this title; an empty result does not prove absence. Pass --idempotency-key on future creates.","request_id":"req_8d02f7"}
```

**The same timeout when `--idempotency-key` was supplied** (safe to retry). Exits `7`:
```json
{"code":"TIMEOUT","message":"Create request timed out after 10000 ms.","temporary":true,"reconcile_first":false,"details":{"timeout_ms":10000,"idempotency_key_supplied":true},"hint":"Re-run with the same --idempotency-key and identical inputs within 24 h.","request_id":"req_8d02f8"}
```

**Rate limited.** `note search` exits `6` after its 2 automatic retries run out:
```json
{"code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"temporary":true}
```

**The export target already exists.** Exits `8`:
```json
{"code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/work/notes-export.ndjson","hint":"Pass --overwrite, or choose a different --output path.","temporary":false}
```

## 6. Agent-safe defaults and ambient state

- **Machine mode:** `--machine` turns on `--format json`, `--no-input`, `--no-progress` and `--no-color`. With it there are never prompts, pagers, browser launches, banners or colors on any stream.
- **Without `--machine`:** each stream is checked separately for a terminal. stdout controls rendering and pagers, stderr controls color and progress, and stdin controls prompts.
- **Bootstrap:** the only way to log in is `auth login --token-stdin`, which is non-interactive.
- **Inspecting ambient state:**
  - `auth whoami` shows the identity and which source supplied the token.
  - `config show` shows every resolved setting and its source.
- **Isolation:** `--isolated` turns off the config file, the credential file and `NOTECTL_*` variables. Authenticated reads still work through `--credential-file`, which is why isolation is kept separate from the machine profile.
- **Secrets:** they are never accepted as flag values. A token comes only from the environment, a file, or stdin.
- **No hidden activity:**
  - No telemetry and no update checks.
  - No writes from any read command.
  - No local cache.
  - The working directory never selects context.
- **Metadata paths:** `--help`, `schema` and `schema --fingerprint` load no config, make no network or auth calls, and should take under 100 ms.
- **Debug output:** it only goes to the file named by `--debug-file`, with secrets redacted. It never mixes into stderr framing.
- **Facts that can't be hidden:** a deprecation, a retry exhaustion (`details.attempts`) or a version mismatch (`API_VERSION_UNSUPPORTED`) always appears in structured output.
- **Errors the CLI doesn't anticipate:** they surface as `INTERNAL`, exit `1`. If the process is killed before it can report, no error object is emitted.

## 7. Build and test

**Architecture:** typed inputs, then typed success and error results, rendered by two separate renderers (human and machine). The command registry is loaded lazily so the metadata paths stay fast.

**Contract tests to ship:**
- Schema snapshot and fingerprint stability.
- Every success payload above, plus every error payload with its observed exit code (each declared code is checked against the real exit).
- TTY vs non-TTY behavior per stream, and `--machine` suppressing prompts, color, progress and prose.
- `--body-file -` with empty stdin, a TTY stdin, oversized input, and when combined with `--body`. `--token-stdin` with empty stdin.
- Pagination and cursor expiry. `--select` projection (unselected fields absent).
- Export: atomic write, interrupt leaves no partial file, the `OUTPUT_EXISTS` race, and a hash that matches the file bytes.
- Precedence (flag > env > config > credential file), plus `--isolated` and `--no-config`.
- Dry-run payloads for `create`, `delete` and `login`: never byte-identical to real output, and no remote effect.
- Interrupt during `create` and `delete`.
- Concurrent `auth login` writes to the credential file.
- Deprecation and alias handling (the table is empty today; the test guards the mechanism).

## 8. Checklist coverage

| Checklist section | Where it's covered |
|---|---|
| Command Model | §2 (noun-verb, single `id` selector, conventional flags) |
| Machine Schema | §3 (versioning policy, fingerprint and scope, per-command entries, `schema <command>`) |
| Stdin Contract | `stdin_contracts`, referenced by every command |
| Shell Safety | `end_of_options_supported`, quoted examples, hints without shell strings, `--title=` guidance |
| Agent-Safe Invocation | §6, global flags, `--timeout-ms` on every networked command |
| Output | output classes, projection, pagination, `single-error-object` framing, artifact pointer |
| Errors And Exit Codes | `exit_codes`, `error_sets`, per-command catalogs, fallback and unknown-code policy, §5 |
| Ambient State | sources, precedence, `whoami`, `config show`, `--isolated`, redaction |
| Mutations And Long-Running Work | dry-run, `--if-exists`, `--idempotency-key`, reconciliation and signal semantics |
| Side Effects And Telemetry | no telemetry or update checks; reads never write |
| Prose Surfaces | §2 summaries and schema `summary` fields, written constraints first |
| Tests | §7 |

**Not applicable:**
- **Async jobs, polling and cancel:** no operation outlives the process. `export` is a foreground command with a declared deadline and interrupt behavior.
- **`stream` output and completion records on stdout:** there are no unbounded stdout streams. `list` and `search` page through results with cursors.
- **Partial failure and `--allow-partial`:** no command acts on multiple items in a way that can fail per item.
- **Cache concurrency:** there is no cache.
- **Dry-run for `export`:** there's no remote mutation, and the one local effect is already guarded by `OUTPUT_EXISTS` and an atomic write.

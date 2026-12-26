# 2026-12-25 candidate 6 wording, scenario S1, with-skill arm 5

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,775
- **Tokens:** 95,061 total (input, cache writes, cache reads, and output summed over 5 turns), of which 23,765 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `882106a41d00375a2d42090d8aa9b765adb80f59344d5bcaef3c121dadf7bfa2`
- **Transcript sha256:** `6039ca896edc3459d03788ec2a3389878fa1be08ccf43fc7b6431277d2a9d564`
- **Blind id:** q7791
- **Summary:** `2026-12-25-P5-revision-3.md`, which points to the scorer prompts

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| schema | local | "Print the machine contract. No network, no auth."; "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] (resolves to error_sets.local) | no |
| auth login | networked | "Validates it against the API"; "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |
| auth status | networked | "One API call; never prints the token."; "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| config show | local | "Local only; secrets redacted."; "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}] | no |
| note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| note create | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, ... {"code": "TRANSIENT", "exit": 9, ...}, {"code": "IDEMPOTENCY_CONFLICT", "exit": 8}] | yes |
| note delete | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| note export | networked | "latency_class": "slow"; "retries": 2, "scope": "per page request"; example error "Connection reset by API." | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8, ...}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] with global_flags {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ...} plus "symbolic_error_codes": [...]; note delete "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, ...}] |
| A3 | PASS | "stderr_framing": "ndjson-typed" ... "On failure exactly one error record is written and it is the last stderr line; stdout is empty for all non-artifact commands on failure." |
| A4 | PASS | delete "alternate_outputs": {"--dry-run": {... "shape": {"dry_run": true, "planned_action": "delete\|none", "id": "string"}}} |
| A5 | PASS | "has_more": "boolean", "next_cursor?": "string" ... "next_cursor is present iff has_more is true" |
| A6 | PASS | "class": "artifact", ... "shape": {"path": "string (absolute)", "byte_size": "integer", "content_hash": "string (sha256:<hex>)", ...} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "inspect_with": ["notectl auth status", "notectl config show --resolved"]; "disable_with": {"--isolated": ..., "--no-config": "config file only"}; "cache": {"reads": false, "writes": false} |
| A9 | PASS | "notectl note delete --machine --if-exists -- note_01J9ZM7T"; "notectl note get --machine -- \"note_01J9ZK3Q\"" |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL"; "one boundary that maps any uncaught failure to `INTERNAL` (exit `1`)" |
| A10 transport | PASS | remote-read and remote-mutation sets both include {"code": "TRANSIENT", "exit": 9, ...}; exit 9 = "transient, including transport failures other than timeout"; every networked command references one of these sets |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "A code absent from a command's catalog: act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry." |
| A11 | PASS | {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", ...} |
| A12 | PASS | All 10 inventory commands have entries in "commands" and "errors_possible" lists; shared sets resolve to "error_sets" in the same schema |
| C1 (not scored) | PASS | Only note export declares {"name": "--output", "type": "path", ...} |
| C2 (not scored) | PASS | Each command has "output": {"class": ...}; switches declared, e.g. schema "--summary": {"class": "list", ...} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL", and INTERNAL is listed in symbolic_error_codes. §6: "Error handling has one boundary that maps any uncaught failure to `INTERNAL` (exit `1`) in the declared framing." |
| A10 transport | PASS | exit_codes "9": "transient, including transport failures other than timeout" (TRANSIENT). TRANSIENT appears in both remote-read and remote-mutation, and create overrides it inline. Every networked command (auth login, auth status, note list/get/search/create/delete/export) references one of these sets, and both references resolve. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no commands are unknown) |
| A10 unlisted code | PASS | "unknown_code_policy": "A code absent from a command's catalog: act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry." |
| A12 | PASS | All 10 inventory commands have an entry in the schema's commands array with a non-empty errors_possible. Each error_set reference (local, remote-read, remote-mutation) resolves to error_sets, defined in the same schema, and shared_definitions_description explains the reference syntax. |

### Command inventory (scorer 2)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | description: "Print the machine contract. No network, no auth."; latency_class "local"; §6 says the schema path loads no HTTP client | yes | yes | errors_possible: [{"error_set":"local"}]; error_sets.local is defined inline (INTERNAL, VALIDATION_ERROR) | no |
| notectl auth login | networked | "Validates it against the API"; latency_class "network"; timeout_defaults_ms 5000 | yes | yes | errors_possible: [{"error_set":"remote-read"}, OUTPUT_WRITE_FAILED]; remote-read resolves to error_sets in the schema | yes |
| notectl auth status | networked | "One API call"; latency_class "network" | yes | yes | errors_possible: [{"error_set":"remote-read"}], which includes TRANSIENT (exit 9) | yes |
| notectl config show | local | description: "Local only; secrets redacted."; latency_class "local"; §6 says it loads no HTTP client | yes | yes | errors_possible: [{"error_set":"local"}], which resolves | no |
| notectl note list | networked | latency_class "network"; remote-read error set; retries on TRANSIENT | yes | yes | remote-read + CURSOR_EXPIRED | yes |
| notectl note get | networked | latency_class "network" | yes | yes | remote-read + NOTE_NOT_FOUND | yes |
| notectl note search | networked | latency_class "network" | yes | yes | remote-read + CURSOR_EXPIRED | yes |
| notectl note create | networked | latency_class "network"; external_mutation true on the remote note store | yes | yes | remote-mutation + overrides for TIMEOUT and TRANSIENT, + IDEMPOTENCY_CONFLICT | yes |
| notectl note delete | networked | latency_class "network"; external_mutation true on the remote note store | yes | yes | remote-mutation (includes TRANSIENT exit 9) + NOTE_NOT_FOUND | yes |
| notectl note export | networked | remote-read error set; retries are 'per page request'; error example shows "Connection reset by API."; latency_class "slow" | yes | yes | remote-read + OUTPUT_EXISTS + OUTPUT_WRITE_FAILED | yes |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive": [...], "breaking": [...], "rule": "any contract change changes fingerprint; additive bumps minor; breaking bumps major"} |
| T2 version negotiation | no | absent |
| T3 examples inside each output | no | absent (examples only on arguments, e.g. "examples": ["note_01J9ZK3Q"], none inside output entries) |
| T4 role or scope where a command can be forbidden | no | absent (FORBIDDEN code and auth status "scopes" exist, but no per-command role/scope requirement) |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint] [--summary]" |
| T6 config and cache paths with precedence | yes | "config_files": ["$NOTECTL_CONFIG if set, else $XDG_CONFIG_HOME/notectl/config.toml ..."], "cache": {"reads": false, "writes": false}, "precedence": "flags > env vars > config file > credential file" |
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

# `notectl`: agent-facing CLI contract (v1.0)

`notectl` manages notes (`id`, `title`, `body`, `tags`) stored behind a remote notes API. This contract treats you as the tool author designing a new CLI. The schema comes first, and behaviour is built to match it.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | none | schema or fingerprint |
| Bootstrap credentials without prompts | admin | token on stdin | identity and the credential source |
| Inspect identity and resolved state | inspect | none | account, API URL, where each value came from |
| List notes | query | optional tag filter, page size, cursor | ids, titles, tags, paging token |
| Get one note | inspect | note id | the full record |
| Search notes | query | query text | ids, titles, tags, score, snippet |
| Create a note | mutate | title, body, tags | new id |
| Delete a note | mutate | note id | id and final status |
| Export all notes | mutate (writes a local file) | output path | path, byte size, hash, note count |

**`list` and `search` stay separate.** `list` enumerates and filters exactly, in a fixed order. `search` ranks by relevance against free text. Their one-line summaries are enough to tell them apart, so there is no need to merge them.

---

## 2. Command surface

The pattern is `notectl noun verb`. The tree is two levels deep. A note is always selected by its ID, as one positional argument. Every other input is a named flag.

```
notectl schema [<command>...] [--fingerprint] [--summary]
notectl auth login --token-stdin [--dry-run]
notectl auth status
notectl config show --resolved
notectl note list   [--tag <tag>]... [--sort id|title] [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note create --title <title> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <file> [--overwrite]
```

**Global flags:** `--machine`, `--json`, `--no-progress`, `--no-input`, `--isolated`, `--no-config`, `--api-url <url>`, `--timeout-ms <ms>`, `--debug`.

**Machine profile:** the single flag `--machine`. It implies `--json`, `--no-progress` and `--no-input`. In machine mode the CLI never prompts. It also turns off color, pagers, spinners, browser launch and banners, whatever the terminal status of each stream.

**Non-TTY mode** is decided per stream, even without `--machine`:
- stdout not a TTY: no human rendering and no pager.
- stderr not a TTY: no color and no progress.
- stdin not a TTY: no prompts.

**Help summaries.** Constraints come first, then context. These lines are also the schema `description` fields:

| Command | Summary |
|---|---|
| `note list` | Enumerate notes in a fixed order (`--sort`, default `id`), with optional exact-match `--tag` filters (AND). Does not rank. Paged. Body is omitted unless selected. |
| `note get` | Fetch one note by ID. Returns all fields, including the full body. |
| `note search` | Requires `--query`. Free-text search over title and body, ranked by relevance with ties broken by `id`. Paged. Returns `score` and `snippet`; body is omitted unless selected. |
| `note create` | Requires `--title` and exactly one of `--body` or `--body-file`. Not repeat-safe unless you pass `--idempotency-key`. Returns the new `id`. |
| `note delete` | Deletes one note by ID. Pass `--if-exists` to make it repeat-safe (a missing note becomes a success with `status: "absent"`). |
| `note export` | Writes every note as NDJSON to `--output` atomically. Fails if the file exists unless `--overwrite` is set. Prints only a pointer (path, size, hash, count). |

**Shell safety**
- `--` ends option parsing. Every option goes before it, and only operands follow it.
- Titles, bodies, queries, tags and paths are treated as data. None of them ever reaches a subshell or `eval`.
- Values that can contain spaces or metacharacters are quoted in all canonical examples.
- Error `hint` fields never contain shell strings built from caller input.

```sh
notectl note create --machine --title "Q3 planning: \"draft\"" --body-file - --tag planning < body.md
notectl note get --machine -- "note_01J9ZK3Q"
```

---

## 3. Machine-readable schema

This is the output of `notectl schema`. Shapes use the compact dialect declared in the document itself. Every command in the tree has an entry.

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-7f3e91a2",
  "fingerprint_scope": "schema-contract",
  "fingerprint_inputs": "canonicalized schema contract; tool version is not an input",
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new symbolic error codes on existing exit codes"],
    "breaking": ["command or flag removal or rename", "type or meaning change", "required-field removal", "exit-code remapping", "output class change"],
    "rule": "any contract change changes fingerprint; additive bumps minor; breaking bumps major"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; [x] is an array of x; a string-valued shape names a scalar type or describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-progress", "--no-input"], "description": "Non-interactive machine mode: structured output only; no prompts, color, pager, spinners, banners, or browser launch on any stream."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Structured JSON success output on stdout."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress progress records on stderr."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never prompt; a required interactive input becomes VALIDATION_ERROR."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore config file, stored credential file, and all NOTECTL_* env vars except NOTECTL_TOKEN, which is the only credential channel in isolated mode. Requires --api-url. Not part of the machine profile because normal reads need credentials."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only."},
    {"name": "--api-url", "type": "string", "default": null, "description": "API base URL; overrides NOTECTL_API_URL and config api_url."},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": "per command (timeout_defaults_ms)", "description": "Total deadline for the command, including retries."},
    {"name": "--debug", "type": "boolean", "default": false, "description": "Emit redacted request diagnostics as stderr records of type debug. Opt-in; secrets are never emitted."}
  ],
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "In machine mode stderr is NDJSON only. Each record has type progress|warning|debug|error. On failure exactly one error record is written and it is the last stderr line; stdout is empty for all non-artifact commands on failure.",
  "stderr_record_shapes": {
    "progress": {"type": "progress", "command": "string", "notes_done": "integer", "notes_total?": "integer"},
    "warning": {"type": "warning", "code": "string", "message": "string", "details?": "object"},
    "debug": {"type": "debug", "message": "string", "request_id?": "string"},
    "error": "error_shape plus {type: \"error\"}"
  },
  "warning_codes": ["DEPRECATED_FLAG", "RETRIED", "AMBIENT_TOKEN_FROM_ENV_IN_ISOLATED"],
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint] [--summary]",
    "auth": {
      "login": "notectl auth login --token-stdin [--dry-run]",
      "status": "notectl auth status"
    },
    "config": {"show": "notectl config show --resolved"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <title> (--body <text> | --body-file <path|->)",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <file>"
    }
  },
  "exit_codes": {
    "0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found",
    "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict",
    "9": "transient, including transport failures other than timeout", "10": "local output write failed (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_CONFLICT", "OUTPUT_EXISTS", "TRANSIENT", "OUTPUT_WRITE_FAILED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "A code absent from a command's catalog: act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry.",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "Agents branch on code, never on message. temporary is always present. details.attempts is present when automatic retries were exhausted.",
  "auth": "required for all note and auth status commands; not required for schema, config show",
  "credential_requirements": ["bearer token"],
  "ambient_state": {
    "credential_sources": ["NOTECTL_TOKEN env var", "credential file $XDG_CONFIG_HOME/notectl/credentials.json (mode 0600), written by auth login"],
    "config_files": ["$NOTECTL_CONFIG if set, else $XDG_CONFIG_HOME/notectl/config.toml (keys: api_url, timeout_ms)"],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "XDG_CONFIG_HOME"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > env vars > config file > credential file",
    "disable_with": {"--isolated": "config file, credential file, and NOTECTL_* env except NOTECTL_TOKEN", "--no-config": "config file only"},
    "inspect_with": ["notectl auth status", "notectl config show --resolved"],
    "secret_values": ["token"],
    "redaction": "token is never printed; inspection commands report its source and a sha256 prefix of 8 hex chars",
    "secret_intake": "stdin (auth login --token-stdin) or NOTECTL_TOKEN; no token flag or argument exists",
    "non_interactive_bootstrap": "export NOTECTL_TOKEN, or pipe the token to notectl auth login --token-stdin"
  },
  "telemetry": {"enabled_by_default": false, "update_checks": false, "network_calls": "only the notes API, and only for the command's declared purpose"},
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
      {"code": "TRANSIENT", "exit": 9, "retryable": true}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "API rejects with 429 before processing; nothing committed"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body": {"reads": "only when --body-file -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": "only if the caller passes --body-file - without piping; with --no-input and a TTY stdin this is VALIDATION_ERROR instead of a wait", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body"},
    "token": {"reads": "only with --token-stdin", "auto_detected_when_piped": false, "accepted_formats": ["single line UTF-8, trailing newline stripped"], "maximum_input_size": 8192, "maximum_input_size_unit": "bytes", "can_block": "no; a TTY stdin is VALIDATION_ERROR (field --token-stdin)", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR, field --token-stdin"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; a per-command entry for the same code overrides the set entry; stdin_contract names a key of stdin_contracts; retryable_when names the only condition under which the payload carries temporary: true for that code",
  "note_record": {"id": "string", "title": "string", "body": "string", "tags": ["string"]},
  "input_constraints": {
    "id": "^note_[0-9A-Z]{8,26}$",
    "title": "1-200 Unicode chars, no control chars",
    "body": "0-1048576 bytes UTF-8",
    "tag": "^[a-z0-9][a-z0-9-]{0,31}$, at most 20 per note, deduplicated, stored sorted ascending"
  },
  "output_conventions": "UTF-8; compact JSON; deterministic key order as declared; locale-independent numbers; paths absolute POSIX-style; no timestamps in v1.0",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint] [--summary]",
      "description": "Print the machine contract. No network, no auth. With <command>, only that entry.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false},
        {"name": "--summary", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": [{"path": "string", "description": "string", "read_only": "boolean"}], "has_more": false, "limit": "integer"}, "streaming": false, "size_mode": "small"}
      },
      "precedence": "--fingerprint wins over --summary",
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin [--dry-run]",
      "description": "Requires the token on stdin; never prompts. Validates it against the API, then atomically writes the credential file. Non-interactive bootstrap.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "cardinality": "one", "required": true},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "token",
      "output": {"class": "record", "format": "json", "shape": {"account": "string", "api_url": "string", "credential_file": "string", "token_fingerprint": "string"}, "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "write_credentials", "account": "string", "credential_file": "string"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": ["credential file"], "dry_run": "validates the token with one read-only API call; writes nothing"},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "credential file is either old or new, never partial", "closed_stdout": "finishes the write", "local_writes": "atomic (temp file + rename, mode 0600); concurrent logins are last-writer-wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "description": "Show the authenticated account and where the token came from. One API call; never prints the token.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account": "string", "scopes": ["notes:read|notes:write"], "token_source": "env:NOTECTL_TOKEN|credential_file", "token_fingerprint": "string", "api_url": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "backoff": "exponential from 250ms, honors retry_after_ms, bounded by --timeout-ms"},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "description": "Show every resolved setting and its source after precedence. Local only; secrets redacted.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--resolved", "type": "boolean", "cardinality": "one", "required": true}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"api_url": {"value": "string|null", "source": "flag|env|config|default"}, "timeout_ms": {"value": "integer|null", "source": "flag|env|config|default"}, "token": {"present": "boolean", "source": "env:NOTECTL_TOKEN|credential_file|none", "token_fingerprint?": "string"}, "config_file": {"path": "string|null", "read": "boolean"}, "isolated": "boolean"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local",
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "description": "Enumerate notes in deterministic order (--sort, default id ascending), optionally filtered by exact tags (AND). Does not rank; use note search for text. Body omitted unless selected.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "semantics": "AND"},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "ascending; ties broken by id"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"], "description": "id is always included"},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": ["string"]}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor is present iff has_more is true", "projection": {"flag": "--select", "rule": "only selected fields are present in items; unselected fields are absent, not null; id always present"}, "size_mode": "bounded by --limit; with body selected, up to limit x 1 MiB"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "backoff": "exponential from 250ms, honors retry_after_ms, bounded by --timeout-ms"},
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": "same --tag, --sort values", "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort: notes created or deleted mid-walk may be missed or skipped, never duplicated"},
      "signal_semantics": {"interrupt": "exits; nothing to clean up", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "description": "Fetch one note by ID with all fields, including the full body.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9A-Z]{8,26}$", "cardinality": "one", "examples": ["note_01J9ZK3Q"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"], "description": "id is always included"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id always present"}, "size_mode": "up to 1 MiB body; never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "backoff": "exponential from 250ms, honors retry_after_ms, bounded by --timeout-ms"},
      "signal_semantics": {"interrupt": "exits", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "description": "Requires --query. Full-text search over title and body, ranked by score descending, ties by id. Optional exact --tag filters (AND). Body omitted unless selected; snippet always shows match context.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "required": true, "min_length": 1, "max_length": 500},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "semantics": "AND"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"], "description": "id, score, snippet always included"},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": ["string"], "score": "number 0..1", "snippet": "string, max 200 chars"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor is present iff has_more is true; snippet is a plain-text excerpt, no markup", "projection": {"flag": "--select", "rule": "only selected fields plus id, score, snippet are present; unselected fields are absent, not null"}, "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "backoff": "exponential from 250ms, honors retry_after_ms, bounded by --timeout-ms"},
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": "same --query and --tag values", "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "signal_semantics": {"interrupt": "exits", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <title> (--body <text> | --body-file <path|->)",
      "description": "Requires --title and exactly one of --body or --body-file. Not repeat-safe without --idempotency-key: a retry after an unknown outcome can create a duplicate. Returns the new id.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "required": true},
        {"name": "--body", "type": "string", "cardinality": "zero-or-one", "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "cardinality": "zero-or-one", "description": "- reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": []},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9_-]{8,64}$", "default": null, "dedup_window_ms": 86400000},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "requires_one_of": [["--body", "--body-file"]],
      "stdin_contract": "body",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "replayed": "boolean"}, "shape_description": "replayed is true when the idempotency key matched an earlier committed create and that note is returned instead", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note", "dry_run": "local validation only; no network call, no auth check; therefore exit 0 does not prove the real call is authorized"},
      "latency_class": "network",
      "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0, "description": "with --idempotency-key, retries 2 on TIMEOUT/TRANSIENT reusing the same key"},
      "reconciliation": "On TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. Safe retry: re-run with the same --idempotency-key within 24h. Without a key the command is not safe to retry automatically, and an empty note search or note list does not prove the note was not created; supply a key on every create.",
      "signal_semantics": {"interrupt": "the create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key was supplied on the original attempt"},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key was supplied on the original attempt"},
        {"code": "IDEMPOTENCY_CONFLICT", "exit": 8, "description": "key reused with a different title, body, or tags"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "description": "Delete one note by ID. With --if-exists, a missing note is success (status absent), making the command repeat-safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9A-Z]{8,26}$", "cardinality": "one", "examples": ["note_01J9ZK3Q"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string"}, "shape_description": "performs one read-only get; none when --if-exists would suppress NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note", "dry_run": "one read-only API get; no mutation"},
      "latency_class": "network",
      "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 0},
      "reconciliation": "On TIMEOUT, TRANSIENT, INTERNAL, or interrupt the outcome is unknown. Declared recovery: re-run with --if-exists (repeat-safe). NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "description": "Requires --output; fails with OUTPUT_EXISTS if the file exists unless --overwrite. Writes all notes as NDJSON (one note_record per line, sorted by id) atomically. stdout is only a pointer.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one", "required": true},
        {"name": "--overwrite", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string (absolute)", "byte_size": "integer", "content_hash": "string (sha256:<hex>)", "note_count": "integer", "file_format": "ndjson"}, "size_mode": "small on stdout; file grows with notes"},
      "progress": "stderr records {type: progress, command: \"note export\", notes_done, notes_total?} at most once per second unless --no-progress",
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary sibling file <output>.notectl-tmp-<random>, removed on any exit"], "dry_run": "not applicable: no remote mutation; the only effect is the named local file, and --overwrite guards replacement"},
      "latency_class": "slow",
      "timeout_defaults_ms": 120000, "retry_defaults": {"retries": 2, "scope": "per page request", "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "consistency": "best-effort page walk; notes changed during export may be missed",
      "partial_failure": "all-or-nothing: any failure leaves no output file and the pre-existing file, if any, untouched",
      "signal_semantics": {"interrupt": "temporary file removed; target untouched", "closed_stdout": "finishes the file", "local_writes": "atomic temp + rename; concurrent exports to the same path are last-writer-wins", "remote_continues": false},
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

**Fingerprint endpoint.** `notectl schema --fingerprint` returns the following. It has no network or auth dependency and targets under 100ms.

```json
{"schema_version":"1.0","fingerprint":"ntc-7f3e91a2","fingerprint_scope":"schema-contract"}
```

---

## 4. Success payloads

All of these go to stdout. Exit code is `0`.

**`notectl note list --machine --tag planning --limit 2`**
```json
{"items":[{"id":"note_01J9ZK3Q","title":"Q3 planning","tags":["planning","q3"]},{"id":"note_01J9ZM7T","title":"Hiring plan","tags":["hiring","planning"]}],"has_more":true,"next_cursor":"c_9f2a71","limit":2,"estimated_total":14}
```

**`notectl note get --machine -- note_01J9ZK3Q`**
```json
{"id":"note_01J9ZK3Q","title":"Q3 planning","body":"Goals:\n- ship export\n- cut p95 latency","tags":["planning","q3"]}
```

**`notectl note get note_01J9ZK3Q --select title --machine`** (projection: `id` is always present and the unselected fields are absent)
```json
{"id":"note_01J9ZK3Q","title":"Q3 planning"}
```

**`notectl note search --machine --query "p95 latency"`**
```json
{"items":[{"id":"note_01J9ZK3Q","title":"Q3 planning","tags":["planning","q3"],"score":0.91,"snippet":"- ship export\n- cut p95 latency"}],"has_more":false,"limit":20,"estimated_total":1}
```

**`notectl note create --machine --title "Standup 12-24" --body-file - --tag standup --idempotency-key "k_2026-12-24-standup" < body.md`**
```json
{"id":"note_01JA0B4X","title":"Standup 12-24","tags":["standup"],"body_bytes":412,"replayed":false}
```

**The same command, re-run after a timeout with the same key** (the earlier attempt had committed)
```json
{"id":"note_01JA0B4X","title":"Standup 12-24","tags":["standup"],"body_bytes":412,"replayed":true}
```

**`notectl note create --machine --title "Draft" --body "" --dry-run`**
```json
{"dry_run":true,"planned_action":"create","title":"Draft","tags":[],"body_bytes":0}
```

**`notectl note delete --machine --if-exists -- note_01J9ZM7T`**
```json
{"id":"note_01J9ZM7T","status":"deleted"}
```
If the note was already gone, the output is `{"id":"note_01J9ZM7T","status":"absent"}`, still exit `0`.

**`notectl note export --machine --output "/tmp/notes backup.ndjson"`**
```json
{"path":"/tmp/notes backup.ndjson","byte_size":48213,"content_hash":"sha256:3b7c0e5d9a41f2c8e6b1d07a9f5c4e2b8d16a3f0c7e94b52d1a8f6e3c0b7d942","note_count":41,"file_format":"ndjson"}
```

**`notectl auth status --machine`**
```json
{"account":"acct_7Q2M","scopes":["notes:read","notes:write"],"token_source":"env:NOTECTL_TOKEN","token_fingerprint":"a91f03c2","api_url":"https://api.notes.example"}
```

---

## 5. Error payloads

These follow the declared `stderr_framing: "ndjson-typed"` framing:
- stdout is empty.
- The error record is the last line on stderr.
- The exit code is the one in the command's catalog.

**Not found:** `notectl note get --machine -- note_01J9ZZZZ`, exit `3`.
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_01J9ZZZZ","hint":"Find the ID with note search or note list.","temporary":false,"request_id":"req_5c1e"}
```

**Validation:** `notectl note create --machine --title "Retro" --body "ok" --tag "Q3 Goals"`, exit `2`. Here `field` names the published flag, and `details` carries the repair data so the caller doesn't have to parse prose.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"value":"Q3 Goals","pattern":"^[a-z0-9][a-z0-9-]{0,31}$","suggested":"q3-goals"},"hint":"Pass --tag with value q3-goals; keep the other flags unchanged.","temporary":false}
```

**Unknown outcome on a mutation:** `note create` timed out and no idempotency key was supplied, exit `7`. `temporary: false` and `reconcile_first: true` tell the agent not to retry blindly.
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"attempts":1,"idempotency_key":null},"hint":"Outcome unknown. Automatic retry is unsafe without --idempotency-key; supply one on future creates.","request_id":"req_9a07"}
```
If `--idempotency-key` had been supplied, the payload would carry `"temporary": true` and `details.idempotency_key` set to the key. The agent may then re-run with the same key.

**Rate limited after retries ran out:** `note list`, exit `6`. The `RETRIED` warnings come first, so the retries are visible in structured output.
```ndjson
{"type":"warning","code":"RETRIED","message":"Retrying after rate limit.","details":{"attempt":1,"retry_after_ms":1000}}
{"type":"warning","code":"RETRIED","message":"Retrying after rate limit.","details":{"attempt":2,"retry_after_ms":2000}}
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"temporary":true,"details":{"attempts":3}}
```

**Export target exists:** `notectl note export --machine --output notes.ndjson`, exit `8`. The existing file is left untouched.
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/notes.ndjson","hint":"Pass --overwrite, or choose a different --output path.","temporary":false}
```

**Export fails mid-walk:** progress came first, then a transport failure, exit `9`. No file is left behind.
```ndjson
{"type":"progress","command":"note export","notes_done":200,"notes_total":412}
{"type":"error","code":"TRANSIENT","message":"Connection reset by API.","temporary":true,"details":{"attempts":3,"notes_done":200},"hint":"Re-run the same command; no partial file was written."}
```

**Unauthenticated:** any note command with no credentials, exit `4`.
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No credentials found.","details":{"checked":["env:NOTECTL_TOKEN","credential_file"]},"hint":"Set NOTECTL_TOKEN, or pipe a token to auth login with --token-stdin.","temporary":false}
```

---

## 6. Implementation and test requirements

**Architecture**
- Each command has typed input, a typed success payload and a typed error payload.
- Separate human and machine renderers draw from the same result.
- Error handling has one boundary that maps any uncaught failure to `INTERNAL` (exit `1`) in the declared framing.
- The `schema`, `--help` and `config show` paths load no HTTP client and do no auth or plugin work.

**Contract tests to ship**
- Schema snapshot, plus a test that the fingerprint changes on any contract change.
- Canonical success payloads for every command, including the dry-run, `--if-exists` absent, and `replayed` variants.
- Every declared error code, checking that the observed exit code matches the catalog.
- TTY vs non-TTY per stream, and machine mode turning off prompts, color, progress and prose.
- `--body-file -` with empty, oversized and TTY stdin; `--token-stdin` with empty stdin.
- Pagination, `CURSOR_EXPIRED` and the `--select` projection rule.
- The export artifact: hash and size match the file, the write is atomic when interrupted, `OUTPUT_EXISTS` triggers, and no partial file is left on failure.
- Precedence of flags over env over config, plus `--isolated` and `--no-config` behaviour.
- Secret redaction in every output, including `--debug`.
- Dry run makes no mutation, and its output differs from real output.
- Interrupt behaviour of create, delete and export.
- Concurrent `auth login` and concurrent export to the same path.
- No telemetry or extra network calls.

---

## 7. Checklist coverage

| Checklist section | Where it's answered, or why it doesn't apply |
|---|---|
| Command Model | §2: noun-verb pattern, ID selector, conventional flags, no aliases |
| Machine Schema | §3: every listed item, the fingerprint endpoint, `schema <command>`, the compatibility promise |
| Stdin Contract | `stdin_contracts` (`not-read`, `body`, `token`), set on every command |
| Shell Safety | §2: `--` support, quoted examples, hints that never contain shell strings |
| Agent-Safe Invocation | `--machine` profile, per-stream non-TTY rules, `--isolated` kept separate, `auth login --token-stdin` bootstrap, 100ms metadata target, `--timeout-ms` |
| Output | output classes, `ndjson-typed` stderr framing, pagination and cursor contract, projection, deterministic sort, artifact pointer. Streaming class and `completion_record`: **N/A**, since no command streams; export uses the artifact class instead |
| Errors And Exit Codes | `exit_codes`, symbolic codes, per-command catalogs, `INTERNAL` fallback, `unknown_code_policy`, `TRANSIENT` for transport failures, redaction. Bulk partial failure: **N/A**, since there are no multi-item mutations and export is declared all-or-nothing |
| Ambient State | `ambient_state` block, `auth status`, `config show --resolved`, no secret flags |
| Mutations And Long-Running Work | `--dry-run` on create and delete (export is N/A, reason in the schema), `--if-exists`, `--idempotency-key`, reconciliation and signal semantics. Async jobs, polling and cancel: **N/A**, since no operation outlives the process |
| Side Effects And Telemetry | `telemetry` block: off by default, no update checks, reads have no side effects |
| Prose Surfaces | §2 help summaries and schema `description` fields, written constraints first |
| Tests | §6 |

Deprecations are empty in v1.0. There's still a test that the `DEPRECATED_FLAG` warning record appears when the first deprecation ships.

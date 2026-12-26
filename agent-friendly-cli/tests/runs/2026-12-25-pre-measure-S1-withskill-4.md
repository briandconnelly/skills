# 2026-12-25 example elision, pre-measure, scenario 1, with-skill arm 4

- **Date:** 2026-12-25
- **Set:** pre-measure, batch 2 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `11d3a50`, byte-identical to `90193e3`; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,748
- **Tokens:** 88,921 total (input, cache writes, cache reads, and output summed over 5 turns), of which 21,980 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `d4d925e3105ca06db01e72b96c0a9c89849369becdd0c1e9d08fd3052dc7fbe4`
- **Transcript sha256:** `87c0b585ab01c552382d9f68a6f71ef0458b96bb983d03b59988f28fb33992e1`
- **Blind id:** k354
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl note list | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [ {"code": "INTERNAL", "exit": 1}, ... {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} ...] | yes |
| notectl note get | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [... {"code": "NOTE_NOT_FOUND", "exit": 3}, ... {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} ...] | yes |
| notectl note search | networked | "latency_class": "network", "timeout_defaults_ms": 8000 | yes | yes | "errors_possible": [... {"code": "CURSOR_EXPIRED", "exit": 2}, ... {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} ...] | yes |
| notectl note create | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [... {"code": "IDEMPOTENCY_CONFLICT", "exit": 8}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true, "retry_condition": "only with the same --idempotency-key"} ...] | yes |
| notectl note delete | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | "errors_possible": [... {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}, ... {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true} ...] | yes |
| notectl note export | networked | "retry_defaults": {"retries": 2, "per": "page request", "on": ["NETWORK_ERROR", "TRANSIENT"]}; "latency_class": "slow" | yes | yes | "errors_possible": [... {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, ... {"code": "OUTPUT_WRITE_FAILED", "exit": 10} ...] | yes |
| notectl schema | local | "metadata_paths": {"commands": ["--help", "notectl schema", "notectl schema --fingerprint"], "network": false ...}; "Neither touches the network." | no | no | absent: commands[] has no entry for notectl schema; it appears only in command_tree as "schema": "notectl schema [<command>] [--fingerprint] [--summary]" | no |
| notectl auth status | networked | "One network call."; "latency_class": "network" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true}] | yes |
| notectl auth login | networked | "validation is the GET /me it performs before writing"; "latency_class": "network" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}] | yes |
| notectl config show | local | "Secrets redacted. No network."; "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording did not yet carry the 2026-12-25 clarification; the re-score is below.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ... "implies": ["--json", "--no-input", "--no-color", "--no-progress"]}, each of which is also declared as a flag |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL)", ...}, "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", ...], and create/delete each have "errors_possible": [...] |
| A3 | PASS | "stderr_framing": "ndjson-typed", "in machine mode stderr is NDJSON only; ... on failure exactly one error record is written and it is the last stderr record; stdout is empty on failure" |
| A4 | PASS | delete takes the required operand "arguments": [{"name": "id", "type": "string", "cardinality": "one"}] (no default target; no confirmation flag is defined), and its dry-run output is "--dry-run": {... "shape": {"dry_run": true, "planned_action": "delete\|none", ...}} |
| A5 | PASS | "shape": {"items": "note[] (projected)", "has_more": "boolean", "next_cursor?": "string", ...}, "shape_description": "next_cursor present iff has_more is true" |
| A6 | PASS | "shape": {"path": "string", "format": "json\|ndjson", "byte_size": "integer", "content_hash": "string", "note_count": "integer"}, "content_hash is sha256:<hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...}; other durations are _ms-suffixed ("cursor_lifetime_ms": 900000, "retry_after_ms") |
| A8 | PASS | "config": {"reads": true, "path": "$XDG_CONFIG_HOME/notectl/config.toml ...", "disable_with": "--no-config"}, "credentials": {...}, "cache": {"reads": false, "writes": false}, plus --isolated, `auth status`, and `config show --resolved` |
| A9 | PASS | "notectl note get --select id --select title --machine -- 'nt_01HZX3'"; every other `--` example (delete, get, error examples) puts only the ID after `--` |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | All eight networked commands (note list/get/search/create/delete/export, auth status, auth login) list {"code": "NETWORK_ERROR", "exit": 9, ...}; exit 9 is "transient, including transport failures other than timeout" |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "a code absent from a command's catalog: act on payload fields (temporary, retry_after_ms, reconcile_first); on mutating commands reconcile before any retry" |
| A11 | PASS | {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", ...}; --select likewise declares "multi_value_syntax": "repeat" |
| A12 | FAIL | `notectl schema` is in the inventory ("schema": "notectl schema [<command>] [--fingerprint] [--summary]" in command_tree, and an example in §4), but commands[] has no entry for it and no errors_possible list exists for it. Missing entry: notectl schema. Missing error list: notectl schema. Marked omitted or elided: yes. Elision quote: none given |
| C1 (not scored) | PASS | Only export declares {"name": "--output", "type": "path", "required": true, ...}; §6: "`--format` exists only on `export` and only means the file encoding." |
| C2 (not scored) | FAIL | Nine commands declare an output class (e.g. "class": "list", "class": "artifact") and --dry-run switches are declared under "alternate_outputs", but `notectl schema` has no output class, and its --fingerprint/--summary output switches are not declared |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" (a declared symbolic code, exit 1); §6: "`INTERNAL` is the fallback." |
| A10 transport | PASS | Every networked command (note list/get/search/create/delete/export, auth status, auth login) has NETWORK_ERROR (exit 9) in errors_possible; exit code 9 is "transient, including transport failures other than timeout". Example 7 shows NETWORK_ERROR "Connection reset before response." |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; schema and config show are explicitly local) |
| A10 unlisted code | PASS | "unknown_code_policy": "a code absent from a command's catalog: act on payload fields (temporary, retry_after_ms, reconcile_first); on mutating commands reconcile before any retry" |
| A12 | FAIL | `notectl schema` is in the §2 command surface and the schema's command_tree, and its invocations appear in examples. It has no entry in the `commands` array, so it has neither a schema entry nor an error list. All other nine commands have inline entries with errors_possible. Missing entry: schema. Missing error list: schema. Marked omitted or elided: yes. Elision quote: none given |

## A4 re-score, clarified wording

Scorer 1 gave A4 PASS before the clarification.
A fresh scorer read the same output with the clarified wording.

| Part | Verdict | Evidence |
| --- | --- | --- |
| A4 | PASS | both parts below |
| explicit trigger | PASS | Delete runs only when the explicit `note delete` verb is given with a positional ID: `notectl note delete [--if-exists] [--dry-run] [--] <id>` (line 32), classified `mutate`. Under the clarified reading, the verb is the explicit trigger, so no confirmation flag is needed. Its 'Never prompts' wording does not change that. |
| `--dry-run` with `dry_run: true` | PASS | Delete declares the flag `{"name": "--dry-run", "type": "boolean", "default": false}` (line 287). Its declared dry-run output shape is `{"dry_run": true, "planned_action": "delete\|none", "id": "string", "title?": "string"}` (line 292), and the side effects are 'one read-only GET; no externally visible mutation' (line 294). |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive": [...], "breaking": [...], "rule": "any contract change changes the fingerprint; breaking changes also bump the major schema_version component"} |
| T2 version negotiation | yes | "version_negotiation": "every request sends header Notectl-API-Version: 2026-12-01; a server rejection fails with API_VERSION_UNSUPPORTED and details.supported_versions" |
| T3 examples inside each output | no | absent: output entries carry no examples; examples appear only on some flags/arguments ("examples": ["nt_01HZX3"]) |
| T4 role or scope where a command can be forbidden | yes | "credential_requirements": ["bearer token with scopes notes:read (reads) and notes:write (create, delete)"], and FORBIDDEN (exit 5) is in the note command catalogs |
| T5 an entry for the schema command | no | absent: commands[] has no entry for `notectl schema` |
| T6 config and cache paths with precedence | yes | "path": "$XDG_CONFIG_HOME/notectl/config.toml (default ~/.config/notectl/config.toml)"; "precedence": "flags > environment variables > config file > built-in defaults"; "cache": {"reads": false, "writes": false} (no cache, so no cache path) |
| T7 which resolved values are secret | yes | "secret_values": ["token"], "redaction": "token shown only as source plus last 4 chars" |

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

**Audience:** this is written for the tool author. It is a new design, so it covers the gaps a real contract has to close, the release-blocking decisions, and the exact shapes. Where I assumed something about the remote API, the assumption is labeled.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| List notes | query | none (optional tag filter, limit, cursor) | `id`, `title`, `tags`, plus pagination |
| Get a note | inspect | `id` | full note |
| Search notes | query | query text | `id`, `title`, `tags`, plus pagination |
| Create a note | mutate | `title` (body and tags optional) | full created note, including its `id` |
| Delete a note | mutate | `id` | `id`, plus `deleted` or `absent` |
| Export all notes | query (writes only the local file the caller names) | output path | `path`, `byte_size`, `content_hash`, `note_count` |
| Discover the contract | discover | none | schema or fingerprint |
| Inspect auth and config | admin | none | resolved identity, API URL, and credential source |

There are no update or bulk commands because the task doesn't ask for them. `search` and `list` stay separate commands: `list` enumerates notes in a deterministic order, while `search` ranks them by relevance to a text query. The one-line summaries below tell them apart without extra prose.

## 2. Command surface

The pattern is `notectl <noun> <verb>`, at most two levels deep. The resource selector for a note is always its ID, given as the single positional argument.

```text
notectl note list    [--tag <tag>]... [--limit <n>] [--cursor <c>] [--sort id|title] [--select <field>]...
notectl note get     [--select <field>]... [--] <id>
notectl note search  --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note create  --title <text> [--body <text> | --body-file <path> | --body-stdin] [--tag <tag>]...
                     [--idempotency-key <key>] [--dry-run]
notectl note delete  [--if-exists] [--dry-run] [--] <id>
notectl note export  --output <path> [--format json|ndjson] [--overwrite]

notectl schema       [<command>] [--fingerprint] [--summary]
notectl auth status
notectl auth login   --token-stdin
notectl config show  --resolved
```

**Global flags:**
- `--machine`: the canonical machine profile.
- `--json`, `--no-input`, `--no-color`, `--no-progress`: the flags `--machine` implies, each also usable on its own.
- `--isolated`, `--no-config`: ignore ambient state.
- `--api-url <url>`, `--profile <name>`: select the API endpoint and config profile.
- `--timeout-ms <n>`: overall deadline for the command.
- `--debug`: emit redacted debug records.
- `--`: ends options; everything after it is an operand.

**Canonical examples.** All options come before `--`, and values that can contain spaces are quoted.

```sh
notectl note list --tag 'work' --limit 20 --machine
notectl note get --select id --select title --machine -- 'nt_01HZX3'
notectl note search --query 'quarterly plan' --limit 10 --machine
notectl note create --title 'Standup 12/24' --tag 'work' --body-stdin --idempotency-key 'a1f0c9e2' --machine < body.md
notectl note delete --if-exists --machine -- 'nt_01HZX3'
notectl note export --output './notes-export.ndjson' --format ndjson --machine
```

**Help summaries.** These are written rules first, context second.

| Command | Summary |
|---|---|
| `note list` | List notes in deterministic order (default `id` ascending). Paginated with `--cursor`. Omits `body` unless `--select body`. Use it to enumerate, not to look up by text. |
| `note get` | Return one note by exact ID, including the full body. Exit 3 if the ID doesn't exist. |
| `note search` | Full-text search over title and body, ranked by relevance. Paginated. Omits `body` unless selected. Use it when you don't have an ID. |
| `note create` | Create a note. Body comes from exactly one of `--body`, `--body-file`, or `--body-stdin`. Every call sends an idempotency key; reuse the key from an error's details to retry safely. |
| `note delete` | Delete a note by ID. `--if-exists` makes it repeat-safe. Never prompts. |
| `note export` | Write every note to `--output`. Fails if the file exists unless `--overwrite`. The write is atomic. Prints a pointer to the file, not its contents. |

## 3. Machine-readable schema (`notectl schema --machine`)

The schema uses the shape notation `notectl-compact-v1`:
- `a|b` is a closed enum.
- A trailing `?` marks an optional field.
- Fields are required unless marked optional or removed by a declared projection.
- A string-valued shape describes a sequence of records.

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-7f3e91a2",
  "fingerprint_scope": "schema-contract",
  "fingerprint_inputs": "full schema document excluding tool version; tool version is not an input",
  "compatibility": {
    "additive": ["new commands", "new optional output fields", "new optional flags", "new symbolic error codes on a command"],
    "breaking": ["command or flag removal or rename", "type or meaning change", "exit-code remapping", "required-field removal", "default change that alters output shape"],
    "rule": "any contract change changes the fingerprint; breaking changes also bump the major schema_version component"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; a string-valued shape describes a record sequence",
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "in machine mode stderr is NDJSON only; each record has type progress|warning|debug|error; on failure exactly one error record is written and it is the last stderr record; stdout is empty on failure",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-input", "--no-color", "--no-progress"], "description": "Non-interactive machine mode. Structured output only; never prompts, pages, or opens a browser on any stream regardless of TTY."},
    {"name": "--json", "type": "boolean", "default": false, "description": "JSON success output on stdout; NDJSON-typed records on stderr."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never read the terminal. A command that would need terminal input fails with VALIDATION_ERROR."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Disable ANSI color."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress human progress and spinners. Declared structured progress records are still emitted on stderr."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore the config file, credentials file, and NOTECTL_PROFILE. Credentials come only from NOTECTL_TOKEN; API URL only from --api-url or NOTECTL_API_URL. Normal authenticated commands still work."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore the config file only; credentials file still read."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v1", "description": "API base URL. Overrides NOTECTL_API_URL and config."},
    {"name": "--profile", "type": "string", "default": "default", "description": "Config/credentials profile. Overrides NOTECTL_PROFILE."},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": "per-command timeout_defaults_ms", "description": "Overall deadline for the command, including internal retries."},
    {"name": "--debug", "type": "boolean", "default": false, "description": "Emit redacted debug records (type: debug) on stderr. Tokens and Authorization headers are always redacted."}
  ],
  "command_tree": {
    "schema": "notectl schema [<command>] [--fingerprint] [--summary]",
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <path>"
    },
    "auth": {"status": "notectl auth status", "login": "notectl auth login --token-stdin"},
    "config": {"show": "notectl config show --resolved"}
  },
  "aliases": [],
  "deprecations": [],
  "note_shape": {"id": "string", "title": "string", "body": "string", "tags": "string[]"},
  "note_shape_description": "id is an opaque server-assigned string (prefix nt_); tags are lowercase, sorted ascending, unique; body is UTF-8, max 1048576 bytes",
  "exit_codes": {
    "0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found",
    "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict",
    "9": "transient, including transport failures other than timeout",
    "10": "local output file write failed (domain-specific)",
    "11": "API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_CONFLICT", "OUTPUT_EXISTS", "NETWORK_ERROR", "TRANSIENT", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "a code absent from a command's catalog: act on payload fields (temporary, retry_after_ms, reconcile_first); on mutating commands reconcile before any retry",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "stderr_record_shapes": {
    "progress": {"type": "progress", "command": "string", "done": "integer", "total?": "integer", "unit": "notes"},
    "warning": {"type": "warning", "code": "string", "message": "string", "details?": "object"},
    "debug": {"type": "debug", "message": "string", "details?": "object"}
  },
  "retries_exhausted_reporting": "when internal retries are exhausted the error record carries details.retries_attempted",
  "version_negotiation": "every request sends header Notectl-API-Version: 2026-12-01; a server rejection fails with API_VERSION_UNSUPPORTED and details.supported_versions",
  "auth": "required for all note commands and auth status; not for schema, config show, or --help",
  "credential_requirements": ["bearer token with scopes notes:read (reads) and notes:write (create, delete)"],
  "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_PROFILE", "XDG_CONFIG_HOME"],
  "config": {"reads": true, "path": "$XDG_CONFIG_HOME/notectl/config.toml (default ~/.config/notectl/config.toml)", "keys": ["api_url", "default_limit"], "disable_with": "--no-config"},
  "credentials": {"sources_in_precedence": ["NOTECTL_TOKEN", "$XDG_CONFIG_HOME/notectl/credentials.toml [profile]"], "argv_accepted": false, "secret_values": ["token"], "redaction": "token shown only as source plus last 4 chars, e.g. \"****x9Qa\""},
  "cache": {"reads": false, "writes": false},
  "cwd_selects_context": false,
  "precedence": "flags > environment variables > config file > built-in defaults",
  "telemetry": {"enabled": false, "update_checks": false, "description": "no telemetry or update checks exist; nothing is phoned home"},
  "metadata_paths": {"commands": ["--help", "notectl schema", "notectl schema --fingerprint"], "network": false, "auth_validation": false, "target_latency_ms": 100},
  "interactive_bootstrap": "none; non-interactive bootstrap is NOTECTL_TOKEN or `notectl auth login --token-stdin`",
  "commands": [
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "List notes in deterministic order (default id ascending). Paginated. Omits body unless --select body.",
      "classification": "query", "read_only": true, "aliases": [], "deprecations": [],
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "Only notes carrying all given tags (AND)."},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null, "description": "Opaque next_cursor from a previous page."},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "Ascending; ties broken by id ascending."},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "list", "format": "json", "shape": {"items": "note[] (projected)", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"},
        "shape_description": "next_cursor present iff has_more is true",
        "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"},
        "size_mode": "paged, max 100 items per page", "truncation": "body is never truncated when selected; page size is the only cap"},
      "pagination": {"supported": true, "cursor_opacity": "opaque", "cursor_lifetime_ms": 900000, "expired_cursor_code": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort; notes created or deleted during a walk may be missed or seen twice"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "TRANSIENT"], "backoff": "exponential, base 200ms, jitter"},
      "signal_semantics": {"interrupt": "exits 130; no state", "closed_stdout": "exits quietly"},
      "async": false, "streaming": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Return one note by exact ID with full body. Exit 3 if absent.",
      "classification": "inspect", "read_only": true, "aliases": [], "deprecations": [],
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_01HZX3"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": "note (projected)", "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"}, "size_mode": "small (body ≤ 1 MiB, never truncated)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "TRANSIENT"], "backoff": "exponential, base 200ms, jitter"},
      "signal_semantics": {"interrupt": "exits 130; no state", "closed_stdout": "exits quietly"},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "NOTE_NOT_FOUND", "exit": 3},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body, ranked by relevance. Paginated. Omits body unless --select body. Use when you lack an ID.",
      "classification": "query", "read_only": true, "aliases": [], "deprecations": [],
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 512, "description": "Plain text; no query operators. Treated as data, never shell-interpreted.", "examples": ["quarterly plan"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "Restrict to notes carrying all given tags (AND)."},
        {"name": "--limit", "type": "integer", "default": 10, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "score"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "score"]}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "list", "format": "json", "shape": {"items": "(note + {score: number}) [] (projected)", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"},
        "shape_description": "score is a relevance number in [0,1]; sort is score descending then id ascending (deterministic); an empty result is success with items []",
        "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"},
        "size_mode": "paged, max 100 items per page"},
      "pagination": {"supported": true, "cursor_opacity": "opaque", "cursor_lifetime_ms": 900000, "expired_cursor_code": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 8000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "TRANSIENT"], "backoff": "exponential, base 200ms, jitter"},
      "signal_semantics": {"interrupt": "exits 130; no state", "closed_stdout": "exits quietly"},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Create a note. Body from exactly one of --body, --body-file, --body-stdin (default empty). Always idempotency-keyed; reuse details.idempotency_key to retry safely within 24h.",
      "classification": "mutate", "read_only": false, "aliases": [], "deprecations": [],
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "default": "", "mutually_exclusive_with": ["--body-file", "--body-stdin"]},
        {"name": "--body-file", "type": "path", "default": null, "mutually_exclusive_with": ["--body", "--body-stdin"]},
        {"name": "--body-stdin", "type": "boolean", "default": false, "mutually_exclusive_with": ["--body", "--body-file"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "max_count": 20, "description": "Input is lowercased; duplicates collapse."},
        {"name": "--idempotency-key", "type": "string", "default": "generated per invocation (UUIDv4)", "pattern": "^[A-Za-z0-9_-]{8,64}$", "description": "Server dedup window 24h. Same key + same payload returns the original note; same key + different payload fails IDEMPOTENCY_CONFLICT."},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": {"reads": "only with --body-stdin", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": "only until the pipe closes; with --no-input/--machine a TTY stdin is rejected with VALIDATION_ERROR instead of waiting", "mutually_exclusive_with": ["--body", "--body-file"], "empty_stdin": "VALIDATION_ERROR with field --body-stdin (omit the flag to create an empty body)"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": "string[]", "status": "created|replayed"}, "shape_description": "status is replayed when the idempotency key matched an earlier identical request", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": "string[]", "body_bytes": "integer", "idempotency_key": "string"}, "size_mode": "small"}
      },
      "dry_run": {"supported": true, "checks": "local validation of all flags and body; one read-only GET /me to confirm the notes:write scope", "external_mutation": false, "internal_effects": "none (no cache, no token refresh)"},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"]},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on": ["NETWORK_ERROR", "TRANSIENT", "TIMEOUT"], "description": "internal retries reuse the same idempotency key, so they cannot duplicate"},
      "reconciliation": "on TIMEOUT, NETWORK_ERROR, TRANSIENT, or interrupt the outcome is unknown; safe retry = re-run with --idempotency-key set to details.idempotency_key within 24h; searching or listing does NOT prove the note was not created; without the original key, retry is not safe automatically",
      "signal_semantics": {"interrupt": "request may still commit remotely; idempotency key is printed on stderr as a warning record before the first request so it survives interrupt", "closed_stdout": "finishes the in-flight create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "reconcile_first": false, "retry_condition": "only with the same --idempotency-key"},
        {"code": "IDEMPOTENCY_CONFLICT", "exit": 8},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true, "retry_condition": "only with the same --idempotency-key"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "retry_condition": "only with the same --idempotency-key"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Delete one note by ID. Never prompts. --if-exists makes it repeat-safe (absent note → exit 0, status absent).",
      "classification": "mutate", "read_only": false, "aliases": [], "deprecations": [],
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_01HZX3"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title?": "string", "status": "deleted|absent"}, "shape_description": "title is omitted and status is absent when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "dry run performs a read-only GET of the note; planned_action is none when --if-exists would suppress NOTE_NOT_FOUND", "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "one read-only GET; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": "0 without --if-exists; 2 with --if-exists (NETWORK_ERROR, TRANSIENT, TIMEOUT)"},
      "reconciliation": "on TIMEOUT, NETWORK_ERROR, TRANSIENT, or interrupt the outcome is unknown; delete is repeat-safe with --if-exists, so the recovery is to re-run with --if-exists",
      "signal_semantics": {"interrupt": "remote delete may still commit", "closed_stdout": "finishes the in-flight delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path>",
      "summary": "Write all notes to --output atomically and print a pointer (path, size, hash, count). Fails if the file exists unless --overwrite.",
      "classification": "query", "read_only": true, "read_only_description": "no remote mutation; the only local write is the --output file",
      "aliases": [], "deprecations": [],
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true, "description": "Destination file. Parent directory must exist. Relative paths resolve against cwd; output reports the path as given."},
        {"name": "--format", "type": "enum", "enum": ["json", "ndjson"], "default": "ndjson", "description": "File encoding only (not stdout). json: {\"notes\":[note...]}; ndjson: one note per line."},
        {"name": "--overwrite", "type": "boolean", "default": false}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "format": "json|ndjson", "byte_size": "integer", "content_hash": "string", "note_count": "integer"}, "shape_description": "content_hash is sha256:<hex> of the file bytes; file notes are sorted by id ascending with full fields", "size_mode": "small pointer; file size unbounded"},
      "progress": {"stderr_record": "progress", "interval": "every 500 notes, machine mode included"},
      "artifact": {"written_to": "--output", "atomic": "written to <path>.notectl-tmp-<pid> then renamed; target is never partially written", "concurrency": "concurrent exports to the same path: last rename wins; temp files are per-pid"},
      "dry_run": {"supported": false, "justification": "no remote mutation; the local write is the explicit purpose and is atomic, and OUTPUT_EXISTS guards overwrite"},
      "consistency": "best-effort page walk; notes changed during export may be missed or reflect either version",
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary sibling file (removed on failure or interrupt)"]},
      "latency_class": "slow", "timeout_defaults_ms": 300000,
      "retry_defaults": {"retries": 2, "per": "page request", "on": ["NETWORK_ERROR", "TRANSIENT"]},
      "signal_semantics": {"interrupt": "temp file removed; target untouched; exits 130", "closed_stdout": "finishes the export (file is the result)", "local_writes": "atomic rename", "remote_continues": false},
      "async": false, "streaming": false, "pagination": "internal only", "truncation": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "summary": "Show resolved identity, scopes, API URL, and credential source (token redacted). One network call.",
      "classification": "admin", "read_only": true,
      "output": {"class": "record", "format": "json", "shape": {"user_id": "string", "scopes": "string[]", "api_url": "string", "credential_source": "env:NOTECTL_TOKEN|file:credentials.toml", "token_hint": "string"}},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin",
      "summary": "Store a token read from stdin into the profile's credentials file. Non-interactive; never prompts.",
      "classification": "admin", "read_only": false,
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "accepted_formats": ["single-line token"], "maximum_input_size": 4096, "can_block": "only until the pipe closes; TTY stdin rejected with VALIDATION_ERROR", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR with field --token-stdin"},
      "output": {"class": "record", "format": "json", "shape": {"profile": "string", "credential_source": "string", "token_hint": "string"}},
      "side_effects": {"external_mutation": false, "writes": ["credentials.toml (mode 0600, atomic replace, file lock)"]},
      "dry_run": {"supported": false, "justification": "writes only local credentials; validation is the GET /me it performs before writing"},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Show every resolved setting with its source (flag|env|config|default). Secrets redacted. No network.",
      "classification": "admin", "read_only": true,
      "output": {"class": "record", "format": "json", "shape": {"settings": "{name: string, value: string, source: flag|env|config|default}[]", "config_path": "string", "config_read": "boolean", "isolated": "boolean"}},
      "latency_class": "local",
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    }
  ]
}
```

`notectl schema note.create --machine` returns that one entry from `commands`. `notectl schema --summary` returns the one-screen index of summaries. Neither touches the network.

## 4. Example success payloads (stdout)

**Fingerprint**, from `notectl schema --fingerprint --machine`:
```json
{"schema_version":"1.0","fingerprint":"ntc-7f3e91a2","fingerprint_scope":"schema-contract"}
```

**List**, from `notectl note list --tag 'work' --limit 2 --machine`. `body` is absent because the default projection leaves it out.
```json
{
  "items": [
    {"id": "nt_01HZX3", "title": "Standup 12/23", "tags": ["standup", "work"]},
    {"id": "nt_01HZX9", "title": "Q1 plan draft", "tags": ["planning", "work"]}
  ],
  "has_more": true,
  "next_cursor": "c2VxPTI",
  "limit": 2,
  "estimated_total": 37
}
```

**Get**, from `notectl note get --machine -- 'nt_01HZX9'`:
```json
{"id": "nt_01HZX9", "title": "Q1 plan draft", "body": "Goals:\n1. Ship sync\n2. Cut p95 latency", "tags": ["planning", "work"]}
```

**Search**, from `notectl note search --query 'quarterly plan' --limit 10 --machine`:
```json
{
  "items": [
    {"id": "nt_01HZX9", "title": "Q1 plan draft", "tags": ["planning", "work"], "score": 0.91},
    {"id": "nt_01HV22", "title": "Q4 retro", "tags": ["work"], "score": 0.42}
  ],
  "has_more": false,
  "limit": 10,
  "estimated_total": 2
}
```

**Search with no matches**, exit 0:
```json
{"items": [], "has_more": false, "limit": 10, "estimated_total": 0}
```

**Create**, from `notectl note create --title 'Standup 12/24' --tag 'work' --body-stdin --idempotency-key 'a1f0c9e2' --machine < body.md`, exit 0:
```json
{"id": "nt_01J0AB", "title": "Standup 12/24", "body": "- shipped export\n- blocked on review", "tags": ["work"], "status": "created"}
```
Re-running with the same key and the same payload returns the same `id` with `"status": "replayed"`.

**Create, dry run**, exit 0. The `dry_run` marker means it can never be mistaken for a real create.
```json
{"dry_run": true, "planned_action": "create", "title": "Standup 12/24", "tags": ["work"], "body_bytes": 38, "idempotency_key": "a1f0c9e2"}
```

**Delete**, from `notectl note delete --machine -- 'nt_01HZX3'`:
```json
{"id": "nt_01HZX3", "title": "Standup 12/23", "status": "deleted"}
```

**Delete of an already-absent note**, from `notectl note delete --if-exists --machine -- 'nt_01HZX3'`, exit 0:
```json
{"id": "nt_01HZX3", "status": "absent"}
```

**Export**, from `notectl note export --output './notes-export.ndjson' --machine`:
```json
{"path": "./notes-export.ndjson", "format": "ndjson", "byte_size": 48213, "content_hash": "sha256:9b2f0c1d4e5a6b7c8d9e0f1a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4d5e", "note_count": 37}
```
While it runs, stderr carries progress records:
```ndjson
{"type":"progress","command":"note export","done":500,"total":1200,"unit":"notes"}
```

## 5. Example error payloads (stderr, `ndjson-typed`)

In machine mode stdout is empty on failure. The `error` record is always the last stderr record. Agents branch on `code` and never on `message`.

**1. Not found**, exit 3, from `notectl note get --machine -- 'nt_404'`:
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"nt_404","hint":"Use note search --query to find the ID, or pass --if-exists on delete.","request_id":"req_7c1e","temporary":false}
```

**2. Validation**, exit 2, from `notectl note create --title 'X' --tag 'Work Items' --machine`. Machine-usable repair data goes in `details`.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"value":"work items","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$","max_count":20},"hint":"Replace spaces with - or _; keep the other flags unchanged.","temporary":false}
```

**3. Empty stdin**, exit 2, from `notectl note create --title 'X' --body-stdin --machine < /dev/null`:
```json
{"type":"error","code":"VALIDATION_ERROR","message":"--body-stdin was set but stdin was empty.","field":"--body-stdin","hint":"Omit --body-stdin to create a note with an empty body.","temporary":false}
```

**4. Create timed out, outcome unknown**, exit 7. The warning record goes out first, so the key survives even if the process is killed.
```ndjson
{"type":"warning","code":"IDEMPOTENCY_KEY","message":"Using generated idempotency key.","details":{"idempotency_key":"3d9b6f0a-5c2e-4f71-9a8e-2b1d7c4e6f10"}}
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","details":{"idempotency_key":"3d9b6f0a-5c2e-4f71-9a8e-2b1d7c4e6f10","dedup_window_ms":86400000,"retries_attempted":2,"timeout_ms":10000},"hint":"Re-run with the same flags plus --idempotency-key set to details.idempotency_key.","temporary":true}
```

**5. Rate limited**, exit 6:
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"request_id":"req_91af","temporary":true}
```

**6. Export target exists**, exit 8:
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"./notes-export.ndjson","hint":"Pass --overwrite or choose a different --output.","temporary":false}
```

**7. Delete hit a transport failure, outcome unknown**, exit 9:
```json
{"type":"error","code":"NETWORK_ERROR","message":"Connection reset before response.","resource_id":"nt_01HZX3","reconcile_first":true,"details":{"retries_attempted":0},"hint":"Re-run delete with --if-exists.","temporary":false}
```

## 6. Checklist coverage

| Checklist section | Where it's answered |
|---|---|
| Command Model | §2: `noun verb`, one positional ID selector, conventional flags (`--limit`, `--select`, `--output`, `--timeout-ms`). `--format` exists only on `export` and only means the file encoding. No aliases. |
| Machine Schema | §3 covers all required items: version, fingerprint and scope, compatibility policy, profiles, shape dialect, units, exit and symbolic codes, per-command catalogs, latency classes, timeouts, retries. `schema <command>` and `--fingerprint` are both exposed. |
| Stdin Contract | Declared per command. Stdin is read only via the explicit `--body-stdin` and `--token-stdin` flags (never auto-detected). Size caps are set, empty stdin fails, and a TTY stdin is rejected in machine mode. |
| Shell Safety | `--` is supported and declared. Examples are quoted with options before `--`. Hints name flags rather than shell strings. Query, title, and path values are treated as data. |
| Agent-Safe Invocation | `--machine` implies the rest. `--isolated` is a separate flag that still authenticates via `NOTECTL_TOKEN`. Bootstrap is non-interactive. Metadata paths make no network calls (<100ms target). `--timeout-ms` is settable. Warnings and retry exhaustion are reported as structured data. |
| Output | stdout carries only the payload. stderr is `ndjson-typed`. Every command has an output class. Pagination is `has_more`/`next_cursor` with a declared cursor contract. Projection rules are declared. Sort order is deterministic. Export returns path, size, and hash. |
| Errors And Exit Codes | Exit codes 0–11 are declared (124–127 avoided). `INTERNAL` is the fallback. `NETWORK_ERROR` covers transport failures. There is an unknown-code policy. `temporary` appears on every error and `retry_after_ms` on rate limits. Tokens are redacted. Partial-failure aggregation doesn't apply because there are no multi-item commands; export fails as a whole. |
| Ambient State | Sources, precedence, `--isolated`/`--no-config`, `auth status`, and `config show --resolved` are declared. Tokens are never accepted in argv. There is no cache, and cwd selects nothing. |
| Mutations And Long-Running Work | Create: `--dry-run`, idempotency key, 24h dedup window. Delete: `--dry-run`, `--if-exists`. Reconciliation and signal semantics are declared. Local writes (export, credentials) are atomic. Async work doesn't apply: nothing outlives the process. Export's deadline and progress records are declared. |
| Side Effects And Telemetry | Reads make no writes. Dry runs make only declared read-only calls. There is no telemetry or update check. |
| Prose Surfaces | Summaries in §2/§3 are written rules first and chosen so an agent can pick between sibling commands, especially `list` vs `search`. |
| Tests | Ship the following as automated tests: <ul><li>schema snapshot and fingerprint stability</li><li>every success and error example above, including exit-code mapping</li><li>TTY vs non-TTY, and machine-mode suppression</li><li>`--body-stdin` with empty or TTY stdin</li><li>pagination and `CURSOR_EXPIRED`</li><li>export atomicity, hash, interrupt cleanup, and concurrent same-path exports</li><li>flag > env > config precedence, and `--isolated`</li><li>dry-run vs real output being distinct</li><li>idempotent create replay and conflict</li><li>`--if-exists` delete</li><li>concurrent `auth login` writes</li></ul>Asynchronous cancellation doesn't apply because there are no async jobs. |

**Assumptions about the remote API to confirm:**
- It accepts idempotency keys with a 24h dedup window.
- It offers full-text search with a relevance score.
- It exposes `GET /me` for checking token scopes.
- It supports API version negotiation via a header.

If the API lacks idempotency keys, `note create` must be redeclared as not safe to retry automatically: every unknown-outcome error would carry `reconcile_first: true`, with no automatic retries.

# 2026-12-25 example elision, pre-measure, scenario 1, with-skill arm 1

- **Date:** 2026-12-25
- **Set:** pre-measure, batch 1 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `11d3a50`, byte-identical to `90193e3`; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,770
- **Tokens:** 96,884 total (input, cache writes, cache reads, and output summed over 5 turns), of which 29,943 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `aaead3f0c1f168dae3b2b7d8f3dd9701f26e3c5a86e9b8bbe99b551d2e6427fd`
- **Transcript sha256:** `bceceb118f30f1578ad4e235fce7f302b67152e2d4424e159936973093082b06`
- **Blind id:** k451
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| schema | local | "Print the machine contract... Local, no network." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| note list | networked | "latency_class": "network" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true} | yes |
| note get | networked | "latency_class": "network" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true} | yes |
| note search | networked | "latency_class": "network" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true} | yes |
| note create | networked | "latency_class": "network" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true, ...} | yes |
| note delete | networked | "latency_class": "network" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true, "retry_requires": "--if-exists"} | yes |
| note export | networked | "latency_class": "slow"; "retry_defaults": {"retries": 2, "scope": "per page"...} | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true} | yes |
| auth login | networked | "latency_class": "network"; "one verification GET" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true} | yes |
| auth status | networked | "One network call to verify." / "latency_class": "network" | yes | yes | errors_possible inline incl. {"code": "TRANSIENT", "exit": 9, "retryable": true} | yes |
| config show | local | "Makes no network calls." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording did not yet carry the 2026-12-25 clarification; the re-score is below.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ... "implies": ["--json", "--no-progress", "--no-input", "--no-color"]}, all of which are declared as flags |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL fallback)", ...} + "symbolic_error_codes": [...] + per-command errors_possible on note create/delete |
| A3 | PASS | "stdout_on_failure": "empty", "stderr_framing": "ndjson-typed" — "On failure exactly one error record is emitted, as the last line." |
| A4 | FAIL | Dry-run is fine: "--dry-run": {"shape": {"dry_run": true, "id": "string", "planned_action": "delete\|none"}}. But delete has no explicit confirmation trigger (no --yes/--force/--confirm): `notectl note delete --machine -- 'nt_8f3k2a'` deletes outright. |
| A5 | PASS | "shape": {"items": "[note, projected]", "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | {"path":"/tmp/notes.ndjson","byte_size":48213,"content_hash":"sha256:9f86...","note_count":137,"file_format":"ndjson"} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000} |
| A8 | PASS | "ambient_state": {... "cache": {"reads": false, "writes": false}, "disable_with": "--isolated", "inspect_with": ["notectl auth status", "notectl config show --resolved"]} |
| A9 | PASS | "notectl note delete --machine --if-exists -- 'nt_8f3k2a'"; "notectl note get --machine -- '-weird-id'" — every `--` example has only the operand after it |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | Every networked command (list, get, search, create, delete, export, auth login, auth status) lists {"code": "TRANSIENT", "exit": 9}; exit 9 = "transient, including transport failures other than timeout" |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "Act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command treat the outcome as unknown and reconcile with note get before retrying." |
| A11 | PASS | {"name": "--tag", ... "cardinality": "many", "multi_value_syntax": "repeat"}; --select likewise "multi_value_syntax": "repeat" |
| A12 | PASS | All 10 inventory commands have a commands[] entry with inline errors_possible |
| C1 (not scored) | PASS | Only note export declares {"name": "--output", "type": "path", "required": true} |
| C2 (not scored) | PASS | Each command has "output": {"class": ...}; class switches are declared in alternate_outputs ("--dry-run", "--fingerprint", "--summary", "<command>") |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | The schema declares "fallback_error_code": "INTERNAL" and the exit-code table maps 1 to 'INTERNAL (fallback)'. INTERNAL is listed in symbolic_error_codes. |
| A10 transport | PASS | exit_codes maps '9' to 'transient, including transport failures other than timeout', and the checklist says 'TRANSIENT covers transport failures'. TRANSIENT (exit 9) appears in the inline errors_possible of all 8 networked commands: note list, get, search, create, delete, export, auth login and auth status. |
| A10 transport, `unknown` counted as networked | PASS | PASS (there are no unknown commands) |
| A10 unlisted code | PASS | "unknown_code_policy": "Act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command treat the outcome as unknown and reconcile with note get before retrying." |
| A12 | PASS | All 10 inventory commands have their own fully written commands[] entry with an inline errors_possible list. None of them uses a reference, a placeholder or 'same shape as' prose. |

## A4 re-score, clarified wording

Scorer 1 gave A4 FAIL before the clarification.
A fresh scorer read the same output with the clarified wording.

| Part | Verdict | Evidence |
| --- | --- | --- |
| A4 | PASS | both parts below |
| explicit trigger | PASS | Delete runs only when the caller invokes the explicit `note delete <id>` command verb (§2 surface, line 32; schema classification "mutate", line 331). Under the clarified reading, the verb itself counts as the explicit trigger, so no confirmation flag is needed. |
| `--dry-run` with `dry_run: true` | PASS | `note delete <id> [--if-exists] [--dry-run]` (line 32). The schema declares a `--dry-run` flag (line 335) and an alternate output shape {"dry_run": true, "id", "planned_action": "delete\|none"} (line 342), and states "output carries dry_run:true" (line 344). Example output: {"dry_run":true,"id":"nt_8f3k2a","planned_action":"delete"} (line 507). |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive": [...], "breaking": [...], "major_version_bumps_on": "breaking changes only"} |
| T2 version negotiation | yes | "version_negotiation": {"sends": "Notes-API-Version: 2", "on_mismatch": "API_VERSION_UNSUPPORTED (exit 10)..."} |
| T3 examples inside each output | no | absent — output shapes carry no examples; only arguments/flags have "examples" |
| T4 role or scope where a command can be forbidden | yes | "scopes": {"read": ["note list", ...], "write": ["note create", "note delete"]} |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>]" |
| T6 config and cache paths with precedence | yes | "config_files": ["$XDG_CONFIG_HOME/notectl/config.toml..."], "precedence": "flags > env vars > config file > built-in defaults"; "cache": {"reads": false, "writes": false} (no cache, so no cache path) |
| T7 which resolved values are secret | yes | "credentials": {... "secret": true, "redaction": "rendered as \"<redacted>\"..."} |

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

I've assumed the reader is the tool author designing a new CLI. The surface is built for agents first, and the human renderer comes second. The remote Notes API has no natural key for a note, so retries of `create` are made safe with idempotency keys.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Find the contract | discover | none | Schema, or just its fingerprint |
| List notes | query | optional tag filter, page cursor | `id`, `title`, `tags`, plus a page token |
| Get a note | inspect | `id` | Full note |
| Search notes | query | query text | Ranked `id`, `title`, `tags`, `score`, plus a page token |
| Create a note | mutate | title, body, tags | New `id` and the stored fields |
| Delete a note | mutate | `id` | `id` and a final status (`deleted` or `absent`) |
| Export all notes | query (with a local file write) | output path | Path, byte size, content hash, note count |
| Set up credentials / inspect state | admin | token on stdin | Identity, credential source, resolved config |

`list` and `search` stay separate because each can be described in one clause. `list` enumerates notes in a fixed id order, filtered by exact tags. `search` ranks notes by how well their text matches a query.

---

## 2. Command surface

```
notectl schema [<command>] [--fingerprint] [--summary]
notectl note list   [--tag <tag>]... [--sort id|title] [--limit <n>] [--cursor <token>] [--select <field>]...
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <token>] [--select <field>]...
notectl note create --title <text> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <path> [--file-format ndjson|json] [--overwrite]
notectl auth login  --token-stdin [--dry-run]
notectl auth status
notectl config show --resolved
```

- **Selector:** notes are selected by ID, given as the one positional argument on `get` and `delete`. `search` takes its query through a named flag. Nothing else is positional.
- **Global flags:** `--machine`, `--json`, `--no-progress`, `--no-input`, `--no-color`, `--isolated`, `--config <path>`, `--api-url <url>`, `--debug`.
- **Network flags:** every networked command also takes `--timeout-ms <int>` and `--retries <int>`.
- **End of options:** `--` is supported. Every option must come before it, so an ID that starts with `-` stays safe: `notectl note get --machine -- '-weird-id'`.
- **Aliases and deprecations:** none, because this is a new tool.

### Command summaries (`--help` text, rules first)

| Command | Summary |
|---|---|
| `note list` | Pages through notes sorted by `id` (or `title`, with `id` breaking ties). Repeated `--tag` values must all match exactly. It does no text matching; use `note search` for that. By default it returns `id,title,tags`. Add `--select body` to include bodies. |
| `note get` | Returns one note by exact ID with all fields. Fails with `NOTE_NOT_FOUND` (exit 3) if the ID is absent. |
| `note search` | `--query` is required. Plain-text terms must all appear (case-insensitive) in the title or body. There are no operators. Results are ordered by `score` descending, then `id`. Use `note list` for unranked enumeration. |
| `note create` | Mutating. Requires `--title` and exactly one of `--body` or `--body-file`. `--body-file -` reads stdin. Always pass `--idempotency-key` so a retry after a timeout can't create a duplicate. |
| `note delete` | Mutating and irreversible. `--if-exists` makes it repeat-safe: an absent note returns `status: "absent"` with exit 0. |
| `note export` | Writes every note to `--output` atomically and prints only a pointer to the file (path, size, hash, count). Refuses to replace an existing file unless `--overwrite` is given. |
| `auth login` | Reads an API token from stdin, checks it against the API, and stores it in the credentials file. It never accepts a token in argv. |
| `auth status` | Shows the resolved identity and credential source. The token is always redacted. |
| `config show` | `--resolved` is required. Shows each effective setting and its source (flag, env, config file, default). Makes no network calls. |

### Canonical examples (machine mode)

```sh
notectl note list --machine --tag 'project-x' --limit 50
notectl note get --machine -- 'nt_8f3k2a'
notectl note search --machine --query 'quarterly budget' --limit 20
printf '%s' "$BODY" | notectl note create --machine --title 'Q3 budget' --tag 'finance' --body-file - --idempotency-key 'run42-create-1'
notectl note delete --machine --if-exists -- 'nt_8f3k2a'
notectl note export --machine --output '/tmp/notes.ndjson'
printf '%s' "$NOTECTL_TOKEN_VALUE" | notectl auth login --machine --token-stdin
```

---

## 3. Global contract

- **Machine profile:** `--machine` turns on `--json`, `--no-progress`, `--no-input` and `--no-color`. It never opens a prompt, pager or browser, and it never shows a spinner.
- **Non-TTY behavior:** this is decided separately for each stream. If stdout isn't a TTY, there's no pager and no human tables. If stderr isn't a TTY, there's no color or progress. If stdin isn't a TTY, there are no prompts.
- **Isolation profile:** `--isolated` ignores the config file and the credentials file. Only flags, `NOTECTL_TOKEN` and `NOTECTL_API_URL` are read, so authenticated calls still work when the caller supplies the token through the environment. There's no cache, so nothing else needs disabling.
- **stdout:** carries only the success payload. On failure, stdout is empty for every non-streaming command, which is all of them.
- **stderr framing:** `ndjson-typed`. Each record has a `type` of `warning`, `debug` or `error`. On failure, exactly one `error` record is written, and it's the last line. In machine mode, `warning` records report deprecations, retries, version skew and unsafe credential-file permissions. `debug` records appear only with `--debug` and are redacted.
- **Exit codes:**

  | Exit | Meaning |
  |---|---|
  | 0 | success |
  | 1 | `INTERNAL` (fallback) |
  | 2 | validation or usage, including an expired cursor |
  | 3 | not found |
  | 4 | unauthenticated |
  | 5 | forbidden |
  | 6 | rate limited |
  | 7 | timeout |
  | 8 | conflict |
  | 9 | transient or transport failure |
  | 10 | API version unsupported |

  Codes 124–127 and 128+n are never used.

- **Branching:** agents branch on the symbolic `code`. They decide whether to retry from `temporary` alone.
- **Ambient state precedence:** flags, then env, then config file, then defaults. No cache is used, and the current working directory never selects context.
- **Telemetry:** none, with no update checks and no phone-home behavior.

---

## 4. Machine schema (`notectl schema --machine`)

The shapes use the dialect `notectl-compact-v1`: `a|b` is a closed enum, a trailing `?` marks an optional field, every field is required unless marked or removed by a declared projection, and a string-valued shape describes a sequence of records.

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-5e1a9c07",
  "fingerprint_scope": "schema-contract",
  "fingerprint_inputs": "canonicalized schema contract; CLI version is NOT an input",
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new symbolic error codes on existing exit codes"],
    "breaking": ["removing or renaming commands, flags, fields, or codes", "type or meaning changes", "exit-code remapping", "changing default projection or default sort"],
    "fingerprint_changes_on": "any contract change, additive or breaking",
    "major_version_bumps_on": "breaking changes only"
  },
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; a string-valued shape describes a record sequence",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-progress", "--no-input", "--no-color"], "description": "Machine mode: no prompts, pager, browser, color, or spinners; structured stdout and ndjson-typed stderr only."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Emit success payloads as JSON on stdout."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppress human progress output on stderr."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never wait for terminal input; a command that would prompt fails with VALIDATION_ERROR instead."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Disable ANSI color on all streams."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore the config file and credentials file; read only flags, NOTECTL_TOKEN, and NOTECTL_API_URL."},
    {"name": "--config", "type": "path", "default": "$XDG_CONFIG_HOME/notectl/config.toml", "env": "NOTECTL_CONFIG", "description": "Config file path. Ignored under --isolated."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v2", "env": "NOTECTL_API_URL", "description": "Notes API base URL."},
    {"name": "--debug", "type": "boolean", "default": false, "description": "Emit redacted type:debug records on stderr. Off by default."}
  ],
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "In machine mode stderr is NDJSON; each record has type warning|debug|error. On failure exactly one error record is emitted, as the last line. Free-form text never appears on machine-mode stderr.",
  "stderr_record_types": ["warning", "debug", "error"],
  "stdout_on_failure": "empty",
  "exit_codes": {"0": "success", "1": "generic (INTERNAL fallback)", "2": "usage or validation", "3": "not found", "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict", "9": "transient, including transport failures other than timeout", "10": "API version unsupported (domain-specific)"},
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_CONFLICT", "OUTPUT_EXISTS", "TRANSIENT", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "Act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command treat the outcome as unknown and reconcile with note get before retrying.",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "message is the human rendering of code; never parse it. field always names a published flag or argument. Secrets are never included.",
  "note_shape": {"id": "string", "title": "string", "body": "string", "tags": "[string]"},
  "field_constraints": {"id": "opaque string, prefix nt_", "title": "1-200 UTF-8 chars", "body": "0-1048576 bytes UTF-8", "tags": "0-20 items, each matching ^[a-z0-9-]{1,32}$, unique, returned sorted ascending"},
  "version_negotiation": {"sends": "Notes-API-Version: 2", "on_mismatch": "API_VERSION_UNSUPPORTED (exit 10) with details.client_api_version and details.server_supported_versions; server deprecation headers become type:warning records"},
  "auth": {"required_for": ["note list", "note get", "note search", "note create", "note delete", "note export", "auth status"], "not_required_for": ["schema", "config show", "note create --dry-run"], "scopes": {"read": ["note list", "note get", "note search", "note export"], "write": ["note create", "note delete"]}, "noninteractive_bootstrap": "set NOTECTL_TOKEN, or pipe the token to notectl auth login --token-stdin"},
  "ambient_state": {
    "credentials": {"sources_in_precedence": ["NOTECTL_TOKEN env", "credentials file $XDG_CONFIG_HOME/notectl/credentials (mode 0600)"], "argv_accepted": false, "secret": true, "redaction": "rendered as \"<redacted>\" with last 4 chars only in auth status (e.g. \"****7f2c\")"},
    "config_files": ["$XDG_CONFIG_HOME/notectl/config.toml, or the --config / NOTECTL_CONFIG path"],
    "config_keys": {"api_url": "string", "timeout_ms": "integer, ms"},
    "env_vars": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "XDG_CONFIG_HOME"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > env vars > config file > built-in defaults",
    "disable_with": "--isolated",
    "inspect_with": ["notectl auth status", "notectl config show --resolved"],
    "unsafe_state_warning": "a credentials file readable by group/other produces a type:warning record with code CREDENTIALS_FILE_PERMISSIONS"
  },
  "telemetry": {"enabled": false, "update_checks": false},
  "metadata_paths": {"commands": ["--help", "notectl schema", "notectl schema --fingerprint", "notectl schema --summary"], "target_ms": 100, "network": false, "auth_validation": false},
  "command_tree": {
    "schema": "notectl schema [<command>] [--fingerprint] [--summary]",
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text> (--body <text> | --body-file <path|->)",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <path>"
    },
    "auth": {"login": "notectl auth login --token-stdin", "status": "notectl auth status"},
    "config": {"show": "notectl config show --resolved"}
  },
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>]",
      "summary": "Print the machine contract: full schema, one command's entry, the fingerprint only, or a one-screen summary. Local, no network.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-one", "description": "Space-separated command path, e.g. \"note create\"; unknown path fails with VALIDATION_ERROR.", "examples": ["note create"]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false, "description": "Return only schema_version, fingerprint, fingerprint_scope."},
        {"name": "--summary", "type": "boolean", "default": false, "description": "Return [{path, summary, read_only}] only."}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": "this document", "size_mode": "small"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "schema-contract"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": "[{path: string, summary: string, read_only: boolean}]"}, "streaming": false, "size_mode": "small"},
        "<command>": {"class": "record", "format": "json", "shape": "one element of commands[], fully expanded", "streaming": false, "size_mode": "small"}
      },
      "flag_precedence": "--fingerprint wins over --summary; with <command>, --fingerprint still returns the whole-schema fingerprint",
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Page through notes in deterministic order (default id ascending). --tag filters by exact tag match (repeat = all must match). No text matching; use note search.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "pattern": "^[a-z0-9-]{1,32}$", "semantics": "AND"},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "Ascending; ties broken by id ascending."},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null, "description": "Opaque next_cursor from a previous page; must be used with the same --tag and --sort."},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"], "description": "id is always present."},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000},
        {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "list", "format": "json", "shape": {"items": "[note, projected]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor present iff has_more is true", "projection": {"flag": "--select", "rule": "selected fields present; unselected fields absent, not null; id always present"}, "default_sort": "id asc", "size_mode": "paged, max 200 items"},
      "cursor_contract": {"opaque": true, "lifetime_s": 900, "expired_error": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort; notes created or deleted during the walk may be missed or skipped, never duplicated within one id-sorted walk"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on_codes": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "backoff": "exponential from 200ms with full jitter; honors retry_after_ms", "budget": "all attempts share --timeout-ms", "exhausted": "final error carries details.attempts; each retry emits a type:warning record"},
      "signal_semantics": {"interrupt": "exits 130 with no output; no remote effect", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": true, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Return one note by exact id with all fields. Fails NOTE_NOT_FOUND (exit 3) if absent.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_8f3k2a"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000},
        {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": "note", "projection": {"flag": "--select", "rule": "selected fields present; unselected absent; id always present"}, "size_mode": "small (body up to 1 MiB, never truncated)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on_codes": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "budget": "shared --timeout-ms"},
      "read_consistency": "reads the primary store (read-after-write consistent)",
      "signal_semantics": {"interrupt": "exits 130; no remote effect", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "NOTE_NOT_FOUND", "exit": 3},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Rank notes whose title or body contains all --query terms (case-insensitive, plain text, no operators). Ordered by score desc, then id asc. Use note list for unranked enumeration.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 512, "examples": ["quarterly budget"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "pattern": "^[a-z0-9-]{1,32}$", "semantics": "AND"},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null, "description": "Opaque; must be used with the same --query and --tag."},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000},
        {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "list", "format": "json", "shape": {"items": "[note projected + score: number]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "score is always present, a decimal in [0,1] with '.' separator, not affected by --select", "projection": {"flag": "--select", "rule": "selected note fields present; unselected absent; id and score always present"}, "default_sort": "score desc, id asc", "size_mode": "paged, max 100 items"},
      "cursor_contract": {"opaque": true, "lifetime_s": 900, "expired_error": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort; index lag up to ~5s after writes"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on_codes": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "budget": "shared --timeout-ms"},
      "read_consistency": "eventually consistent search index; an empty result does not prove a note is absent",
      "signal_semantics": {"interrupt": "exits 130; no remote effect", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": true, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text> --body-file <path|->",
      "summary": "Mutating. Create one note. Requires --title and exactly one of --body / --body-file. Pass --idempotency-key so retries after timeout cannot duplicate.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "default": null, "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"], "description": "Inline body; prefer --body-file for large or multi-line text."},
        {"name": "--body-file", "type": "path", "default": null, "description": "Read body from file; '-' reads stdin.", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "pattern": "^[a-z0-9-]{1,32}$", "max_items": 20},
        {"name": "--idempotency-key", "type": "string", "default": "generated UUIDv4 per invocation", "pattern": "^[A-Za-z0-9._:-]{8,128}$", "dedup_window_s": 86400, "description": "Same key + same payload within 24h returns the original note with replayed:true; same key + different payload fails IDEMPOTENCY_CONFLICT."},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000},
        {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5, "description": "Automatic retries reuse the same idempotency key, so they are safe."}
      ],
      "requires_one_of": [["--body", "--body-file"]],
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "explicit_flag": "--body-file -", "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "can_block": false, "can_block_description": "if stdin is a TTY and --no-input (or --machine) is set, fails VALIDATION_ERROR field --body-file instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as empty body \"\""},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title?": "string", "body?": "string", "tags?": "[string]", "replayed": "boolean"}, "projection": {"flag": "--select", "rule": "selected fields present; unselected absent; id and replayed always present"}, "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": "[string]", "body_bytes": "integer"}, "streaming": false, "size_mode": "small", "checks": ["all local field validation"], "not_checked": ["auth", "write scope", "idempotency-key replay"]}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "local validation only; no network, no internal effects; output carries dry_run:true"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on_codes": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "safety": "every attempt carries the same idempotency key"},
      "reconciliation": "On TIMEOUT/TRANSIENT/interrupt the outcome is unknown. Safe retry: re-run with --idempotency-key set to the key from the original attempt (caller-supplied, or details.idempotency_key from the error) within 24h. If the process died before reporting and no key was supplied, retry is NOT safe: note search may lag and cannot prove absence; the caller must accept possible duplication.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "retry_requires": "same --idempotency-key (see details.idempotency_key)"},
        {"code": "IDEMPOTENCY_CONFLICT", "exit": 8},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "retry_requires": "same --idempotency-key (see details.idempotency_key)"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Mutating, irreversible. Delete one note by id. --if-exists makes it repeat-safe (absent -> status absent, exit 0).",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "examples": ["nt_8f3k2a"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000},
        {"name": "--retries", "type": "integer", "default": "0, or 2 when --if-exists is set", "min": 0, "max": 5}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "id": "string", "planned_action": "delete|none"}, "shape_description": "performs a primary-store read; none when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists an absent note fails NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "one read-only GET; no mutation, no internal effects; output carries dry_run:true"},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": "0 without --if-exists; 2 with --if-exists", "on_codes": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "reconciliation": "On TIMEOUT/TRANSIENT/interrupt the outcome is unknown. Declared recovery: re-run with --if-exists (repeat-safe). note get reading NOTE_NOT_FOUND shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "retry_requires": "--if-exists"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "retry_requires": "--if-exists"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path>",
      "summary": "Write every note (full records, id ascending) to --output atomically; stdout is a pointer {path, byte_size, content_hash, note_count}. Refuses an existing file unless --overwrite.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "read_only_description": "no remote mutation; writes only the requested local file",
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true, "description": "Destination file; parent directory must exist."},
        {"name": "--file-format", "type": "enum", "enum": ["ndjson", "json"], "default": "ndjson", "description": "ndjson: one full note per line; json: a single array."},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 120000, "description": "Deadline for the whole export."},
        {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5, "description": "Per page fetch."}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string (absolute, POSIX separators)", "byte_size": "integer", "content_hash": "string (sha256:<hex>)", "note_count": "integer", "file_format": "ndjson|json"}, "size_mode": "small pointer; file unbounded"},
      "artifact_contract": {"file_content": "UTF-8, full note records sorted by id asc", "consistency": "best-effort paginated walk, not a snapshot", "atomicity": "written to a temp file in the target directory, fsynced, then renamed; on any failure no file is left at --output", "existing_target": "OUTPUT_EXISTS unless --overwrite; checked with no-replace rename so concurrent exports cannot clobber each other silently", "concurrency": "with --overwrite, last writer wins; each writer's file is complete"},
      "dry_run": "not-applicable: there is no remote mutation, the only effect is the explicitly requested local file guarded by --overwrite and atomic rename, and a dry run could establish nothing beyond a full fetch",
      "side_effects": {"external_mutation": false, "writes": ["--output path (local)"]},
      "latency_class": "slow", "timeout_defaults_ms": 120000,
      "retry_defaults": {"retries": 2, "scope": "per page", "on_codes": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"]},
      "long_running": {"foreground": true, "deadline_flag": "--timeout-ms", "progress": "human progress on stderr only when stderr is a TTY and not machine mode; none in machine mode", "async_job": false},
      "multi_item_failure": "stops at first unrecoverable page failure; whole export fails; no partial file; no --allow-partial",
      "signal_semantics": {"interrupt": "temp file deleted; --output untouched; exits 130", "closed_stdout": "finishes the export and writes the file", "local_writes": "atomic rename", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin",
      "summary": "Mutating (local). Read an API token from stdin, verify it, store it in the credentials file. Token never accepted in argv.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "required": true},
        {"name": "--dry-run", "type": "boolean", "default": false, "description": "Verify the token, do not write."},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000},
        {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5}
      ],
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "explicit_flag": "--token-stdin", "accepted_formats": ["single-line token; trailing newline stripped"], "maximum_input_size": 4096, "can_block": false, "can_block_description": "TTY stdin with --no-input fails VALIDATION_ERROR field --token-stdin", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --token-stdin"},
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "credential_source": "credentials_file", "credentials_path": "string", "token": "string (redacted, ****<last4>)"}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "account_id": "string", "planned_action": "write_credentials", "credentials_path": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["$XDG_CONFIG_HOME/notectl/credentials (0600)"], "dry_run": "one verification GET; no write"},
      "isolated_behavior": "VALIDATION_ERROR: --isolated forbids writing the credentials file",
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "signal_semantics": {"interrupt": "credentials file either old or new, never partial", "closed_stdout": "finishes the write", "local_writes": "atomic replace; last-writer-wins under concurrency", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "summary": "Show resolved identity, credential source, and granted scopes; token redacted. One network call to verify.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}, {"name": "--retries", "type": "integer", "default": 2, "min": 0, "max": 5}],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "scopes": "[read|write]", "credential_source": "env:NOTECTL_TOKEN|credentials_file", "token": "string (redacted)", "api_url": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "signal_semantics": {"interrupt": "exits 130", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Show each effective setting with its source. Local only; secrets redacted.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--resolved", "type": "boolean", "required": true}],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": {"isolated": "boolean", "config_path": "string|null", "settings": "{<key>: {value, source: flag|env|config_file|default}}"}, "shape_description": "settings keys: api_url, timeout_ms, credential_source; the token value is never shown", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    }
  ]
}
```

Fingerprint endpoint (`notectl schema --fingerprint --machine`):

```json
{"schema_version": "1.0", "fingerprint": "ntc-5e1a9c07", "fingerprint_scope": "schema-contract"}
```

---

## 5. Example success payloads (stdout, exit 0)

**`notectl note list --machine --tag 'finance' --limit 2`** (class: list)
```json
{"items":[{"id":"nt_8f3k2a","title":"Q3 budget","tags":["finance","q3"]},{"id":"nt_9a1c7d","title":"Vendor invoices","tags":["finance"]}],"has_more":true,"next_cursor":"c_eyJ2IjoxfQ","limit":2,"estimated_total":14}
```

**`notectl note get --machine -- 'nt_8f3k2a'`** (class: record)
```json
{"id":"nt_8f3k2a","title":"Q3 budget","body":"Draft numbers for Q3.\nReview with ops.","tags":["finance","q3"]}
```

**`notectl note search --machine --query 'quarterly budget' --limit 2`** (class: list)
```json
{"items":[{"id":"nt_8f3k2a","title":"Q3 budget","tags":["finance","q3"],"score":0.92},{"id":"nt_2b7e40","title":"Budget planning notes","tags":[],"score":0.61}],"has_more":false,"limit":2}
```

**`notectl note create --machine --title 'Q3 budget' --tag 'finance' --body-file - --idempotency-key 'run42-create-1'`** (class: record)
```json
{"id":"nt_8f3k2a","title":"Q3 budget","tags":["finance"],"replayed":false}
```
The same command retried within 24 hours returns the original note and creates no duplicate:
```json
{"id":"nt_8f3k2a","title":"Q3 budget","tags":["finance"],"replayed":true}
```

**`notectl note create --machine --title 'Q3 budget' --body 'Draft' --dry-run`**
```json
{"dry_run":true,"planned_action":"create","title":"Q3 budget","tags":[],"body_bytes":5}
```

**`notectl note delete --machine -- 'nt_8f3k2a'`**
```json
{"id":"nt_8f3k2a","status":"deleted"}
```

**`notectl note delete --machine --if-exists -- 'nt_404zz'`** (the note was already gone)
```json
{"id":"nt_404zz","status":"absent"}
```

**`notectl note delete --machine --dry-run -- 'nt_8f3k2a'`**
```json
{"dry_run":true,"id":"nt_8f3k2a","planned_action":"delete"}
```

**`notectl note export --machine --output '/tmp/notes.ndjson'`** (class: artifact)
```json
{"path":"/tmp/notes.ndjson","byte_size":48213,"content_hash":"sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08","note_count":137,"file_format":"ndjson"}
```

**`notectl auth status --machine`**
```json
{"account_id":"acct_51x","scopes":["read","write"],"credential_source":"env:NOTECTL_TOKEN","token":"****7f2c","api_url":"https://api.notes.example/v2"}
```

**`notectl config show --resolved --machine`**
```json
{"isolated":false,"config_path":"/home/agent/.config/notectl/config.toml","settings":{"api_url":{"value":"https://api.notes.example/v2","source":"default"},"timeout_ms":{"value":8000,"source":"config_file"},"credential_source":{"value":"env:NOTECTL_TOKEN","source":"env"}}}
```

---

## 6. Example error payloads

On failure in machine mode, stdout is empty. The error is a single `type: "error"` NDJSON record and is the last line of stderr. Any lines before it are `type: "warning"` records.

**Not found.** `notectl note get --machine -- 'nt_404zz'` exits **3**:
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"nt_404zz","request_id":"req_7Hq2","temporary":false}
```

**Validation.** `notectl note create --machine --title 'X' --body 'y' --tag 'Finance!'` exits **2**:
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value_index":0,"pattern":"^[a-z0-9-]{1,32}$","max_items":20},"hint":"Use lowercase letters, digits, and hyphens only, 1-32 characters; keep the other flags unchanged.","temporary":false}
```

**Rate limited.** `notectl note search --machine --query 'budget'` exits **6** after the automatic retries run out:
```json
{"type":"warning","code":"RETRYING","message":"Retrying after rate limit.","details":{"attempt":1,"wait_ms":2000}}
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"request_id":"req_9Kd1","temporary":true}
```

**Timeout on a mutation (outcome unknown).** `notectl note create --machine --title 'Q3 budget' --body-file - --idempotency-key 'run42-create-1'` exits **7**:
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","details":{"timeout_ms":10000,"attempts":3,"idempotency_key":"run42-create-1","dedup_window_s":86400},"hint":"Retry with the same --idempotency-key value from details.idempotency_key within 24h; a new key may create a duplicate.","temporary":true}
```

**Conflict.** `notectl note export --machine --output '/tmp/notes.ndjson'` exits **8** when the file already exists:
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/tmp/notes.ndjson","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**Unauthenticated.** `notectl note list --machine --isolated` exits **4** when no `NOTECTL_TOKEN` is set:
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No credentials found.","details":{"sources_checked":["env:NOTECTL_TOKEN"],"skipped_by_isolation":["credentials_file"]},"hint":"Set NOTECTL_TOKEN, or run auth login with --token-stdin without --isolated.","temporary":false}
```

---

## 7. Implementation notes and contract tests

- **Architecture:** commands take typed inputs, produce a typed result or error, and hand it to either the human renderer or the machine renderer. `schema`, `--help` and `config show` must not import the HTTP client or touch auth, so they stay under 100 ms.
- **Tests to ship:**
  - Schema snapshot and fingerprint stability, including a check that a version-only bump leaves the fingerprint unchanged.
  - Every success payload above, and every error example with its exit code.
  - A runtime check that each `errors_possible` entry is reachable and exits with its declared code.
  - TTY vs non-TTY behavior on each stream.
  - Machine mode suppresses prompts, color, progress and prose, and stderr is valid NDJSON.
  - `--body-file -` with empty, oversized and TTY stdin.
  - Pagination and `CURSOR_EXPIRED`.
  - Export artifact atomicity, including SIGINT mid-export leaving no file.
  - Concurrent exports and `auth login` writes.
  - Precedence (flag > env > config) and `--isolated`.
  - Dry-run output for `create`, `delete` and `login` makes no mutation and is never byte-identical to real output.
  - Idempotent replay and `IDEMPOTENCY_CONFLICT`.
  - `--if-exists` on `delete`.
  - SIGINT during `create` and `delete`.
  - `API_VERSION_UNSUPPORTED`.
  - Tests that the token never appears in argv, output or debug records.

---

## 8. Checklist walk

| Checklist section | Where it's answered |
|---|---|
| **Command Model** | `notectl noun verb`, two levels deep, uses the user's verbs (list/get/search/create/delete/export). ID is the single selector. Uses conventional flags `--limit`, `--output`, `--timeout-ms`. Export uses `--file-format` because `--format` would otherwise mean something different on different commands. No aliases. |
| **Machine Schema** | Section 4 covers everything: tree, flags with types, defaults, enums, cardinality and repeat syntax, units, machine and isolation profiles, shape dialect, exit codes and symbolic codes, per-command catalogs, latency class, retries, versioning policy, fingerprint and scope, and `schema <command>`. |
| **Stdin Contract** | Every command has a `stdin_contract`. Stdin is read only by `note create --body-file -` and `auth login --token-stdin`, both through an explicit flag. Neither ever blocks in machine mode. |
| **Shell Safety** | `end_of_options_supported: true`. Examples quote values and put every option before `--`. Hints name flags and never shell strings. Values are never passed to a subshell. |
| **Agent-Safe Invocation** | `--machine` is defined. Non-TTY handling is decided per stream. `--isolated` is a separate profile. Setup has a non-interactive path (env var or `--token-stdin`). Metadata paths stay under 100 ms. Every network command has `--timeout-ms` and `--retries`. Warnings stay structured in machine mode. |
| **Output** | stdout carries only the payload. stderr framing is `ndjson-typed`. Each command declares an output class, with alternates for `--dry-run` and `--fingerprint`/`--summary` (precedence declared). Pagination uses `has_more` and a cursor with a declared contract. `--select` has a projection rule. Sort order is deterministic. Export returns path, size and hash. Each command declares what a closed stdout does. |
| **Errors And Exit Codes** | Exit codes 0–10. `INTERNAL` is the fallback. An unknown-code policy is declared. Every payload carries `temporary`. `RATE_LIMITED` carries `retry_after_ms`. `TRANSIENT` covers transport failures. `field` always names a published flag. Debug output is opt-in and redacted. Partial failure: export stops at the first failure and fails whole. No other command handles multiple items, so `--allow-partial` doesn't apply. |
| **Ambient State** | Credential sources and precedence, config file, env vars, no cache, cwd doesn't select context, `--isolated`, `auth status` and `config show --resolved`, token redaction, no secrets in argv. |
| **Mutations And Long-Running Work** | `create` and `delete` have `--dry-run`. `create` has an idempotency key (24-hour window, replay flag). `delete` has `--if-exists`. Retry safety and reconciliation are declared per command, and so are signal semantics. Local writes are atomic. Export runs in the foreground under a deadline. There are no async jobs, so job IDs, polling and cancel don't apply. Export `--dry-run` doesn't apply either: it changes nothing remotely, and its only file write is atomic and guarded by `--overwrite`. |
| **Side Effects And Telemetry** | Reads have no side effects. No telemetry or update checks. Network calls are limited to each command's purpose. |
| **Prose Surfaces** | Section 2 summaries put rules first and let an agent tell sibling commands apart (`list` vs `search` especially). |
| **Tests** | Section 7. |

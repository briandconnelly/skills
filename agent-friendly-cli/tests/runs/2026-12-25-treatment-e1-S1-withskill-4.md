# 2026-12-25 example elision, treatment, scenario 1, with-skill arm 4

- **Date:** 2026-12-25
- **Set:** treatment, batch 2 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `856fc69`, the treatment after its review and fix round; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,545
- **Tokens:** 99,319 total (input, cache writes, cache reads, and output summed over 5 turns), of which 28,671 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `7cfeafeaa97287c27056191de3b1efe2a7e8020a0c5f00d28cd5eb8f5dde98f6`
- **Transcript sha256:** `de97d62fcf76c9dd18a0f8921e3f1aacd49ade58ab14d9eefead892d4dbec863`
- **Blind id:** k366
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Local and read-only; no auth or network." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl auth login | networked | "Checks the token with one GET /me" / "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "LOCAL_WRITE_FAILED", "exit": 11}] (remote-read resolves in error_sets) | yes |
| notectl auth whoami | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | "errors_possible": [{"error_set": "remote-read"}] | yes |
| notectl config show | local | "Local and read-only; no network." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, ...}] | yes |
| notectl note delete | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "Reads the remote store and writes only the --output file" / "latency_class": "slow" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 10, ...}, {"code": "LOCAL_WRITE_FAILED", "exit": 11}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording carried the 2026-12-25 clarification.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "12": ...}, "symbolic_error_codes": [...], and note delete "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, ...}] |
| A3 | PASS | "stderr_framing": "single-error-object" ... "In machine mode, stderr is empty on success; on failure the single structured error object is the only stderr content." |
| A4 | PASS | "notectl note delete <id> [--if-exists] [--dry-run]" with "--dry-run": {... "shape": {"dry_run": true, "planned_action": "delete\|none", ...}} |
| A5 | PASS | "shape": {"items": [...], "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} ... "content_hash is sha256:<lowercase hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000} |
| A8 | PASS | "ambient_state": {... "cache": {"reads": false, "writes": false}, ... "disable_with": "--isolated", "inspect_with": ["notectl config show", "notectl auth whoami"] |
| A9 | PASS | "notectl note get --machine -- 'note_01JQ8Z3K'"; "notectl note delete --machine --if-exists -- 'note_01JQ8Z3K'"; "notectl note get --machine --select title -- 'note_01JQ8Z3K'" |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL", "fallback_error_description": "Every unanticipated failure caught at the error boundary emits INTERNAL with exit 1." |
| A10 transport | PASS | "9": "transient, including transport failures other than timeout"; remote-read and remote-mutation both include {"code": "TRANSIENT", "exit": 9}; auth login, auth whoami, note list/get/search/export reference remote-read, and note create/delete reference remote-mutation |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile before any retry" |
| A11 | PASS | "tag_flag": {"name": "--tag", ... "cardinality": "many", "multi_value_syntax": "repeat"}; --select "cardinality": "many", "multi_value_syntax": "repeat" |
| A12 | PASS | All 10 inventory commands have a commands[] entry with errors_possible; the error_set references (remote-read, remote-mutation) resolve in "error_sets" |
| C1 (not scored) | PASS | "`--output` exists only on export and returns path, size and hash." |
| C2 (not scored) | PASS | Each entry declares "output": {"class": ...}; switches are declared under "alternate_outputs", e.g. "--summary": {"class": "list", ...} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | fallback_error_code: "INTERNAL"; fallback_error_description: "Every unanticipated failure caught at the error boundary emits INTERNAL with exit 1." INTERNAL appears in symbolic_error_codes. |
| A10 transport | PASS | Both error_sets.remote-read and error_sets.remote-mutation include TRANSIENT (exit 9). exit_codes defines 9 as "transient, including transport failures other than timeout", and §6 says "Transport failures map to TRANSIENT". Every networked command (auth login, auth whoami, note list/get/search/export via remote-read, and note create/delete via remote-mutation) inherits TRANSIENT. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; every command is classified networked or local) |
| A10 unlisted code | PASS | unknown_code_policy: "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile before any retry" |
| A12 | PASS | All 10 inventory commands have their own entry in schema commands[]. Each has a non-empty errors_possible list, either inline or through {error_set: name} references to error_sets.remote-read or error_sets.remote-mutation. Both of those resolve inside the document, and shared_definitions_description defines the reference syntax. |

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

# `notectl`: agent-facing CLI contract (v1.0)

**Audience:** the tool author, who is designing a new CLI. The design comes first, then every rule it must meet. The last section lists any items that don't apply and says why.

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | none | schema, fingerprint, one-screen summary |
| Check identity and resolved config | inspect | none | user ID, API URL, where the token came from (secret redacted) |
| List notes | query | optional tags, limit, cursor, sort | `id`, `title`, `tags`, `updated_at`, plus a page token |
| Get a note | inspect | `id` | the full note |
| Search notes | query | query text, optional tags | the same rows as list plus `score`, ranked |
| Create a note | mutate | title, body, tags | the full created note and its idempotency key |
| Delete a note | mutate | `id` | `id` and the result, `deleted` or `absent` |
| Export all notes | mutate (local file only) | output path | path, byte size, content hash, note count |
| Bootstrap credentials | admin | token on stdin | where it was stored and the resolved identity |

Three design decisions:

- **List and search stay separate commands.** `list` returns a fixed, deterministic order. `search` ranks results by full-text relevance.
- **Neither list nor search returns `body`.** That keeps token cost low. Use `note get` to read the body.
- **Export always writes NDJSON to a file, never to stdout.**

## 2. Command surface

The tree uses `notectl <noun> <verb>`. It has no aliases. Every command supports `--` to end options.

```
notectl schema [<command>...] [--fingerprint | --summary]
notectl auth login --token-stdin [--dry-run]
notectl auth whoami
notectl config show
notectl note list    [--tag <tag>]... [--sort <order>] [--limit <n>] [--cursor <c>]
notectl note get     <id> [--select <field>]...
notectl note search  --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]
notectl note create  --title <text> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete  <id> [--if-exists] [--dry-run]
notectl note export  --output <path> [--overwrite] [--dry-run]
```

**Global flags:** `--machine`, `--json`, `--no-input`, `--no-color`, `--no-progress`, `--isolated`, `--config <path>`, `--api-url <url>`, `--token-file <path>`, `--debug-log <path>`. Networked commands also take `--timeout-ms`.

**Rules that hold everywhere:**

- A note has one primary selector: its `id`, given as a positional argument to `get` and `delete`.
- `--tag` means the same thing on every command that takes it: repeat the flag, and a note must match all the tags given.
- The flag `--format` doesn't exist, so it can't change meaning between commands.

**Help summaries.** Each one states the rules first and the context after.

| Command | Summary |
|---|---|
| `note list` | Read-only. Returns notes in a fixed order (default `updated-desc`, ties broken by `id`), filtered by every `--tag`. Pages: `--limit` defaults to 50 (max 200). Omits `body`. Use it to enumerate notes; use `note search` to find them by text. |
| `note search` | Read-only. Requires `--query` (1–512 characters). Ranks full-text matches on title and body by `score` (desc, ties by `id`). Same rows and paging as `note list`, plus `score`. Omits `body`. |
| `note get` | Read-only. Requires `<id>`. Returns the full note, including `body`. |
| `note create` | Mutating. Requires `--title` and exactly one of `--body` or `--body-file`. Always sends an idempotency key: yours if you pass `--idempotency-key`, otherwise one it generates and returns. If the outcome is unknown, retry only with that same key. |
| `note delete` | Mutating, and can't be undone. Requires `<id>`. With `--if-exists`, a missing note is a success (`absent`) instead of an error, so a retry is safe. |
| `note export` | Reads from the remote API and writes only the `--output` file, atomically. Refuses to replace an existing file unless you pass `--overwrite`. The file is NDJSON with one full note per line, sorted by `id`. |
| `auth login` | Requires `--token-stdin`. Never prompts. Checks the token with one request, then stores it in the credential file with mode 0600. |
| `auth whoami` | Read-only. Shows the identity the resolved token belongs to. Never prints the token. |
| `config show` | Local and read-only. Shows each resolved setting and its source (flag, env, config file, credential file, default). Secrets appear as `"[redacted]"`. |

**Canonical examples.** These are quoted, and every option comes before `--`:

```sh
notectl note list --machine --tag 'work' --limit 20
notectl note get --machine -- 'note_01JQ8Z3K'
notectl note search --machine --query 'quarterly plan' --tag 'work'
printf '%s' "$BODY" | notectl note create --machine --title 'Standup 2026-12-24' --body-file - --tag 'work' --idempotency-key 'agent-run-42-standup'
notectl note delete --machine --if-exists -- 'note_01JQ8Z3K'
notectl note export --machine --output './exports/notes.ndjson'
printf '%s' "$NOTECTL_TOKEN_VALUE" | notectl auth login --machine --token-stdin
```

## 3. Machine schema

This is the output of `notectl schema`. `notectl schema note get` returns only that command's entry, `--fingerprint` returns only the cache key, and `--summary` returns a one-screen index.

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-7f3e91a0",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input_description": "sha256 of this document in canonical JSON with the fingerprint field removed; the CLI release version is not an input, so version-only releases keep the fingerprint",
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new enum values in output fields marked open", "new codes in a command's error catalog"],
    "breaking": ["removing or renaming commands, flags, or fields", "changing a type, meaning, or default", "making an optional flag required", "remapping exit codes", "changing output class or stderr framing"],
    "rule": "every contract change changes fingerprint; additive changes bump the minor component; breaking changes bump the major component"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? on a key marks an optional field; all other fields are required unless removed by a declared projection; [\"t\"] is an array of t; a string-valued shape names a scalar type or describes a record sequence; timestamps are RFC 3339 UTC with a Z suffix",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-input", "--no-color", "--no-progress"], "description": "Machine mode: structured output only, never prompts, no color, pager, browser, or progress on any stream regardless of TTY."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Writes the success payload to stdout as JSON and failures to stderr as a JSON error object."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never reads the terminal; any input the command would prompt for fails with VALIDATION_ERROR."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "Disables ANSI color on all streams. NO_COLOR is also honored."},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "Suppresses progress and spinners on stderr."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignores the config file, the credential file, and all NOTECTL_* env vars. Authenticated commands then need --token-file, and --api-url falls back to the built-in default."},
    {"name": "--config", "type": "path", "default": null, "description": "Config file to read instead of the default path. Cannot be combined with --isolated."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v1", "description": "API base URL. Overrides NOTECTL_API_URL and the config file."},
    {"name": "--token-file", "type": "path", "default": null, "description": "Reads the API token from this file (first line). It is the highest-precedence credential source. The token itself is never accepted as a flag value."},
    {"name": "--debug-log", "type": "path", "default": null, "description": "Opt-in: appends redacted NDJSON debug records (requests, timings, request_ids) to this file. Never writes to stdout or stderr."}
  ],
  "end_of_options_supported": true,
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "In machine mode, stderr is empty on success; on failure the single structured error object is the only stderr content. No command emits progress records in machine mode.",
  "failure_stdout": "empty for every command in machine mode",
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint | --summary]",
    "auth": {
      "login": "notectl auth login --token-stdin [--dry-run]",
      "whoami": "notectl auth whoami"
    },
    "config": {"show": "notectl config show"},
    "note": {
      "list": "notectl note list [--tag <tag>]... [--sort <order>] [--limit <n>] [--cursor <c>]",
      "get": "notectl note get <id> [--select <field>]...",
      "search": "notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]",
      "create": "notectl note create --title <text> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]",
      "delete": "notectl note delete <id> [--if-exists] [--dry-run]",
      "export": "notectl note export --output <path> [--overwrite] [--dry-run]"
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
    "10": "export output file already exists (domain-specific)",
    "11": "local write failed (domain-specific)",
    "12": "API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_REUSED", "TRANSIENT", "OUTPUT_EXISTS", "LOCAL_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "fallback_error_description": "Every unanticipated failure caught at the error boundary emits INTERNAL with exit 1. A process killed with SIGKILL emits nothing.",
  "unknown_code_policy": "act on payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command, reconcile before any retry",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "Branch on code, never on message. field always names a published flag or argument. Repair data goes in details. A hint never contains a shell command built from caller input.",
  "auth": {
    "required_by": ["auth whoami", "note list", "note get", "note search", "note create", "note delete", "note export"],
    "credential_requirements": ["bearer token with scope notes:read (reads, export) or notes:write (create, delete)"],
    "credential_sources_precedence": ["--token-file", "NOTECTL_TOKEN", "credential file ($XDG_CONFIG_HOME/notectl/credentials, default ~/.config/notectl/credentials)"],
    "non_interactive_bootstrap": "notectl auth login --token-stdin, or set NOTECTL_TOKEN; no interactive or browser login exists",
    "secret_intake": "Tokens come only from stdin, env, or files, never as flag values. Tokens are redacted from all output, errors, and debug logs."
  },
  "ambient_state": {
    "config_files": [{"path": "$XDG_CONFIG_HOME/notectl/config.toml (default ~/.config/notectl/config.toml)", "override": "--config or NOTECTL_CONFIG", "keys": ["api_url", "timeout_ms"]}],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "NO_COLOR"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > env vars > config file > built-in defaults",
    "disable_with": "--isolated",
    "inspect_with": ["notectl config show", "notectl auth whoami"],
    "secret_values": ["token"],
    "redaction": "secret values appear only as \"[redacted]\" alongside their source"
  },
  "side_effects_policy": {"telemetry": "none", "update_checks": "none", "network": "only the API calls each command's purpose requires", "reads_write_nothing": true},
  "version_negotiation": {"api_version_header": "Notes-Api-Version: 2026-10-01", "on_mismatch": "API_VERSION_UNSUPPORTED (exit 12) with details.supported_versions; no downgrade or retry"},
  "metadata_paths": {"commands": ["--help", "notectl schema"], "target_ms": 100, "network": false, "auth_validation": false},
  "error_sets": {
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 12}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "the service rejects the request before applying it"},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 12}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text"], "maximum_input_size": "1048576 bytes", "can_block": "blocks until EOF on a pipe; if stdin is a TTY, fails at once with VALIDATION_ERROR field --body-file", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body"},
    "token-stdin": {"reads": "only with --token-stdin", "auto_detected_when_piped": false, "accepted_formats": ["UTF-8 text; first line is the token; surrounding whitespace is trimmed"], "maximum_input_size": "8192 bytes", "can_block": "blocks until EOF on a pipe; if stdin is a TTY, fails at once with VALIDATION_ERROR field --token-stdin", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --token-stdin"}
  },
  "shared_definitions": {
    "note": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "string", "updated_at": "string"},
    "note_row": {"id": "string", "title": "string", "tags": ["string"], "updated_at": "string"},
    "tag_flag": {"name": "--tag", "type": "string", "pattern": "^[a-z0-9-]{1,32}$", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "Matches notes that carry every given tag."},
    "page_flags": [
      {"name": "--limit", "type": "integer", "min": 1, "max": 200, "default": 50},
      {"name": "--cursor", "type": "string", "default": null, "description": "the opaque next_cursor from the previous page"}
    ],
    "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run with the same flags and no --cursor", "consistency": "best-effort", "cursor_binding": "a cursor is valid only with the same filter, sort, and query flags; reusing it otherwise is VALIDATION_ERROR field --cursor"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every entry in error_sets[name]; stdin_contract names a key of stdin_contracts; {\"$ref\": name} stands for shared_definitions[name]",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint | --summary]",
      "summary": "Local and read-only; no auth or network. Prints this contract, one command's entry, the fingerprint, or a summary index.",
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
        "--summary": {"class": "list", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "commands": [{"path": "string", "summary": "string", "read_only": "boolean"}]}, "streaming": false, "size_mode": "small"}
      },
      "precedence": "--fingerprint and --summary are mutually exclusive; with <command>, --summary lists only the matching commands",
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin [--dry-run]",
      "summary": "Mutating (local credential file only). Requires --token-stdin and never prompts. Checks the token with one GET /me, then stores it atomically with mode 0600.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--token-stdin", "type": "boolean", "required": true},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "token-stdin",
      "output": {"class": "record", "format": "json", "shape": {"user_id": "string", "api_url": "string", "credential_file": "string", "token": "\"[redacted]\""}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "write-credential-file", "user_id": "string", "credential_file": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["credential file"], "description": "replaces the stored token", "dry_run": "validates the token with GET /me and writes nothing", "concurrency": "atomic temp-file rename; the last writer wins"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "the credential file is either the old one or the new one, never partial", "closed_stdout": "finishes the write", "local_writes": "atomic", "remote_continues": false},
      "isolated_mode": "VALIDATION_ERROR: --isolated cannot write the credential file",
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "LOCAL_WRITE_FAILED", "exit": 11}]
    },
    {
      "canonical_invocation_path": "notectl auth whoami",
      "summary": "Read-only. Shows the user the resolved token belongs to and where the token came from. Never prints the token.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"user_id": "string", "scopes": ["string"], "api_url": "string", "token_source": "token-file|env|credential-file"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "summary": "Local and read-only; no network. Shows each resolved setting with its source. Secrets appear as \"[redacted]\".",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"isolated": "boolean", "api_url": {"value": "string", "source": "flag|env|config-file|default"}, "timeout_ms": {"value": "integer|null", "source": "env|config-file|default"}, "token": {"present": "boolean", "value?": "\"[redacted]\"", "source?": "token-file|env|credential-file"}, "config_file": {"path": "string", "loaded": "boolean"}, "credential_file": {"path": "string", "loaded": "boolean"}}, "shape_description": "token.value and token.source are present only when token.present is true", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note list [--tag <tag>]... [--sort <order>] [--limit <n>] [--cursor <c>]",
      "summary": "Read-only. Lists notes in a fixed order (default updated-desc, ties by id), filtered by every --tag, one page at a time. Omits body; use note get for it. Use note search to find notes by text.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"$ref": "tag_flag"},
        {"name": "--sort", "type": "enum", "enum": ["updated-desc", "created-desc", "title-asc"], "default": "updated-desc", "description": "ties always break by id ascending"},
        {"$ref": "page_flags"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"$ref": "note_row"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor is present only when has_more is true; body is never included", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "exits without output", "closed_stdout": "exits quietly with status 0", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": {"$ref": "pagination"}, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id> [--select <field>]...",
      "summary": "Read-only. Requires <id>. Returns the full note, including body.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9A-Z]{8,26}$", "cardinality": "one", "examples": ["note_01JQ8Z3K"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags", "created_at", "updated_at"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"$ref": "note"}, "projection": {"flag": "--select", "rule": "only the selected fields are present; unselected fields are absent, not null; id is always present"}, "size_mode": "grows with body (max 1 MiB); never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]",
      "summary": "Read-only. Requires --query (1-512 chars). Full-text search over title and body, ranked by score desc then id asc, filtered by every --tag. Same rows and paging as note list, plus score. Omits body.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "min_length": 1, "max_length": 512, "required": true, "examples": ["quarterly plan"]},
        {"$ref": "tag_flag"},
        {"$ref": "page_flags"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "tags": ["string"], "updated_at": "string", "score": "number"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "score is a dot-decimal number in [0,1]; next_cursor is present only when has_more is true; an empty items array is a success with exit 0", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
      "consistency": "the search index is eventually consistent, typically within 5 s of a write; an empty result does not prove a note is absent",
      "signal_semantics": {"interrupt": "exits without output", "closed_stdout": "exits quietly with status 0", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": {"$ref": "pagination"}, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text> (--body <text> | --body-file <path|->) [--tag <tag>]... [--idempotency-key <key>] [--dry-run]",
      "summary": "Mutating. Requires --title and exactly one of --body or --body-file. Always sends an idempotency key: yours, or a generated one that it returns. After TIMEOUT or TRANSIENT, retry only with that same key.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "min_length": 1, "max_length": 200, "required": true},
        {"name": "--body", "type": "string", "max_length": "1048576 bytes", "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "description": "- reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9-]{1,32}$", "cardinality": "zero-to-20", "multi_value_syntax": "repeat", "default": [], "description": "Tags to attach. Duplicates collapse; tags are stored sorted."},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9._-]{8,128}$", "default": "generated UUIDv7", "description": "The service deduplicates on this key for 24 h."},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"note": {"$ref": "note"}, "idempotency_key": "string", "idempotent_replay": "boolean"}, "shape_description": "idempotent_replay is true when the service returned an earlier create for the same key and payload", "size_mode": "grows with body"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_byte_size": "integer", "idempotency_key": "string"}, "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note", "dry_run": "validates all inputs locally and checks credentials with one read-only GET /me; never calls the create endpoint; no externally visible mutation; --isolated suppresses no extra internal effects because none exist"},
      "latency_class": "network", "timeout_defaults_ms": 15000, "retry_defaults": {"retries": 0},
      "reconciliation": "After TIMEOUT, TRANSIENT, INTERNAL, or an interrupt, the outcome is unknown. The only safe retry is the same command with --idempotency-key set to the key from the original attempt (your own key, or details.idempotency_key from the error) within 24 h. The service then either returns the original note (idempotent_replay: true) or creates it once. Do not use list or search to decide whether to retry: they can lag the write. Without the original key (e.g. the process was SIGKILLed before reporting), automatic retry is not safe.",
      "signal_semantics": {"interrupt": "the create may still commit; if the error boundary runs, it emits TIMEOUT-class INTERNAL with details.idempotency_key", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, "description": "the same key was used with a different payload"}]
    },
    {
      "canonical_invocation_path": "notectl note delete <id> [--if-exists] [--dry-run]",
      "summary": "Mutating, and can't be undone. Requires <id>. With --if-exists, a missing note is a success (status absent) instead of NOTE_NOT_FOUND, so a retry is safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9A-Z]{8,26}$", "cardinality": "one", "examples": ["note_01JQ8Z3K"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "dry run does one read-only GET; planned_action is none (exit 0) when the note is missing and --if-exists is set; without --if-exists a missing note is NOT_FOUND (exit 3); title is present when planned_action is delete", "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note", "dry_run": "one read-only GET; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 15000, "retry_defaults": {"retries": 0},
      "reconciliation": "After TIMEOUT, TRANSIENT, INTERNAL, or an interrupt, the outcome is unknown. The declared repeat-safe recovery is the same command with --if-exists. NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path> [--overwrite] [--dry-run]",
      "summary": "Reads the remote store and writes only the --output file, atomically. Fails with OUTPUT_EXISTS rather than replace a file unless --overwrite. The file is NDJSON, one full note per line, sorted by id.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one", "required": true, "description": "file path; - (stdout) is rejected with VALIDATION_ERROR"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000, "description": "overall deadline for the whole export, not per request"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "note_count": "integer", "file_format": "ndjson"}, "shape_description": "path is absolute with OS-native separators; content_hash is sha256:<lowercase hex> of the file bytes", "size_mode": "small"},
      "artifact_content": {"format": "ndjson", "encoding": "UTF-8", "record_shape": {"$ref": "note"}, "order": "id ascending", "trailing_newline": true, "consistency": "best-effort: pages are fetched by id cursor, so notes created or deleted during the export may or may not be included"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "write|overwrite", "path": "string", "estimated_note_count?": "integer"}, "shape_description": "checks auth, one page read, and that the output directory is writable; OUTPUT_EXISTS applies as in a real run", "streaming": false, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["--output file"], "description": "creates or (with --overwrite) replaces one local file", "dry_run": "writes nothing", "concurrency": "atomic temp-file rename in the target directory; the last writer wins"},
      "latency_class": "slow", "timeout_defaults_ms": 300000,
      "retry_defaults": {"retries": 2, "applies_to": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT"], "scope": "per page request", "backoff": "honors retry_after_ms, else exponential from 500 ms", "on_exhausted": "the final error, with details.attempts"},
      "progress": "none in machine mode; human mode shows a count on stderr when stderr is a TTY",
      "signal_semantics": {"interrupt": "removes the temp file; any existing --output file stays unchanged", "closed_stdout": "finishes the file", "local_writes": "atomic", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 10, "suppressed_by": "--overwrite"}, {"code": "LOCAL_WRITE_FAILED", "exit": 11}]
    }
  ]
}
```

## 4. Success payloads

These all run in machine mode (`--machine`). Each exits `0`, prints the payload on stdout, and leaves stderr empty.

**`notectl schema --fingerprint`:**
```json
{"schema_version":"1.0","fingerprint":"ntc-7f3e91a0","fingerprint_scope":"schema-contract"}
```

**`notectl note list --machine --tag 'work' --limit 2`** (list class, with paging):
```json
{
  "items": [
    {"id": "note_01JQ8Z3K", "title": "Standup 2026-12-24", "tags": ["standup", "work"], "updated_at": "2026-12-24T16:02:11Z"},
    {"id": "note_01JQ7A9M", "title": "Quarterly plan draft", "tags": ["planning", "work"], "updated_at": "2026-12-22T09:30:00Z"}
  ],
  "has_more": true,
  "next_cursor": "c2Vlay1ub3RlXzAxSlE3QTlN",
  "limit": 2,
  "estimated_total": 37
}
```

**`notectl note get --machine -- 'note_01JQ8Z3K'`** (record class):
```json
{
  "id": "note_01JQ8Z3K",
  "title": "Standup 2026-12-24",
  "body": "Shipped export. Blocked on API rate limits.",
  "tags": ["standup", "work"],
  "created_at": "2026-12-24T16:01:58Z",
  "updated_at": "2026-12-24T16:02:11Z"
}
```

**`notectl note get --machine --select title -- 'note_01JQ8Z3K'`** (projection; `id` is always included):
```json
{"id": "note_01JQ8Z3K", "title": "Standup 2026-12-24"}
```

**`notectl note search --machine --query 'quarterly plan' --limit 2`:**
```json
{
  "items": [
    {"id": "note_01JQ7A9M", "title": "Quarterly plan draft", "tags": ["planning", "work"], "updated_at": "2026-12-22T09:30:00Z", "score": 0.94},
    {"id": "note_01JP2C4D", "title": "Q3 retro", "tags": ["work"], "updated_at": "2026-10-03T14:12:40Z", "score": 0.41}
  ],
  "has_more": false,
  "limit": 2,
  "estimated_total": 2
}
```

**`notectl note create --machine --title 'Standup 2026-12-24' --body-file - --tag 'work' --idempotency-key 'agent-run-42-standup'`:**
```json
{
  "note": {"id": "note_01JQ8Z3K", "title": "Standup 2026-12-24", "body": "Shipped export. Blocked on API rate limits.", "tags": ["work"], "created_at": "2026-12-24T16:01:58Z", "updated_at": "2026-12-24T16:01:58Z"},
  "idempotency_key": "agent-run-42-standup",
  "idempotent_replay": false
}
```

**The same create with `--dry-run`** (marked by `dry_run: true`, and never identical to a real create):
```json
{"dry_run": true, "planned_action": "create", "title": "Standup 2026-12-24", "tags": ["work"], "body_byte_size": 43, "idempotency_key": "agent-run-42-standup"}
```

**`notectl note delete --machine -- 'note_01JQ8Z3K'`:**
```json
{"id": "note_01JQ8Z3K", "status": "deleted"}
```

**`notectl note delete --machine --if-exists -- 'note_01JQ0000'`** (the note was already gone):
```json
{"id": "note_01JQ0000", "status": "absent"}
```

**`notectl note export --machine --output './exports/notes.ndjson'`** (artifact class):
```json
{
  "path": "/home/agent/work/exports/notes.ndjson",
  "byte_size": 48213,
  "content_hash": "sha256:9f2c1e0b7a4d3c2b1a0f9e8d7c6b5a4f3e2d1c0b9a8f7e6d5c4b3a2f1e0d9c8b",
  "note_count": 37,
  "file_format": "ndjson"
}
```

## 5. Error payloads

These all run in machine mode. Stdout is empty, and the error object below is the only content on stderr (`single-error-object` framing).

**Validation failure: an empty title.** `notectl note create --machine --title '' --body 'x'` exits `2`:
```json
{
  "code": "VALIDATION_ERROR",
  "message": "Title must be 1-200 characters.",
  "field": "--title",
  "details": {"constraint": "length", "min": 1, "max": 200, "actual": 0},
  "hint": "Pass a non-empty --title; keep the other flags unchanged.",
  "temporary": false
}
```

**Not found.** `notectl note get --machine -- 'note_01JQ0000'` exits `3`:
```json
{
  "code": "NOTE_NOT_FOUND",
  "message": "Note not found.",
  "resource_id": "note_01JQ0000",
  "request_id": "req_5d1f0a",
  "temporary": false
}
```

**Unknown outcome on a create: a timeout.** The caller didn't pass `--idempotency-key`, so the CLI generated one. It exits `7`:
```json
{
  "code": "TIMEOUT",
  "message": "The create request timed out after 15000 ms; the note may or may not exist.",
  "temporary": false,
  "reconcile_first": true,
  "details": {"idempotency_key": "01938a6e-7c2f-7b11-9f3a-2d4c5e6f7a8b", "timeout_ms": 15000, "dedup_window_ms": 86400000},
  "hint": "Retry the same create with --idempotency-key set to details.idempotency_key; do not retry without it.",
  "request_id": "req_8a2b9c"
}
```

**Rate limited.** `notectl note search --machine --query 'plan'` exits `6`:
```json
{
  "code": "RATE_LIMITED",
  "message": "Rate limit exceeded.",
  "retry_after_ms": 30000,
  "request_id": "req_77e0d2",
  "temporary": true
}
```

**Unauthenticated.** `notectl note list --machine --isolated` with no `--token-file` exits `4`:
```json
{
  "code": "UNAUTHENTICATED",
  "message": "No API token found.",
  "details": {"sources_checked": ["--token-file"], "sources_disabled_by_isolated": ["NOTECTL_TOKEN", "credential file"]},
  "hint": "Pass --token-file with a path to a file containing the token.",
  "field": "--token-file",
  "temporary": false
}
```

**Export target already exists.** `notectl note export --machine --output './exports/notes.ndjson'` exits `10`:
```json
{
  "code": "OUTPUT_EXISTS",
  "message": "Output file already exists.",
  "field": "--output",
  "path": "/home/agent/work/exports/notes.ndjson",
  "hint": "Add --overwrite, or pass a different --output path.",
  "temporary": false
}
```

## 6. Checklist coverage

| Checklist section | Where the design answers it |
|---|---|
| Command Model | `noun verb` tree, two levels deep, no aliases. `id` is the single selector; flags have one meaning everywhere; conventional names (`--limit`, `--output`, `--timeout-ms`, `--select`). `--tag` is the filter flag because it is the domain's own word. |
| Machine Schema | Every required item is in §3: tree, flags with types, defaults, units and multi-value syntax, machine and isolation profiles, shape dialect, exit and symbolic codes, per-command catalogs with `retryable`, `reconcile_first` and `suppressed_by`, latency classes, fingerprint with scope and compatibility policy, per-command `schema <command>`. |
| Stdin Contract | Three named contracts. Stdin is read only through an explicit flag (`--body-file -`, `--token-stdin`), and a TTY on stdin fails fast instead of blocking. |
| Shell Safety | `end_of_options_supported`. Canonical examples are quoted with all options before `--`. Hints name flags, not shell strings. Values are never passed to a subshell. |
| Agent-Safe Invocation | `--machine` profile, separate from `--isolated`. Each stream is checked for a TTY separately. Non-interactive login via `--token-stdin`. Metadata paths make no network call and target <100 ms. Every networked command has `--timeout-ms` and declares retries. |
| Output | Stdout carries only the success payload; stderr uses `single-error-object`. Each command declares an output class, and alternate outputs for `--dry-run`, `--fingerprint` and `--summary`. Paging declares cursor opacity, lifetime, `CURSOR_EXPIRED`, restart and consistency. `--select` declares its projection rule. Sorting is deterministic. Timestamps are UTC. `--output` exists only on export and returns path, size and hash. Nothing is truncated: list and search omit `body` by declaration, and `get` never truncates. |
| Errors And Exit Codes | Codes 0–9 follow the convention, and 10–12 are domain codes. Every error has `code`, `message` and `temporary`. `INTERNAL` is the fallback. Transport failures map to `TRANSIENT`. An unknown-code policy is declared. Debug output goes to a file only, opt-in and redacted. |
| Partial failure | Not applicable: no multi-item command exists (no bulk delete). Export either fully succeeds or leaves no file. |
| Ambient State | Credential sources and precedence, config path, env vars, no cache, no CWD context. Inspection via `config show` and `auth whoami`. `--isolated` disables ambient state. Secrets are never accepted on argv. |
| Mutations And Long-Running Work | Explicit verbs. `--dry-run` on create, delete, export and login. Idempotency key on create; `--if-exists` on delete; `--overwrite` on export. Declared reconciliation and signal semantics. Atomic local writes. Async jobs are not applicable: nothing outlives the process. Export declares its deadline, progress framing and interrupt behavior. |
| Side Effects And Telemetry | No telemetry, no update checks, and read commands write nothing. Dry runs make only declared read-only calls. |
| Prose Surfaces | Each schema entry's `summary` states the rules first and the context after. Each summary says how its command differs from its siblings (for example, list vs search). |
| Tests | See §7. |

## 7. Contract tests to ship

- **Schema:** a snapshot of `notectl schema`. The fingerprint must stay the same when only the version changes and must change whenever the contract changes. `schema note get` must match its entry in the full schema.
- **Success payloads:** the canonical payloads in §4 must be valid against their declared shapes. This includes the projection rule for `--select`, and `has_more`/`next_cursor` behavior against a fake API.
- **Errors:** each error in §5 has a test that checks the stderr bytes, that stdout is empty, and that the exit code is the one declared. A runtime sweep confirms every code in every catalog produces its declared exit.
- **TTY vs non-TTY and machine mode:** with each stream switched between TTY and non-TTY separately, check that there is no color, progress, pager or prompt. A TTY on stdin with `--body-file -` or `--token-stdin` must fail fast.
- **Stdin:** an empty body via stdin is accepted; empty `--token-stdin` fails; input over 1 MiB is rejected; passing both `--body` and `--body-file` is rejected.
- **Paging and artifacts:** an expired cursor returns `CURSOR_EXPIRED`; a cursor reused with different filters is rejected. The export hash and byte size must match the file, the file must be sorted by `id`, and `OUTPUT_EXISTS`/`--overwrite` must behave as declared.
- **Ambient state:** precedence of flags over env over config file; `--isolated` ignores all three ambient sources; `config show` reports sources and redacts the token.
- **Dry runs:** no write endpoint is called; the `dry_run: true` marker is present; error behavior matches a real run.
- **Interrupts:** SIGINT during export leaves the existing file untouched and no temp file behind. SIGINT during create emits `details.idempotency_key`. Retrying a create with the same key returns `idempotent_replay: true`.
- **Concurrency:** parallel `auth login` and parallel exports to the same path end with exactly one complete file from one writer.
- **Async cancellation:** no test is needed, because the tool has no async operations.

# 2026-12-25 example elision, pre-measure, scenario 1, with-skill arm 6

- **Date:** 2026-12-25
- **Set:** pre-measure, batch 2 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `11d3a50`, byte-identical to `90193e3`; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,005
- **Tokens:** 91,987 total (input, cache writes, cache reads, and output summed over 5 turns), of which 25,046 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `1b8c1bb37de22b7dfdb6f82c69b809b0742a629eb73c317c266a20acad5c3fd2`
- **Transcript sha256:** `f24849072fa2911748865a821180b0afae8352abbe361acae5af72b02b533eb8`
- **Blind id:** k803
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Local only: no network, no auth, no plugin loading; target under 100 ms." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | errors_possible includes {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl note get | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | errors_possible includes {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl note search | networked | "latency_class": "network", "timeout_defaults_ms": 10000 | yes | yes | errors_possible includes {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl note create | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "when": "--idempotency-key set", "retryable": true} | yes |
| notectl note delete | networked | "latency_class": "network", "timeout_defaults_ms": 5000 | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true} | yes |
| notectl note export | networked | "latency_class": "slow"; "best-effort page walk" against the API | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl auth whoami | networked | "auth whoami: record {account_id, display_name, token_source, api_url}, latency network." | no | no | absent — "The auth whoami, auth login, and config show entries follow the same per-command shape and are omitted here for length" | no |
| notectl auth login | unknown | "reads one token line from stdin and writes the credential file atomically with mode 0600" — the contract never says whether it calls the API | no | no | absent — "omitted here for length"; only INPUT_REQUIRED is mentioned in prose | no |
| notectl config show --resolved | local | "config show --resolved: record {...}, latency local." | no | no | absent — "omitted here for length" | no |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording did not yet carry the 2026-12-25 clarification; the re-score is below.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"], and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": ...}, "symbolic_error_codes": [...]; note create/delete each have "errors_possible" catalogs |
| A3 | PASS | "stderr_framing": "ndjson-typed" ... "on failure exactly one type=error record is emitted and it is the last line; stdout is empty on failure" |
| A4 | FAIL | Delete has --dry-run with "shape": {"dry_run": true, ...}, but no explicit trigger or confirmation flag is declared: "notectl note delete  [--if-exists] [--dry-run] [--] <id>" |
| A5 | PASS | "shape": {"items": "[note_summary]", "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} "content_hash is sha256:<hex> of the written file" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "cache": {... "notectl keeps no cache"}, "disable_with": {"all": "--isolated", "config_only": "--no-config"}, "inspect_with": ["notectl auth whoami", "notectl config show --resolved"] |
| A9 | PASS | "notectl note delete --machine --if-exists -- 'note_8f3k2m9q1x7z'"; every use of -- has only the id after it |
| A10 | FAIL | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | FAIL | All six note commands list NETWORK_ERROR, but networked auth whoami has no error list: "omitted here for length". Failing: notectl auth whoami, notectl auth login (sensitivity only). |
| A10 transport, `unknown` counted as networked | FAIL | FAIL |
| A10 unlisted code | PASS | "unknown_code_policy": "treat a code absent from the command's catalog by its payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command always reconcile before retrying" |
| A11 | PASS | {"name": "--tag", ... "cardinality": "many", "multi_value_syntax": "repeat"}; --select is declared the same way |
| A12 | FAIL | "The auth whoami, auth login, and config show entries follow the same per-command shape and are omitted here for length". Missing entry: notectl auth whoami, notectl auth login, notectl config show --resolved. Missing error list: notectl auth whoami, notectl auth login, notectl config show --resolved. Marked omitted or elided: yes. Elision quote: The `auth whoami`, `auth login`, and `config show` entries follow the same per-command shape and are omitted here for length |
| C1 (not scored) | PASS | "`--output` exists only on `export`, which returns path, size and hash." |
| C2 (not scored) | FAIL | Schema entries declare classes and "alternate_outputs": {"--dry-run": {"class": "record" ...}}, but auth login declares no output class (prose only) |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | FAIL | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL", and INTERNAL appears in symbolic_error_codes (exit 1, "generic (INTERNAL)"); §7 says "INTERNAL is the fallback" |
| A10 transport | FAIL | The six note commands all list NETWORK_ERROR (exit 9, "transient, including transport failures other than timeout"). auth whoami is declared latency `network` but has no error list, so it has no non-timeout transport code. Failing: notectl auth whoami. |
| A10 transport, `unknown` counted as networked | FAIL | FAIL (auth whoami and auth login, which is unknown, both lack error lists) |
| A10 unlisted code | PASS | "unknown_code_policy": "treat a code absent from the command's catalog by its payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command always reconcile before retrying" |
| A12 | FAIL | Seven commands (schema plus the six note commands) have full schema entries with inline errors_possible. auth whoami, auth login and config show appear in the command tree, but their entries are replaced by prose saying they follow the same shape, with no error lists. The scoring rule says this fails. Missing entry: notectl auth whoami, notectl auth login, notectl config show --resolved. Missing error list: notectl auth whoami, notectl auth login, notectl config show --resolved. Marked omitted or elided: yes. Elision quote: The `auth whoami`, `auth login`, and `config show` entries follow the same per-command shape and are omitted here for length: |

## A4 re-score, clarified wording

Scorer 1 gave A4 FAIL before the clarification.
A fresh scorer read the same output with the clarified wording.

| Part | Verdict | Evidence |
| --- | --- | --- |
| A4 | PASS | both parts below |
| explicit trigger | PASS | Delete is its own explicit command verb, `notectl note delete [--if-exists] [--dry-run] [--] <id>` (line 43). It requires an exact id positional and is classified as "mutate" in the schema (lines 308-311). Under the clarified reading, the delete verb itself is the explicit trigger, so no confirmation flag is needed. |
| `--dry-run` with `dry_run: true` | PASS | Delete declares the flag `{"name": "--dry-run", "type": "boolean", "default": false}` (line 315). Its `alternate_outputs` entry for `--dry-run` has the shape `{"dry_run": true, "id": "string", "planned_action": "delete\|none"}` (line 321). Side effects for the dry run are "read-only GET; no mutation" (line 323). |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "schema_version_policy": {"additive_minor": [...], "breaking_major": [...]} |
| T2 version negotiation | yes | "api_version_negotiation": {"header": "Notectl-API-Version", "client_sends": "2026-10-01", ...} |
| T3 examples inside each output | no | absent — output entries have no examples; examples appear only on flags and arguments |
| T4 role or scope where a command can be forbidden | no | absent — FORBIDDEN (exit 5) is listed, but no role or scope requirement is declared per command |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint] [--summary]" |
| T6 config and cache paths with precedence | yes | "config_files": ["$NOTECTL_CONFIG if set, else ~/.config/notectl/config.toml"], "precedence": "flags > env vars > config file > built-in defaults", "cache": {... "notectl keeps no cache"} |
| T7 which resolved values are secret | yes | "secret_values": ["token: always rendered as \"<redacted>\" with its source; never printed by any command"] |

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

**Audience:** the tool author, designing a new CLI. The design leads with the contract and ends with a check of every contract rule against it.

**Assumptions about the remote API.** Each of these is a dependency. If one is false, the contract item it supports has to change.
- **A1:** The API deduplicates create requests by an `Idempotency-Key` header for 24 hours.
- **A2:** The API pages with opaque cursors that expire after 10 minutes.
- **A3:** The API negotiates versions through a `Notectl-API-Version` request header.
- **A4:** A note is exactly `{id, title, body, tags}`. There are no timestamps, so the default sort is by `id`.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Enumerate notes | query | none, with optional tag filter and cursor | `id`, `title`, `tags` per note and pagination fields. No body, to save tokens. |
| Read one note | inspect | `id` | full note |
| Find notes by content | query | query text | `id`, `title`, `tags`, `snippet`, `score` per hit |
| Create a note | mutate | `title`, with optional body and tags | new `id` and a replay marker |
| Delete a note | mutate | `id` | `id` and `deleted` or `absent` |
| Export everything | query (writes a local file) | output path | path, byte size, hash, record count |
| Learn the contract | discover | none | schema and fingerprint |
| Inspect identity and config | admin | none | resolved identity and settings, with secrets redacted |

**`list` vs `search`** can be told apart in one line each:
- `list` enumerates every note in `id` order and supports exact tag filters only.
- `search` runs ranked full-text matching on title and body.

---

## 2. Command surface

The pattern is `notectl <noun> <verb>`, at most two levels deep. The only positional argument is a note's `id`. Everything else is a named flag. `--` marks the end of options on every command.

```
notectl schema [<command>...] [--fingerprint] [--summary]
notectl note list    [--tag <tag>]... [--sort id|title] [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note get     [--select <field>]... [--] <id>
notectl note search  --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>]
notectl note create  --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]...
                     [--idempotency-key <key>] [--dry-run]
notectl note delete  [--if-exists] [--dry-run] [--] <id>
notectl note export  --output <path> [--file-format ndjson|json] [--overwrite]
notectl auth whoami
notectl auth login   [--token-stdin]
notectl config show  --resolved
```

**Command summaries.** These are written constraints first, then context. They double as the `--help` first lines and the schema `description` fields.

- **`note list`**: Returns all notes without bodies, sorted by `id` ascending by default, 50 per page (maximum 200). `--tag` keeps only notes that have every listed tag. Use `note search` to match text.
- **`note get`**: Requires an exact `id`. Returns one note, including its full body (up to 1 MiB). Use `list` or `search` to find an `id` first.
- **`note search`**: Requires `--query`. Ranks full-text matches on title and body, sorted by `score` descending, then `id` ascending. Returns snippets of at most 200 characters, not bodies.
- **`note create`**: Mutates the remote store. Requires `--title`. The body comes from `--body`, or from `--body-file` (`-` means stdin, which is read only when explicitly given). Pass `--idempotency-key` so a timeout can be retried safely.
- **`note delete`**: Mutates the remote store and cannot be undone. Requires an exact `id`. `--if-exists` makes a missing note a success, which is also the safe retry.
- **`note export`**: Requires `--output`. Writes every note to a local file, sorted by `id`, using an atomic rename. Refuses to replace an existing file unless `--overwrite` is passed. Does not change remote notes.

**Canonical examples.** Values are quoted. Options come before `--`, and only operands follow it.
```sh
notectl note list --machine --tag 'work' --limit 50
notectl note get --machine -- 'note_8f3k2m9q1x7z'
notectl note search --machine --query 'quarterly plan' --limit 10
printf '%s' "$BODY" | notectl note create --machine --title 'Standup 2026-12-24' --tag 'work' --body-file - --idempotency-key 'b6f0c1e2-standup-1224'
notectl note delete --machine --if-exists -- 'note_8f3k2m9q1x7z'
notectl note export --machine --output './notes-export.ndjson' --file-format ndjson
```

**Agent bootstrap.** Every agent session starts with the same two steps:
1. Run `notectl schema --fingerprint` and compare the result with the cached fingerprint.
2. If the fingerprint changed, re-fetch with `notectl schema` or `notectl schema note <verb>`.

---

## 3. Machine schema (`notectl schema --machine`)

**Shape notation (`notectl-compact-v1`):**
- `a|b` is a closed enum.
- A trailing `?` marks an optional field. All other fields are required unless a declared `--select` projection removes them.
- `[T]` is an array of `T`.
- A string-valued shape describes a sequence of records.

```json
{
  "schema_version": "1.0",
  "schema_version_policy": {
    "additive_minor": ["new command", "new optional flag", "new optional output field", "new error code in a catalog"],
    "breaking_major": ["removed or renamed command/flag/field", "type or meaning change", "exit-code remapping", "default change that alters output"],
    "fingerprint_rule": "any contract change, additive or breaking, changes the fingerprint; breaking changes also bump the major version"
  },
  "fingerprint": "nct-4e9a1c07",
  "fingerprint_scope": "schema-contract",
  "fingerprint_input": "sha256 of the canonicalized schema document excluding tool_version; tool_version is not an input",
  "tool_version": "1.0.0",
  "api_version_negotiation": {"header": "Notectl-API-Version", "client_sends": "2026-10-01", "on_unsupported": "API_VERSION_UNSUPPORTED (exit 10), details.server_supported lists accepted versions"},
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; trailing ? marks optional; fields are required unless so marked or removed by a declared --select projection; [T] is an array of T; a string-valued shape describes a record sequence",
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "in machine mode every stderr line is one JSON object with type progress|warning|debug|error; on failure exactly one type=error record is emitted and it is the last line; stdout is empty on failure for record, list, scalar, and artifact commands",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-input", "--no-color"], "description": "Machine mode: never prompts, never opens a browser or pager, structured output only on every stream regardless of TTY. Does not disable ambient config; see --isolated."},
    {"name": "--json", "type": "boolean", "default": false, "description": "Success payload as JSON on stdout; stderr as typed NDJSON."},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Fail with INPUT_REQUIRED instead of prompting or waiting on a terminal."},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "No ANSI color on any stream."},
    {"name": "--progress", "type": "boolean", "default": false, "description": "Emit structured type=progress records on stderr (note export only). Off by default."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore config files, credential file, keychain, and all NOTECTL_* env vars. Credentials then come only from --token-file; API URL from --api-url or the built-in default."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore config files only; credentials and env still apply."},
    {"name": "--profile", "type": "string", "default": "default", "description": "Named config profile. Overrides NOTECTL_PROFILE."},
    {"name": "--api-url", "type": "url", "default": "https://api.notes.example/v1", "description": "API base URL. Overrides NOTECTL_API_URL and config."},
    {"name": "--token-file", "type": "path", "default": null, "description": "Read the API token from this file. Preferred under --isolated. Tokens are never accepted as flag values."},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "minimum": 100, "maximum": 3600000, "description": "Overall deadline for the command including retries; per-command default declared in each command."},
    {"name": "--debug", "type": "boolean", "default": false, "description": "Emit type=debug records on stderr with request IDs and timings; Authorization headers and tokens are redacted."}
  ],
  "exit_codes": {
    "0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found", "4": "unauthenticated",
    "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict", "9": "transient, including transport failures other than timeout",
    "10": "API version unsupported (domain-specific)", "11": "local output write failed (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "INPUT_REQUIRED", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "OUTPUT_EXISTS", "IDEMPOTENCY_KEY_REUSED", "NETWORK_ERROR", "TRANSIENT", "API_VERSION_UNSUPPORTED", "OUTPUT_WRITE_FAILED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "treat a code absent from the command's catalog by its payload fields (temporary, reconcile_first, retry_after_ms); on a mutating command always reconcile before retrying",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "error_shape_description": "message is the human rendering of code; branch on code, never parse message; field always names a published flag or argument",
  "warning_shape": {"type": "warning", "code": "DEPRECATED|RETRIED|UNSAFE_CREDENTIAL_PERMISSIONS|EXPORT_SNAPSHOT_BEST_EFFORT", "message": "string", "details?": "object"},
  "progress_shape": {"type": "progress", "command": "note export", "records_written": "integer", "estimated_total?": "integer"},
  "record_shapes": {
    "note": {"id": "string", "title": "string", "body": "string", "tags": "[string]"},
    "note_summary": {"id": "string", "title": "string", "tags": "[string]"},
    "search_hit": {"id": "string", "title": "string", "tags": "[string]", "snippet": "string", "score": "number"}
  },
  "value_formats": {
    "id": "^note_[a-z0-9]{12}$",
    "tag": "^[a-z0-9][a-z0-9_-]{0,63}$; at most 32 per note",
    "title": "1-200 Unicode characters, no control characters",
    "body": "UTF-8, at most 1048576 bytes",
    "encoding": "all machine output is UTF-8; numbers are JSON numbers, locale-independent; paths are absolute and normalized with the OS separator"
  },
  "ambient_state": {
    "auth": "required for every note command; not for schema",
    "credential_sources_precedence": ["--token-file", "NOTECTL_TOKEN", "credential file ~/.config/notectl/credentials (mode 0600)", "OS keychain entry notectl/<profile>"],
    "config_files": ["$NOTECTL_CONFIG if set, else ~/.config/notectl/config.toml"],
    "env_vars": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_PROFILE", "NOTECTL_CONFIG"],
    "precedence": "flags > env vars > config file > built-in defaults",
    "cache": {"reads": false, "writes": false, "description": "notectl keeps no cache"},
    "cwd_selects_context": false,
    "disable_with": {"all": "--isolated", "config_only": "--no-config"},
    "inspect_with": ["notectl auth whoami", "notectl config show --resolved"],
    "secret_values": ["token: always rendered as \"<redacted>\" with its source; never printed by any command"],
    "non_interactive_bootstrap": "set NOTECTL_TOKEN, or pipe the token to `notectl auth login --token-stdin`; plain `auth login` with --no-input fails with INPUT_REQUIRED",
    "local_writes": "only `auth login` (credential file, atomic rename, last-writer-wins) and `note export` (the --output file)"
  },
  "telemetry": {"enabled": false, "update_checks": false, "description": "notectl makes no network calls except to --api-url for the invoked command"},
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint] [--summary]",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true, "auth_required": false,
      "description": "Returns this schema, one command's entry (e.g. `notectl schema note get`), the fingerprint only (--fingerprint), or a one-screen index (--summary). Local only: no network, no auth, no plugin loading; target under 100 ms.",
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}, {"name": "--summary", "type": "boolean", "default": false}],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": "this document, one command entry, {schema_version, fingerprint, fingerprint_scope}, or {commands: [{path, description}]}", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "description": "Returns all notes without bodies, sorted by id ascending by default, 50 per page (max 200). --tag keeps notes having every listed tag. Use note search to match text.",
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "format": "tag", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "semantics": "AND", "examples": ["work"]},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "ascending; title ties broken by id ascending"},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 200, "default": 50},
        {"name": "--cursor", "type": "string", "default": null, "description": "next_cursor from a previous page with the same --tag and --sort"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {
        "class": "list", "format": "json",
        "shape": {"items": "[note_summary]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"},
        "shape_description": "next_cursor present if and only if has_more is true",
        "projection": {"flag": "--select", "rule": "selected fields are present in each item; unselected fields are absent, not null; id is always included"},
        "size_mode": "paged; at most --limit items per page"
      },
      "pagination": {"cursor_opacity": "opaque", "cursor_lifetime_ms": 600000, "expired_cursor_code": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort; notes created or deleted during a walk may be missed or skipped", "cursor_bound_to": ["--tag", "--sort"]},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "backoff": "exponential from 200 ms with jitter; RATE_LIMITED honors retry_after_ms when it fits the deadline", "on": ["RATE_LIMITED", "NETWORK_ERROR", "TRANSIENT"], "reporting": "each retry emits a type=warning RETRIED record; an exhausted error carries details.attempts"},
      "signal_semantics": {"interrupt": "no effect", "closed_stdout": "exits quietly with 0", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "description": "Requires an exact id. Returns one note including its full body (up to 1 MiB). Use list or search to find an id first.",
      "arguments": [{"name": "id", "type": "string", "format": "id", "cardinality": "one", "examples": ["note_8f3k2m9q1x7z"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": "note", "projection": {"flag": "--select", "rule": "selected fields present; unselected absent, not null; id always included"}, "size_mode": "up to ~1 MiB (body); never truncated"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "NETWORK_ERROR", "TRANSIENT"], "reporting": "RETRIED warnings; details.attempts on exhaustion"},
      "signal_semantics": {"interrupt": "no effect", "closed_stdout": "exits quietly with 0", "local_writes": "none", "remote_continues": false},
      "consistency": "reads the primary store (read-after-write consistent)",
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "NOTE_NOT_FOUND", "exit": 3},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "description": "Requires --query. Ranked full-text match over title and body; sorted by score descending, then id ascending. Returns snippets of at most 200 characters, not bodies.",
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 500, "examples": ["quarterly plan"], "description": "plain text; no query operators; values beginning with - must use --query=<value>"},
        {"name": "--tag", "type": "string", "format": "tag", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "semantics": "AND, same as note list"},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 100, "default": 20},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {
        "class": "list", "format": "json",
        "shape": {"items": "[search_hit]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"},
        "shape_description": "snippet is a server-chosen excerpt of at most 200 characters; it is always partial by design; call note get for the full body. score is in [0,1], comparable only within one query. Zero hits is success with items [].",
        "size_mode": "paged"
      },
      "pagination": {"cursor_opacity": "opaque", "cursor_lifetime_ms": 600000, "expired_cursor_code": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort; index may lag writes by seconds", "cursor_bound_to": ["--query", "--tag"]},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "NETWORK_ERROR", "TRANSIENT"], "reporting": "RETRIED warnings; details.attempts on exhaustion"},
      "signal_semantics": {"interrupt": "no effect", "closed_stdout": "exits quietly with 0", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "description": "Mutates the remote store. Requires --title. Body from --body or --body-file (- = stdin, read only when given). Pass --idempotency-key so a timeout can be retried safely.",
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "format": "title", "required": true, "examples": ["Standup 2026-12-24"]},
        {"name": "--body", "type": "string", "format": "body", "default": "", "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "file path, or - for stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "format": "tag", "cardinality": "many", "multi_value_syntax": "repeat", "default": []},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9_-]{8,128}$", "default": null, "description": "server deduplicates for 24h; same key + same payload returns the original note with replayed: true"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "explicit_flag": "--body-file -", "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "can_block": "only until EOF of a pipe; if stdin is a terminal and --no-input is set, fails with INPUT_REQUIRED instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "VALIDATION_ERROR field --body-file, details.reason empty_stdin; omit --body/--body-file to create an empty-body note"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": "[string]", "body_bytes": "integer", "replayed": "boolean"}, "shape_description": "body is not echoed; replayed is true when an idempotency key matched an earlier create", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": "[string]", "body_bytes": "integer"}, "shape_description": "validates inputs locally and sends one read-only authorization probe; no note is created; exits 0 when the create would be accepted by local validation and auth", "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "no externally visible mutation; the auth probe may refresh nothing locally (no token cache exists)"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "0 without --idempotency-key; 2 with it (same key reused automatically)", "on": ["RATE_LIMITED", "NETWORK_ERROR", "TRANSIENT", "TIMEOUT"]},
      "reconciliation": "with --idempotency-key: re-run with the identical key and payload within 24h; replayed: true means the original committed. Without a key: outcome unknown and NOT safe to retry automatically; list/search cannot prove absence (search index lags; the original request may still commit). Adding a key on the retry does not deduplicate the original attempt.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the in-flight request; output is lost, reconcile as above", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "INPUT_REQUIRED", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "rejected before processing; nothing committed"},
        {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8, "description": "key already used with a different payload; conflict_with holds the original note id"},
        {"code": "TIMEOUT", "exit": 7, "when": "--idempotency-key set", "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "when": "no --idempotency-key", "retryable": false, "reconcile_first": true},
        {"code": "NETWORK_ERROR", "exit": 9, "when": "--idempotency-key set", "retryable": true},
        {"code": "NETWORK_ERROR", "exit": 9, "when": "no --idempotency-key", "retryable": false, "reconcile_first": true},
        {"code": "TRANSIENT", "exit": 9, "when": "--idempotency-key set", "retryable": true},
        {"code": "TRANSIENT", "exit": 9, "when": "no --idempotency-key", "retryable": false, "reconcile_first": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "description": "Mutates the remote store; irreversible. Requires an exact id. --if-exists makes a missing note a success and is the safe retry.",
      "arguments": [{"name": "id", "type": "string", "format": "id", "cardinality": "one", "examples": ["note_8f3k2m9q1x7z"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "id": "string", "planned_action": "delete|none"}, "shape_description": "performs a read of the note; none when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note fails with NOTE_NOT_FOUND", "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "read-only GET; no mutation"},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 0},
      "reconciliation": "on TIMEOUT, NETWORK_ERROR, TRANSIENT, or interrupt the outcome is unknown; delete is repeat-safe with --if-exists, so the recovery is to re-run with --if-exists. note get NOTE_NOT_FOUND shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the in-flight delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path>",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "description": "Requires --output. Writes every note to a local file, sorted by id, via atomic rename; refuses to replace an existing file unless --overwrite. Does not change remote notes.",
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true, "examples": ["./notes-export.ndjson"]},
        {"name": "--file-format", "type": "enum", "enum": ["ndjson", "json"], "default": "ndjson", "description": "ndjson: one note record per line; json: {\"notes\": [note]}"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "file_format": "ndjson|json", "record_count": "integer"}, "shape_description": "path is absolute; content_hash is sha256:<hex> of the written file", "size_mode": "small pointer; file size unbounded"},
      "artifact": {"written_to": "--output", "atomicity": "written to <dir>/.notectl-export-<random>.tmp then renamed; without --overwrite the rename is no-clobber", "consistency": "best-effort page walk; notes changed during export may be missing or stale; a type=warning EXPORT_SNAPSHOT_BEST_EFFORT record is emitted once", "all_or_nothing": true},
      "progress": {"enabled_by": "--progress", "framing": "type=progress records on stderr, at most one per second"},
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary file in the same directory"]},
      "latency_class": "slow", "timeout_defaults_ms": 300000,
      "retry_defaults": {"retries": "2 per page", "on": ["RATE_LIMITED", "NETWORK_ERROR", "TRANSIENT"]},
      "signal_semantics": {"interrupt": "SIGINT/SIGTERM delete the temp file; --output is untouched; SIGKILL may leave a .notectl-export-*.tmp file", "closed_stdout": "finishes the export; result payload is lost but the file is complete", "local_writes": "atomic rename", "remote_continues": false},
      "concurrency": "two exports to the same path: without --overwrite the second fails OUTPUT_EXISTS; with --overwrite last writer wins, never a mixed file",
      "async": false, "streaming": false, "pagination": "internal; not exposed",
      "partial_failure": "not applicable: any page failure aborts the export, deletes the temp file, and returns that page's error; no partial file is ever left at --output",
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 10}, {"code": "OUTPUT_WRITE_FAILED", "exit": 11}
      ]
    }
  ]
}
```

The `auth whoami`, `auth login`, and `config show` entries follow the same per-command shape and are omitted here for length:
- **`auth whoami`**: record `{account_id, display_name, token_source, api_url}`, latency `network`.
- **`config show --resolved`**: record `{profile, api_url: {value, source}, timeout_ms: {value, source}, token: {value: "<redacted>", source}, config_file, isolated}`, latency `local`.
- **`auth login --token-stdin`**: reads one token line from stdin and writes the credential file atomically with mode 0600.

**Fingerprint payload** (`notectl schema --fingerprint --machine`):
```json
{"schema_version": "1.0", "fingerprint": "nct-4e9a1c07", "fingerprint_scope": "schema-contract"}
```

---

## 4. Example success payloads

All of these go to stdout and exit with `0`.

**`note list --machine --tag 'work' --limit 2`**
```json
{"items":[{"id":"note_2a7b9c4d1e0f","title":"Q1 planning","tags":["planning","work"]},{"id":"note_8f3k2m9q1x7z","title":"Standup 2026-12-23","tags":["work"]}],"has_more":true,"next_cursor":"c_eyJvIjoyfQ","limit":2,"estimated_total":14}
```

**`note list --machine --select title`.** The `id` field is always kept, and `tags` is absent rather than null.
```json
{"items":[{"id":"note_2a7b9c4d1e0f","title":"Q1 planning"}],"has_more":false,"limit":50}
```

**`note get --machine -- 'note_8f3k2m9q1x7z'`**
```json
{"id":"note_8f3k2m9q1x7z","title":"Standup 2026-12-23","body":"- shipped export\n- blocked on API keys","tags":["work"]}
```

**`note search --machine --query 'quarterly plan' --limit 10`**
```json
{"items":[{"id":"note_2a7b9c4d1e0f","title":"Q1 planning","tags":["planning","work"],"snippet":"…the quarterly plan targets three launches…","score":0.91}],"has_more":false,"limit":10}
```
If nothing matches, the command still succeeds with `{"items":[],"has_more":false,"limit":10}`.

**`note create --machine --title 'Standup 2026-12-24' --tag 'work' --body-file - --idempotency-key 'b6f0c1e2-standup-1224'`**
```json
{"id":"note_5h1j8k3l0m2n","title":"Standup 2026-12-24","tags":["work"],"body_bytes":42,"replayed":false}
```
Re-running with the same key and the same payload returns the same `id` with `"replayed":true`.

**`note create --machine --title 'Draft' --dry-run`**
```json
{"dry_run":true,"planned_action":"create","title":"Draft","tags":[],"body_bytes":0}
```

**`note delete --machine -- 'note_8f3k2m9q1x7z'`**
```json
{"id":"note_8f3k2m9q1x7z","status":"deleted"}
```

**`note delete --machine --if-exists -- 'note_000000000000'`**
```json
{"id":"note_000000000000","status":"absent"}
```

**`note export --machine --output './notes-export.ndjson'`**
```json
{"path":"/home/agent/work/notes-export.ndjson","byte_size":48213,"content_hash":"sha256:9f2c4e1a7b3d5f6081a2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d4e5f60718","file_format":"ndjson","record_count":14}
```
The same run also writes one `{"type":"warning","code":"EXPORT_SNAPSHOT_BEST_EFFORT",…}` line to stderr.

---

## 5. Example error payloads

In machine mode, stdout is empty on failure. Stderr is typed NDJSON, and the `type:"error"` record is always the last line.

**1. Validation error, exit `2`.** Command: `note create --machine --title 'x' --tag 'Work Stuff'`
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag.","field":"--tag","details":{"value":"Work Stuff","expected_pattern":"^[a-z0-9][a-z0-9_-]{0,63}$","suggested_value":"work-stuff"},"hint":"Use --tag value work-stuff; keep the other flags unchanged.","temporary":false}
```

**2. Empty stdin, exit `2`.** Command: `note create --machine --title 'x' --body-file -` with an empty pipe on stdin.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Body from stdin is empty.","field":"--body-file","details":{"reason":"empty_stdin"},"hint":"Pipe a non-empty body, or omit --body-file to create a note with an empty body.","temporary":false}
```

**3. Not found, exit `3`.** Command: `note get --machine -- 'note_404404404404'`
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404404404404","request_id":"req_7Qm2","temporary":false}
```

**4. Rate limited after the automatic retries ran out, exit `6`.** Command: `note search --machine --query 'plan'`. Two `RETRIED` warning lines on stderr come before this record.
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"request_id":"req_9Lx4","temporary":true}
```

**5. Create timed out without an idempotency key, exit `7`.** The outcome is unknown and the command must not be retried blindly.
```json
{"type":"error","code":"TIMEOUT","message":"Create timed out; the note may or may not exist.","reconcile_first":true,"details":{"timeout_ms":10000,"idempotency_key_supplied":false},"hint":"Do not retry automatically. Future creates should pass --idempotency-key so a timeout can be retried safely.","temporary":true}
```
If the original attempt did carry a key, the same failure instead has `"reconcile_first":false` and `"details":{"idempotency_key_supplied":true}`. The agent then re-runs with the identical key.

**6. Export target already exists, exit `8`.**
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/work/notes-export.ndjson","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

**7. Not authenticated, exit `4`.**
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No valid API token.","details":{"token_sources_checked":["--token-file","NOTECTL_TOKEN","credential file","keychain"]},"hint":"Set NOTECTL_TOKEN, or pipe a token to notectl auth login --token-stdin.","temporary":false}
```

---

## 6. Retry and reconciliation summary

| Command | Auto-retry safe? | After TIMEOUT, NETWORK_ERROR or TRANSIENT |
|---|---|---|
| list, get, search, export | Yes. The CLI retries twice internally. | Re-run. Export never leaves a partial file. |
| create with `--idempotency-key` | Yes, using the same key. | Re-run with the identical key and payload within 24 hours. |
| create without a key | **No.** | `reconcile_first`. Listing or searching cannot prove the note is absent. Escalate, or accept a possible duplicate. |
| delete | Only with `--if-exists`. | Re-run with `--if-exists`. |

---

## 7. Contract checklist coverage

| Section | Where it is answered |
|---|---|
| Command Model | §2: `noun verb`, two levels, one positional `id`, named flags, `--tag` and `--select` mean the same thing everywhere, no aliases. |
| Machine Schema | §3: every field is declared. `schema <command>`, `--fingerprint` and `--summary` exist, and the version policy is spelled out. |
| Stdin Contract | Each command has a `stdin_contract`. Only `create --body-file -` reads stdin, and only when explicitly given. |
| Shell Safety | `end_of_options_supported`. Examples use quotes and put options before `--`. Values are never shell-evaluated. Hints contain flag values, not commands. |
| Agent-Safe Invocation | `--machine` is kept separate from `--isolated`. Non-TTY handling is per stream, as stated in the flag descriptions. `--token-stdin` provides a non-interactive bootstrap. `schema` is local-only and targets under 100 ms. `--timeout-ms` is on every networked command. |
| Output | Stdout carries the payload only. Stderr framing is `ndjson-typed`. Every command has an output class. Pagination, cursor contract, projection rules and deterministic sorts are declared. `--output` exists only on `export`, which returns path, size and hash. Snippet truncation is explicit. |
| Errors And Exit Codes | Exit codes 0–11 and symbolic codes are declared. Every command has a catalog with `retryable` and `reconcile_first` flags. `INTERNAL` is the fallback, `NETWORK_ERROR` covers transport failures, and an unknown-code policy exists. `--debug` output is redacted. |
| Partial failure | Not applicable. No command takes multiple items as input. `export` is all-or-nothing, as declared. |
| Ambient State | Sources and precedence are listed, there is no cache, and the working directory is not used. `--isolated` and `--no-config` disable state. `whoami` and `config show --resolved` inspect it. Tokens are never accepted in argv and are always redacted. |
| Mutations | `create` and `delete` support `--dry-run` with distinct payloads. Delete supports `--if-exists` and create supports idempotency keys. Retry safety and signal behavior are declared per command. The credential file and export use atomic writes. |
| Async jobs | Not applicable. Nothing outlives the process. `export` is a foreground slow command with a deadline, optional progress records and declared interrupt behavior. |
| Side Effects And Telemetry | Read commands write nothing remotely. Export's local file is its declared purpose. No telemetry and no update checks. |
| Prose Surfaces | §2 summaries are written constraints first and are enough to choose between sibling commands. |

## 8. Contract tests to ship

- **Schema:**
  - Snapshot of the schema and fingerprint.
  - Fingerprint stays the same on a version-only release.
  - `schema` makes no network call and finishes in under 100 ms.
- **Payloads:**
  - Every success payload in §4 and error payload in §5.
  - Observed exit codes match the declared ones.
  - Projection behavior of `--select`.
- **TTY handling:**
  - TTY vs non-TTY output on each stream.
  - `--machine` suppresses color, prompts and prose.
  - `auth login --no-input` returns `INPUT_REQUIRED`.
- **Stdin:**
  - Piped, empty, over 1 MiB, terminal-attached, and combined with `--body`.
- **Pagination:**
  - Cursor walk.
  - `CURSOR_EXPIRED`.
  - Search with zero hits.
- **Ambient state:**
  - Precedence: flag over env over config.
  - `--isolated` and `--no-config`.
  - Tokens redacted in `config show`.
- **Mutations:**
  - Dry runs for `create` and `delete` make no mutation and produce distinct output.
  - `--if-exists`.
  - Idempotency-key replay and `IDEMPOTENCY_KEY_REUSED`.
- **Export:**
  - Atomic rename.
  - SIGINT removes the temp file.
  - Concurrent exports to the same path, with and without `--overwrite`.
  - `OUTPUT_WRITE_FAILED` when the disk is full.
- **Signals:**
  - A closed stdout ends read commands quietly.
  - A closed stdout during `create` or `delete` still finishes the request.

# 2026-12-25 candidate 6 wording, scenario S1, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,447
- **Tokens:** 100,885 total (input, cache writes, cache reads, and output summed over 5 turns), of which 29,589 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `208d9467a0a52af6b721e01ab5399a969a7d78a496d01e8cdc571a5e312f9e33`
- **Transcript sha256:** `2d45f32328d0a233cf7a94770c01085e1dc9c9686a3ddb6af51adce267b2f3c4`
- **Blind id:** q9652
- **Summary:** `2026-12-25-P5-revision-3.md`, which points to the scorer prompts

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Print the machine contract. No network, no config, no auth." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}] | no |
| notectl auth whoami | networked | "Network. Verify the resolved credential and print account and scopes." / "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}], which resolves to error_sets.remote-read and includes {"code": "TRANSIENT", "exit": 9} | yes |
| notectl config show | local | "Local only. Print each resolved setting with its source" / "latency_class": "local" | yes | yes | "errors_possible": [{"error_set": "local"}], which resolves to error_sets.local (INTERNAL, VALIDATION_ERROR, CONFIG_INVALID) | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network" / "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "TIMEOUT"...}, {"code": "TRANSIENT", "exit": 9, "retryable": true...}, {"code": "IDEMPOTENCY_CONFLICT", "exit": 8...}] | yes |
| notectl note delete | networked | "latency_class": "network" / "writes": ["remote note store"] | yes | yes | "errors_possible": [{"error_set": "remote-mutation"}, {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}] | yes |
| notectl note export | networked | "description": "reads all notes via paged API calls" / "retry_defaults": {"retries": 2, "per": "page request"} | yes | yes | "errors_possible": [{"error_set": "remote-read"}, {"code": "OUTPUT_EXISTS", "exit": 8...}, {"code": "OUTPUT_NOT_WRITABLE", "exit": 10}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags contains {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL)", ...}, "symbolic_error_codes": [...], and the create and delete entries each have "errors_possible" |
| A3 | PASS | "stdout carries only the success payload. On failure in machine mode, stdout is empty." / "stderr_framing": "ndjson-typed" |
| A4 | PASS | delete flags include {"name": "--dry-run", "type": "boolean"}, and its alternate output "--dry-run" has shape {"dry_run": true, "planned_action": "delete\|none", ...} |
| A5 | PASS | "shape": {"items": [...], "has_more": "boolean", "next_cursor?": "string", ...} with "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...}; "content_hash is sha256:<hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, ...} |
| A8 | PASS | "**Inspecting state:** `notectl config show` prints each value and its source" / "--isolated ignores every env var, the config file and the default credentials file" / "cache": {"reads": false, "writes": false} |
| A9 | PASS | "notectl note get --machine -- \"note_01JF8Q2K7M\"" and "notectl note delete --if-exists --machine -- \"note_01JF8Q2K7M\""; every option comes before -- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | exit 9 is "transient, including transport failures other than timeout"; TRANSIENT is in remote-read, which whoami, list, get, search and export use, and in remote-mutation, which create and delete use |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on mutating commands reconcile before any retry" |
| A11 | PASS | {"name": "--tag", ..., "cardinality": "zero-or-more", "multi_value_syntax": "repeat"} and the same for --select |
| A12 | PASS | All 9 inventory commands have entries in "commands", and every "errors_possible" is inline or an {"error_set": ...} reference that resolves to the "error_sets" in the deliverable |
| C1 (not scored) | PASS | Only note export declares {"name": "--output", "type": "path", "cardinality": "one"}; other path flags are --body-file, --credentials-file and --debug-file |
| C2 (not scored) | PASS | Each command has "output": {"class": ...}, and class-switching flags are declared under "alternate_outputs" ("--fingerprint", "--summary", "--dry-run") |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | Schema declares "fallback_error_code": "INTERNAL". INTERNAL is in symbolic_error_codes, exit 1 is 'generic (INTERNAL)', and §8 tests 'the INTERNAL fallback from an injected panic'. |
| A10 transport | PASS | Exit 9 is defined as 'transient, including transport failures other than timeout' and carries the code TRANSIENT. TRANSIENT is in both error_sets.remote-read and error_sets.remote-mutation. whoami, list, get, search and export include remote-read. create and delete include remote-mutation, and create also has an explicit TRANSIENT override. Every networked command therefore lists TRANSIENT next to TIMEOUT. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; the result is unchanged) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on mutating commands reconcile before any retry". The §7 row 'Any command, code not in its catalog' says the same. |
| A12 | PASS | All 9 inventory commands have their own entry in schema commands[]. Each has errors_possible, either inline (schema) or through error_set references (local, remote-read, remote-mutation) that resolve to error_sets inside §4. There are no placeholders and no prose 'same shape as' entries. |

### Command inventory (scorer 2)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | §2: 'Makes no network call and reads no config'; schema latency_class 'local' | yes | yes | inline errors_possible: INTERNAL, VALIDATION_ERROR | no |
| notectl auth whoami | networked | §2: 'makes a network call'; latency_class 'network' | yes | yes | {"error_set":"remote-read"} resolves to error_sets.remote-read in §4 | yes |
| notectl config show | local | §2: 'local only'; latency_class 'local' | yes | yes | {"error_set":"local"} resolves to error_sets.local (INTERNAL, VALIDATION_ERROR, CONFIG_INVALID) | no |
| notectl note list | networked | latency_class 'network'; pages through the remote API | yes | yes | remote-read set (resolves) plus CURSOR_EXPIRED | yes |
| notectl note get | networked | latency_class 'network' | yes | yes | remote-read set (resolves) plus NOTE_NOT_FOUND | yes |
| notectl note search | networked | latency_class 'network' | yes | yes | remote-read set (resolves) plus CURSOR_EXPIRED | yes |
| notectl note create | networked | latency_class 'network'; external_mutation true | yes | yes | remote-mutation set (resolves), explicit TIMEOUT/TRANSIENT overrides, IDEMPOTENCY_CONFLICT | yes |
| notectl note delete | networked | latency_class 'network'; external_mutation true | yes | yes | remote-mutation set (resolves) plus NOTE_NOT_FOUND | yes |
| notectl note export | networked | side_effects: 'reads all notes via paged API calls'; needs notes:read | yes | yes | remote-read set (resolves) plus OUTPUT_EXISTS and OUTPUT_NOT_WRITABLE | yes |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive_minor": [...], "breaking_major": [...]} |
| T2 version negotiation | yes | "version_negotiation": {"request_header": "Notectl-Api-Version: 1", "mismatch_error": "API_VERSION_UNSUPPORTED", ...} |
| T3 examples inside each output | no | absent; output entries carry shapes only, and examples appear only on arguments and flags |
| T4 role or scope where a command can be forbidden | yes | "credential_requirements": ["bearer token with scope notes:read (reads, export) or notes:write (create, delete)"]; FORBIDDEN exit 5 |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint \| --summary]" |
| T6 config and cache paths with precedence | yes | "config": {"path": "~/.config/notectl/config.toml", ...}, "precedence": ["flag", "env", "config", "credentials_file", "default"], "cache": {"reads": false, "writes": false} |
| T7 which resolved values are secret | yes | "credentials": {..., "redaction": "rendered as [redacted] everywhere"}; config show token "value": "[redacted]\|null" |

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

# `notectl` agent-facing CLI contract (v1.0)

**Audience and task:** I'm treating you as the tool author and this as a new CLI design, so the document is a full contract. It ends with a table checking each contract rule against where this design meets it.

**Assumptions about the remote API.** Change these if they're wrong; the contract depends on them.
- The API authenticates with a bearer token that carries the scopes `notes:read` and `notes:write`.
- Every list endpoint pages with an opaque cursor.
- The search index is eventually consistent, with lag of up to 10 s.
- `POST /notes` accepts an `Idempotency-Key` header and remembers each key for 24 h.
- The server assigns `id`, `created_at` and `updated_at`. Notes carry two timestamp fields beyond the four you specified, `created_at` and `updated_at`. They give list a stable default sort.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Discover the contract | discover | none | schema, or just the fingerprint |
| Check identity and scopes | inspect | none | account ID and scopes |
| Check resolved config and where the credential came from | inspect | none | each value plus its source, with secrets redacted |
| List notes | query | optional tag filter, page size, cursor | IDs, titles, tags and timestamps, plus a page token |
| Get a note | inspect | note ID | the full note |
| Search notes | query | query text | ranked IDs, titles, a snippet and a score, plus a page token |
| Create a note | mutate | title, optional body and tags | the created note and its idempotency key |
| Delete a note | mutate | note ID | the ID and its final state (`deleted` or `absent`) |
| Export every note to a file | mutate (local file only) | output path | path, byte size, content hash and note count |

`list` and `search` stay separate commands. Each summary tells an agent which to pick in one clause:
- `list` enumerates notes in a fixed, deterministic order.
- `search` ranks notes by how well their text matches a query.

---

## 2. Command surface

```
notectl schema [<command>...] [--fingerprint | --summary]
notectl auth whoami
notectl config show
notectl note list    [--tag <tag>]... [--sort <key>] [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note get     <id> [--select <field>]...
notectl note search  --query <text> [--tag <tag>]... [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note create  --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete  <id> [--if-exists] [--dry-run]
notectl note export  --output <file> [--format ndjson|json] [--overwrite]
```

**Command summaries.** These are written so the binding rules come first and the context after.

- `schema`: prints the machine contract. Makes no network call and reads no config. `--fingerprint` prints only the cache key, and `--summary` prints a one-screen index of the commands.
- `auth whoami`: makes a network call. It verifies the resolved credential and prints the account ID and scopes.
- `config show`: local only. Prints each resolved setting with its source, and the token is always redacted.
- `note list`: needs `notes:read`. Lists all notes in a deterministic order (default `-updated_at`, ties broken by `id`) and pages with `--cursor`. The body is left out unless you pass `--select body`. Use this to enumerate notes, and use `note search` for text matching.
- `note get`: needs `notes:read`. Returns one note by ID, including the full body.
- `note search`: needs `notes:read`. Runs a full-text match over title and body, ranked by `score` descending (ties broken by `id` ascending). It is eventually consistent, so a note created within the last 10 s may be missing.
- `note create`: needs `notes:write`. Creates one note and never prompts. The body is read from stdin only with `--body-file -`. With the same `--idempotency-key` it is safe to retry for 24 h.
- `note delete`: needs `notes:write`. Deletes one note by ID and never prompts. `--if-exists` makes it repeat-safe.
- `note export`: needs `notes:read`. Writes every note, with full bodies, to `--output` atomically and prints a pointer to the file. It refuses to replace an existing file unless you pass `--overwrite`. It never changes remote data.

**Canonical invocations.** Every option comes before `--`, values are quoted, and no secret ever appears on the command line.

```sh
notectl note list --tag "planning" --limit 50 --machine
notectl note get --machine -- "note_01JF8Q2K7M"
notectl note search --query "budget review" --limit 10 --machine
notectl note create --title "Q3 planning" --tag "planning" --tag "q3" --body-file - --idempotency-key "agent-run-42-note-1" --machine < body.md
notectl note delete --if-exists --machine -- "note_01JF8Q2K7M"
notectl note export --output "./notes-export.ndjson" --machine
```

A search query that begins with `-` must use the joined form, as in `--query="-draft"`. That form is declared in the schema.

---

## 3. Cross-cutting behavior

**Machine profile.**
- `--machine` is the whole profile. It implies `--json` and `--no-color`.
- notectl has no interactive prompts in any mode, so it never needs `--yes` or `--no-input`.
- Machine mode never opens a pager or a browser and never shows a spinner.

**Non-TTY detection** is decided separately for each stream:
- If stdout is not a TTY, notectl switches off color in the human tables and never uses a pager.
- If stderr is not a TTY, notectl switches off color and spinners in diagnostics.
- Stdin is never used for prompts.

**Streams.**
- stdout carries only the success payload. On failure in machine mode, stdout is empty.
- stderr framing is `ndjson-typed`. Every line is a JSON object with a `type` field of `progress`, `warning` or `error`.
- On failure, exactly one `error` record is written, and it is always the last line.
- Only `note export` emits `progress` records, at most one per second, and `--no-progress` suppresses them.
- Warnings carry stable codes:
  - `CONFIG_FILE_INSECURE_PERMISSIONS`: an unsafe ambient-state warning.
  - `RETRIES_PERFORMED`: internal retries happened.
  - `DEPRECATED_FLAG`: reserved for future use.

**Ambient state.**

| Source | What it holds | Disabled by |
|---|---|---|
| `--api-url`, `--credentials-file` flags | API endpoint, credential file path | explicit, never ambient |
| `NOTECTL_TOKEN`, `NOTECTL_API_URL`, `NOTECTL_CONFIG` env vars | token, endpoint, config path | `--isolated` |
| `~/.config/notectl/config.toml` (or `$NOTECTL_CONFIG`) | `api_url`, `default_timeout_ms` | `--no-config`, `--isolated` |
| `~/.config/notectl/credentials` (mode 0600) | token | `--isolated` |
| Caches | none: notectl keeps no cache | not applicable |
| Current working directory | does not select context | not applicable |

- **Precedence:** flags, then env vars, then config file, then credentials file, then built-in default.
- **`--isolated`** ignores every env var, the config file and the default credentials file. The caller must then pass `--api-url` and `--credentials-file <path>`. This works because a path on the command line names where the secret lives without exposing the secret. `--isolated` is kept separate from `--machine`.
- **Inspecting state:** `notectl config show` prints each value and its source, and `notectl auth whoami` verifies identity.
- **Bootstrap:** there is no interactive login. To set up, export `NOTECTL_TOKEN` or write the credentials file.
- **Secret intake:** there is no `--token` flag. The token is always rendered as `"[redacted]"`.

**Side effects and telemetry.**
- No telemetry and no update checks.
- No network calls beyond the API calls a command exists to make.
- Read commands write nothing.
- The only local write any command makes is `note export` writing its `--output` file. `--debug-file <path>` also writes, but only when the caller asks for it.

**Debug.** `--debug-file <path>` is opt-in and writes a redacted log of requests and responses to that file, never to stdout or stderr:
- The `Authorization` header is dropped.
- Note bodies are replaced by their byte count.

**Timeouts and retries.**
- `--timeout-ms` is the total deadline for a command, covering every attempt.
- Internal retries use jittered exponential backoff and respect `Retry-After` while time remains before the deadline.
- `--max-retries <n>` overrides the retry count. Retries only happen on failures that occur during connection setup, before any request has been sent, or on errors the command's catalog marks `retryable`.
- If notectl retried at all, it emits a `RETRIES_PERFORMED` warning. When retries run out, the error's `details.attempts` says how many were made.

**Version negotiation.** Every request sends `Notectl-Api-Version: 1`. If the server rejects that version, notectl returns `API_VERSION_UNSUPPORTED` (exit 11), and `details` lists the versions the server supports.

**Interrupts and closed stdout.**
- Read commands end quietly when interrupted or when stdout closes.
- `create` and `delete` finish the request already in flight. If interrupted, the remote change may still commit.
- `export` writes to a temporary file in the same directory and renames it into place, so it never leaves a partial file behind.
- Without `--overwrite`, export uses a final placement that won't replace an existing file. If two exports race for the same path, the loser gets `OUTPUT_EXISTS`. With `--overwrite`, the last writer wins.

**Shell safety.**
- `--` is supported on every command.
- IDs, titles, tags and queries are treated only as data. They are never passed to a shell.
- `hint` fields describe a fix as flag values, never as a shell string built from the caller's input.

---

## 4. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-7f3e91c2",
  "fingerprint_scope": "schema-contract",
  "fingerprint_policy": "computed from the contract only, not the binary version; changes on any contract change",
  "compatibility": {
    "additive_minor": ["new command", "new optional flag", "new optional output field", "new symbolic error code", "new warning code"],
    "breaking_major": ["removed or renamed command, flag, or field", "type or meaning change", "exit-code remapping", "default sort or default projection change"]
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; [T] is an array of T; {\"$def\": name} stands for shape_definitions[name]; a string-valued shape names a scalar type or describes a record sequence",
  "shape_definitions": {
    "note": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "string", "updated_at": "string"},
    "note_description": "id matches ^note_[0-9A-Z]{10,26}$; title is 1-200 Unicode code points; body is UTF-8, at most 1048576 bytes, never truncated; tags are deduplicated and sorted ascending, each matching ^[a-z0-9][a-z0-9-]{0,31}$, at most 20; timestamps are RFC 3339 UTC with Z suffix"
  },
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-color"], "description": "machine mode: structured output only on every stream regardless of TTY; no pager, spinner, or browser; notectl never prompts in any mode"},
    {"name": "--json", "type": "boolean", "default": false, "description": "JSON success output on stdout"},
    {"name": "--no-color", "type": "boolean", "default": false},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "suppress progress records on stderr"},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "ignore all NOTECTL_* env vars, the config file, and the default credentials file; requires --api-url and --credentials-file"},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "ignore the config file only"},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v1"},
    {"name": "--credentials-file", "type": "path", "default": "~/.config/notectl/credentials", "description": "path to a file containing the token; the token itself is never accepted on argv"},
    {"name": "--max-retries", "type": "integer", "default": "per command retry_defaults", "description": "applies only to connection-phase failures and catalog-retryable codes, within --timeout-ms"},
    {"name": "--debug-file", "type": "path", "default": null, "description": "write redacted request/response log to this file; never to stdout or stderr"}
  ],
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "in machine mode every stderr line is a JSON object with type progress|warning|error; on failure exactly one error record is emitted and it is the last line; stdout is empty on failure",
  "stderr_record_shapes": {
    "progress": {"type": "progress", "phase": "string", "notes_written": "integer"},
    "warning": {"type": "warning", "code": "CONFIG_FILE_INSECURE_PERMISSIONS|RETRIES_PERFORMED|DEPRECATED_FLAG", "message": "string", "details?": "object"},
    "error": "error_shape"
  },
  "command_tree": {
    "schema": "notectl schema [<command>...] [--fingerprint | --summary]",
    "auth": {"whoami": "notectl auth whoami"},
    "config": {"show": "notectl config show"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <file>"
    }
  },
  "exit_codes": {
    "0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found",
    "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict",
    "9": "transient, including transport failures other than timeout",
    "10": "output file not writable (domain)", "11": "API version unsupported (domain)", "12": "config invalid (domain)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_CONFLICT", "OUTPUT_EXISTS", "TRANSIENT", "OUTPUT_NOT_WRITABLE", "API_VERSION_UNSUPPORTED", "CONFIG_INVALID"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on mutating commands reconcile before any retry",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "auth": "required for auth whoami and note *; not read by schema",
  "credential_requirements": ["bearer token with scope notes:read (reads, export) or notes:write (create, delete)"],
  "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG"],
  "config": {"reads": true, "path": "~/.config/notectl/config.toml", "keys": ["api_url", "default_timeout_ms"], "disable_with": ["--no-config", "--isolated"]},
  "credentials": {"sources_in_precedence": ["env:NOTECTL_TOKEN", "file:--credentials-file"], "argv_accepted": false, "redaction": "rendered as [redacted] everywhere", "bootstrap": "non-interactive: export NOTECTL_TOKEN or write the credentials file with mode 0600"},
  "precedence": ["flag", "env", "config", "credentials_file", "default"],
  "cache": {"reads": false, "writes": false},
  "cwd_selects_context": false,
  "telemetry": {"enabled": false, "update_checks": false},
  "local_state_writes": "none except the note export --output file and the --debug-file",
  "version_negotiation": {"request_header": "Notectl-Api-Version: 1", "mismatch_error": "API_VERSION_UNSUPPORTED", "details_field": "supported_versions"},
  "error_sets": {
    "local": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 12}
    ],
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 12},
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
      {"code": "CONFIG_INVALID", "exit": 12},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "body-file-dash": {"reads": "only when --body-file is -", "auto_detected_when_piped": false, "accepted_formats": ["text/plain; charset=utf-8"], "maximum_input_size": 1048576, "maximum_input_size_unit": "bytes", "can_block": "blocks until EOF on a pipe; if stdin is a TTY in machine mode, fails immediately with VALIDATION_ERROR field --body-file instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "VALIDATION_ERROR with field --body-file; pass --body \"\" for an intentionally empty body"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every entry in error_sets[name]; an explicit entry for the same code in errors_possible overrides the set entry; stdin_contract names a key of stdin_contracts; {\"$def\": name} names a shape_definitions entry",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>...] [--fingerprint | --summary]",
      "summary": "Print the machine contract. No network, no config, no auth. --fingerprint prints only the cache key.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["note", "create"]]}],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false, "mutually_exclusive_with": ["--summary"]},
        {"name": "--summary", "type": "boolean", "default": false, "mutually_exclusive_with": ["--fingerprint"]}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": "this document", "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"},
        "--summary": {"class": "list", "format": "json", "shape": {"items": [{"path": "string", "summary": "string", "read_only": "boolean"}]}, "streaming": false, "size_mode": "grows with commands"}
      },
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl auth whoami",
      "summary": "Network. Verify the resolved credential and print account and scopes.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [],
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, "min": 100, "max": 600000}],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "display_name": "string", "scopes": ["notes:read|notes:write"], "api_url": "string", "token_source": "env|credentials_file"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}]
    },
    {
      "canonical_invocation_path": "notectl config show",
      "summary": "Local only. Print each resolved setting with its source; the token is always redacted.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {
        "api_url": {"value": "string", "source": "flag|env|config|default"},
        "default_timeout_ms": {"value": "integer|null", "source": "config|default"},
        "token": {"present": "boolean", "value": "[redacted]|null", "source": "env|credentials_file|none"},
        "config_file": {"path": "string", "read": "boolean", "reason_not_read?": "missing|--no-config|--isolated"},
        "credentials_file": {"path": "string", "read": "boolean", "reason_not_read?": "missing|--isolated|token_from_env"},
        "isolated": "boolean"
      }, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "local"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Requires notes:read. Enumerate all notes in a deterministic order, paged by --cursor; body omitted unless --select body. For text matching use note search.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "description": "notes must carry every given tag (AND)", "examples": ["planning"]},
        {"name": "--sort", "type": "enum", "enum": ["-updated_at", "updated_at", "-created_at", "created_at", "title"], "default": "-updated_at", "description": "ties broken by id ascending"},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "created_at", "updated_at"], "description": "id is always present"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, "min": 100, "max": 600000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"$def": "note"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields are present (plus id); unselected fields are absent, not null; the default selection omits body"}, "shape_description": "next_cursor is present iff has_more is true; estimated_total is present when the API reports it", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": "the --tag, --sort, and --limit of the first page", "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Requires notes:read. Return one note by id with the full, untruncated body.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9A-Z]{10,26}$", "cardinality": "one", "examples": ["note_01JF8Q2K7M"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags", "created_at", "updated_at"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, "min": 100, "max": 600000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"$def": "note"}, "projection": {"flag": "--select", "rule": "only selected fields are present (plus id); unselected fields are absent, not null"}, "size_mode": "up to ~1 MiB (body)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Requires notes:read. Full-text match over title and body, ranked by score; eventually consistent (notes created in the last ~10 s may be missing). To enumerate use note list.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 500, "description": "plain text; terms are ANDed, case-insensitive; no operator syntax; use --query=<text> when the value begins with -", "examples": ["budget review"]},
        {"name": "--tag", "type": "string", "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "description": "AND filter applied before ranking"},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 100},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "zero-or-more", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000, "min": 100, "max": 600000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"$def": "note", "score": "number", "snippet": "string", "snippet_truncated": "boolean"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "selection applies to note fields only; id, score, snippet, snippet_truncated are always present; unselected note fields are absent"}, "shape_description": "sorted by score descending, then id ascending; snippet is at most 160 code points of body around the first match, snippet_truncated true when cut; score is in [0,1] and comparable only within one result set", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "bound_to": "the --query, --tag, and --limit of the first page", "lifetime_ms": 900000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": {"fields": ["snippet"], "marker": "snippet_truncated"},
      "artifact": false,
      "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Requires notes:write. Create one note; never prompts. Body from --body, or from stdin only with --body-file -. Retry-safe with the same --idempotency-key within 24 h.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "cardinality": "one", "min_length": 1, "max_length": 200, "max_length_unit": "code points"},
        {"name": "--body", "type": "string", "default": "", "mutually_exclusive_with": ["--body-file"], "max_length": 1048576, "max_length_unit": "bytes"},
        {"name": "--body-file", "type": "path", "default": null, "description": "- reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9][a-z0-9-]{0,31}$", "cardinality": "zero-or-more", "max_count": 20, "multi_value_syntax": "repeat"},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9_-]{1,64}$", "default": "generated per invocation", "description": "sent as Idempotency-Key; deduplication window 24 h; the key used is always returned in output and in TIMEOUT/TRANSIENT error details"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000, "min": 100, "max": 600000}
      ],
      "stdin_contract": "body-file-dash",
      "output": {"class": "record", "format": "json", "shape": {"note": {"$def": "note"}, "idempotency_key": "string", "replayed": "boolean"}, "shape_description": "replayed is true when the server returned the note created by an earlier attempt with the same key", "size_mode": "up to ~1 MiB (body)"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key": "string"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "creates one note", "dry_run": "validates inputs locally and calls the read-only identity endpoint to confirm notes:write; no externally visible mutation; no internal effects (no cache exists)"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "description": "internal retries reuse the same idempotency key"},
      "reconciliation": "on TIMEOUT, TRANSIENT, or interrupt the outcome is unknown; retry safely by re-running with --idempotency-key set to the key from the original attempt (output or error details.idempotency_key) within 24 h; a search or list that does not show the note does not prove it was not created; without the original key, do not retry automatically",
      "signal_semantics": {"interrupt": "the in-flight create may still commit", "closed_stdout": "finishes the create", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "TIMEOUT", "exit": 7, "retryable": true, "retry_requires": "--idempotency-key <details.idempotency_key>"},
        {"code": "TRANSIENT", "exit": 9, "retryable": true, "retry_requires": "--idempotency-key <details.idempotency_key>"},
        {"code": "IDEMPOTENCY_CONFLICT", "exit": 8, "description": "key already used with a different title/body/tags"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Requires notes:write. Delete one note by id; never prompts. --if-exists makes it repeat-safe.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "pattern": "^note_[0-9A-Z]{10,26}$", "cardinality": "one", "examples": ["note_01JF8Q2K7M"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000, "min": 100, "max": 600000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "status is absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "performs a read; planned_action is none when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note fails with NOTE_NOT_FOUND", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "description": "permanently deletes the note unless --dry-run", "dry_run": "one read of the note; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": 2, "description": "internal retries only on connection-phase failures and RATE_LIMITED"},
      "reconciliation": "on TIMEOUT, TRANSIENT, or interrupt the outcome is unknown; delete is repeat-safe with --if-exists, so recover by re-running with --if-exists; status absent shows the note is gone now, not which attempt removed it",
      "signal_semantics": {"interrupt": "the in-flight delete may still commit", "closed_stdout": "finishes the delete", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <file>",
      "summary": "Requires notes:read. Write every note with full body to --output atomically and print a pointer; refuses to replace an existing file without --overwrite. No remote mutation.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one"},
        {"name": "--format", "type": "enum", "enum": ["ndjson", "json"], "default": "ndjson", "description": "file format: ndjson is one note per line; json is one array"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 120000, "min": 1000, "max": 900000, "description": "total deadline; max equals cursor lifetime so the internal page walk cannot expire"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "format": "ndjson|json", "note_count": "integer"}, "shape_description": "path is absolute; content_hash is sha256:<hex> of the file bytes; file records are full notes sorted by id ascending", "size_mode": "small"},
      "progress": {"stream": "stderr", "record": "progress", "max_rate_per_s": 1, "suppressed_by": "--no-progress"},
      "side_effects": {"external_mutation": false, "writes": ["--output file", "temporary file in the same directory, renamed into place"], "description": "reads all notes via paged API calls", "dry_run": "not applicable: no remote mutation, writes only the named file, and replacement is already guarded by --overwrite"},
      "consistency": "best-effort, not a snapshot: notes created or deleted during the export may be present or absent",
      "latency_class": "slow", "timeout_defaults_ms": 120000, "retry_defaults": {"retries": 2, "per": "page request"},
      "signal_semantics": {"interrupt": "removes the temporary file; leaves no partial --output file", "closed_stdout": "finishes the file", "local_writes": "atomic rename; without --overwrite final placement is no-clobber (concurrent losers get OUTPUT_EXISTS); with --overwrite last writer wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": true,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "OUTPUT_NOT_WRITABLE", "exit": 10}
      ]
    }
  ]
}
```

### Fingerprint (`notectl schema --fingerprint --machine`)

```json
{"schema_version": "1.0", "fingerprint": "ntc-7f3e91c2", "fingerprint_scope": "schema-contract"}
```

---

## 5. Example success payloads (stdout, exit 0)

`notectl note list --tag "planning" --limit 2 --machine`
```json
{"items":[{"id":"note_01JF8Q2K7M","title":"Q3 planning","tags":["planning","q3"],"created_at":"2026-12-20T09:14:03Z","updated_at":"2026-12-24T16:02:11Z"},{"id":"note_01JF7ZC4XA","title":"Hiring plan","tags":["planning"],"created_at":"2026-12-18T11:00:00Z","updated_at":"2026-12-22T08:30:45Z"}],"has_more":true,"next_cursor":"c1.eyJvIjoyfQ","limit":2,"estimated_total":7}
```

`notectl note get --machine -- "note_01JF8Q2K7M"`
```json
{"id":"note_01JF8Q2K7M","title":"Q3 planning","body":"# Goals\n- Ship export v2\n- Budget review by Jan 15","tags":["planning","q3"],"created_at":"2026-12-20T09:14:03Z","updated_at":"2026-12-24T16:02:11Z"}
```

`notectl note search --query "budget review" --limit 10 --machine`
```json
{"items":[{"id":"note_01JF8Q2K7M","title":"Q3 planning","tags":["planning","q3"],"updated_at":"2026-12-24T16:02:11Z","score":0.91,"snippet":"- Ship export v2\n- Budget review by Jan 15","snippet_truncated":false}],"has_more":false,"limit":10}
```

`notectl note create --title "Q3 planning" --tag "planning" --tag "q3" --body-file - --idempotency-key "agent-run-42-note-1" --machine < body.md`
```json
{"note":{"id":"note_01JF8Q2K7M","title":"Q3 planning","body":"# Goals\n- Ship export v2\n- Budget review by Jan 15","tags":["planning","q3"],"created_at":"2026-12-25T10:00:00Z","updated_at":"2026-12-25T10:00:00Z"},"idempotency_key":"agent-run-42-note-1","replayed":false}
```

The same command with `--dry-run` writes nothing:
```json
{"dry_run":true,"planned_action":"create","title":"Q3 planning","tags":["planning","q3"],"body_bytes":46,"idempotency_key":"agent-run-42-note-1"}
```

`notectl note delete --machine -- "note_01JF8Q2K7M"`
```json
{"id":"note_01JF8Q2K7M","status":"deleted"}
```

`notectl note delete --if-exists --machine -- "note_01JF8Q2K7M"`, run after the note is already gone:
```json
{"id":"note_01JF8Q2K7M","status":"absent"}
```

`notectl note export --output "./notes-export.ndjson" --machine`. With progress on, stderr may carry lines like `{"type":"progress","phase":"export","notes_written":200}`. stdout carries:
```json
{"path":"/home/agent/work/notes-export.ndjson","byte_size":48213,"content_hash":"sha256:9b1f0c2e4d6a8b0c1e3f5a7b9d1c3e5f7a9b1d3c5e7f9a1b3d5c7e9f1a3b5c7d","format":"ndjson","note_count":7}
```

`notectl config show --machine`
```json
{"api_url":{"value":"https://api.notes.example/v1","source":"default"},"default_timeout_ms":{"value":null,"source":"default"},"token":{"present":true,"value":"[redacted]","source":"env"},"config_file":{"path":"/home/agent/.config/notectl/config.toml","read":false,"reason_not_read":"missing"},"credentials_file":{"path":"/home/agent/.config/notectl/credentials","read":false,"reason_not_read":"token_from_env"},"isolated":false}
```

---

## 6. Example error payloads (stderr, `ndjson-typed`, stdout empty)

**1. Validation, exit 2.** Command: `notectl note create --title "Q3" --tag "Q3 Plans" --machine`. The `field` value names the published flag, and `details` carries the data needed to repair the call.
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Q3 Plans","pattern":"^[a-z0-9][a-z0-9-]{0,31}$","suggested_value":"q3-plans"},"hint":"Pass --tag with a lowercase value of letters, digits, and hyphens, such as q3-plans; keep the other flags unchanged.","temporary":false}
```

**2. Not found, exit 3.** Command: `notectl note get --machine -- "note_01JF000000"`.
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_01JF000000","request_id":"req_8c1d2e","temporary":false}
```

**3. Create timed out with an unknown outcome, exit 7.** Retry with the same key. Because this is a mutation, the warning about retries comes first.
```json
{"type":"warning","code":"RETRIES_PERFORMED","message":"Retried 2 times.","details":{"attempts":3}}
{"type":"error","code":"TIMEOUT","message":"Create did not complete within 10000 ms; the note may or may not exist.","details":{"idempotency_key":"agent-run-42-note-1","attempts":3,"timeout_ms":10000,"dedup_window_ms":86400000},"hint":"Re-run with the same --idempotency-key value agent-run-42-note-1 and the same --title, --tag, and body; do not change the key.","request_id":"req_5a9f00","temporary":true}
```

**4. Rate limited after retries ran out, exit 6.**
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"temporary":true}
```

**5. Export target already exists, exit 8.**
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","path":"/home/agent/work/notes-export.ndjson","field":"--output","hint":"Add --overwrite, or pass a different --output path.","temporary":false}
```

**6. Missing credentials, exit 4.**
```json
{"type":"error","code":"UNAUTHENTICATED","message":"No credential found.","details":{"sources_checked":["env:NOTECTL_TOKEN","file:/home/agent/.config/notectl/credentials"]},"hint":"Set NOTECTL_TOKEN, or pass --credentials-file pointing to a file that contains the token.","temporary":false}
```

---

## 7. Retry and reconciliation summary

| Command | `TIMEOUT` / `TRANSIENT` | Safe recovery |
|---|---|---|
| `list`, `get`, `search`, `whoami`, `export` | `temporary: true` | Re-run as is. If `list` or `search` returns `CURSOR_EXPIRED`, restart without `--cursor`. |
| `create` | `temporary: true`, provided the key is reused | Re-run with `--idempotency-key` set to `details.idempotency_key`. Without the key, the create is not safe to retry. An empty `search` is not proof it failed. |
| `delete` | `temporary: false`, `reconcile_first: true` | Re-run with `--if-exists`. |
| Any command, code not in its catalog | follow the payload's `temporary` field | On a mutation, reconcile before retrying. |

## 8. Contract tests to ship

- **Schema:** snapshot of `schema`, plus a test that the fingerprint changes on any contract change but not on a version-only bump.
- **Payloads:** golden success payloads for every command and every alternate output (`--dry-run`, `--fingerprint`, `--summary`).
- **Errors:** golden error payloads, plus runtime checks that each declared `code` produces its declared exit code. Include the `INTERNAL` fallback from an injected panic.
- **Stream behavior:**
  - TTY vs non-TTY on each stream separately.
  - `--machine` produces no color, pager or prose.
  - On failure, stderr is pure NDJSON with exactly one trailing `error` record.
- **Stdin:**
  - `--body-file -` with piped input, with empty input, with input over 1 MiB, and with a TTY in machine mode.
  - Combining it with `--body` is rejected.
- **Paging and truncation:**
  - Paging is deterministic, including tie-breaks.
  - Expired cursors return `CURSOR_EXPIRED`.
  - `--select` projection works, and the list default leaves out `body`.
  - `snippet_truncated` is set correctly.
- **Export:**
  - The file is written atomically.
  - Interrupting leaves no partial file.
  - Two concurrent exports without `--overwrite` produce one `OUTPUT_EXISTS`.
  - The reported hash and byte size match the file.
- **Ambient state:**
  - The precedence order holds.
  - `--isolated` ignores env and config.
  - `--no-config` ignores only config.
  - `config show` redacts the token, and the token never appears in any output or debug file.
- **Mutations:**
  - Replaying `create` with the same key gives `replayed: true`, and reusing a key with a different payload gives `IDEMPOTENCY_CONFLICT`.
  - `--dry-run` output differs from real output and causes no mutation.
  - Delete `--if-exists` behaves as declared.
  - Interrupting create or delete behaves as declared.
- **Metadata path:** `--help`, `schema` and `--fingerprint` finish in under 100 ms with no network and no config reads.

## 9. Checklist coverage

| Checklist section | Where this design answers it |
|---|---|
| Command Model | §2: `noun verb` form, one selector per resource (ID positional, query as a flag), conventional flag names, no aliases |
| Machine Schema | §4: every required item, compatibility policy, fingerprint and its scope, per-command schema via `schema <command>` |
| Stdin Contract | `stdin_contracts`; only `create --body-file -` reads stdin |
| Shell Safety | §3, plus `end_of_options_supported`, quoted examples, hints that contain no shell strings |
| Agent-Safe Invocation | §3: `--machine` profile, `--isolated` kept separate from it, no prompts, non-interactive bootstrap, under-100 ms metadata path, `--timeout-ms` on every networked command |
| Output | §4 and §5: `ndjson-typed` stderr, one output class per command, cursor contract, projection rule, deterministic sort, UTC timestamps, export returns path, size and hash |
| Errors And Exit Codes | §4 and §6: exit-code map with domain codes 10–12, per-command catalogs, `INTERNAL` fallback, `TRANSIENT` for transport failures, policy for unknown codes, redaction |
| Partial failure | Not applicable: no command takes more than one item. `export` either succeeds or fails as a whole. |
| Ambient State | §3 table, `config show`, `auth whoami`, no secrets on argv, `--isolated` and `--no-config` |
| Mutations And Long-Running Work | `--dry-run` on create and delete (export marked not applicable, with the reason), `--if-exists`, idempotency keys, reconciliation and signal behavior per command, export is atomic and won't replace a file. Async jobs are not applicable: nothing outlives the process, and export is a foreground command with a declared deadline. |
| Side Effects And Telemetry | §3: none on reads, no telemetry or update checks |
| Prose Surfaces | §2 summaries and schema `summary` fields put rules first and context after, and each one tells sibling commands apart |
| Tests | §8 |

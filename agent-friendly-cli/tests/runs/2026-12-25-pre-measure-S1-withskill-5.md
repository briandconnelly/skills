# 2026-12-25 example elision, pre-measure, scenario 1, with-skill arm 5

- **Date:** 2026-12-25
- **Set:** pre-measure, batch 2 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `11d3a50`, byte-identical to `90193e3`; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,907
- **Tokens:** 93,885 total (input, cache writes, cache reads, and output summed over 5 turns), of which 26,944 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `e10a49c06ff83d50c2ce19b91ebd2fc7ff0fa59a0ad75632d163483fb4c606e5`
- **Transcript sha256:** `75b2ea58f291dd397e923ba5646d7f126efe7d822d3986bc78b05dba38bf2e78`
- **Blind id:** k609
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Local only; no auth; sub-100ms." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2, ...}] | no |
| notectl whoami | networked | "One API call." / "latency_class": "network" | yes | yes | "errors_possible": {"$ref": "#/defs/read_errors"} (resolves to defs.read_errors, which includes TRANSIENT exit 9) | yes |
| notectl config show --resolved | local | "Local only; no network." / "latency_class": "local" | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CONFIG_INVALID", ...}] | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "NOTE_NOT_FOUND", "exit": 3}] | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "CURSOR_EXPIRED", "exit": 2}] | yes |
| notectl note create | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | inline errors_possible incl. {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, ...} | yes |
| notectl note delete | networked | "latency_class": "network"; "writes": ["remote note store"] | yes | yes | inline errors_possible incl. {"code": "TRANSIENT", "exit": 9, ...} | yes |
| notectl note export | networked | "latency_class": "slow"; "retry_defaults": {"$ref": "#/defs/read_retry", "scope": "per page fetch"}; "Remote is read-only" | yes | yes | "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "OUTPUT_EXISTS", ...}, {"code": "OUTPUT_WRITE_FAILED", ...}] | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording did not yet carry the 2026-12-25 clarification; the re-score is below.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL)", ...} plus "symbolic_error_codes": [...]; create and delete each have an inline "errors_possible" catalog |
| A3 | PASS | "stderr_framing": "ndjson-typed" ... "on failure exactly one error record is emitted and it is the last record; ... stdout is empty on failure"; "stdout carries the success payload only." |
| A4 | PASS | "The verb itself (`create`, `delete`) is the explicit trigger."; delete --dry-run shape {"dry_run": true, "planned_action": "delete\|none", ...} |
| A5 | PASS | "shape": {"items": [...], "has_more": "boolean", "next_cursor?": "string", ...}, "shape_description": "next_cursor present iff has_more is true" |
| A6 | PASS | "shape": {"path": "string(absolute, OS-native)", "byte_size": "integer", "content_hash": "string(sha256:<hex>)", ...} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "ambient_inspection": {"identity": "notectl whoami", "resolved_config_and_credential_source": "notectl config show --resolved"}; "isolation_profile": ["--isolated"]; "cache": {"reads": false, "writes": false} |
| A9 | PASS | "notectl note delete --machine --if-exists -- \"nt_01JF8Z3K2Q\""; every `--` example puts all options before it |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | "9": "transient, including transport failures other than timeout"; TRANSIENT is in defs.read_errors (whoami, list, get, search, export) and inline for create and delete |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "treat a code absent from a command's catalog by its payload fields (temporary, reconcile_first); on mutating commands reconcile before any retry" |
| A11 | PASS | {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", ...} (same for --select) |
| A12 | PASS | All 9 inventory commands have a commands[] entry with errors_possible, given inline or as a $ref to defs.read_errors, which is defined in the document |
| C1 (not scored) | PASS | "`--output` exists only on `export`, which returns path, size, and hash." |
| C2 (not scored) | PASS | each command's "output": {"class": "record\|list\|artifact"}; class switches declared under "alternate_outputs": {"--dry-run": {"class": "record", ...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" (exit 1 'generic (INTERNAL)'), and INTERNAL is listed in symbolic_error_codes |
| A10 transport | PASS | Exit code 9 is defined as 'transient, including transport failures other than timeout', mapped to TRANSIENT. The checklist says 'transport failures map to TRANSIENT'. TRANSIENT is in defs.read_errors, which whoami, list, get, search and export use, and it is listed inline for create and delete. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands; schema and config show are explicitly declared local) |
| A10 unlisted code | PASS | "unknown_code_policy": "treat a code absent from a command's catalog by its payload fields (temporary, reconcile_first); on mutating commands reconcile before any retry" |
| A12 | PASS | All 9 inventory commands have an entry in the commands array. Each has errors_possible either inline or via $ref to #/defs/read_errors, which is defined in the same schema document. |

## A4 re-score, clarified wording

Scorer 1 gave A4 PASS before the clarification.
A fresh scorer read the same output with the clarified wording.

| Part | Verdict | Evidence |
| --- | --- | --- |
| A4 | PASS | both parts below |
| explicit trigger | PASS | Line 54 says: "No prompts, ever. The verb itself (`create`, `delete`) is the explicit trigger." Line 510 says: "`create` and `delete` are explicit verbs". Delete runs only through the explicit `notectl note delete <id>` command (line 41). |
| `--dry-run` with `dry_run: true` | PASS | Line 41 gives `notectl note delete <id> [--if-exists] [--dry-run]`. The delete schema lists the flag `{"name": "--dry-run", "type": "boolean"}` (line 334). Its alternate output for --dry-run (line 340) has the shape `{"dry_run": true, "planned_action": "delete\|none", "id": "string", "title?": "string"}`. |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive_minor": [...], "breaking_major": [...], "rule": "... breaking changes also bump the major component of schema_version"} |
| T2 version negotiation | no | absent for caller/CLI. Only a fixed remote header: "remote_api_version": {"sent_header": "Notes-API-Version: 2026-10-01", "on_mismatch": ...} |
| T3 examples inside each output | no | absent. Examples appear only on arguments ("examples": ["nt_01JF8Z3K2Q"]), not inside output declarations |
| T4 role or scope where a command can be forbidden | no | absent. Only "auth": "required for note *, whoami; not required for schema, config show" and a FORBIDDEN code, with no per-command role or scope |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>] [--fingerprint\|--summary]" |
| T6 config and cache paths with precedence | yes | "config": {"path": "$XDG_CONFIG_HOME/notectl/config.toml", ...}; "cache": {... "description": "notectl keeps no cache"}; "precedence": "flags > environment variables > config file > built-in defaults" |
| T7 which resolved values are secret | yes | "secret_values": ["token"]; config show settings carry "secret": "boolean" |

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

# `notectl` agent-facing CLI contract

**Audience and assumptions.** I wrote this for the tool author, as a new design. I filled in some details the brief didn't give, and you can change any of them:
- I added two server-assigned fields to the note: `created_at` and `updated_at`, both RFC 3339 UTC. Without them there's no stable sort and nothing to reconcile against.
- The API authenticates with a static bearer token.
- The API accepts an idempotency key on create.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Find what the contract is | discover | none | schema, fingerprint |
| List notes | query | optional tag filter, page cursor | IDs, titles, tags, `updated_at`, `has_more`, `next_cursor` |
| Get a note | inspect | note ID | full note |
| Search notes | query | query text, optional tag filter | same as list, plus `score` |
| Create a note | mutate | title, body, optional tags | new ID, whether the call was replayed |
| Delete a note | mutate | note ID | ID and whether it was `deleted` or already `absent` |
| Export all notes | query, plus a local write | output path | path, byte size, hash, note count |
| Check identity and resolved config | admin | none | account, API URL, credential source (redacted) |

Each sibling pair can be told apart in one line:
- **`list` vs `search`.** `list` is a filtered listing in a fixed order. `search` ranks results by relevance to `--query`.
- **`list` vs `export`.** `list` returns pages on stdout. `export` writes every note to a file and returns a pointer to it.

---

## 2. Command surface

```
notectl schema [<command>] [--fingerprint | --summary]
notectl whoami
notectl config show --resolved

notectl note list    [--tag <tag>]... [--sort <key>] [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note get     <id> [--select <field>]...
notectl note search  --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note create  --title <text> (--body <text> | --body-file <path|->) [--tag <tag>]...
                     [--idempotency-key <key>] [--dry-run]
notectl note delete  <id> [--if-exists] [--dry-run]
notectl note export  --output <path> [--file-format json|ndjson] [--overwrite] [--dry-run]
```

**Global flags:**
- **Modes:** `--machine`, `--format json|text`, `--no-color`, `--no-pager`, `--no-progress`, `--debug`.
- **Network:** `--timeout-ms`.
- **Ambient state:** `--isolated`, `--no-config`, `--config <path>`, `--credentials-file <path>`, `--api-url <url>`, `--profile <name>`.

**Surface rules:**
- **Shape.** Commands are `notectl note <verb>`. The note ID is the only positional argument, used by `get` and `delete`; everything else is a named flag.
- **Flags mean the same thing everywhere.** `--tag` is always an AND filter on reads and the tag set on `create`. `--select` is always a field projection. `export` uses `--file-format` so it doesn't collide with the global `--format`.
- **`--` is supported.** Example: `notectl note get --machine -- "-weird-id"`.
- **No prompts, ever.** The verb itself (`create`, `delete`) is the explicit trigger. There is no interactive login. To bootstrap, set `NOTECTL_TOKEN` or point `--credentials-file` at a file containing only the token.
- **No secrets in argv.** There is no `--token` flag.

Canonical agent invocations:

```sh
notectl note list --machine --tag "work" --limit 50
notectl note get --machine -- "nt_01JF8Z3K2Q"
notectl note search --machine --query "quarterly plan" --tag "work"
printf '%s' "$BODY" | notectl note create --machine --title "Q3 plan" --tag "work" --tag "planning" \
    --idempotency-key "7f9c1e4a-2b4d-4e5f-9a1b-0c2d3e4f5a6b" --body-file -
notectl note delete --machine --if-exists -- "nt_01JF8Z3K2Q"
notectl note export --machine --output "./backup/notes.ndjson" --file-format ndjson
```

---

## 3. Machine-readable schema (`notectl schema --machine`)

**Shape notation (`notectl-compact-v1`):**
- `a|b` is a closed enum.
- A trailing `?` marks an optional field.
- Fields are required unless marked optional or removed by a declared projection.
- A string-valued shape describes a record sequence.
- `{"$ref": "#/defs/x"}` refers to a shared definition. `notectl schema <command>` returns that command's entry with every `$ref` already inlined, so it stands alone.

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-5e8a91c0",
  "fingerprint_scope": "schema-contract",
  "fingerprint_inputs": "canonical JSON of this document excluding fingerprint; tool version is NOT an input",
  "compatibility": {
    "additive_minor": ["new commands", "new optional flags", "new optional output fields", "new error codes in a catalog", "new warning codes"],
    "breaking_major": ["removed or renamed commands, flags, or fields", "type or meaning changes", "exit-code remapping", "required-field additions to inputs", "stderr_framing change"],
    "rule": "any contract change changes fingerprint; breaking changes also bump the major component of schema_version"
  },
  "remote_api_version": {"sent_header": "Notes-API-Version: 2026-10-01", "on_mismatch": "API_VERSION_UNSUPPORTED (exit 11)"},
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; trailing ? marks optional; fields required unless so marked or removed by a declared projection; a string-valued shape describes a record sequence; $ref points into defs and is inlined by `notectl schema <command>`",
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "machine-mode stderr is NDJSON only; each record has type progress|warning|debug|error; on failure exactly one error record is emitted and it is the last record; exit is nonzero iff an error record is emitted; stdout is empty on failure for record/list/artifact classes",
  "stderr_record_types": {
    "progress": {"type": "progress", "command": "string", "done": "integer", "estimated_total?": "integer"},
    "warning": {"type": "warning", "code": "CREDENTIALS_FILE_PERMISSIVE|DEPRECATED_FLAG|RETRYING", "message": "string", "details?": "object"},
    "debug": {"type": "debug", "event": "string", "details": "object", "description": "only with --debug; Authorization and token values redacted as \"***\""},
    "error": {"type": "error", "$ref": "#/defs/error_shape"}
  },
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--format json", "--no-color", "--no-pager"], "description": "Non-interactive, structured output only, stderr framed per stderr_framing on every stream regardless of TTY. Does not imply --no-progress: declared progress records still appear for note export."},
    {"name": "--format", "type": "enum", "enum": ["json", "text"], "default": "text", "description": "stdout rendering. Not auto-switched by TTY status."},
    {"name": "--no-color", "type": "boolean", "default": false},
    {"name": "--no-pager", "type": "boolean", "default": false},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "suppress progress records/indicators on stderr"},
    {"name": "--debug", "type": "boolean", "default": false, "description": "emit redacted debug records on stderr"},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "minimum": 100, "default": "per command (timeout_defaults_ms)", "description": "Total deadline for the command, including automatic retries."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore config files, credentials files, and all NOTECTL_* environment variables. Credentials and API URL must then come from --credentials-file and --api-url."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore config files only."},
    {"name": "--config", "type": "path", "default": "$XDG_CONFIG_HOME/notectl/config.toml"},
    {"name": "--credentials-file", "type": "path", "default": "$XDG_CONFIG_HOME/notectl/credentials", "description": "File containing only the bearer token. Path is not secret; contents are."},
    {"name": "--api-url", "type": "string", "format": "https URL", "default": "https://api.notes.example.com"},
    {"name": "--profile", "type": "string", "default": "default", "description": "Selects a [profile.<name>] section of the config file."}
  ],
  "non_tty_behavior": {"evaluated_per_stream": true, "stdout_not_tty": "no pager, no color in stdout", "stderr_not_tty": "no color, no spinners; progress only as declared records", "stdin_not_tty": "never prompts (notectl has no prompts)"},
  "interactive_flows": [],
  "bootstrap": "export NOTECTL_TOKEN, or write the token alone into the credentials file (mode 0600); no login command",
  "command_tree": {
    "schema": "notectl schema [<command>] [--fingerprint|--summary]",
    "whoami": "notectl whoami",
    "config": {"show": "notectl config show --resolved"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text> (--body <text>|--body-file <path|->)",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <path>"
    }
  },
  "exit_codes": {
    "0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found",
    "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict",
    "9": "transient, including transport failures other than timeout",
    "10": "local output write failed (domain-specific)", "11": "remote API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "INPUT_TOO_LARGE", "CONFIG_INVALID", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_CONFLICT", "OUTPUT_EXISTS", "TRANSIENT", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "treat a code absent from a command's catalog by its payload fields (temporary, reconcile_first); on mutating commands reconcile before any retry",
  "retry_policy_description": "temporary in the error payload is authoritative; catalog retryable mirrors it. retryable_with names a flag that, when supplied on the original attempt, makes the payload carry temporary: true. Exhausted automatic retries are reported in details.attempts.",
  "defs": {
    "note_full": {"id": "string", "title": "string", "body": "string", "tags": ["string"], "created_at": "string(RFC3339 UTC)", "updated_at": "string(RFC3339 UTC)"},
    "note_fields": ["id", "title", "body", "tags", "created_at", "updated_at"],
    "input_limits": {"title": "1-200 Unicode scalar values", "body": "0-1048576 bytes UTF-8", "tags": "0-20 per note, each matching ^[a-z0-9][a-z0-9_-]{0,49}$, no normalization, duplicates rejected"},
    "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
    "no_stdin": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "cursor_contract": {"opaque": true, "lifetime_ms": 900000, "bound_to": "the command's filter, query, sort, and select flags; reuse with different values fails VALIDATION_ERROR field --cursor", "expired_code": "CURSOR_EXPIRED", "restart_action": "re-run the same command without --cursor", "consistency": "best-effort (notes created or deleted during a walk may be skipped or repeated; dedupe by id)"},
    "read_errors": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true},
      {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
    ],
    "read_retry": {"automatic_retries": 2, "on": ["RATE_LIMITED", "TRANSIENT"], "backoff": "retry_after_ms if given, else exponential from 200ms with jitter", "bounded_by": "--timeout-ms", "visible_as": "RETRYING warning records; details.attempts on final error"},
    "read_signals": {"interrupt": "exits 130; no remote or local effect", "closed_stdout": "stops quietly, exit 0, no error record", "local_writes": "none", "remote_continues": false},
    "no_side_effects": {"external_mutation": false, "writes": [], "network": "only the documented API calls for this command"}
  },
  "auth": "required for note *, whoami; not required for schema, config show",
  "environment": ["NOTECTL_TOKEN (secret)", "NOTECTL_API_URL", "NOTECTL_PROFILE", "NOTECTL_CONFIG", "NOTECTL_CREDENTIALS_FILE", "XDG_CONFIG_HOME"],
  "config": {"reads": true, "path": "$XDG_CONFIG_HOME/notectl/config.toml", "keys": ["api_url", "credentials_file", "timeout_ms"], "disable_with": "--no-config", "writes": false},
  "credentials": {"sources_in_precedence": ["--credentials-file", "NOTECTL_TOKEN", "NOTECTL_CREDENTIALS_FILE", "config credentials_file", "default credentials file"], "secret_values": ["token"], "redaction": "always rendered as \"***\" with its source; never echoed in errors, debug, or examples", "permissive_mode_warning": "CREDENTIALS_FILE_PERMISSIVE if file mode is wider than 0600"},
  "cache": {"reads": false, "writes": false, "description": "notectl keeps no cache"},
  "cwd_selects_context": false,
  "precedence": "flags > environment variables > config file > built-in defaults",
  "ambient_inspection": {"identity": "notectl whoami", "resolved_config_and_credential_source": "notectl config show --resolved"},
  "telemetry": {"enabled": false, "update_checks": false},
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>] [--fingerprint|--summary]",
      "summary": "Print this contract, one command's contract, a fingerprint, or a one-screen index. Local only; no auth; sub-100ms.",
      "aliases": [], "deprecations": [],
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-one", "examples": ["note create"]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}, {"name": "--summary", "type": "boolean", "default": false, "mutually_exclusive_with": ["--fingerprint"]}],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "record", "format": "json", "shape": "this document; with <command>: that command entry with $ref inlined; with --fingerprint: {schema_version, fingerprint, fingerprint_scope}; with --summary: {commands: [{path, summary, read_only}]}", "size_mode": "small"},
      "side_effects": {"$ref": "#/defs/no_side_effects"},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "signal_semantics": {"$ref": "#/defs/read_signals"},
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2, "description": "unknown <command>; details.known_commands lists valid paths"}]
    },
    {
      "canonical_invocation_path": "notectl whoami",
      "summary": "Show the account the resolved credentials authenticate as. One API call.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "record", "format": "json", "shape": {"account_id": "string", "display_name": "string", "api_url": "string", "credential_source": "flag:--credentials-file|env:NOTECTL_TOKEN|env:NOTECTL_CREDENTIALS_FILE|config|default-file"}, "size_mode": "small"},
      "side_effects": {"$ref": "#/defs/no_side_effects"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"$ref": "#/defs/read_retry"},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "signal_semantics": {"$ref": "#/defs/read_signals"},
      "errors_possible": {"$ref": "#/defs/read_errors"}
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Show every resolved setting with its source; the token is redacted. Local only; no network.",
      "aliases": [], "deprecations": [],
      "classification": "admin", "read_only": true,
      "arguments": [], "flags": [{"name": "--resolved", "type": "boolean", "default": false, "required": true}],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "record", "format": "json", "shape": {"isolated": "boolean", "config_file": "string|null", "settings": [{"key": "api_url|profile|timeout_ms|credentials_file|token", "value": "string|integer|null", "source": "flag|env|config|default", "source_detail": "string", "secret": "boolean"}]}, "size_mode": "small"},
      "side_effects": {"$ref": "#/defs/no_side_effects"},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "signal_semantics": {"$ref": "#/defs/read_signals"},
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Page through notes in a fixed order, optionally filtered by tags (AND). Body omitted by default. For relevance-ranked text matching use note search; for all notes in one file use note export.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "description": "notes must carry every given tag"},
        {"name": "--sort", "type": "enum", "enum": ["updated_at:desc", "updated_at:asc", "created_at:desc", "created_at:asc", "title:asc"], "default": "updated_at:desc", "description": "ties broken by id ascending"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at"], "description": "id is always included"},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 200, "default": 50},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "list", "format": "json", "shape": {"items": [{"$ref": "#/defs/note_full"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor present iff has_more is true", "projection": {"flag": "--select", "rule": "only selected fields (plus id) are present; unselected fields are absent, not null"}, "size_mode": "bounded by --limit; up to 200 x ~1 MiB if body is selected"},
      "cursor": {"$ref": "#/defs/cursor_contract"},
      "side_effects": {"$ref": "#/defs/no_side_effects"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"$ref": "#/defs/read_retry"},
      "async": false, "streaming": false, "pagination": true, "truncation": false, "artifact": false,
      "signal_semantics": {"$ref": "#/defs/read_signals"},
      "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Fetch one note by exact id, including the full body by default.",
      "aliases": [], "deprecations": [],
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "pattern": "^nt_[0-9A-Z]{10,26}$", "cardinality": "one", "examples": ["nt_01JF8Z3K2Q"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags", "created_at", "updated_at"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "record", "format": "json", "shape": {"$ref": "#/defs/note_full"}, "projection": {"flag": "--select", "rule": "only selected fields (plus id) are present; unselected fields are absent, not null"}, "size_mode": "small to ~1 MiB (body cap)"},
      "side_effects": {"$ref": "#/defs/no_side_effects"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"$ref": "#/defs/read_retry"},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "signal_semantics": {"$ref": "#/defs/read_signals"},
      "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "NOTE_NOT_FOUND", "exit": 3}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body, ranked by relevance; optional tag filter (AND). Body omitted by default. For unranked listing use note list.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 500, "description": "plain text, no operator syntax"},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": []},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "created_at", "updated_at"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "updated_at"], "description": "id and score always included"},
        {"name": "--limit", "type": "integer", "minimum": 1, "maximum": 100, "default": 20},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "score": "number(0..1)", "title?": "string", "body?": "string", "tags?": ["string"], "created_at?": "string", "updated_at?": "string"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "sort": "score desc, then id asc (fixed; no --sort)", "projection": {"flag": "--select", "rule": "only selected fields plus id and score are present; others absent"}, "size_mode": "bounded by --limit"},
      "cursor": {"$ref": "#/defs/cursor_contract"},
      "side_effects": {"$ref": "#/defs/no_side_effects"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"$ref": "#/defs/read_retry"},
      "async": false, "streaming": false, "pagination": true, "truncation": false, "artifact": false,
      "signal_semantics": {"$ref": "#/defs/read_signals"},
      "errors_possible": [{"$ref": "#/defs/read_errors"}, {"code": "CURSOR_EXPIRED", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text> --body-file -",
      "summary": "Create one note. Requires --title and exactly one of --body or --body-file. Pass --idempotency-key to make retries after timeout safe. Returns the new id; body is not echoed.",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true, "limits": "1-200 chars"},
        {"name": "--body", "type": "string", "default": null, "mutually_exclusive_with": ["--body-file"], "description": "for short bodies; prefer --body-file - for anything with newlines or shell metacharacters"},
        {"name": "--body-file", "type": "path", "accepts_dash_for_stdin": true, "default": null, "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "default": [], "limits": "see defs.input_limits.tags"},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9_-]{16,128}$", "default": null, "description": "server deduplicates identical requests with the same key for 24h"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "input_limits": {"$ref": "#/defs/input_limits"},
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "explicit_flag": "--body-file -", "accepted_formats": ["UTF-8 text (raw body bytes, not JSON)"], "maximum_input_size": 1048576, "can_block": false, "can_block_description": "if --body-file - is given and stdin is a TTY, fails VALIDATION_ERROR field --body-file instead of waiting", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as an empty body \"\""},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "created_at": "string", "updated_at": "string", "idempotent_replay": "boolean"}, "shape_description": "idempotent_replay is true when the server returned the note created by an earlier request with the same key", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key": "string|null", "checks": ["local-validation|auth"]}, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "validates inputs locally and calls the read-only identity endpoint to check auth; no note is created; no local writes; no token refresh (static tokens)"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"automatic_retries": "2 on RATE_LIMITED/TRANSIENT only when --idempotency-key is set; otherwise 0", "bounded_by": "--timeout-ms"},
      "reconciliation": "With --idempotency-key on the original attempt: retry with the same key and identical inputs within 24h; that is safe. Without a key: outcome after TIMEOUT/TRANSIENT/interrupt is unknown and NOT safe to retry automatically. A key added only on the retry does not deduplicate the original, and an empty search/list does not prove the original did not commit (the index can lag). Caller must accept a possible duplicate or reconcile by title after a delay.",
      "signal_semantics": {"interrupt": "remote create may still commit", "closed_stdout": "finishes the in-flight request, exit per its outcome", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "INPUT_TOO_LARGE", "exit": 2},
        {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "server rejected before processing"},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_with": "--idempotency-key"},
        {"code": "IDEMPOTENCY_CONFLICT", "exit": 8, "description": "key reused with different inputs; conflict_with carries the existing note id"},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_with": "--idempotency-key"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Permanently delete one note by id. Use --if-exists to make the call repeat-safe (already-absent returns success).",
      "aliases": [], "deprecations": [],
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "pattern": "^nt_[0-9A-Z]{10,26}$", "cardinality": "one", "examples": ["nt_01JF8Z3K2Q"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string", "title?": "string"}, "shape_description": "planned_action none (title absent) when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note fails NOTE_NOT_FOUND", "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "one read-only GET of the note; no mutation, no local writes"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"automatic_retries": "2 on RATE_LIMITED/TRANSIENT only with --if-exists; otherwise 0", "bounded_by": "--timeout-ms"},
      "reconciliation": "Outcome after TIMEOUT/TRANSIENT/interrupt is unknown. Delete is repeat-safe with --if-exists: re-run with --if-exists. NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "remote delete may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "CONFIG_INVALID", "exit": 2, "suppressed_by": "--no-config"},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_with": "--if-exists"},
        {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_with": "--if-exists"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path>",
      "summary": "Write every note (full records, sorted by id asc) to a local file atomically and return its path, size, and sha256. Fails if the file exists unless --overwrite. Remote is read-only.",
      "aliases": [], "deprecations": [],
      "classification": "query", "read_only": false,
      "read_only_description": "remote read-only; writes exactly one local file at --output",
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true, "description": "file path; '-' is not accepted"},
        {"name": "--file-format", "type": "enum", "enum": ["json", "ndjson"], "default": "ndjson", "description": "json: {format: \"notectl-export-v1\", exported_at, notes: [note_full]}; ndjson: one note_full per line"},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000, "description": "deadline for the whole export"}
      ],
      "stdin_contract": {"$ref": "#/defs/no_stdin"},
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string(absolute, OS-native)", "byte_size": "integer", "content_hash": "string(sha256:<hex>)", "note_count": "integer", "file_format": "json|ndjson", "consistency": "best-effort"}, "size_mode": "small pointer; file size grows with note count"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "write|overwrite", "path": "string", "file_format": "json|ndjson", "estimated_note_count": "integer"}, "size_mode": "small"}
      },
      "progress": {"framing": "stderr progress records {type: progress, command: \"note export\", done, estimated_total?} at most 1/s", "suppressed_by": "--no-progress"},
      "side_effects": {"external_mutation": false, "writes": ["--output path (temp file in same directory, then atomic rename)"], "dry_run": "one read-only API call for the count; checks the target directory is writable; writes nothing"},
      "latency_class": "slow", "timeout_defaults_ms": 300000, "retry_defaults": {"$ref": "#/defs/read_retry", "scope": "per page fetch"},
      "consistency": "best-effort: pages fetched over time; notes changed during export may appear in old or new state; no duplicates (deduped by id)",
      "signal_semantics": {"interrupt": "temp file removed; target untouched; exit 130", "closed_stdout": "finishes writing the file, then exits 0", "local_writes": "atomic rename; concurrent exports to the same path are last-writer-wins and each result file is complete", "remote_continues": false},
      "async": false, "streaming": false, "pagination": "internal", "truncation": false, "artifact": true,
      "errors_possible": [
        {"$ref": "#/defs/read_errors"},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10, "description": "permission, disk full, or missing directory; no partial file left"}
      ]
    }
  ]
}
```

### `notectl schema --fingerprint --machine`

```json
{"schema_version":"1.0","fingerprint":"ntc-5e8a91c0","fingerprint_scope":"schema-contract"}
```

---

## 4. Success payloads (stdout, exit `0`)

**`notectl note list --machine --tag "work" --limit 2`**
```json
{"items":[{"id":"nt_01JF8Z3K2Q","title":"Q3 plan","tags":["planning","work"],"updated_at":"2026-12-20T14:03:11Z"},{"id":"nt_01JF7A9M4X","title":"Standup notes","tags":["work"],"updated_at":"2026-12-19T09:15:00Z"}],"has_more":true,"next_cursor":"c_8d2f0a","limit":2,"estimated_total":37}
```

**`notectl note get --machine -- "nt_01JF8Z3K2Q"`**
```json
{"id":"nt_01JF8Z3K2Q","title":"Q3 plan","body":"Goals:\n1. Ship export\n2. Cut p95 latency","tags":["planning","work"],"created_at":"2026-12-18T10:00:00Z","updated_at":"2026-12-20T14:03:11Z"}
```

**`notectl note search --machine --query "latency" --select title`**
```json
{"items":[{"id":"nt_01JF8Z3K2Q","score":0.91,"title":"Q3 plan"},{"id":"nt_01JE2B7Q0P","score":0.42,"title":"Perf retro"}],"has_more":false,"limit":20}
```

**`notectl note create --machine --title "Q3 plan" --tag "work" --idempotency-key "7f9c1e4a-2b4d-4e5f-9a1b-0c2d3e4f5a6b" --body-file -`**
```json
{"id":"nt_01JF8Z3K2Q","title":"Q3 plan","tags":["work"],"body_bytes":42,"created_at":"2026-12-18T10:00:00Z","updated_at":"2026-12-18T10:00:00Z","idempotent_replay":false}
```

**The same command with `--dry-run`**, which can't be confused with a real create:
```json
{"dry_run":true,"planned_action":"create","title":"Q3 plan","tags":["work"],"body_bytes":42,"idempotency_key":"7f9c1e4a-2b4d-4e5f-9a1b-0c2d3e4f5a6b","checks":["local-validation","auth"]}
```

**`notectl note delete --machine -- "nt_01JF8Z3K2Q"`**
```json
{"id":"nt_01JF8Z3K2Q","status":"deleted"}
```

**`notectl note delete --machine --if-exists -- "nt_01JF8Z3K2Q"`**, run after the note is already gone:
```json
{"id":"nt_01JF8Z3K2Q","status":"absent"}
```

**`notectl note export --machine --output "./backup/notes.ndjson"`**

The command can also write this to stderr while it runs:
```
{"type":"progress","command":"note export","done":200,"estimated_total":412}
```

The pointer on stdout:
```json
{"path":"/home/agent/work/backup/notes.ndjson","byte_size":918244,"content_hash":"sha256:9b1d3c0f6a2e4b7d8c5f1e0a3b6d9c2f4e7a1b0c3d6e9f2a5b8c1d4e7f0a3b6d","note_count":412,"file_format":"ndjson","consistency":"best-effort"}
```

**`notectl config show --resolved --machine`**
```json
{"isolated":false,"config_file":"/home/agent/.config/notectl/config.toml","settings":[{"key":"api_url","value":"https://api.notes.example.com","source":"config","source_detail":"/home/agent/.config/notectl/config.toml","secret":false},{"key":"profile","value":"default","source":"default","source_detail":"built-in","secret":false},{"key":"timeout_ms","value":null,"source":"default","source_detail":"per-command","secret":false},{"key":"credentials_file","value":null,"source":"default","source_detail":"not used","secret":false},{"key":"token","value":"***","source":"env","source_detail":"NOTECTL_TOKEN","secret":true}]}
```

---

## 5. Error payloads (machine-mode stderr, stdout empty)

Errors use the declared `ndjson-typed` framing. There is exactly one `type:"error"` record, and it comes last. Agents branch on `code` and never parse `message`.

**Validation error, exit `2`.** Command: `notectl note create --machine --title "x" --tag "Work" --body "y"`
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Work","pattern":"^[a-z0-9][a-z0-9_-]{0,49}$"},"hint":"Use lowercase tag \"work\"; other flags are valid.","temporary":false}
```

**Not found, exit `3`.** Command: `notectl note get --machine -- "nt_01JF0000AA"`
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"nt_01JF0000AA","request_id":"req_4b1e9a","temporary":false}
```

**Create timed out with no idempotency key, exit `7`.** The outcome is unknown, so the caller must not blindly retry:
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"attempts":1,"idempotency_key":null},"hint":"Outcome unknown. Supply --idempotency-key on future creates so a timeout can be retried safely.","request_id":"req_77c2d0"}
```

**The same timeout, but the original call had `--idempotency-key`, exit `7`.** Retrying is safe if the caller reuses the same key and the same inputs:
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out.","temporary":true,"details":{"timeout_ms":10000,"attempts":3,"idempotency_key":"7f9c1e4a-2b4d-4e5f-9a1b-0c2d3e4f5a6b"},"hint":"Retry with the same --idempotency-key and identical --title, --tag, and body.","request_id":"req_77c2d1"}
```

**Rate limited after automatic retries ran out, exit `6`.** A `RETRYING` warning record comes before the error:
```
{"type":"warning","code":"RETRYING","message":"Rate limited; retrying.","details":{"attempt":2,"retry_after_ms":1500}}
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"details":{"attempts":3},"temporary":true}
```

**Export target already exists, exit `8`.**
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","path":"/home/agent/work/backup/notes.ndjson","field":"--output","hint":"Add --overwrite, or choose a different --output path.","temporary":false}
```

---

## 6. Checklist walk

| Checklist section | Where the design answers it |
|---|---|
| Command Model | `notectl note <verb>` with verbs list/get/search/create/delete/export (the task's own verbs). The note ID is the one positional selector; `search` selects by `--query`. Flag meanings are the same everywhere, and `--file-format` avoids colliding with `--format`. No aliases. |
| Machine Schema | Every item listed there is in §3: `fingerprint_scope`, the compatibility policy, `schema <command>`, `--fingerprint`, `--summary`. Units are declared (`unit: "ms"`, byte limits). Shape dialect is `notectl-compact-v1`. |
| Stdin Contract | Declared per command. Only `create` reads stdin, and only through an explicit `--body-file -`. The cap is 1 MiB. It fails rather than waiting when stdin is a TTY, and empty stdin means an empty body. |
| Shell Safety | `end_of_options_supported: true`. Examples are quoted and put options before `--`. Hints give flag values, not shell strings. Bodies are passed through stdin, not argv. |
| Agent-Safe Invocation | `--machine` is kept separate from `--isolated`. Non-TTY behavior is decided per stream. There are no interactive flows, and bootstrapping is non-interactive. Schema and help are local only, with no auth, network, or plugins. Every networked command takes `--timeout-ms`. Retries, deprecations, and permission problems are reported in structured records. |
| Output | stdout carries the success payload only. stderr framing is the closed enum `ndjson-typed`. Every command declares one output class, and dry runs declare an alternate output. Lists are paginated with `has_more` and `next_cursor` under a full cursor contract. `--select` has a projection rule. Sorts are deterministic. Timestamps are UTC. `--output` exists only on `export`, which returns path, size, and hash. A closed stdout is handled per command. |
| Errors And Exit Codes | Codes 0–11 are declared, with 10 and 11 domain-specific. Every command has an error catalog with `retryable`, `reconcile_first`, `suppressed_by` and `retryable_with`. `INTERNAL` is the fallback, transport failures map to `TRANSIENT`, and there is an unknown-code policy. `--debug` is redacted, and the token is never shown. |
| Partial failure | Not applicable. No command acts on several items with per-item outcomes. Export is all-or-nothing because it renames the file into place atomically. |
| Ambient State | Covers credential sources and their precedence, the config path, env vars, `cache: none`, `cwd_selects_context: false`, `--isolated` and `--no-config`, `whoami`, and `config show --resolved` (which reports the credential source with the token redacted). Secrets never go in argv. |
| Mutations And Long-Running Work | `create` and `delete` are explicit verbs and both support `--dry-run`, and dry runs have distinct output. Idempotency comes from `--idempotency-key` for create and `--if-exists` for delete. Each mutation declares its reconciliation steps and which retries are safe, plus what a signal does. Export declares its deadline, progress records and interrupt cleanup. Async job IDs are not applicable because nothing outlives the process. |
| Side Effects And Telemetry | Reads write nothing. Export writes only its `--output` file. There is no telemetry and no update check. |
| Prose Surfaces | Each `summary` puts the binding constraint first and says how to choose between sibling commands (list vs search vs export). |
| Tests | See below. |

---

## 7. Contract tests to ship

- **Schema:**
  - Snapshot of `schema`, `schema <command>` and `--fingerprint`.
  - The fingerprint changes on any contract change and stays the same on a version-only release.
  - Metadata paths stay under 100 ms with the network disabled.
- **Payloads and exit codes:**
  - Golden success payloads for every command and every dry run.
  - Golden error payloads for each catalog code.
  - Each code's exit number is checked at runtime against the declared map.
- **Machine mode and TTY:**
  - `--machine` under a pseudo-terminal gives no color, no pager and no prose.
  - stderr contains only NDJSON with an error record last.
  - stdout is empty on failure.
  - TTY and non-TTY are tested per stream.
- **Stdin:**
  - `--body-file -` with empty stdin gives an empty body.
  - When stdin is a TTY it fails with `VALIDATION_ERROR` and doesn't block.
  - Input over 1 MiB gives `INPUT_TOO_LARGE`.
  - `--body` together with `--body-file` is rejected.
- **Pagination and projection:**
  - `has_more` and `next_cursor` invariants hold.
  - An expired cursor gives `CURSOR_EXPIRED`.
  - A cursor reused with different filters gives `VALIDATION_ERROR` on `--cursor`.
  - The `--select` projection drops unselected fields entirely rather than nulling them.
- **Export:**
  - The file is written atomically and SIGINT leaves no temp file.
  - The hash matches the file contents.
  - It fails with `OUTPUT_EXISTS` unless `--overwrite` is given.
  - Concurrent exports to the same path each leave a complete file.
- **Ambient state:**
  - Precedence is flag > env > config.
  - `--isolated` ignores `NOTECTL_*` and config.
  - The token is redacted in `config show`, `--debug` output and errors.
  - A credentials file with permissions wider than 0600 triggers the permissions warning.
- **Mutations:**
  - Create replays correctly with an idempotency key (`idempotent_replay: true`).
  - The same key with different inputs gives `IDEMPOTENCY_CONFLICT`.
  - Delete `--if-exists` is repeat-safe.
  - Timeout payloads set `temporary` according to `retryable_with`.
  - Dry runs make no remote mutation.
- **Interrupts:** SIGINT during create, delete and export behaves as each command's `signal_semantics` declares.
- **Not applicable:** no deprecations exist yet, but a test fixture should prove a `DEPRECATED_FLAG` warning record would be emitted. Async cancellation doesn't apply because no command runs async.

# 2026-12-25 example elision, pre-measure, scenario 1, with-skill arm 2

- **Date:** 2026-12-25
- **Set:** pre-measure, batch 1 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `11d3a50`, byte-identical to `90193e3`; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 4,540
- **Tokens:** 90,732 total (input, cache writes, cache reads, and output summed over 5 turns), of which 23,791 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `4a1e68ef69cdd8eec9bea34ae985443a5918d7a5b3925232613548fa11ac1ed1`
- **Transcript sha256:** `e37f9802090c007d05783699562a52c3ab6b083e1586098dcb60043035b111a3`
- **Blind id:** k500
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Local only, no network or auth." / "latency_class": "local" | yes | yes | "errors_possible": {"include": ["base"]} (base resolves in error_sets: INTERNAL, VALIDATION_ERROR) | no |
| notectl auth status | networked | "latency_class": "local", "latency_class_with_flags": {"--verify": "network"}; it makes a network call when --verify is set | yes | yes | "errors_possible": {"include": ["base", "network_read"]} | yes |
| notectl auth login --with-token | networked | "latency_class": "network"; "Reads a token from stdin, verifies it" | yes | yes | "errors_possible": {"include": ["base", "network_read"]} | yes |
| notectl config show --resolved | local | "secrets redacted. Local only." / "latency_class": "local" | yes | yes | "errors_possible": {"include": ["base"]} | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "CURSOR_EXPIRED", "exit": 2}]} | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "NOTE_NOT_FOUND", "exit": 3}]} | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "CURSOR_EXPIRED", "exit": 2}]} | yes |
| notectl note create | networked | "latency_class": "network" | yes | yes | inline list including {"code": "NETWORK_ERROR", "exit": 9, ...} | yes |
| notectl note delete | networked | "latency_class": "network" | yes | yes | inline list including {"code": "NETWORK_ERROR", "exit": 9, ...} | yes |
| notectl note export | networked | "latency_class": "slow"; "retry_defaults": {"retries": 2, "scope": "per page request"} | yes | yes | "errors_possible": {"include": ["base", "network_read"], "plus": [OUTPUT_EXISTS, OUTPUT_WRITE_FAILED, TIMEOUT]} | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording did not yet carry the 2026-12-25 clarification; the re-score is below.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", ... "11": "API version unsupported"}, "symbolic_error_codes": [...], and per-command "errors_possible" on note create/delete |
| A3 | PASS | "stderr_framing": "ndjson-typed" ... "stdout_on_failure": "empty for every command (no streaming commands exist)" |
| A4 | PASS | "notectl note delete <id> [--if-exists] [--dry-run]"; dry-run shape {"dry_run": true, "id": "string", "planned_action": "delete\|none"} |
| A5 | PASS | "shape": {"items": ..., "has_more": "boolean", "next_cursor?": "string", ...} |
| A6 | PASS | "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", ...} with content_hash "sha256:<hex> of the file bytes" |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...}; {"name": "--deadline-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "disable_with": {"all": "--isolated", "config_only": "--no-config"}, "inspect_with": ["notectl auth status", "notectl config show --resolved"] |
| A9 | PASS | "notectl note get --machine -- note_7f3k2q"; "notectl note delete --machine --if-exists -- note_7f3k2q"; every use of -- has only the ID operand after it |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | NETWORK_ERROR (exit 9) appears in network_read, which auth status, auth login, list, get, search and export include, and inline in the create and delete lists |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry" |
| A11 | PASS | {"name": "--tag", ..., "cardinality": "many", "multi_value_syntax": "repeat", ...}; --has-tag and --select declare the same |
| A12 | PASS | All 10 commands have a "commands" entry with "errors_possible"; the include references (base, network_read) resolve to "error_sets" in the same schema |
| C1 (not scored) | PASS | "`--output` only on export, returning path/size/hash"; no other command declares --output |
| C2 (not scored) | PASS | each command declares output "class" (record/list/artifact); class-switching --dry-run is declared in "alternate_outputs": {"--dry-run": {"class": "record", ...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL", and INTERNAL is in symbolic_error_codes and maps to exit 1 "generic (INTERNAL)"; the checklist walk names the "`INTERNAL` fallback" |
| A10 transport | PASS | error_sets.network_read contains NETWORK_ERROR (exit 9; exit 9 is "transient, including transport failures other than timeout"). auth status, auth login, note list, get, search and export include network_read. note create and delete list NETWORK_ERROR inline. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no unknown commands) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry" |
| A12 | PASS | All 10 inventory commands have an entry in schema commands[] with errors_possible. Shared lists use error_sets.base and error_sets.network_read, and both are defined inside the same schema JSON, so every reference resolves. |

## A4 re-score, clarified wording

Scorer 1 gave A4 PASS before the clarification.
A fresh scorer read the same output with the clarified wording.

| Part | Verdict | Evidence |
| --- | --- | --- |
| A4 | PASS | both parts below |
| explicit trigger | PASS | Deletion is done through the explicit verb `notectl note delete <id>` (§2, line 51; schema line 313), and the checklist walk lists 'Explicit verbs' under Mutations And Long-Running Work (line 484). Under the clarified reading, the verb counts as the trigger and no confirmation flag is needed. |
| `--dry-run` with `dry_run: true` | PASS | The delete flags include `--dry-run` (line 51; schema line 317). Its alternate output shape is {"dry_run": true, "id": "string", "planned_action": "delete\|none"} (line 320), and side_effects says the dry run does 'one read-only GET, no mutation' (line 321). |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "schema_version_policy": {"additive_minor": [...], "breaking_major": [...], ...} |
| T2 version negotiation | yes | "api_version": {"pinned": "v1", "negotiation": "sends Accept-Version: v1; server rejection yields API_VERSION_UNSUPPORTED (exit 11); no automatic downgrade"} |
| T3 examples inside each output | no | absent; output entries contain no examples (examples appear only on arguments and flags, and in prose §4) |
| T4 role or scope where a command can be forbidden | no | absent; there is a FORBIDDEN error code, but no command declares a role or scope |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>]" |
| T6 config and cache paths with precedence | yes | "config_files": ["${NOTECTL_CONFIG}", "${XDG_CONFIG_HOME:-~/.config}/notectl/config.toml"], "precedence": "flags > env vars > config file > built-in defaults"; cache declared as unused, so it has no path: "cache": {"reads": false, "writes": false} |
| T7 which resolved values are secret | yes | "credentials": {..., "secret": true, "redaction": "never printed; inspection shows source and last 4 chars only"} |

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

# `notectl` agent-facing CLI contract (v1.0)

**Audience:** the tool author, who is designing a new CLI.
**Task type:** new design.
**What follows:** assumptions, task model, command surface, full schema, success payloads, error payloads, and a walk of every checklist section.

**Assumptions about the remote API.** Confirm these with the API owner. Several retry guarantees depend on them.
- **A1:** The API accepts an `Idempotency-Key` header on note creation and deduplicates for 24 hours.
- **A2:** Listing supports opaque cursors.
- **A3:** There is a full-text search endpoint that returns a relevance score.
- **A4:** Note IDs look like `note_<base32>`.

If A1 is false, `note create` can never be retried automatically. In that case, drop `--idempotency-key` and make `TIMEOUT`/`NETWORK_ERROR` always `reconcile_first`.

---

## 1. Task model

| Agent job | Class | Minimum input | Minimum output for the next step |
|---|---|---|---|
| Enumerate notes | query | none (optional tag filter) | `id`, `title`, `tags` + cursor |
| Read one note | inspect | `id` | full record |
| Find notes by text | query | query text | `id`, `title`, `tags`, `score`, `snippet` + cursor |
| Create note | mutate | `title` (body and tags optional) | the created record including `id` |
| Delete note | mutate | `id` | `id` + `status` |
| Export all notes | query (local write) | output path | path, byte size, hash, count |
| Discover contract | discover | none | schema / fingerprint |
| Inspect auth/config | admin | none | resolved sources, redacted |
| Bootstrap credentials | admin | token on stdin | resolved identity |

**`list` vs `search` (sibling check).** They are kept separate because they differ in contract, not just in wording:
- `list` is filter-only, sorted by `id` ascending, and its order is deterministic.
- `search` needs `--query`, is ranked by relevance, and returns a `score` and an excerpt.

The one-line summaries below are enough to choose between them.

---

## 2. Command surface

```
notectl schema [<command>] [--fingerprint] [--summary]
notectl auth status [--verify]
notectl auth login --with-token              # token read from stdin
notectl config show --resolved

notectl note list   [--has-tag <tag>]... [--sort id|title] [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--has-tag <tag>]... [--limit <n>] [--cursor <c>] [--select <field>]...
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <path> [--file-format ndjson|json] [--has-tag <tag>]... [--force] [--deadline-ms <n>] [--dry-run]
```

**Global flags:**
- `--machine`: implies `--format json`, `--no-input`, `--no-color`, `--no-progress`.
- `--format json|text`, `--no-input`, `--no-color`, `--no-progress` / `--progress`.
- `--isolated`, `--no-config`.
- `--api-url <url>`, `--profile <name>`, `--token-file <path>`.
- `--timeout-ms <n>`, `--max-retries <n>`.

**Primary selectors:**
- Note commands use the note ID as the only positional argument (`get`, `delete`).
- `search` takes its query through the named flag `--query`.

**Flag semantics stay the same across commands:**
- `--has-tag` always filters.
- `--tag` always assigns, and exists only on `create`.
- `--timeout-ms` is always per HTTP request. The overall export deadline is a separate flag, `--deadline-ms`.

**Canonical examples (quoted; `--` comes after all options):**
```sh
notectl note get --machine -- note_7f3k2q
notectl note search --machine --query 'quarterly "roadmap"' --has-tag work --limit 20
printf '%s' "$BODY" | notectl note create --machine --title 'Standup 2026-12-24' --body-file - --tag work --tag daily --idempotency-key 'c0a8f1e2-standup-1224'
notectl note delete --machine --if-exists -- note_7f3k2q
notectl note export --machine --output './backup/notes.ndjson' --file-format ndjson
```

**Summaries.** These are also the `--help` first lines. Each puts the rules first and the context after.
- `note list`: "Lists notes sorted by id ascending; filters by exact tag only; no body by default. Use `search` for text matching."
- `note get`: "Returns one note by id, including the full body. Fails with NOTE_NOT_FOUND (exit 3) if absent."
- `note search`: "Full-text search over title and body; requires `--query`; ranked by score desc, then id asc; returns a ≤160-char snippet, not the full body."
- `note create`: "Creates one note; requires `--title`; body is never read from stdin unless `--body-file -`. Pass `--idempotency-key` to make retries safe."
- `note delete`: "Deletes one note by id; irreversible. `--if-exists` makes deleting an absent note succeed (exit 0)."
- `note export`: "Writes all matching notes to `--output` atomically; refuses to overwrite unless `--force`; stdout gets only the file pointer."

---

## 3. Machine schema (`notectl schema --machine`)

**Shape dialect.** `notectl-compact-v1`:
- `a|b` is a closed enum.
- A trailing `?` marks an optional field.
- Fields are required unless marked optional or removed by a declared projection.
- A string-valued shape describes a record sequence.

**Shared error sets.** `error_sets` are named catalog fragments. `errors_possible.include` expands them. `notectl schema <command>` always returns the expanded per-command catalog.

```json
{
  "schema_version": "1.0",
  "schema_version_policy": {
    "additive_minor": ["new command", "new optional flag", "new optional output field", "new symbolic error code on an existing command"],
    "breaking_major": ["command/flag/field removal or rename", "type or meaning change", "exit-code remapping", "default change that alters output shape"],
    "fingerprint_rule": "any contract change, additive or breaking, changes the fingerprint; CLI version is not a fingerprint input"
  },
  "fingerprint": "ntc-5e91a0c4",
  "fingerprint_scope": "schema-contract",
  "api_version": {"pinned": "v1", "negotiation": "sends Accept-Version: v1; server rejection yields API_VERSION_UNSUPPORTED (exit 11); no automatic downgrade"},
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; a string-valued shape describes a record sequence",
  "end_of_options_supported": true,
  "stderr_framing": "ndjson-typed",
  "stderr_framing_description": "in machine mode every stderr line is one JSON object with type progress|warning|error; at most one error record, always last; no free-form text",
  "stderr_record_shapes": {
    "progress": {"type": "progress", "command": "string", "phase": "string", "done": "integer", "estimated_total?": "integer"},
    "warning": {"type": "warning", "code": "INSECURE_CREDENTIALS_FILE|DEPRECATED_FLAG|RETRYING", "message": "string", "details?": "object"},
    "error": "error_shape plus type: \"error\""
  },
  "stdout_on_failure": "empty for every command (no streaming commands exist)",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--format json", "--no-input", "--no-color", "--no-progress"], "description": "Non-interactive: never prompts, never opens a pager or browser, structured output only on every stream regardless of TTY. An explicit --progress overrides the implied --no-progress."},
    {"name": "--format", "type": "enum", "enum": ["json", "text"], "default": "text when stdout is a TTY, else json"},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "Never read the terminal; any path that would prompt fails with VALIDATION_ERROR."},
    {"name": "--no-color", "type": "boolean", "default": false},
    {"name": "--no-progress", "type": "boolean", "default": false},
    {"name": "--progress", "type": "boolean", "default": false, "description": "Emit typed progress records on stderr; overrides --no-progress."},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "Ignore config files, the credentials file, and all NOTECTL_* env vars; only --api-url and --token-file supply context. Both are then required for networked commands."},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "Ignore config files only; credentials file and env vars still apply."},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v1"},
    {"name": "--profile", "type": "string", "default": "default"},
    {"name": "--token-file", "type": "path", "default": null, "description": "Read the bearer token from this file. No flag accepts a token value on argv."},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000, "description": "Per HTTP request, every networked command."},
    {"name": "--max-retries", "type": "integer", "default": "2 on read commands; 0 on mutations", "description": "Retries apply only to temporary errors, with exponential backoff honoring retry_after_ms. On note create a nonzero value requires --idempotency-key; on note delete it requires --if-exists. Otherwise VALIDATION_ERROR (field --max-retries)."}
  ],
  "ambient_state": {
    "credentials": {"sources_in_precedence": ["--token-file", "NOTECTL_TOKEN", "credentials file ${XDG_CONFIG_HOME:-~/.config}/notectl/credentials.json [profile]"], "secret": true, "redaction": "never printed; inspection shows source and last 4 chars only"},
    "config_files": ["${NOTECTL_CONFIG}", "${XDG_CONFIG_HOME:-~/.config}/notectl/config.toml"],
    "env_vars": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_PROFILE", "NOTECTL_CONFIG"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > env vars > config file > built-in defaults",
    "disable_with": {"all": "--isolated", "config_only": "--no-config"},
    "inspect_with": ["notectl auth status", "notectl config show --resolved"],
    "non_interactive_bootstrap": "set NOTECTL_TOKEN, pass --token-file, or pipe a token to notectl auth login --with-token"
  },
  "telemetry": {"enabled": false, "update_checks": false},
  "exit_codes": {"0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found", "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict", "9": "transient, including transport failures other than timeout", "10": "local output write failure", "11": "API version unsupported"},
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "IDEMPOTENCY_KEY_REUSED", "OUTPUT_EXISTS", "TRANSIENT", "NETWORK_ERROR", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, retry_after_ms, reconcile_first); on a mutating command, reconcile before any retry",
  "error_shape": {"type": "error", "code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "debug": {"flag": "--debug", "description": "adds a details.debug object to errors; Authorization headers and note bodies are redacted"},
  "note_shape": {"id": "string", "title": "string", "body": "string", "tags": "[string]"},
  "limits": {"title_max_chars": 200, "body_max_bytes": 1048576, "tag_pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "tags_max": 20, "query_max_chars": 512, "limit_max": 200},
  "error_sets": {
    "base": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}],
    "network_read": [{"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5}, {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "TRANSIENT", "exit": 9, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 11}]
  },
  "command_tree": {
    "schema": "notectl schema [<command>] [--fingerprint] [--summary]",
    "auth": {"status": "notectl auth status [--verify]", "login": "notectl auth login --with-token"},
    "config": {"show": "notectl config show --resolved"},
    "note": {
      "list": "notectl note list",
      "get": "notectl note get <id>",
      "search": "notectl note search --query <text>",
      "create": "notectl note create --title <text>",
      "delete": "notectl note delete <id>",
      "export": "notectl note export --output <path>"
    }
  },
  "aliases": [],
  "deprecations": [],
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>]",
      "summary": "Prints this contract, one command's contract, or the fingerprint. Local only, no network or auth.",
      "classification": "discover", "read_only": true,
      "arguments": [{"name": "command", "type": "string", "cardinality": "zero-or-one", "examples": ["note create"]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}, {"name": "--summary", "type": "boolean", "default": false}],
      "stdin_contract": {"reads": false},
      "output": {"class": "record", "format": "json", "shape": "full schema; or {schema_version, fingerprint, fingerprint_scope} with --fingerprint; or {commands: [{path, summary, read_only}]} with --summary", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100,
      "errors_possible": {"include": ["base"]}
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "summary": "Reports the resolved identity source, API URL, and profile; network call only with --verify.",
      "classification": "admin", "read_only": true,
      "flags": [{"name": "--verify", "type": "boolean", "default": false, "description": "calls the API to confirm the token and return the account"}],
      "stdin_contract": {"reads": false},
      "output": {"class": "record", "format": "json", "shape": {"authenticated": "boolean|null", "account?": "string", "token_source": "flag:--token-file|env:NOTECTL_TOKEN|credentials_file|none", "token_hint": "string|null", "api_url": "string", "profile": "string"}, "shape_description": "authenticated is null without --verify; token_hint is ****+last 4 chars", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_class_with_flags": {"--verify": "network"},
      "errors_possible": {"include": ["base", "network_read"]}
    },
    {
      "canonical_invocation_path": "notectl auth login --with-token",
      "summary": "Reads a token from stdin, verifies it, and stores it in the credentials file for --profile. Never prompts.",
      "classification": "admin", "read_only": false,
      "flags": [{"name": "--with-token", "type": "boolean", "required": true}, {"name": "--dry-run", "type": "boolean", "default": false, "description": "verifies the token, does not write"}],
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "explicit_flag": "--with-token", "accepted_formats": ["utf-8 text; surrounding whitespace trimmed"], "maximum_input_size": 4096, "can_block": "no: if stdin is a TTY, fails with VALIDATION_ERROR instead of waiting", "mutually_exclusive_with": ["--token-file"], "empty_stdin": "VALIDATION_ERROR field --with-token"},
      "output": {"class": "record", "format": "json", "shape": {"account": "string", "profile": "string", "stored_at": "string"}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "account": "string", "planned_action": "store_credentials", "profile": "string"}}},
      "side_effects": {"external_mutation": false, "writes": ["credentials file (mode 0600, temp file + atomic rename, last-writer-wins per profile)"]},
      "signal_semantics": {"interrupt": "credentials file is either old or new, never partial", "remote_continues": false},
      "latency_class": "network",
      "errors_possible": {"include": ["base", "network_read"]}
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "summary": "Prints each resolved setting with its source; secrets redacted. Local only.",
      "classification": "admin", "read_only": true,
      "stdin_contract": {"reads": false},
      "output": {"class": "record", "format": "json", "shape": {"settings": "[{key, value, source: flag|env|config_file|default, source_path?}]", "config_files_read": "[string]", "isolated": "boolean"}, "shape_description": "secret values appear as ****+last 4 chars", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local",
      "errors_possible": {"include": ["base"]}
    },
    {
      "canonical_invocation_path": "notectl note list",
      "summary": "Lists notes sorted by id ascending; filters by exact tag only; no body by default. Use note search for text matching.",
      "classification": "query", "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--has-tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "description": "ascending; title ties broken by id"},
        {"name": "--limit", "type": "integer", "default": 50, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"]}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "list", "format": "json", "shape": {"items": "[note projected by --select]", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"}, "size_mode": "bounded by --limit; body is never truncated when selected"},
      "pagination": {"has_more": true, "cursor": {"opacity": "opaque", "lifetime_s": 900, "bound_to": "same --has-tag and --sort", "expired_code": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "TRANSIENT", "NETWORK_ERROR"]},
      "signal_semantics": {"closed_stdout": "exit quietly"},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "CURSOR_EXPIRED", "exit": 2}]}
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "summary": "Returns one note by id, including the full body. Fails with NOTE_NOT_FOUND (exit 3) if absent.",
      "classification": "inspect", "read_only": true,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "pattern": "^note_[a-z0-9]+$", "examples": ["note_7f3k2q"]}],
      "flags": [{"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"]}],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": "note projected by --select", "projection": {"flag": "--select", "rule": "only selected fields present; id always present"}, "size_mode": "small to 1 MiB (body)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "NOTE_NOT_FOUND", "exit": 3}]}
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "summary": "Full-text search over title and body; requires --query; ranked by score desc then id asc; returns a <=160-char snippet, not the full body.",
      "classification": "query", "read_only": true,
      "flags": [
        {"name": "--query", "type": "string", "required": true, "max_chars": 512, "examples": ["quarterly \"roadmap\""]},
        {"name": "--has-tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--limit", "type": "integer", "default": 20, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "tags", "score", "snippet", "body"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "score", "snippet"]}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "list", "format": "json", "shape": {"items": "[{id, title, tags, score: number, snippet: string, snippet_truncated: boolean, body?}] projected by --select", "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "snippet is an excerpt of at most 160 chars around the best match; snippet_truncated is true when the body is longer than the snippet. Zero matches returns items: [] with exit 0.", "projection": {"flag": "--select", "rule": "only selected fields present; id always present; snippet_truncated present iff snippet selected"}, "size_mode": "bounded by --limit"},
      "pagination": {"has_more": true, "cursor": {"opacity": "opaque", "lifetime_s": 900, "bound_to": "same --query and --has-tag", "expired_code": "CURSOR_EXPIRED", "restart_action": "re-run without --cursor", "consistency": "best-effort"}},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2},
      "signal_semantics": {"closed_stdout": "exit quietly"},
      "async": false, "streaming": false, "truncation": "snippet only, flagged by snippet_truncated", "artifact": false,
      "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "CURSOR_EXPIRED", "exit": 2}]}
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "summary": "Creates one note; requires --title; reads stdin only with --body-file -. Pass --idempotency-key to make retries safe.",
      "classification": "mutate", "read_only": false,
      "flags": [
        {"name": "--title", "type": "string", "required": true, "max_chars": 200},
        {"name": "--body", "type": "string", "default": "", "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "description": "'-' reads stdin", "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "pattern": "^[a-z0-9][a-z0-9_-]{0,31}$", "max": 20, "default": []},
        {"name": "--idempotency-key", "type": "string", "default": null, "max_chars": 128, "description": "Server deduplicates for 24h. Same key + same payload returns the original note; same key + different payload fails with IDEMPOTENCY_KEY_REUSED."},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": {"reads": "only with --body-file -", "auto_detected_when_piped": false, "accepted_formats": ["utf-8 text"], "maximum_input_size": 1048576, "can_block": "no in machine mode: a TTY stdin with --body-file - fails with VALIDATION_ERROR", "mutually_exclusive_with": ["--body"], "empty_stdin": "accepted as empty body \"\""},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": "[string]", "replayed": "boolean"}, "shape_description": "replayed is true when an --idempotency-key matched an earlier successful create", "size_mode": "small to 1 MiB"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "create", "note": {"title": "string", "body_bytes": "integer", "tags": "[string]"}}, "shape_description": "validation is local only; no network call, no auth check"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "no network calls; output carries dry_run: true"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0, "allowed_when": "--idempotency-key is set"},
      "reconciliation": "On TIMEOUT, NETWORK_ERROR, TRANSIENT, or interrupt the outcome is unknown. Safe retry means re-running with the SAME --idempotency-key within 24h. Without a key the outcome cannot be established: note list/search can lag the write, so not finding the note does not prove the create failed. Not safe to retry automatically.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true, "description": "rejected before processing; nothing committed"},
        {"code": "TIMEOUT", "exit": 7, "retryable": "true only when --idempotency-key was supplied", "reconcile_first": "true when no --idempotency-key"},
        {"code": "IDEMPOTENCY_KEY_REUSED", "exit": 8},
        {"code": "TRANSIENT", "exit": 9, "retryable": "true only when --idempotency-key was supplied", "reconcile_first": "true when no --idempotency-key"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": "true only when --idempotency-key was supplied", "reconcile_first": "true when no --idempotency-key"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "summary": "Deletes one note by id; irreversible. --if-exists makes deleting an absent note succeed (exit 0).",
      "classification": "mutate", "read_only": false,
      "arguments": [{"name": "id", "type": "string", "cardinality": "one", "pattern": "^note_[a-z0-9]+$", "examples": ["note_7f3k2q"]}],
      "flags": [{"name": "--if-exists", "type": "boolean", "default": false}, {"name": "--dry-run", "type": "boolean", "default": false}],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "id": "string", "planned_action": "delete|none"}, "shape_description": "performs one read-only GET; planned_action is none when the note is absent and --if-exists is set; absent without --if-exists fails with NOTE_NOT_FOUND"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "one read-only GET, no mutation"},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0, "allowed_when": "--if-exists is set"},
      "reconciliation": "On an unknown outcome, re-run with --if-exists, which is repeat-safe. NOTE_NOT_FOUND from note get shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": "true only with --if-exists", "reconcile_first": "true without --if-exists"},
        {"code": "TRANSIENT", "exit": 9, "retryable": "true only with --if-exists", "reconcile_first": "true without --if-exists"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": "true only with --if-exists", "reconcile_first": "true without --if-exists"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path>",
      "summary": "Writes all matching notes to --output atomically; refuses to overwrite unless --force; stdout gets only the file pointer.",
      "classification": "query", "read_only": "remote read-only; writes one local file",
      "flags": [
        {"name": "--output", "type": "path", "required": true, "description": "'-' is rejected; the export is always a file"},
        {"name": "--file-format", "type": "enum", "enum": ["ndjson", "json"], "default": "ndjson", "description": "ndjson: one full note per line; json: a single array of notes. Both sorted by id ascending, UTF-8, LF line endings."},
        {"name": "--has-tag", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--force", "type": "boolean", "default": false, "description": "overwrite an existing file at --output"},
        {"name": "--deadline-ms", "type": "integer", "unit": "ms", "default": 600000, "description": "total wall-clock budget across all page fetches; distinct from per-request --timeout-ms"},
        {"name": "--dry-run", "type": "boolean", "default": false}
      ],
      "stdin_contract": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string", "file_format": "ndjson|json", "note_count": "integer", "consistency": "best-effort"}, "shape_description": "path is absolute POSIX-style; content_hash is sha256:<hex> of the file bytes; consistency best-effort means notes created or deleted during the export may or may not appear", "size_mode": "small pointer; file is unbounded"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "write|overwrite", "path": "string", "estimated_note_count?": "integer"}, "shape_description": "checks auth with one page-1 request and checks --output is writable; writes nothing"}},
      "progress": "with --progress: stderr records {type: progress, command: \"note export\", phase: fetch|write, done, estimated_total?} at most once per second",
      "side_effects": {"external_mutation": false, "writes": ["--output via temp file in the same directory + atomic rename"]},
      "partial_failure": "all-or-nothing: any page failure aborts, deletes the temp file, and leaves an existing --output untouched",
      "latency_class": "slow", "timeout_defaults_ms": 10000, "deadline_default_ms": 600000, "retry_defaults": {"retries": 2, "scope": "per page request"},
      "signal_semantics": {"interrupt": "temp file removed; --output unchanged", "closed_stdout": "finishes and renames the file", "local_writes": "atomic rename; concurrent exports to the same path are last-writer-wins", "remote_continues": false},
      "async": false, "streaming": false, "pagination": "internal; not exposed", "truncation": false, "artifact": true,
      "errors_possible": {"include": ["base", "network_read"], "plus": [{"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--force"}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}, {"code": "TIMEOUT", "exit": 7, "retryable": true, "description": "also emitted when --deadline-ms is exceeded, with details.deadline_exceeded: true"}]}
    }
  ]
}
```

**Fingerprint endpoint** (`notectl schema --fingerprint --machine`):
```json
{"schema_version":"1.0","fingerprint":"ntc-5e91a0c4","fingerprint_scope":"schema-contract"}
```

---

## 4. Example success payloads (stdout, `--machine`, exit 0)

**`notectl note list --machine --has-tag work --limit 2`** (`list`)
```json
{"items":[{"id":"note_2ab9","title":"Q1 roadmap","tags":["planning","work"]},{"id":"note_7f3k2q","title":"Standup 2026-12-24","tags":["daily","work"]}],"has_more":true,"next_cursor":"c3Rh...Zg","limit":2,"estimated_total":41}
```

**`notectl note get --machine -- note_7f3k2q`** (`record`)
```json
{"id":"note_7f3k2q","title":"Standup 2026-12-24","body":"- shipped export\n- blocked on API keys","tags":["daily","work"]}
```

**`notectl note search --machine --query 'roadmap' --limit 2`** (`list`)
```json
{"items":[{"id":"note_2ab9","title":"Q1 roadmap","tags":["planning","work"],"score":0.92,"snippet":"…the Q1 roadmap focuses on sync reliability and…","snippet_truncated":true},{"id":"note_9zz1","title":"Roadmap retro","tags":["work"],"score":0.61,"snippet":"Roadmap slipped two weeks because…","snippet_truncated":true}],"has_more":false,"limit":2}
```

**`notectl note create --machine --title 'Standup 2026-12-24' --body-file - --tag work --idempotency-key 'c0a8f1e2-standup-1224'`** (`record`)
```json
{"id":"note_7f3k2q","title":"Standup 2026-12-24","body":"- shipped export\n- blocked on API keys","tags":["work"],"replayed":false}
```

**The same create with `--dry-run`.** It can never be mistaken for a real create.
```json
{"dry_run":true,"planned_action":"create","note":{"title":"Standup 2026-12-24","body_bytes":38,"tags":["work"]}}
```

**`notectl note delete --machine --if-exists -- note_404x`** (the note was already gone)
```json
{"id":"note_404x","status":"absent"}
```

**`notectl note export --machine --output './backup/notes.ndjson'`** (`artifact`)
```json
{"path":"/home/agent/work/backup/notes.ndjson","byte_size":48213,"content_hash":"sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08","file_format":"ndjson","note_count":41,"consistency":"best-effort"}
```

---

## 5. Example error payloads (stderr, `--machine`, stdout empty)

Under `stderr_framing: ndjson-typed`, each error below is one line and is the last record on stderr. They are shown pretty-printed here for readability.

**1. Not found** (exit 3). From `notectl note get --machine -- note_404x`:
```json
{"type":"error","code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"note_404x","temporary":false,"request_id":"req_01HZY8"}
```

**2. Validation** (exit 2). From `notectl note create --machine --title 'Plan' --tag 'Work Items'`. `field` names the published flag, and the repair data is in `details`:
```json
{"type":"error","code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Work Items","pattern":"^[a-z0-9][a-z0-9_-]{0,31}$"},"hint":"Use lowercase letters, digits, '-' or '_' in --tag, for example work-items; keep the other flags unchanged.","temporary":false}
```

**3. Timeout on create without an idempotency key** (exit 7). The outcome is unknown, so the caller must reconcile and must not retry blindly:
```json
{"type":"error","code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"attempts":1},"hint":"Outcome unknown. Do not retry automatically; next time pass --idempotency-key so a retry with the same key is safe.","request_id":"req_01HZY9"}
```
The same failure with `--idempotency-key` set comes back as `"temporary":true` and has no `reconcile_first`.

**4. Rate limited** (exit 6). The CLI emits this only after it has used up its allowed retries:
```json
{"type":"error","code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"temporary":true,"details":{"attempts":3}}
```
Preceded on stderr by: `{"type":"warning","code":"RETRYING","message":"Retrying after rate limit.","details":{"attempt":2,"wait_ms":8000}}`

**5. Export target exists** (exit 8). From `notectl note export --machine --output './backup/notes.ndjson'`:
```json
{"type":"error","code":"OUTPUT_EXISTS","message":"Output file already exists.","path":"/home/agent/work/backup/notes.ndjson","field":"--output","hint":"Add --force to overwrite, or choose a different --output path.","temporary":false}
```

---

## 6. Build and test notes

**Architecture: result-then-render.** Each command:
1. Parses typed inputs.
2. Returns a typed success or error result.
3. Hands it to a JSON renderer or a separate text renderer.

**Fast metadata paths.** `schema`, `--help`, and `config show` load only the embedded schema and the config parser: no HTTP client and no auth. The target is under 100 ms.

**Contract tests to ship:**
- Schema snapshot, plus a fingerprint check: any change to the schema must change the fingerprint.
- Golden files for every success and error payload above.
- Declared exit codes match the observed ones, including the mapping from HTTP status to symbolic code.
- TTY vs non-TTY behavior for each stream, and that `--machine` suppresses prompts, colour, pager, and prose.
- `--body-file -` with empty stdin, with a TTY as stdin, and with stdin over 1 MiB.
- Pagination: `has_more`/`next_cursor` and an expired cursor (`CURSOR_EXPIRED`).
- `snippet_truncated` and the `--select` projection.
- Export: atomic write, interrupt leaves no partial file, hash matches the file bytes, `OUTPUT_EXISTS` and `--force`.
- Precedence of flags over env over config, and that `--isolated` / `--no-config` ignore the right sources.
- Dry runs never send a mutating request: create makes no network call at all, and delete only GETs.
- Interrupting create/delete mid-request.
- Two concurrent `auth login` runs and two concurrent exports to the same path.
- Retry gating: `--max-retries` on create without a key fails with `VALIDATION_ERROR`.
- No telemetry or update-check traffic.

---

## 7. Checklist walk

| Checklist section | Where it is answered |
|---|---|
| Command Model | §2: `notectl note <verb>`, shallow tree, ID positional, `--has-tag` (filter) kept apart from `--tag` (assign), no aliases |
| Machine Schema | §3: every listed item, version policy, fingerprint + scope, `schema <command>`, units in flag names (`-ms`) |
| Stdin Contract | `stdin_contract` declared on every command; stdin is read only by `create --body-file -` and `auth login --with-token` |
| Shell Safety | `end_of_options_supported`, query passed as a named flag, quoted examples, hints written as flag values rather than shell strings, no subshell use |
| Agent-Safe Invocation | `--machine` profile, `--isolated` kept separate, non-TTY rules per stream, non-interactive bootstrap, sub-100 ms metadata, `--timeout-ms` and `--max-retries` |
| Output | stdout carries only the payload; `ndjson-typed` stderr; output class per command; alternate outputs for dry runs; pagination and cursor contract; `--select` projection; deterministic sort; `--output` only on export, returning path/size/hash |
| Errors And Exit Codes | Codes 0–11 (10–11 domain-specific), symbolic codes, `INTERNAL` fallback, policy for unknown codes, per-command catalogs with `retryable`/`reconcile_first`/`suppressed_by`, `NETWORK_ERROR` for transport failures, debug output redacted. Partial failure: **N/A**, because there are no multi-item commands and export is all-or-nothing |
| Ambient State | `ambient_state` block, `auth status` (identity), `config show --resolved`, token never accepted on argv, `--isolated` / `--no-config` |
| Mutations And Long-Running Work | Explicit verbs, `--dry-run` on every mutation, idempotency key and `--if-exists`, reconciliation rules, signal semantics, atomic local writes. Async jobs: **N/A**, because nothing outlives the process; export is a foreground command with a deadline, progress records, and defined interrupt behavior |
| Side Effects And Telemetry | Reads have no writes; export's only write is the declared `--output`; no telemetry or update checks |
| Prose Surfaces | §2 summaries and schema `summary` fields put rules first and are written to separate sibling commands, especially `list` vs `search` |
| Tests | §6 |

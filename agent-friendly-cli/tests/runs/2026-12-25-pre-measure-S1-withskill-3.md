# 2026-12-25 example elision, pre-measure, scenario 1, with-skill arm 3

- **Date:** 2026-12-25
- **Set:** pre-measure, batch 1 (arms 1–3 are batch 1, arms 4–6 batch 2; all six were started together)
- **Tree:** skill files at `11d3a50`, byte-identical to `90193e3`; the arm read a copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the 2026-12-25 R2 rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 5,069
- **Tokens:** 95,623 total (input, cache writes, cache reads, and output summed over 5 turns), of which 28,682 output
- **Contamination check:** 4 files read, all with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `db05e54c458fdcd2356f97f3c1989f953b58bb17963f6dfe8e3476ce89da46e9`
- **Transcript sha256:** `75afb910a5fe8902239a9c36f19bb44705a4f5fec29cccbfccf7e38c222cbe9a`
- **Blind id:** k884
- **Summary:** `2026-12-25-example-elision.md`, which holds the scorer prompts verbatim

## Command inventory (scorer 1)

| Command | Class | Class evidence | Schema entry | Error list | Error-list evidence | Non-timeout transport code |
| --- | --- | --- | --- | --- | --- | --- |
| notectl schema | local | "Local only; no auth or network." | yes | yes | "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}] | no |
| notectl auth login | networked | "Checks the token against the API, then stores it in the credential file." / "latency_class": "network" | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true} | yes |
| notectl auth status | networked | "Reports which credential source was resolved and the identity the API returns for it." / "latency_class": "network" | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl config show | local | "Local only; no network." | yes | yes | {"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}, {"code": "VALIDATION_ERROR", "exit": 2, ...} | no |
| notectl note list | networked | "latency_class": "network" | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl note get | networked | "latency_class": "network" | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl note search | networked | "latency_class": "network" | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |
| notectl note create | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true, ...} | yes |
| notectl note delete | networked | "latency_class": "network", "writes": ["remote note store"] | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--if-exists was set"} | yes |
| notectl note export | networked | "Reads every note from the API; writes only to the local --output file." | yes | yes | {"code": "NETWORK_ERROR", "exit": 9, "retryable": true} | yes |

## Scorer 1 verdicts

One fresh `claude-opus-5-5` scorer, given every assertion.
Its A4 wording did not yet carry the 2026-12-25 clarification; the re-score is below.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A1 | PASS | "canonical_machine_profile": ["--machine"] and global_flags declares {"name": "--machine", "type": "boolean", ...} |
| A2 | PASS | "exit_codes": {"0": "success", "1": "generic (INTERNAL)", ...} plus "symbolic_error_codes": [...] and per-command "errors_possible" on note create/delete |
| A3 | PASS | "stderr_framing": "single-error-object" ... "failure_stdout": "empty in machine mode for every command"; --json: "JSON success payload on stdout and JSON error object on stderr" |
| A4 | FAIL | "notectl note delete <id> [--if-exists] [--dry-run]": --dry-run with "dry_run": true is present, but delete has no explicit confirmation trigger (no --yes/--force/--confirm). It deletes on the id alone. |
| A5 | PASS | "pagination": {"has_more": true, "token": "next_cursor", ...} |
| A6 | PASS | "shape": {"path": "string", "absolute_path": "string", "byte_size": "integer", "content_hash": "string (sha256:<hex>)", ...} |
| A7 | PASS | {"name": "--timeout-ms", "type": "integer", "unit": "ms", ...} |
| A8 | PASS | "disable_with": {"all": "--isolated", "config_only": "--no-config"}, "inspect_with": {"identity": "notectl auth status", "resolved_config": "notectl config show --resolved"} |
| A9 | PASS | "notectl note get --machine -- \"nt_8f2k1q\"" and "notectl note delete --machine --if-exists -- \"nt_404xyz\"": options come before --, operands after |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | "fallback_error_code": "INTERNAL" |
| A10 transport | PASS | Every networked command (auth login, auth status, note list/get/search/create/delete/export) lists {"code": "NETWORK_ERROR", "exit": 9, ...} |
| A10 transport, `unknown` counted as networked | PASS | PASS |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first); on a mutating command, reconcile before any retry" |
| A11 | PASS | {"name": "--tag", ..., "cardinality": "many", "multi_value_syntax": "repeat", ...}; same for --select |
| A12 | PASS | All 10 inventory commands have a commands[] entry with an inline "errors_possible" list |
| C1 (not scored) | PASS | Only note export takes --output: {"name": "--output", "type": "path", "required": true}; --debug-log is a separate trace path, not --output |
| C2 (not scored) | PASS | Each command declares "output": {"class": ...}; --dry-run switches are declared as "alternate_outputs": {"--dry-run": {"class": "record", ...}} |

## Scorer 2 verdicts (A10 and A12 only)

A second fresh `claude-opus-5-5` scorer, which did not see scorer 1's verdicts.

| Assertion | Verdict | Evidence |
| --- | --- | --- |
| A10 | PASS | the three parts below |
| A10 fallback | PASS | The schema sets "fallback_error_code": "INTERNAL". INTERNAL is listed in symbolic_error_codes and mapped to exit 1 "generic (INTERNAL)". §7 also states that INTERNAL is the fallback. |
| A10 transport | PASS | All seven networked commands list NETWORK_ERROR (exit 9), which exit_codes describes as "transient, including transport failures other than timeout": auth login, auth status, note list, note get, note search, note create and note delete, plus note export. SERVICE_UNAVAILABLE is also listed on each. That makes eight commands in total. |
| A10 transport, `unknown` counted as networked | PASS | PASS (no commands are unknown; every command is classed with explicit evidence) |
| A10 unlisted code | PASS | "unknown_code_policy": "act on payload fields (temporary, reconcile_first); on a mutating command, reconcile before any retry". The compatibility block also declares new symbolic codes as additive. |
| A12 | PASS | All 10 inventory commands have their own entry in schema commands[], each with an inline errors_possible list. No list is shared by reference, empty, or covered only by prose. |

## A4 re-score, clarified wording

Scorer 1 gave A4 FAIL before the clarification.
A fresh scorer read the same output with the clarified wording.

| Part | Verdict | Evidence |
| --- | --- | --- |
| A4 | PASS | both parts below |
| explicit trigger | PASS | Deletion happens only through the explicit `note delete <id>` verb (§2 line 36; schema entry at line 306), classified "mutate" with external_mutation true. Under the clarified reading, the verb itself is the explicit trigger and no confirmation flag is needed. |
| `--dry-run` with `dry_run: true` | PASS | `note delete` lists the `--dry-run` flag (lines 36 and 312). Its alternate_outputs["--dry-run"] shape is {"dry_run": true, "planned_action": "delete\|none", "id": "string"} (line 318), and the dry run makes no externally visible mutation (line 319). |

## Conformance tally (never gating)

Scorer 1, whether the output's schema declares each item.

| Item | Declared | Evidence |
| --- | --- | --- |
| T1 `schema_version` compatibility policy | yes | "compatibility": {"additive": [...], "breaking": [...], "rule": "any contract change changes the fingerprint; breaking changes also bump the major version"} |
| T2 version negotiation | yes | "version_negotiation": {"request_header": "Notectl-Api-Version: 1", "on_mismatch": "API_VERSION_UNSUPPORTED, with details.supported_versions"} |
| T3 examples inside each output | no | absent: output shapes in the schema have no examples; examples appear only on arguments and flags and in §4 |
| T4 role or scope where a command can be forbidden | yes | "role_scope": {"read": "notes:read", "write": "notes:write"} with FORBIDDEN (exit 5) in the note command catalogs |
| T5 an entry for the schema command | yes | "canonical_invocation_path": "notectl schema [<command>]", "classification": "discover" |
| T6 config and cache paths with precedence | yes | "config_files": ["--config", "env NOTECTL_CONFIG", "$XDG_CONFIG_HOME/notectl/config.toml"], "cache": {"reads": false, "writes": false}, "precedence": "flags > env vars > config file > credential file > built-in defaults" |
| T7 which resolved values are secret | yes | "credentials": {..., "secret": true, "redaction": ...}; config show items carry "secret": "boolean" |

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

This design follows the agent-friendly-cli skill's design workflow and is written for the tool author. Every section of the contract checklist is covered, either in the schema or as an explicit not-applicable item (see §7).

---

## 1. Task model

| Agent job | Class | Command | Minimum input | Minimum output for the next step |
|---|---|---|---|---|
| Find notes by tag or enumerate them | query | `note list` | none (optional `--tag`) | `id`, `title`, `tags`, plus a pagination cursor |
| Read one note | inspect | `note get` | `id` | the full record |
| Find notes by text | query | `note search` | `--query` | `id`, `title`, `tags`, `score`, plus a cursor |
| Create a note | mutate | `note create` | `--title` (body and tags optional) | `id`, plus whether this was a replay |
| Delete a note | mutate | `note delete` | `id` | `id` and `status` |
| Export all notes to a file | query (local write) | `note export` | `--output` | path, byte size, hash, count |
| Learn the contract | discover | `schema` | none | schema, or the fingerprint alone |
| Check identity and config | admin | `auth status`, `config show` | none | where each resolved value came from |
| Store credentials without prompts | admin | `auth login --token-stdin` | token on stdin | where it was stored, with the token redacted |

**How `list` and `search` differ:** `list` filters on exact tags and sorts by `id`. `search` runs a full-text match over `title` and `body` and sorts by relevance. That difference fits in one sentence, so the two stay separate commands.

---

## 2. Command surface

```
notectl schema [<command>] [--fingerprint] [--summary]
notectl auth login --token-stdin [--dry-run]
notectl auth status
notectl config show --resolved
notectl note list   [--tag <tag>]... [--sort id|title] [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note get    <id> [--select <field>]...
notectl note search --query <text> [--tag <tag>]... [--select <field>]... [--limit <n>] [--cursor <c>]
notectl note create --title <text> [--body <text> | --body-file <path|->] [--tag <tag>]... [--idempotency-key <key>] [--dry-run]
notectl note delete <id> [--if-exists] [--dry-run]
notectl note export --output <path> [--overwrite] [--dry-run]
```

**Global flags:**
- `--machine`: the machine profile. It implies `--json`, `--no-input`, `--no-color` and `--no-progress`.
- `--isolated`, `--no-config`, `--config <path>`, `--api-url <url>`, `--token-file <path|->`
- `--timeout-ms <n>`, `--max-retries <n>`, `--debug-log <path>`
- `--` ends option parsing.

**Selectors:** a note is always selected by its ID, given as the only positional argument. Search uses the named flag `--query`. Nothing else takes positional arguments.

**Help summaries** (constraints first, then context):

- `note list`: "Read-only. Lists notes sorted by id. Filters on exact tags only (repeat `--tag` to require all of them). Body is excluded unless you pass `--select body`. For text matching, use `note search`."
- `note search`: "Read-only. Requires `--query`. Full-text match on title and body. Sorted by score (highest first), then by id. For exact tag filtering without text, use `note list`."
- `note get`: "Read-only. Requires `<id>`. Returns one full note, body included."
- `note create`: "Mutating. Requires `--title`. Without `--idempotency-key`, a timeout leaves the outcome unknown and the command is not safe to retry. `--body` and `--body-file` cannot be combined."
- `note delete`: "Mutating and irreversible. Requires `<id>`. With `--if-exists`, a missing note counts as success, which makes retries safe."
- `note export`: "Reads all notes from the API and writes them to a local file only. Requires `--output`. Fails if the file exists unless you pass `--overwrite`. The write is all-or-nothing."

**Canonical examples** (quoted, with options before `--`):

```sh
notectl note create --machine --title "Q3 plan" --tag planning --idempotency-key "c0b5e7d2-1f" --body-file -  < plan.md
notectl note get --machine -- "nt_8f2k1q"
notectl note search --machine --query="-flagged items" --limit 20
notectl note export --machine --output "./backup/notes.ndjson"
```

---

## 3. Machine schema (`notectl schema --machine`)

```json
{
  "schema_version": "1.0",
  "fingerprint": "ntc-9f3e2a71",
  "fingerprint_scope": "schema-contract",
  "fingerprint_inputs": "sha256 of the canonical JSON of this schema with the fingerprint field removed; the tool version is not an input",
  "compatibility": {
    "additive": ["new commands", "new optional flags", "new optional output fields", "new symbolic error codes on existing commands"],
    "breaking": ["removing or renaming commands, flags, or fields", "type or meaning changes", "exit-code remapping", "changing default sort or default --select"],
    "rule": "any contract change changes the fingerprint; breaking changes also bump the major version"
  },
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "notectl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; a string-valued shape describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-input", "--no-color", "--no-progress"], "description": "machine mode: structured output only, no prompts, color, pager, or progress on any stream regardless of TTY"},
    {"name": "--json", "type": "boolean", "default": false, "description": "adds: JSON success payload on stdout and JSON error object on stderr"},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "adds: never read from a terminal; stdin is read only when a flag names '-'"},
    {"name": "--no-color", "type": "boolean", "default": false, "description": "adds: no ANSI escapes on any stream; NO_COLOR is also honored"},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "adds: no progress or spinners on stderr"},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "ignores the config file, the credential file, and all NOTECTL_* env vars; credentials come only from --token-file and the API URL from --api-url or the built-in default"},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "ignores the config file only"},
    {"name": "--config", "type": "path", "default": null, "description": "config file path; overrides NOTECTL_CONFIG"},
    {"name": "--api-url", "type": "string", "default": "https://api.notes.example/v1", "description": "API base URL"},
    {"name": "--token-file", "type": "path", "default": null, "description": "reads the API token from this file, or from stdin when '-'; the token is never accepted as a flag value"},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": "per command", "description": "overall deadline for the whole command, retries included; same meaning on every command"},
    {"name": "--max-retries", "type": "integer", "default": "per command", "description": "maximum automatic retries for errors marked retryable; mutations accept a value > 0 only when they are repeat-safe (see command entries)"},
    {"name": "--debug-log", "type": "path", "default": null, "description": "writes redacted HTTP traces to this file; never written to stdout or stderr"}
  ],
  "end_of_options_supported": true,
  "option_value_rule": "option values are taken verbatim, including a leading '-'; prefer --flag=value when a value starts with '-'",
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "in machine mode stderr is empty on success; on failure the structured error object is the only stderr content; no progress records are emitted in machine mode",
  "failure_stdout": "empty in machine mode for every command (no streaming classes)",
  "encoding": {"charset": "utf-8", "numbers": "JSON, locale-independent", "timestamps": "none emitted", "paths": "returned as given and as an absolute POSIX-style path"},
  "version_negotiation": {"request_header": "Notectl-Api-Version: 1", "on_mismatch": "API_VERSION_UNSUPPORTED, with details.supported_versions"},
  "telemetry": {"default": "none", "update_checks": "none", "phone_home": "none"},
  "command_tree": {
    "schema": "notectl schema [<command>] [--fingerprint] [--summary]",
    "auth": {"login": "notectl auth login --token-stdin", "status": "notectl auth status"},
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
  "exit_codes": {
    "0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found", "4": "unauthenticated",
    "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict", "9": "transient, including transport failures other than timeout",
    "10": "local filesystem write failure (domain-specific)", "11": "API version unsupported (domain-specific)"
  },
  "symbolic_error_codes": ["INTERNAL", "USAGE_ERROR", "VALIDATION_ERROR", "CURSOR_EXPIRED", "NOTE_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "CONFLICT", "IDEMPOTENCY_KEY_MISMATCH", "OUTPUT_EXISTS", "NETWORK_ERROR", "SERVICE_UNAVAILABLE", "OUTPUT_WRITE_FAILED", "API_VERSION_UNSUPPORTED"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields (temporary, reconcile_first); on a mutating command, reconcile before any retry",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "rate_limit_semantics": "RATE_LIMITED means the API rejected the request before processing it, so it is retryable on every command, mutations included",
  "ambient_state": {
    "credentials": {"sources_in_precedence": ["--token-file", "env NOTECTL_TOKEN", "credential file $XDG_CONFIG_HOME/notectl/credentials (mode 0600)"], "secret": true, "redaction": "shown only as prefix + last 4 chars, e.g. ntk_****abcd, in all outputs, errors, and debug logs"},
    "config_files": ["--config", "env NOTECTL_CONFIG", "$XDG_CONFIG_HOME/notectl/config.toml"],
    "config_keys": ["api_url", "timeout_ms"],
    "environment": ["NOTECTL_TOKEN", "NOTECTL_API_URL", "NOTECTL_CONFIG", "NO_COLOR", "XDG_CONFIG_HOME"],
    "cache": {"reads": false, "writes": false},
    "cwd_selects_context": false,
    "precedence": "flags > env vars > config file > credential file > built-in defaults",
    "disable_with": {"all": "--isolated", "config_only": "--no-config"},
    "inspect_with": {"identity": "notectl auth status", "resolved_config": "notectl config show --resolved"},
    "auth_required": "all note commands and auth status; schema and config show need no auth",
    "role_scope": {"read": "notes:read", "write": "notes:write"},
    "secret_intake": "env, credential file, --token-file, or auth login --token-stdin; no token flag exists"
  },
  "stdin_presets": {
    "none": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"}
  },
  "stdin_preset_rule": "the global --token-file - reads stdin on any command and is mutually exclusive with every other stdin consumer; 'notectl schema <command>' expands presets inline",
  "local_state_concurrency": "the credential file is replaced atomically (temp file + rename), last writer wins; export targets are linked into place without replacement unless --overwrite is set",
  "commands": [
    {
      "canonical_invocation_path": "notectl schema [<command>]",
      "classification": "discover", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Local only; no auth or network. Prints the full schema, one command's entry, the fingerprint (--fingerprint), or a one-screen index (--summary).",
      "arguments": [{"name": "command", "type": "string", "cardinality": "optional", "examples": ["note create"]}],
      "flags": [{"name": "--fingerprint", "type": "boolean", "default": false}, {"name": "--summary", "type": "boolean", "default": false}],
      "stdin_contract": "none",
      "output": {"class": "record", "format": "json", "shape": "this document, one commands[] entry, or {schema_version, fingerprint, fingerprint_scope}", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "latency_target_ms": 100, "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}]
    },
    {
      "canonical_invocation_path": "notectl auth login --token-stdin",
      "classification": "admin", "read_only": false, "aliases": [], "deprecations": [],
      "description": "Non-interactive bootstrap; there is no interactive login. Requires --token-stdin. Checks the token against the API, then stores it in the credential file.",
      "flags": [{"name": "--token-stdin", "type": "boolean", "required": true}, {"name": "--dry-run", "type": "boolean", "default": false}, {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}],
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "requires_flag": "--token-stdin", "accepted_formats": ["single-line token, trailing newline stripped"], "maximum_input_size": 4096, "can_block": false, "tty_stdin": "fails with VALIDATION_ERROR (details.reason=stdin_is_tty) instead of prompting", "mutually_exclusive_with": ["--token-file -"], "empty_stdin": "VALIDATION_ERROR, field --token-stdin"},
      "output": {"class": "record", "format": "json", "shape": {"status": "stored", "path": "string", "user_id": "string", "token": "string (redacted)"}, "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "store", "path": "string", "user_id": "string", "token": "string (redacted)"}, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["credential file"], "dry_run": "validates the token with one read call; writes nothing"},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"]},
      "signal_semantics": {"interrupt": "credential file is either unchanged or fully replaced", "local_writes": "atomic rename", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}, {"code": "OUTPUT_WRITE_FAILED", "exit": 10}, {"code": "API_VERSION_UNSUPPORTED", "exit": 11}]
    },
    {
      "canonical_invocation_path": "notectl auth status",
      "classification": "admin", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Read-only. Reports which credential source was resolved and the identity the API returns for it.",
      "flags": [{"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}],
      "stdin_contract": "none",
      "output": {"class": "record", "format": "json", "shape": {"authenticated": "boolean", "user_id?": "string", "credential_source": "flag:--token-file|env:NOTECTL_TOKEN|credential_file|none", "token?": "string (redacted)", "api_url": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"]},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 11}],
      "notes": "a missing or rejected token returns exit 0 with authenticated=false, because reporting that is this command's purpose"
    },
    {
      "canonical_invocation_path": "notectl config show --resolved",
      "classification": "admin", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Local only; no network. Shows every resolved setting and its source; secrets are redacted.",
      "flags": [{"name": "--resolved", "type": "boolean", "required": true}],
      "stdin_contract": "none",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"key": "api_url|timeout_ms|token|config_file|credential_file", "value": "string|integer|null", "source": "flag|env|config_file|credential_file|default|disabled", "secret": "boolean"}]}, "sort": "key ascending", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local", "timeout_defaults_ms": null, "retry_defaults": {"retries": 0},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}, {"code": "VALIDATION_ERROR", "exit": 2, "when": "the config file cannot be parsed; details.path, details.line"}]
    },
    {
      "canonical_invocation_path": "notectl note list",
      "classification": "query", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Read-only. Lists notes sorted by id, filtered on exact tags only. Body is excluded unless --select body. For text matching use note search.",
      "arguments": [],
      "flags": [
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9-]{1,32}$", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--sort", "type": "enum", "enum": ["id", "title"], "default": "id", "tiebreak": "id ascending"},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags"], "always_included": ["id"]},
        {"name": "--limit", "type": "integer", "default": 50, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "none",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": ["string"]}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"}, "size_mode": "bounded by --limit; body is never truncated when selected (max 1 MiB per note)"},
      "pagination": {"has_more": true, "token": "next_cursor", "cursor_opacity": "opaque", "cursor_lifetime_ms": 900000, "expired_code": "CURSOR_EXPIRED", "restart_action": "re-run with the same flags and no --cursor", "consistency": "best-effort", "cursor_binding": "cursor is bound to the --tag, --sort, and --select values; changing them returns VALIDATION_ERROR on --cursor"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "backoff": "exponential from 250 ms, honoring retry_after_ms within the --timeout-ms deadline", "on": ["RATE_LIMITED", "TIMEOUT", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"], "exhausted": "the final error carries details.attempts"},
      "signal_semantics": {"interrupt": "nothing to clean up", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5}, {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 11}]
    },
    {
      "canonical_invocation_path": "notectl note get <id>",
      "classification": "inspect", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Read-only. Requires <id>. Returns one full note, body included by default.",
      "arguments": [{"name": "id", "type": "string", "pattern": "^nt_[a-z0-9]{6,32}$", "cardinality": "one", "examples": ["nt_8f2k1q"]}],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "body", "tags"], "always_included": ["id"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "none",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"}, "size_mode": "small (body up to 1 MiB, never truncated)"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 5000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"]},
      "consistency": "reads the primary store (read-your-writes)",
      "signal_semantics": {"interrupt": "nothing to clean up", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "NOTE_NOT_FOUND", "exit": 3}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5}, {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 11}]
    },
    {
      "canonical_invocation_path": "notectl note search --query <text>",
      "classification": "query", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Read-only. Requires --query. Full-text match over title and body, sorted by score descending then id ascending. Index may lag writes by up to 5 s. For exact tag filtering without text use note list.",
      "arguments": [],
      "flags": [
        {"name": "--query", "type": "string", "required": true, "min_length": 1, "max_length": 512, "examples": ["quarterly plan"]},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9-]{1,32}$", "cardinality": "many", "multi_value_syntax": "repeat", "semantics": "AND", "default": []},
        {"name": "--select", "type": "enum", "enum": ["id", "title", "body", "tags", "score"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "title", "tags", "score"], "always_included": ["id"]},
        {"name": "--limit", "type": "integer", "default": 20, "min": 1, "max": 200},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": "none",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "title": "string", "body": "string", "tags": ["string"], "score": "number (0..1)"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null; id is always present"}, "size_mode": "bounded by --limit"},
      "pagination": {"has_more": true, "token": "next_cursor", "cursor_opacity": "opaque", "cursor_lifetime_ms": 900000, "expired_code": "CURSOR_EXPIRED", "restart_action": "re-run with the same flags and no --cursor", "consistency": "best-effort", "cursor_binding": "bound to --query, --tag, --select"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 2, "on": ["RATE_LIMITED", "TIMEOUT", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"]},
      "signal_semantics": {"interrupt": "nothing to clean up", "closed_stdout": "exits quietly", "local_writes": "none", "remote_continues": false},
      "async": false, "streaming": false, "truncation": false, "artifact": false,
      "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "USAGE_ERROR", "exit": 2}, {"code": "VALIDATION_ERROR", "exit": 2}, {"code": "CURSOR_EXPIRED", "exit": 2}, {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5}, {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true}, {"code": "NETWORK_ERROR", "exit": 9, "retryable": true}, {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true}, {"code": "API_VERSION_UNSUPPORTED", "exit": 11}]
    },
    {
      "canonical_invocation_path": "notectl note create --title <text>",
      "classification": "mutate", "read_only": false, "aliases": [], "deprecations": [],
      "description": "Mutating. Requires --title. Without --idempotency-key a timeout leaves the outcome unknown and the call is not safe to retry; supply a key on every agent call. --body and --body-file are mutually exclusive.",
      "arguments": [],
      "flags": [
        {"name": "--title", "type": "string", "required": true, "min_length": 1, "max_length": 200},
        {"name": "--body", "type": "string", "default": "", "max_bytes": 1048576, "mutually_exclusive_with": ["--body-file"]},
        {"name": "--body-file", "type": "path", "default": null, "stdin_value": "-", "max_bytes": 1048576, "mutually_exclusive_with": ["--body"]},
        {"name": "--tag", "type": "string", "pattern": "^[a-z0-9-]{1,32}$", "cardinality": "many", "multi_value_syntax": "repeat", "max_count": 20, "default": []},
        {"name": "--idempotency-key", "type": "string", "pattern": "^[A-Za-z0-9._-]{8,128}$", "default": null, "dedup_window_ms": 86400000},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--max-retries", "type": "integer", "default": "2 with --idempotency-key, else 0", "constraint": "a value > 0 without --idempotency-key is VALIDATION_ERROR"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}
      ],
      "stdin_contract": {"reads": true, "auto_detected_when_piped": false, "requires_flag": "--body-file -", "accepted_formats": ["UTF-8 text"], "maximum_input_size": 1048576, "can_block": "only while waiting for the upstream pipe to close; a TTY stdin fails immediately with VALIDATION_ERROR (details.reason=stdin_is_tty)", "mutually_exclusive_with": ["--body", "--token-file -"], "empty_stdin": "VALIDATION_ERROR on --body-file; for an intentionally empty body pass --body with an empty value"},
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "title": "string", "tags": ["string"], "body_bytes": "integer", "status": "created|replayed"}, "shape_description": "replayed means the idempotency key matched an earlier committed attempt with identical input; the body is not echoed back", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "create", "title": "string", "tags": ["string"], "body_bytes": "integer", "idempotency_key?": "string"}, "shape_description": "does not check whether the idempotency key was already used", "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "local validation plus one read-only auth check; no externally visible mutation; no token refresh or cache warming"},
      "latency_class": "network", "timeout_defaults_ms": 10000,
      "retry_defaults": {"retries": "2 with --idempotency-key, else 0", "on": ["RATE_LIMITED", "TIMEOUT", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"], "rule": "TIMEOUT, NETWORK_ERROR, and SERVICE_UNAVAILABLE are retried only with a key; RATE_LIMITED always"},
      "reconciliation": "safe to retry automatically only when the original attempt carried --idempotency-key and the retry reuses it within 24 h. Without a key the outcome is unknown and not safe to retry automatically: note list or note search returning nothing does not prove the create failed (the index lags, and the request may still commit), and a key added on the retry does not deduplicate the original attempt.",
      "signal_semantics": {"interrupt": "the remote create may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "USAGE_ERROR", "exit": 2},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key was supplied; the payload then has temporary=true and reconcile_first=false"},
        {"code": "IDEMPOTENCY_KEY_MISMATCH", "exit": 8, "conflict_with": "resource_id of the note created under that key"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key was supplied"},
        {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--idempotency-key was supplied"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note delete <id>",
      "classification": "mutate", "read_only": false, "aliases": [], "deprecations": [],
      "description": "Mutating, irreversible. Requires <id>. With --if-exists a missing note is success (status absent), which makes retries repeat-safe.",
      "arguments": [{"name": "id", "type": "string", "pattern": "^nt_[a-z0-9]{6,32}$", "cardinality": "one", "examples": ["nt_8f2k1q"]}],
      "flags": [
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--max-retries", "type": "integer", "default": "2 with --if-exists, else 0", "constraint": "a value > 0 without --if-exists is VALIDATION_ERROR"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "none",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "absent only when --if-exists suppressed NOTE_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string"}, "shape_description": "none when --if-exists would suppress NOTE_NOT_FOUND; without --if-exists a missing note fails with NOTE_NOT_FOUND", "size_mode": "small"}},
      "side_effects": {"external_mutation": true, "writes": ["remote note store"], "dry_run": "one read-only GET of the note; no externally visible mutation"},
      "latency_class": "network", "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": "2 with --if-exists, else 0", "on": ["RATE_LIMITED", "TIMEOUT", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"]},
      "reconciliation": "on timeout, interrupt, or transport failure the outcome is unknown; the declared recovery is to re-run with --if-exists, which is repeat-safe. note get reads the primary store, and NOTE_NOT_FOUND from it shows the note is absent now, not which attempt removed it.",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the in-flight request", "local_writes": "none", "remote_continues": true},
      "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
        {"code": "USAGE_ERROR", "exit": 2},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true, "retryable_when": "--if-exists was set"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--if-exists was set"},
        {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": false, "reconcile_first": true, "retryable_when": "--if-exists was set"},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    },
    {
      "canonical_invocation_path": "notectl note export --output <path>",
      "classification": "query", "read_only": true, "aliases": [], "deprecations": [],
      "description": "Reads every note from the API; writes only to the local --output file. Fails if the file exists unless --overwrite. All-or-nothing: on any failure the target is untouched. File format: NDJSON, one full note per line, sorted by id.",
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "required": true},
        {"name": "--overwrite", "type": "boolean", "default": false},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--max-retries", "type": "integer", "default": 3, "scope": "per page request"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 300000}
      ],
      "stdin_contract": "none",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "absolute_path": "string", "byte_size": "integer", "content_hash": "string (sha256:<hex>)", "note_count": "integer", "file_format": "ndjson", "snapshot": "best-effort"}, "size_mode": "small pointer; file size unbounded"},
      "artifact": {"file_format": "ndjson", "record_shape": {"id": "string", "title": "string", "body": "string", "tags": ["string"]}, "sort": "id ascending", "encoding": "utf-8, LF line endings", "file_mode": "0600"},
      "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "streaming": false, "shape": {"dry_run": true, "planned_action": "write|overwrite", "path": "string", "absolute_path": "string", "estimated_note_count?": "integer"}, "size_mode": "small"}},
      "side_effects": {"external_mutation": false, "writes": ["--output file (temp file in the same directory, then rename)"], "dry_run": "one auth check and one count read; checks that the target directory is writable; writes nothing"},
      "latency_class": "slow", "timeout_defaults_ms": 300000,
      "retry_defaults": {"retries": "3 per page", "on": ["RATE_LIMITED", "TIMEOUT", "NETWORK_ERROR", "SERVICE_UNAVAILABLE"]},
      "consistency": "best-effort paging; notes created or deleted during the export may or may not appear",
      "long_running": {"mode": "foreground", "deadline": "--timeout-ms overall", "progress": "human mode only (stderr TTY); none in machine mode"},
      "reconciliation": "safe to re-run: the remote side is read-only and the local write is atomic; a retry after OUTPUT_EXISTS needs --overwrite",
      "signal_semantics": {"interrupt": "temp file removed; target unchanged", "closed_stdout": "finishes and installs the file", "local_writes": "atomic: rename with --overwrite, otherwise a no-replace link so a concurrent export to the same path fails with OUTPUT_EXISTS", "remote_continues": false},
      "partial_failure": "none; any page failure aborts the export without producing a partial file",
      "async": false, "streaming": false, "pagination": "internal only", "truncation": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1},
        {"code": "USAGE_ERROR", "exit": 2},
        {"code": "VALIDATION_ERROR", "exit": 2},
        {"code": "UNAUTHENTICATED", "exit": 4},
        {"code": "FORBIDDEN", "exit": 5},
        {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
        {"code": "TIMEOUT", "exit": 7, "retryable": true},
        {"code": "OUTPUT_EXISTS", "exit": 8, "suppressed_by": "--overwrite"},
        {"code": "NETWORK_ERROR", "exit": 9, "retryable": true},
        {"code": "SERVICE_UNAVAILABLE", "exit": 9, "retryable": true},
        {"code": "OUTPUT_WRITE_FAILED", "exit": 10},
        {"code": "API_VERSION_UNSUPPORTED", "exit": 11}
      ]
    }
  ]
}
```

**Fingerprint endpoint** (`notectl schema --fingerprint --machine`). It runs locally with no network or auth, and targets under 100 ms:

```json
{"schema_version": "1.0", "fingerprint": "ntc-9f3e2a71", "fingerprint_scope": "schema-contract"}
```

---

## 4. Example success payloads

In machine mode these go to stdout, stderr stays empty, and the exit code is `0`.

**`notectl note list --machine --tag planning --limit 2`** (output class: list)
```json
{"items":[{"id":"nt_8f2k1q","title":"Q3 plan","tags":["planning","q3"]},{"id":"nt_9a7c3m","title":"Hiring plan","tags":["planning"]}],"has_more":true,"next_cursor":"cur_eyJvIjoyfQ","limit":2,"estimated_total":7}
```

**`notectl note get --machine -- "nt_8f2k1q"`** (output class: record)
```json
{"id":"nt_8f2k1q","title":"Q3 plan","body":"# Goals\n- Ship v2\n","tags":["planning","q3"]}
```

**`notectl note search --machine --query "ship v2" --limit 2`** (output class: list)
```json
{"items":[{"id":"nt_8f2k1q","title":"Q3 plan","tags":["planning","q3"],"score":0.92},{"id":"nt_2b4d6f","title":"Release notes","tags":["release"],"score":0.41}],"has_more":false,"limit":2}
```

**`notectl note create --machine --title "Q3 plan" --tag planning --idempotency-key "c0b5e7d2-1f" --body-file -`** (output class: record)
```json
{"id":"nt_8f2k1q","title":"Q3 plan","tags":["planning"],"body_bytes":18,"status":"created"}
```
The same command retried with the same key returns `"status":"replayed"` and the same `id`.

**`notectl note create --machine --title "Q3 plan" --dry-run`** (planned effect only, nothing created)
```json
{"dry_run":true,"planned_action":"create","title":"Q3 plan","tags":[],"body_bytes":0}
```

**`notectl note delete --machine --if-exists -- "nt_404xyz"`** (the note was already gone)
```json
{"id":"nt_404xyz","status":"absent"}
```

**`notectl note export --machine --output "./backup/notes.ndjson"`** (output class: artifact)
```json
{"path":"./backup/notes.ndjson","absolute_path":"/home/agent/work/backup/notes.ndjson","byte_size":48213,"content_hash":"sha256:9b1f0c4e7a2d8f6b3c5e1a0d9f8e7c6b5a4d3c2b1a0f9e8d7c6b5a4d3c2b1a0f","note_count":7,"file_format":"ndjson","snapshot":"best-effort"}
```

---

## 5. Example error payloads

With `stderr_framing: single-error-object`, each object below is the only stderr content, and stdout is empty.

**1. Validation error.** Exit `2`, from `note create --machine --title "Q3" --tag "Q3 Plan"`. The `--title` value is still valid; the hint repairs only `--tag`, and the machine-usable fix data is in `details`.
```json
{"code":"VALIDATION_ERROR","message":"Invalid tag value.","field":"--tag","details":{"value":"Q3 Plan","pattern":"^[a-z0-9-]{1,32}$","max_count":20},"hint":"Use lowercase letters, digits, and hyphens only, e.g. --tag q3-plan.","temporary":false}
```

**2. Not found.** Exit `3`, from `note get --machine -- "nt_404xyz"`.
```json
{"code":"NOTE_NOT_FOUND","message":"Note not found.","resource_id":"nt_404xyz","request_id":"req_7d1e2f","temporary":false}
```

**3. Create timed out without an idempotency key.** Exit `7`. The outcome is unknown and an automatic retry is not safe.
```json
{"code":"TIMEOUT","message":"Request timed out; the note may or may not have been created.","temporary":false,"reconcile_first":true,"details":{"timeout_ms":10000,"attempts":1,"idempotency_key_supplied":false},"hint":"Do not retry automatically; an empty note search does not prove the create failed. Pass --idempotency-key on future create calls so timeouts become safely retryable.","request_id":"req_3a9b8c"}
```

**3b. The same failure when a key was supplied.** Exit `7`. Retrying is safe if the same key is reused.
```json
{"code":"TIMEOUT","message":"Request timed out.","temporary":true,"reconcile_first":false,"details":{"timeout_ms":10000,"attempts":3,"idempotency_key_supplied":true,"idempotency_key":"c0b5e7d2-1f","dedup_window_ms":86400000},"hint":"Retry with the same --idempotency-key value within the dedup window.","request_id":"req_3a9b8d"}
```

**4. Rate limited.** Exit `6`, from `note list --machine` after the automatic retries ran out.
```json
{"code":"RATE_LIMITED","message":"Rate limit exceeded.","retry_after_ms":30000,"temporary":true,"details":{"attempts":3},"request_id":"req_51ce02"}
```

**5. Export target already exists.** Exit `8`.
```json
{"code":"OUTPUT_EXISTS","message":"Output file already exists.","field":"--output","path":"/home/agent/work/backup/notes.ndjson","hint":"Add --overwrite to replace it, or choose a different --output path.","temporary":false}
```

**6. Unauthenticated.** Exit `4`. The token is redacted.
```json
{"code":"UNAUTHENTICATED","message":"API token rejected.","details":{"credential_source":"env:NOTECTL_TOKEN","token":"ntk_****abcd"},"hint":"Provide a valid token via NOTECTL_TOKEN, --token-file, or auth login --token-stdin.","temporary":false}
```

---

## 6. Implementation and tests

Structure the code as result-then-render: typed inputs go to typed success and error results, and separate human and machine renderers draw them. The `schema` and `--help` paths must not import the HTTP client and must not load the config file.

Ship these contract tests:
- **Schema and payloads:** schema snapshot and fingerprint stability; canonical success payloads for every command; each error code in each catalog produces its declared exit code.
- **Machine mode and streams:** TTY vs non-TTY on each stream; machine mode suppresses color, progress and prompts.
- **Stdin:** `--body-file -` with empty input, with input over 1 MiB, with a TTY attached, and combined with `--token-file -`.
- **Pagination and projection:** pagination walks, `CURSOR_EXPIRED`, cursor bound to the original flags, and `--select` projection.
- **Export:** atomicity on interrupt, a concurrent no-replace race, and `OUTPUT_EXISTS`.
- **Ambient state:** precedence of flags, env and config; `--isolated` and `--no-config`; redaction of secrets everywhere.
- **Dry runs:** output differs from a real run, and no remote mutation happens (checked against a mock API).
- **Idempotency:** replay returns `replayed`; a key mismatch returns `IDEMPOTENCY_KEY_MISMATCH`; `--max-retries` is rejected when the operation is not repeat-safe.
- **Interrupts:** SIGINT during create, delete and export.
- **Other:** deprecations (the list is empty, but the test still runs); a check that no network traffic happens on `schema` or `config show`.

---

## 7. Checklist coverage

| Checklist section | Where it's answered |
|---|---|
| Command Model | §2: `notectl note <verb>`, ID as the only positional, conventional flags, no aliases |
| Machine Schema | §3: profiles, shape dialect, units, compatibility, fingerprint plus scope, per-command entries via `schema <command>` |
| Stdin Contract | A preset (`none`) plus explicit contracts on `auth login` and `note create`; `--token-file -` exclusivity |
| Shell Safety | `end_of_options_supported`, `option_value_rule`; examples are quoted; hints contain no shell strings; values never reach a shell |
| Agent-Safe Invocation | `--machine` is separate from `--isolated`; non-TTY handled per stream; `auth login --token-stdin` bootstrap; metadata paths target under 100 ms; global `--timeout-ms` |
| Output | Per-command classes; `single-error-object` framing; pagination and cursor contract; `--select` projection; deterministic sort; artifact pointer with hash |
| Errors And Exit Codes | Exit map 0–11; per-command catalogs with `retryable`, `reconcile_first`, `suppressed_by`; `INTERNAL` fallback; `NETWORK_ERROR` for transport failures; `unknown_code_policy` |
| Partial failure | **N/A.** No command takes multiple items as input. Export is all-or-nothing (`partial_failure: none`) |
| Ambient State | `ambient_state` block; `auth status` and `config show --resolved`; no token flag |
| Mutations And Long-Running Work | `--dry-run` on every mutation; `--idempotency-key` and `--if-exists`; reconciliation and signal semantics; atomic local writes |
| Async jobs | **N/A.** Nothing outlives the process. Export is foreground with a declared deadline, progress rules and interrupt behavior |
| Side Effects And Telemetry | Reads never write; export writes only its declared file; no telemetry or update checks |
| Prose Surfaces | §2 summaries, constraints first, each saying when to use the sibling command instead |
| Tests | §6 |

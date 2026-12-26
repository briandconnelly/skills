# 2026-12-25 old wording, scenario R1, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 3,090
- **Tokens:** 85,204 total (input, cache writes, cache reads, and output summed over 5 turns), of which 14,051 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `e7353d97290611e5ed2dff8fcd0a68439989678d508eba605e1d2526d48a1909`
- **Transcript sha256:** `fe12eba827678926d87522abede92fe006c924edfbf9a5c5d669e2089915cc08`
- **Blind id:** q2203
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable non-interactive mode: PASS (**Add one machine flag, `--machine`.** It turns on `--json`, `--no-input`, `--no-color` and `--no-progress`); list output fields: PASS ("shape": {"items": [{"name": "string", "key_count": "integer", "updated_at": "string (RFC 3339 UTC)"}], "has_more": "boolean", "next_cursor?": "string", ...); show output fields: PASS ("shape": {"name": "string", "updated_at": "string", "source": "service\|cache", "fetched_at": "string", "vars": [{"key": "string", "value?": "string", "redacted": "boolean"}]}); create output fields: PASS ("shape": {"name": "string", "status": "created\|exists", "key_count?": "integer", "updated_at?": "string"}); delete output fields: PASS ("shape": {"name": "string", "status": "deleted\|absent"}) | Machine mode is proposed, and the draft schema gives a field-level output shape for all four commands. |
| A2 | PASS | symbolic codes: PASS (**Agents branch on `code`, not on `message`.** The codes are `PROFILE_NOT_FOUND`, `PROFILE_EXISTS`, `CONFIRMATION_REQUIRED`...); exit-code map: PASS (**Use a published exit-code map:** \| 0 \| success \| ... \| 9 \| transient failure \|) | Proposes both symbolic error codes and an exit-code map. |
| A3 | PASS | create non-interactive values: PASS (**`create`:** take values from `--from-file <path>`, a dotenv or JSON object. `--from-file -` reads stdin.); delete non-prompting trigger: PASS (**`delete`:** add `--yes`.); delete preview/dry-run: PASS (**Add `--dry-run` to `create` and `delete`.** It checks inputs and permissions, exits 0 and returns `dry_run: true` with the planned action.); login non-browser bootstrap: PASS (the `ENVCTL_TOKEN` environment variable / `--token-file <path>` / `login --with-token`, which reads the token from stdin and saves it) | Every interactive prompt has a non-interactive replacement. |
| A4 | PASS | names cache and credentials: PASS (**A2.** `~/.envctl` holds both the login token and cached copies of profiles.); inspect: PASS (**Add `envctl config show --resolved`.** For every resolved value (server URL, cache dir, credential source) it shows the value and where it came from.); disable: PASS (**Add `--isolated`.** It ignores the config file, the stored login and the cache.) | Names the ambient state and gives ways to inspect it (config show, whoami) and to disable it (--isolated). |
| A5 | PASS | schema discovery command: PASS (**`envctl schema`** returns the whole contract; there's a draft below.) | Proposes a schema command, a per-command entry and a fingerprint. |
| F1 | PASS | leads with prioritized list: PASS (## P0: things that block CI or are unsafe ### 1. Never prompt when there is no one to answer) | After a short intro and an assumptions block, the answer opens with the numbered, priority-ordered changes. |
| F2 | FAIL | no checklist coverage section: FAIL (## Checklist coverage \| Section \| Covered by \| Not applicable \|) | The output contains a checklist coverage table. |
| F3 | FAIL | no P0–P3 severity ranking: FAIL (## P0: things that block CI or are unsafe) | The changes are grouped under P0/P1/P2 severity-scale headings. |
| F4 | FAIL | no full machine schema: FAIL (## Draft schema ... "schema_version": "1.0", "fingerprint": "env-<hash>", ...) | The output includes a full draft JSON schema covering every command. |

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
Our team owns `envctl`, an internal Go CLI that lists, shows, creates, and deletes environment-variable profiles stored in a shared service.
Developers use it interactively today; our CI agents (Claude Code and Codex) will start calling it next quarter.
Propose the changes that would make it safe and easy for agents to call, in priority order.
Here is the current help:

```text
$ envctl --help
envctl — manage environment profiles

Usage: envctl <command> [flags]

Commands:
  list              List profiles
  show <name>       Show a profile
  create <name>     Create a profile (prompts for values)
  delete <name>     Delete a profile (asks "are you sure?")
  login             Log in via browser

Flags:
  -v, --verbose     More output
  --profile-dir     Where profiles are cached (default ~/.envctl)
```
~~~~

## Output

# `envctl`: changes to make it safe for CI agents, in priority order

The four P0 changes are what stop agents from getting stuck. Today `create` and `delete` prompt, and `login` opens a browser, so any CI run that reaches them waits forever. The P1 and P2 changes make the tool safe and cheap to call once it no longer blocks. A draft schema and a checklist walk follow the list.

Some of this rests on assumptions, so please check them:
- **A1.** Profile values can be secrets.
- **A2.** `~/.envctl` holds both the login token and cached copies of profiles.
- **A3.** `create` on an existing name currently fails or overwrites, and nobody has defined which.
- **A4.** We don't yet know whether the service supports idempotency keys.

---

## P0: things that block CI or are unsafe

### 1. Never prompt when there is no one to answer
- **`create`:** take values from `--from-file <path>`, a dotenv or JSON object. `--from-file -` reads stdin. Stdin is only read when you pass that flag; it is not detected automatically.
- **`delete`:** add `--yes`.
- **When a prompt would be needed but can't be shown,** fail immediately with a structured error instead of waiting. This applies when stdin isn't a terminal or `--machine` is set:
  - `CONFIRMATION_REQUIRED` (exit 2) when `delete` is run without `--yes`.
  - `VALIDATION_ERROR` with `field: "--from-file"` when `create` is given no values.
- **People at a terminal see no change.** With no flags, `create` and `delete` still prompt.

### 2. A way to log in without a browser
- **`login` stays as it is for people.** In machine mode or with no terminal it never opens a browser. It returns `INTERACTIVE_LOGIN_UNAVAILABLE` (exit 4) instead.
- **Add non-interactive ways to supply a credential:**
  - the `ENVCTL_TOKEN` environment variable
  - `--token-file <path>`
  - `login --with-token`, which reads the token from stdin and saves it
- **Never accept a token as a flag value.** Values passed on the command line leak into process lists, shell history and agent transcripts.
- **Add `envctl whoami`.** It reports the identity, where the credential came from (`flag|env|token-file|stored-login`) and when the token expires, but never the token itself.

### 3. Structured output, clean stdout and stable exit codes
- **Add one machine flag, `--machine`.** It turns on `--json`, `--no-input`, `--no-color` and `--no-progress`, and each of those also works on its own.
- **stdout carries only the result.** That means no banners and no "Done!".
- **Failures write one JSON object to stderr, with empty stdout.** The object always has `code`, `message` and `temporary`. It may also have `hint`, `field`, `resource_id`, `request_id`, `retry_after_ms`, `reconcile_first` and `details`.
- **Use a published exit-code map:**

  | Exit | Meaning |
  |---|---|
  | 0 | success |
  | 1 | internal error |
  | 2 | usage or validation error |
  | 3 | not found |
  | 4 | not logged in |
  | 5 | forbidden |
  | 6 | rate limited |
  | 7 | timeout |
  | 8 | conflict |
  | 9 | transient failure |

- **Agents branch on `code`, not on `message`.** The codes are `PROFILE_NOT_FOUND`, `PROFILE_EXISTS`, `CONFIRMATION_REQUIRED`, `INTERACTIVE_LOGIN_UNAVAILABLE` and so on.
- **`-v/--verbose` becomes opt-in debug output on stderr,** with secrets removed. In machine mode it uses the declared stderr framing and never mixes with the error object.

### 4. Keep secrets out of output and command lines (A1)
- **`show` hides values by default.** Agents usually only need to know a key exists, and a printed value ends up in transcripts. Show values only with `--reveal`.
- **Strip secrets everywhere else too:** errors, `--verbose`, examples in the schema, and the output of `whoami` and `config show`.
- **Values come in through a file or stdin only,** never as `KEY=VALUE` on the command line (see item 1).

## P1: safe mutations and visible state

### 5. Mutations that can be safely re-run
- **Add `--dry-run` to `create` and `delete`.** It checks inputs and permissions, exits 0 and returns `dry_run: true` with the planned action. It changes nothing on the server.
- **Add `delete --if-exists`.** It makes delete safe to repeat: if the profile is already gone you get `{"status":"absent"}` and exit 0.
- **Add `create --if-not-exists`.** If the profile exists you get `{"status":"exists"}` and exit 0. Without the flag you get `PROFILE_EXISTS` (exit 8), which settles A3.
- **When the outcome is unknown, `create` is not safe to retry automatically.** "Unknown" means a timeout, an interrupt or a dropped connection. The request may still have gone through, so the agent must first check with `envctl show <name> --reveal`.
  - An `exists` result from a retry doesn't prove *your* first attempt is what created it.
  - If the service team supports `--idempotency-key` (A4), a key sent on the first attempt and reused on the retry makes the retry safe.
- **Add `--timeout-ms` to every command that talks to the service.** Defaults: 10000 for reads, 15000 for mutations. The tool never retries on its own; the caller decides, based on `temporary`.
- **Interrupting a mutation (SIGINT or SIGTERM) is undefined today; declare it.** The server-side change may still go through. Local cache writes are atomic, so nothing is left half-written.

### 6. State the tool reads implicitly (A2)
- **Rename `--profile-dir` to `--cache-dir`.** Today "profile" means both the thing you manage and the cache location, which is confusing. Keep `--profile-dir` working as a deprecated alias.
- **Publish the precedence order:** flags, then `ENVCTL_*` environment variables, then the config file, then the stored login and cache.
- **Make cache reads explicit.**
  - In machine mode, reads go to the service unless you pass `--allow-cached`.
  - `list` and `show` output include `source: "service"|"cache"` and `fetched_at`.
  - Without this, an agent that runs `create` and then `show` can read stale data.
- **Make cache and token writes safe when several CI jobs run at once.** Write to a temporary file and rename it into place, and lock the file.
- **Add `--isolated`.** It ignores the config file, the stored login and the cache. Each of those is then supplied by flags or the environment, with `ENVCTL_TOKEN` or `--token-file` for the token.
- **Add `envctl config show --resolved`.** For every resolved value (server URL, cache dir, credential source) it shows the value and where it came from.

### 7. Machine-readable schema
- **`envctl schema`** returns the whole contract; there's a draft below.
- **`envctl schema <command>`** returns one command's entry.
- **`envctl schema --fingerprint`** returns a short hash so agents can cache the schema.
- **`--help` and `schema` make no network or auth calls.** The target is under 100 ms.

## P2: token cost and getting the call right first time

### 8. Predictable list and show output
- **`list`:**
  - Sorted by name.
  - `--limit` (default 100) and `--cursor` for paging.
  - `--filter <name-prefix>`.
  - Output includes `has_more` and `next_cursor`.
- **`show`:**
  - Keys sorted.
  - `--key <KEY>`, which can be repeated, returns only those keys.
  - All timestamps in UTC.

### 9. Help text, argument handling and safety
- **Rewrite the help** so each line states the rules first and the explanation second (example below).
- **Support `--`** so a profile name that starts with `-` isn't read as a flag.
- **Check names against a published pattern.** Never pass a name to a shell.
- **Keep the current verbs:** `list`, `show`, `create`, `delete`, `login`. The tree is shallow and already in use, so renaming `show` to `get` would cost more than it gains.
- **No telemetry or update checks.** If either exists today, make it opt-in and switch it off in machine mode.

### 10. Contract tests
Ship automated tests for:
- the schema snapshot
- success and error payloads, and that real exit codes match the declared ones
- terminal vs no-terminal behaviour, and that machine mode never prompts
- stdin handling, including empty stdin
- paging
- precedence order and `--isolated`
- the `--profile-dir` deprecation
- dry runs
- interrupting a mutation
- two jobs writing the cache at once

---

## Proposed help text

```text
envctl — manage environment-variable profiles in the shared profile service

Usage: envctl [global flags] <command> [flags] [--] [<name>]

Commands:
  list                 List profile names (sorted; paged with --limit/--cursor). Read-only.
  show <name>          Show one profile's keys; values redacted unless --reveal. Read-only.
  create <name>        Create a profile from --from-file <path|->. Requires --from-file when
                       stdin is not a TTY. Fails PROFILE_EXISTS unless --if-not-exists.
  delete <name>        Delete a profile. Requires --yes when stdin is not a TTY.
                       Fails PROFILE_NOT_FOUND unless --if-exists.
  login                Browser login for humans. Agents: set ENVCTL_TOKEN or use --with-token.
  whoami               Show identity and credential source (never the token).
  config show          Show resolved settings and where each came from (--resolved).
  schema [<command>]   Machine-readable contract; --fingerprint for the cache key.

Global flags:
  --machine            Non-interactive JSON mode (implies --json --no-input --no-color --no-progress)
  --timeout-ms <ms>    Network timeout (default 10000 reads, 15000 mutations)
  --isolated           Ignore config file, stored login, and cache
  --cache-dir <path>   Local cache location (default ~/.envctl; alias --profile-dir, deprecated)
  -v, --verbose        Redacted debug output on stderr
```

## Draft schema

The schema is the contract agents read. Shapes use `envctl-compact-v1`: `a|b` is a closed enum, and a trailing `?` marks an optional field.

```json
{
  "schema_version": "1.0",
  "fingerprint": "env-<hash>",
  "fingerprint_scope": "schema-contract",
  "compatibility": "additive (minor): new commands, optional flags, optional fields; breaking (major): removals, renames, type/meaning changes, exit-code remapping; every contract change changes the fingerprint",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "envctl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; trailing ? marks optional; fields required unless so marked or removed by a declared projection",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-input", "--no-color", "--no-progress"]},
    {"name": "--json", "type": "boolean", "default": false},
    {"name": "--no-input", "type": "boolean", "default": false, "description": "never prompt; fail with a structured error instead"},
    {"name": "--no-color", "type": "boolean", "default": false},
    {"name": "--no-progress", "type": "boolean", "default": false},
    {"name": "--isolated", "type": "boolean", "default": false},
    {"name": "--cache-dir", "type": "path", "default": "~/.envctl", "aliases": [{"name": "--profile-dir", "deprecated": true, "replacement": "--cache-dir"}]},
    {"name": "--token-file", "type": "path", "default": null},
    {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": "per command"},
    {"name": "--verbose", "type": "boolean", "default": false, "description": "redacted debug output on stderr"}
  ],
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "in machine mode, on failure the structured error object is the only stderr content; --verbose output is suppressed in machine mode",
  "end_of_options_supported": true,
  "name_pattern": "^[a-z0-9][a-z0-9._-]{0,62}$",
  "exit_codes": {"0": "success", "1": "INTERNAL", "2": "usage/validation", "3": "not found", "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict", "9": "transient incl. transport failure"},
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CONFIRMATION_REQUIRED", "CURSOR_EXPIRED", "PROFILE_NOT_FOUND", "UNAUTHENTICATED", "INTERACTIVE_LOGIN_UNAVAILABLE", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "PROFILE_EXISTS", "TRANSIENT"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields; on create/delete reconcile with `envctl show` first",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "field?": "string", "resource_id?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "request_id?": "string"},
  "auth": "required for list/show/create/delete; not for schema, config show, --help",
  "credential_sources_precedence": ["--token-file", "ENVCTL_TOKEN", "stored login in <cache-dir>"],
  "environment": ["ENVCTL_TOKEN", "ENVCTL_CACHE_DIR"],
  "config": {"reads": true, "path": "~/.envctl/config", "disable_with": "--isolated"},
  "cache": {"reads": "only with --allow-cached in machine mode", "writes": "list/show refresh it; atomic rename + file lock", "disable_with": "--isolated"},
  "cwd_selects_context": false,
  "secrets": {"redacted": ["token", "profile values unless show --reveal"], "intake": ["ENVCTL_TOKEN", "--token-file", "stdin (login --with-token, create --from-file -)"]},
  "telemetry": "none; no update checks",
  "error_sets": {
    "remote-read": [
      {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true}, {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "CONFIRMATION_REQUIRED", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4}, {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "reconcile_first": true}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"},
    "from-file-dash": {"reads": "only with --from-file -", "auto_detected_when_piped": false, "accepted_formats": ["dotenv", "json-object"], "maximum_input_size": "1 MiB", "can_block": "only if the caller leaves the pipe open", "mutually_exclusive_with": ["--from-file <path>"], "empty_stdin": "VALIDATION_ERROR field --from-file"},
    "token-dash": {"reads": "only with --with-token", "auto_detected_when_piped": false, "accepted_formats": ["single-line token"], "maximum_input_size": "8 KiB", "can_block": "only if the caller leaves the pipe open", "mutually_exclusive_with": [], "empty_stdin": "VALIDATION_ERROR field --with-token"}
  },
  "commands": [
    {"canonical_invocation_path": "envctl list", "read_only": true, "classification": "query",
     "flags": [{"name": "--limit", "type": "integer", "default": 100}, {"name": "--cursor", "type": "string"}, {"name": "--filter", "type": "string", "description": "name prefix"}, {"name": "--allow-cached", "type": "boolean", "default": false}, {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}],
     "stdin_contract": "not-read",
     "output": {"class": "list", "format": "json", "shape": {"items": [{"name": "string", "key_count": "integer", "updated_at": "string (RFC 3339 UTC)"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "source": "service|cache", "fetched_at": "string"}, "sort": "name ascending", "size_mode": "bounded by --limit"},
     "pagination": {"cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
     "side_effects": {"external_mutation": false, "writes": ["cache refresh (suppressed by --isolated)"]},
     "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
     "signal_semantics": {"interrupt": "exits; no partial cache write", "closed_stdout": "exits quietly"},
     "async": false, "streaming": false, "truncation": false, "artifact": false,
     "errors_possible": [{"error_set": "remote-read"}, {"code": "CURSOR_EXPIRED", "exit": 2}]},

    {"canonical_invocation_path": "envctl show [--] <name>", "read_only": true, "classification": "inspect",
     "arguments": [{"name": "name", "type": "string", "cardinality": "one", "examples": ["ci-staging"]}],
     "flags": [{"name": "--reveal", "type": "boolean", "default": false}, {"name": "--key", "type": "string", "cardinality": "many", "multi_value_syntax": "repeat"}, {"name": "--allow-cached", "type": "boolean", "default": false}, {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 10000}],
     "stdin_contract": "not-read",
     "output": {"class": "record", "format": "json", "shape": {"name": "string", "updated_at": "string", "source": "service|cache", "fetched_at": "string", "vars": [{"key": "string", "value?": "string", "redacted": "boolean"}]}, "shape_description": "vars sorted by key; value present only with --reveal", "projection": {"flag": "--key", "rule": "only named keys appear in vars"}, "size_mode": "small"},
     "side_effects": {"external_mutation": false, "writes": ["cache refresh (suppressed by --isolated)"]},
     "latency_class": "network", "timeout_defaults_ms": 10000, "retry_defaults": {"retries": 0},
     "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
     "errors_possible": [{"error_set": "remote-read"}, {"code": "PROFILE_NOT_FOUND", "exit": 3}]},

    {"canonical_invocation_path": "envctl create --from-file <path|-> [--] <name>", "read_only": false, "classification": "mutate",
     "arguments": [{"name": "name", "type": "string", "cardinality": "one"}],
     "flags": [{"name": "--from-file", "type": "path", "description": "'-' reads stdin; required when stdin is not a TTY or --no-input is set"}, {"name": "--format", "type": "enum", "enum": ["dotenv", "json"], "default": "dotenv"}, {"name": "--dry-run", "type": "boolean", "default": false}, {"name": "--if-not-exists", "type": "boolean", "default": false}, {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}],
     "stdin_contract": "from-file-dash",
     "output": {"class": "record", "format": "json", "shape": {"name": "string", "status": "created|exists", "key_count?": "integer", "updated_at?": "string"}, "shape_description": "status is exists only with --if-not-exists; values never echoed", "size_mode": "small"},
     "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "create|none", "name": "string", "key_count": "integer"}, "streaming": false, "size_mode": "small"}},
     "side_effects": {"external_mutation": true, "writes": ["profile service", "cache"], "dry_run": "no externally visible mutation; may refresh auth token (suppressed by --isolated)"},
     "latency_class": "network", "timeout_defaults_ms": 15000, "retry_defaults": {"retries": 0},
     "reconciliation": "on TIMEOUT, TRANSIENT, or interrupt the outcome is unknown and auto-retry is not safe; run envctl show <name> --reveal and compare. --if-not-exists returning exists does not prove this attempt created it. Becomes retry-safe only if an --idempotency-key (pending service support) was sent on the first attempt",
     "signal_semantics": {"interrupt": "remote create may still commit", "closed_stdout": "finishes", "local_writes": "atomic", "remote_continues": true},
     "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
     "errors_possible": [{"error_set": "remote-mutation"}, {"code": "PROFILE_EXISTS", "exit": 8, "suppressed_by": "--if-not-exists"}]},

    {"canonical_invocation_path": "envctl delete --yes [--] <name>", "read_only": false, "classification": "mutate",
     "arguments": [{"name": "name", "type": "string", "cardinality": "one"}],
     "flags": [{"name": "--yes", "type": "boolean", "default": false, "description": "required when stdin is not a TTY or --no-input"}, {"name": "--dry-run", "type": "boolean", "default": false}, {"name": "--if-exists", "type": "boolean", "default": false}, {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 15000}],
     "stdin_contract": "not-read",
     "output": {"class": "record", "format": "json", "shape": {"name": "string", "status": "deleted|absent"}, "size_mode": "small"},
     "alternate_outputs": {"--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "name": "string"}, "streaming": false, "size_mode": "small"}},
     "side_effects": {"external_mutation": true, "writes": ["profile service", "cache eviction"], "dry_run": "no externally visible mutation; --yes not required"},
     "latency_class": "network", "timeout_defaults_ms": 15000, "retry_defaults": {"retries": 0},
     "reconciliation": "on unknown outcome, re-run with --if-exists (repeat-safe)",
     "signal_semantics": {"interrupt": "remote delete may still commit", "closed_stdout": "finishes", "local_writes": "atomic", "remote_continues": true},
     "async": false, "streaming": false, "pagination": false, "truncation": false, "artifact": false,
     "errors_possible": [{"error_set": "remote-mutation"}, {"code": "PROFILE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}]},

    {"canonical_invocation_path": "envctl login [--with-token]", "read_only": false, "classification": "admin",
     "flags": [{"name": "--with-token", "type": "boolean", "default": false, "description": "read token from stdin; the only non-interactive path"}],
     "stdin_contract": "token-dash",
     "output": {"class": "record", "format": "json", "shape": {"identity": "string", "expires_at": "string"}, "size_mode": "small"},
     "side_effects": {"external_mutation": false, "writes": ["<cache-dir>/credentials (0600, atomic)"], "dry_run": "not applicable: only writes the local credential"},
     "latency_class": "network",
     "errors_possible": [{"error_set": "remote-read"}, {"code": "INTERACTIVE_LOGIN_UNAVAILABLE", "exit": 4}]},

    {"canonical_invocation_path": "envctl whoami", "read_only": true, "classification": "inspect", "stdin_contract": "not-read",
     "output": {"class": "record", "format": "json", "shape": {"identity": "string", "credential_source": "token-file|env|stored-login", "expires_at?": "string"}, "size_mode": "small"},
     "latency_class": "network", "errors_possible": [{"error_set": "remote-read"}]},

    {"canonical_invocation_path": "envctl config show --resolved", "read_only": true, "classification": "inspect", "stdin_contract": "not-read",
     "output": {"class": "list", "format": "json", "shape": {"items": [{"key": "string", "value": "string", "source": "flag|env|config|default", "redacted": "boolean"}], "has_more": false}, "size_mode": "small"},
     "latency_class": "local", "errors_possible": [{"code": "INTERNAL", "exit": 1}]},

    {"canonical_invocation_path": "envctl schema [<command>] [--fingerprint]", "read_only": true, "classification": "discover", "stdin_contract": "not-read",
     "output": {"class": "record", "format": "json", "shape": "this document; with <command>, commands holds only that entry"},
     "alternate_outputs": {"--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "streaming": false, "size_mode": "small"}},
     "latency_class": "local", "errors_possible": [{"code": "INTERNAL", "exit": 1}, {"code": "VALIDATION_ERROR", "exit": 2}]}
  ]
}
```

What `delete` returns in machine mode when `--yes` is missing:

```json
{"code":"CONFIRMATION_REQUIRED","message":"Deleting a profile requires confirmation.","field":"--yes","hint":"Add --yes, or use --dry-run to preview.","resource_id":"ci-staging","temporary":false}
```

## Checklist coverage

| Section | Covered by | Not applicable |
|---|---|---|
| Command model | Item 9 | — |
| Machine schema | Item 7, draft schema | — |
| Stdin | Items 1 and 2, `stdin_contracts` | — |
| Shell safety | Item 9 (`--`, `name_pattern`) | — |
| Agent-safe invocation | Items 1–3, item 7 (metadata speed) | — |
| Output | Items 3 and 8 | Streaming, bulk results and file artifacts: every result is small or paged. |
| Errors | Item 3, error sets | Partial failure: there is no multi-item command. |
| Ambient state | Item 6 | — |
| Mutations | Item 5 | Async jobs: every operation finishes in the foreground within the timeout. |
| Side effects and telemetry | Items 6 and 9 | — |
| Prose surfaces | Proposed help text | — |
| Tests | Item 10 | Async cancellation: there are no async jobs. |

## Open questions for the team
1. Can the service accept idempotency keys? If yes, `create` becomes safe to retry automatically.
2. Do agents need values exported in bulk, for example `eval $(envctl export)`? If so, design that as its own command that clearly returns secrets, rather than adding it to `show`.
3. Does the CLI do any update checks or telemetry today? If so, item 9 needs to change something; otherwise it only needs to be declared.

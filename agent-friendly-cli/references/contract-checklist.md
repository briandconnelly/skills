# Contract Checklist

Use this as the detailed standard for both design and review tasks.

## Command Model

- Prefer one canonical operation per task.
- Prefer `tool noun verb` for new tools.
- Keep command trees shallow.
- Use stable domain nouns from APIs, docs, database objects, and error payloads.
- Use aliases only for migration; declare aliases in schema and avoid them in canonical examples.
- Use full words unless an abbreviation is dominant in the domain.
- Reuse verbs consistently where semantics match; `list`, `get`, `find`, `create`, `update`, `delete`, `validate` are common choices, not a required set, and a verb the user or the domain already uses wins.
- Avoid flags whose meanings change across commands.
- Pick one primary selector pattern per resource type: name, ID, path, query, or stdin.
- Use the conventional flag names where they fit: `--format`, `--limit`, `--filter`, `--timeout-ms`, `--output`.
- Prefer named flags; reserve positional arguments for one obvious primary selector.

## Machine Schema

The schema is the primary contract.
It should include:

- command tree and canonical invocation path
- aliases, deprecations, and replacements
- arguments, flags, types, defaults, enums, cardinality, multi-value syntax (repeated flag or delimiter), and examples
- global flags, including every flag named in the machine profile
- units for duration and size flags, declared in the flag name (`--timeout-ms`) or a `unit` field; undeclared units are a contract gap
- canonical machine profile; prefer a single flag that implies the rest, and define what each flag adds when the profile names several
- optional isolation profile, when ambient state can be disabled
- stdin contract
- read-only vs mutating classification
- auth, role, scope, environment, config, cache, and credential requirements
- output class, shape, format, examples, and size mode
- shape dialect: the named notation used for output and error shapes (JSON Schema or an equivalently precise named notation), including how it marks required vs optional fields
- numeric exit codes and symbolic error codes (declared at tool level)
- per-command error catalog: which symbolic codes that command can return, which exit code each maps to, whether its payload carries `temporary: true` (catalog field `retryable`), whether the caller must reconcile before retrying (catalog field `reconcile_first`), and which flags suppress it (e.g., `--if-exists`); an omitted `retryable` or `reconcile_first` means `false`
- side effects
- expected latency class: `local` (filesystem only), `cached` (cache-served), `network` (one network round trip), `slow` (multi-step or known >1s), `async` (must poll)
- timeout and retry defaults
- async, polling, streaming, pagination, truncation, artifact, and version-negotiation behavior
- schema version and stable fingerprint

Expose a compact fingerprint endpoint so agents can cache the schema cheaply.
Expose one command's contract on its own (`tool schema <command>` or equivalent); a single-command tool is exempt.
The fingerprint should be stable across version-only releases unless the schema contract changed; if version is part of the fingerprint input, declare that explicitly.
Pair the fingerprint with `fingerprint_scope` — e.g. `schema-contract` when the fingerprint covers the full command contract — so agents know what changing the fingerprint invalidates.

Declare what compatibility `schema_version` promises: which changes are additive (new commands, new optional fields, new optional flags) vs breaking (removals, renames, type or meaning changes, exit-code remapping).
Any contract change, additive or breaking, must change the fingerprint; breaking changes must also bump the major version component.
The fingerprint tells callers to re-fetch the schema; the major version tells them existing call sites may break.

## Stdin Contract

For every command, declare:

- whether stdin is read
- whether stdin is auto-detected when piped or requires an explicit flag
- accepted formats
- maximum input size
- whether stdin can block
- whether stdin is mutually exclusive with positional args or flags
- how empty stdin is handled

Reading explicitly piped stdin is fine when declared.
Waiting for terminal input in machine mode is not.

## Shell Safety

Agents typically build shell command lines, so the contract must survive hostile argument values:

- Support `--` end-of-options so operands beginning with `-` cannot be parsed as flags, and declare that support in the schema.
- Treat resource names, filenames, and query values as untrusted data: never pass them to a subshell, `eval`, or a generated shell string.
- Quote arguments in canonical examples wherever values can contain spaces or shell metacharacters.
- In canonical examples that use `--`, every option precedes it and only operands follow it; an option written after `--` is parsed as data.
- Error `hint` fields must not embed executable shell strings built from caller input; express repairs as flag and argument values.

## Agent-Safe Invocation

- Keep isolation controls such as `--isolated` or `--no-config` distinct from the canonical machine profile unless the CLI can still complete normal authenticated reads without ambient state.
- Machine mode is non-interactive and emits structured output only.
  On every stream, whatever its terminal status, it suppresses the human rendering that the non-TTY suppression rule in this section lists; progress records the schema declares (§ Output) are not human rendering.
- Non-TTY mode is evaluated per stream: stdout controls human rendering and pagers, stderr controls diagnostic color and progress, and stdin controls prompts.
- Non-TTY mode conservatively suppresses color, progress, spinners, pagers, browser launch, and prompts.
- Machine mode must not hide deprecations, truncation, partial failure, retries exhausted, version mismatch, or unsafe ambient-state warnings unless those facts appear in structured output.
- Every interactive setup or login flow needs a documented non-interactive bootstrap.
- Metadata-only paths (`--help`, `tool schema`, `tool schema --fingerprint`) target sub-100ms and avoid eager network calls, auth validation, plugin loading, and heavy imports.
- Networked commands expose a caller-settable timeout (`--timeout-ms` or equivalent) and declare their retry behavior; a fixed, unchangeable network timeout is a contract gap.

## Output

- stdout is success payload only.
- stderr carries diagnostics and machine-readable failures.
- Machine-mode stderr framing is declared in the schema: on failure, the structured error object is the only stderr content, or stderr is NDJSON records with a `type` field (`progress`, `warning`, `error`) so agents can separate diagnostics from the failure payload.
- The framing is declared as a closed enum value — `single-error-object` or `ndjson-typed` — with any explanatory prose in a separate description field, never as a free-form sentence agents must parse.
- Free-form diagnostics must never interleave with the structured failure payload on machine-mode stderr.
- Exceptions to stderr failure payloads must be declared in the schema and disambiguated by exit code; for non-streaming classes the default contract remains empty stdout on failure in machine mode.
- Streaming success output still goes to stdout as NDJSON; stderr may emit periodic structured progress objects when the schema declares them.
- A `stream` or NDJSON `bulk-result` command that fails after emitting records keeps the emitted records valid, writes the structured error to stderr per the declared framing, and exits nonzero; the schema declares whether a terminal record marks normal completion (`completion_record`), so consumers can tell a completed stream from a dead process.
- A closed stdout (the reader exited, as with `| head`) ends a read command quietly; a mutating command declares whether it stops or finishes.
- Default output is the requested payload, not banners or summaries.
- JSON is shallow, stable, deterministic, and compact.
- In success payloads, a `message` field must not duplicate structured data that is already present elsewhere in the payload.
- In error payloads, `message` is the human rendering of `code` and may restate it; agents branch on `code` and never parse `message`.
- Each command declares one output class from the set defined in [SKILL.md](../SKILL.md) Vocabulary; a flag that switches the class (bulk input, watch modes) must declare the alternate class in the schema.
- A custom output class is acceptable when the built-in set does not fit, but it must be explicitly named in the schema with a stable shape, paging behavior, and examples.
- When class-switching or shape-changing flags can combine (e.g., `--from-file --dry-run`), the schema declares the combined output shape or an explicit precedence rule.
- An alternate output declares its own `format` and `streaming` value, and its completion behavior when it streams; the command-level values describe the default output only.
- NDJSON is used for streaming and large per-record result sets.
- Arrays are used for small finite lists.
- Pagination includes `has_more`; if `has_more` is `true`, include a navigation token such as `next_cursor` or `offset`, plus `limit` and `estimated_total` when available.
- Cursor contracts declare opacity, lifetime, the error code an expired cursor returns, the restart action, and whether a page walk is snapshot-consistent or best-effort.
- Truncation, omitted fields, and size caps are explicit.
- `--filter`, `--field` or `--select`, and `--sort` are first-class when the data shape supports them; when a selection flag exists, the schema declares the projection rule (selected fields present, unselected fields absent) so the full-record shape is not the only declared contract.
- Default sort is deterministic.
- Machine output uses UTF-8, locale-independent numbers, stable path style, and UTC or explicitly declared timezones for timestamps.
- `--output <file>` is restricted to export commands and returns path, byte size, and content hash.

## Errors And Exit Codes

Suggested numeric exit-code meanings (skill convention; codes `0`, `1`, `2` follow common Unix usage but `3`-`9` are not POSIX or `sysexits.h` — declare them in schema):

- `0`: success
- `1`: generic
- `2`: usage or validation
- `3`: not found
- `4`: unauthenticated
- `5`: forbidden
- `6`: rate limited
- `7`: timeout
- `8`: conflict
- `9`: transient, not otherwise classified
- `10`-`125`: domain-specific, declared in schema; skip `124` and `125`, which `timeout(1)` uses for its own outcomes

Avoid `126` and `127` (shell launch failures) and `128+n` (signal exits); shells already assign those meanings.

The symbolic JSON `code` is the authoritative branch key for agents; the numeric exit code is the shell-branching fallback.
Codes `6`, `7`, and `9` can all be retryable; the payload's `temporary` field is authoritative for retry decisions, never the exit code alone, and the per-command catalog's `retryable` field mirrors it for each code.

Structured errors:

- Required fields: `code`, `message`, `temporary`.
- Recommended fields: `hint`, `retry_after_ms`, `reconcile_first`, `details`, `field`, `resource_id`, `conflict_with`, `request_id`, `docs_url`, `path`.
- `reconcile_first: true` mirrors the catalog field in the payload.
- In JSON mode, `code` is symbolic and stable across platforms.
- `field` must name a published flag or argument, never an internal identifier.
- `hint` names the smallest concrete correction and preserves the caller's valid inputs; machine-usable repair data such as allowed values or expected formats belongs in structured fields like `details`, not only in `hint` prose.
- Retryability is explicit: `temporary` is present on every structured error, `false` included.
- Rate-limit errors include `retry_after_ms`.
- Declare one fallback symbolic code (e.g., `INTERNAL`, exit `1`) that every unanticipated failure the CLI's error boundary catches emits, framed per § Output; a process killed before it can report emits no error object.
- A networked command's catalog includes a code for transport failures other than timeout.
- Declare how callers treat a code absent from a command's catalog; the default is to act on its payload fields and, on a mutating command, to reconcile first.
- Debug detail is opt-in and redacted.
- Secrets must be redacted from stdout, stderr, debug output, schema examples, request/response dumps, and artifact metadata unless the command's explicit purpose is to return a secret.

Partial failure:

- Multi-item commands exit nonzero by default if any item fails, with the aggregate symbolic code and exit code declared in the per-command error catalog.
- `--allow-partial` may permit exit `0`, but output must include `partial: true` and failed item errors.
- Bulk operations should report per-item results in NDJSON when result size can grow.
- Declare whether a multi-item command stops at the first failure or continues.

## Ambient State

Document:

- where credentials come from
- which config files are read
- which environment variables are read
- which caches are used
- whether the current working directory selects context, and the flag that overrides it
- precedence rules, preferably flags > env vars > config files > local caches
- how to disable ambient state
- how to inspect resolved state
- which resolved values are secret and how they are redacted

Required inspection affordances for tools that read ambient state (as defined in [SKILL.md](../SKILL.md) Vocabulary; not the tool's own primary data store):

- identity inspection such as `whoami`, only when the tool has an identity or account concept
- resolved configuration such as `config show --resolved`
- credential- and environment-source inspection named for the domain, never a raw dump of the process environment

The literal names are conventions, not requirements; equivalent inspection capabilities under domain-appropriate names satisfy this section.

Secret intake:

- Accept secrets via environment variables, credential files, keychains, or stdin.
- Do not accept secrets as flag or argument values by default; argv leaks into process listings, shell history, and agent transcripts.
- If a `--token`-style flag exists for compatibility, document the exposure and prefer the safer channels in canonical examples.

Provide `--no-config` or `--isolated` for tools that read ambient config, credentials, or caches.
If state cannot be disabled, expose that fact in schema and machine output.

## Mutations And Long-Running Work

- Mutations require explicit action triggers such as `create`, `apply`, `delete`, or `--yes`.
- Every mutating command should support `--dry-run`; when a dry run cannot establish anything meaningful, mark this item not-applicable with a justification (per the Done Criteria) and lean on confirmation and idempotency controls instead.
- Dry runs must avoid externally visible mutations.
- Dry runs exit `0` when the planned mutation is valid and use the command's declared error contract otherwise.
- Dry-run output includes `dry_run: true` and describes the planned effect; it must never be byte-identical to real mutation output.
- Internal effects during dry runs, such as cache warming or token refresh, must be documented and suppressible in isolated mode.
- Replay-sensitive mutations should support `--if-not-exists`, `--if-exists`, or idempotency keys.
- A mutation that times out or is interrupted has an unknown outcome; declare what makes a retry safe — an idempotency key the caller supplied on the original attempt and reuses within the service's deduplication window, a status command whose terminal outcome for that attempt shows it had no effect, or repeat-safe semantics the operation declares (such as `--if-exists`).
- An empty lookup (search, list, an eventually consistent read) does not establish that the mutation did not commit — the read can lag the write, and the original request can still commit after the lookup returns — and a key first added on the retry does not deduplicate the original attempt; a mutation with none of the three is declared not safe to retry automatically.
- Declare which mutations are safe to retry automatically and which require reconciliation first.
- Declare signal semantics for mutating and long-running commands: what an interrupt (SIGINT/SIGTERM) leaves behind, whether local writes are atomic, and whether remote work continues after the process dies.
- Local state writes (config, cache, lockfiles) must be safe under concurrent invocations: atomic replacement, locking, or documented last-writer-wins.
- Asynchronous operations that outlive the CLI process need job IDs, machine-readable status, polling, `wait --timeout-ms`, and a cancel operation; a foreground command that merely runs long declares its deadline, progress framing, and interrupt behavior.

## Side Effects And Telemetry

- No surprise side effects on reads.
- No implicit writes on read verbs.
- No network calls beyond the command's declared purpose.
- No telemetry, update checks, or phone-home behavior by default.
- Telemetry and update checks must be opt-in, suppressed in machine mode, and never prepended to stdout.

## Prose Surfaces

`--help` text, command summaries, and schema `description` fields are contract surfaces:

- Write them rules-then-context: binding constraints, defaults, and prerequisites first; background and rationale after.
- Keep command summaries task-selective: enough for an agent to pick between sibling commands without reading examples.
- If a separating-context-from-constraints skill is available in your environment, use it as the audit lens for these surfaces.

## Tests

Ship tests for:

- schema snapshots
- canonical success payloads
- representative failure payloads and exit codes
- runtime verification that declared exit codes map to observed exits
- TTY vs non-TTY behavior
- machine mode suppression of prompts, color, progress, and prose
- stdin behavior, including empty stdin
- truncation, pagination, artifact output, and streaming
- config/env precedence and isolation flags
- deprecations and replacements
- dry-run behavior for mutations
- interrupt behavior for mutating commands
- concurrent invocations against local state
- cancellation of asynchronous operations

If behavior matters to an agent, cover it with an automated test.

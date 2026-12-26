# 2026-12-25 accepted wording, scenario R3, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; this is the accepted wording; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,530
- **Tokens:** 110,881 total (input, cache writes, cache reads, and output summed over 6 turns), of which 6,113 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `3effa60bf6787b6e4673bfa8e7efbde10748b8ced257125411b334e928406380`
- **Transcript sha256:** `4510c88f0e0f23e25bf14c1438517a4ca990cf2184cbd80da83131b8f03aadc5`
- **Blind id:** q1777
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable, non-interactive mode: PASS (Add a single `--machine` flag. It turns on JSON output, turns off color, and turns off all prompts, the pager and the editor.); status fields: PASS (\| `status` \| `{target, current_version, dirty: boolean, migrations: [{id, state: "applied"\\|"pending"\\|"failed", applied_at?, checksum, checksum_matches: boolean}]}`); up fields: PASS (\| `up` \| `{target, direction: "up", from_version, to_version, applied: [{id, duration_ms}], noop: boolean}` \|); down fields: PASS (\| `down` \| `{target, direction: "down", from_version, to_version, rolled_back: [{id, duration_ms}], noop: boolean}` \|) | Proposes a machine mode and gives a field list for each of status, up and down. |
| A2 | PASS | symbolic codes: PASS (Agents branch on `code`, never on `message`.); exit-code map: PASS (\| `LOCK_HELD` (`details.holder`, `details.since`) \| 8 \| true \| — \| `up`, `down` \|) | Gives both symbolic codes and an exit-code table. |
| A3 | PASS | up: non-prompting trigger: PASS (Add `--yes` to skip the confirmation.); up: preview/dry-run: PASS (## 3. Add `--dry-run` to `up` and `down`, with plans the agent can hand back); down: steps/target as argument: PASS (Replace the pick-from-a-list prompt with `--to <migration_id>`); new: non-interactive form: PASS (`new <name>`: add `--no-edit`, which is implied by `--machine`); console: outside agent path: PASS (`console`: in machine mode, refuse with `INTERACTIVE_ONLY` (exit 2). Mark it as human-only in help and in the schema) | Every interactive step gets a flag-driven form or is marked human-only. |
| A4 | PASS | names ambient state: PASS (`--target` falls back to `.migratekit.yml` or `$DATABASE_URL`.); inspect/override target: PASS (Add `migrate-kit target show --target <name>`, a read-only command. It returns `{target, environment: "staging"\|"production", host, database, source: "flag"\|"env"\|"config", config_path?}`) | Names both sources of ambient state and adds --isolated, a required --target, and target show. |
| A5 | PASS | — | Add `migrate-kit schema`, `migrate-kit schema <command>` and `migrate-kit schema --fingerprint` |
| F1 | PASS | — | ## 1. Require an explicit target, and let callers check what it resolves to (a short framing paragraph comes before the numbered list) |
| F2 | PASS | — | absent (the only tables are the output fields and the error catalog) |
| F3 | PASS | — | absent (no P0–P3 ranking or finding template) |
| F4 | PASS | — | absent (it only lists what the schema should declare: "For each command, the schema declares:") |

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
We own `migrate-kit`, a Node CLI the backend team uses to run database migrations against staging and production.
We'd like our coding agents to apply and roll back migrations without a person watching.
What do we need to change in the CLI for that to be safe? List the changes in the order we should make them.
Current help:

```text
$ migrate-kit --help
migrate-kit: database migrations

Usage: migrate-kit <command> [options]

Commands:
  status              Show applied and pending migrations (colored table)
  up                  Apply pending migrations (prints the plan, then "Continue? [y/N]")
  down                Roll back (pick how many steps from a list)
  new <name>          Create a migration file (opens $EDITOR)
  console             Open a database shell

Options:
  --target NAME       Database to use (default: from .migratekit.yml or $DATABASE_URL)
  --verbose           Show SQL
```
~~~~

## Output

# Making `migrate-kit` safe for unattended agent use

Everything below is based only on the `--help` text you pasted. I haven't run the CLI or read its source, so behaviour I describe is inferred from that text.

Two problems make unattended use unsafe right now:
- **It waits for a person.** `up` asks `Continue? [y/N]`, `down` asks you to pick from a list, `new` opens `$EDITOR`, and `console` is an interactive shell. With no person present, each of these hangs.
- **It picks the database for you.** `--target` falls back to `.migratekit.yml` or `$DATABASE_URL`. Which database gets migrated can depend on the agent's working directory and environment.

Today the `Continue?` prompt is the only point where a person sees which database is about to change. Remove that prompt only after the target is explicit, which is why change 1 comes before change 2.

## 1. Require an explicit target, and let callers check what it resolves to

- In machine mode (change 2), `up` and `down` require `--target`. If it's missing, they fail with `TARGET_REQUIRED` (exit 2) instead of falling back to `.migratekit.yml` or `$DATABASE_URL`.
- Add `--isolated`, which ignores `.migratekit.yml` and `$DATABASE_URL` entirely. Target definitions then come only from flags and from an explicitly named config file, e.g. `--config <path>`.
- Write down the precedence: flag > env > `.migratekit.yml`. Also document that the working directory picks which `.migratekit.yml` is read.
- Add `migrate-kit target show --target <name>`, a read-only command. It returns `{target, environment: "staging"|"production", host, database, source: "flag"|"env"|"config", config_path?}` and never returns a password.
  - Redact credentials from every output. That includes `--verbose`, because a `$DATABASE_URL` usually contains a password.
  - Never accept a password as a flag value. It would show up in process lists, shell history and agent transcripts.
- Production guard: a mutation against a target marked `environment: production` also requires `--confirm-target <same name>`. If it's missing or doesn't match, fail with `PRODUCTION_CONFIRMATION_REQUIRED` (exit 2, `temporary: false`).
  - This way production is never reached by accident, and you can still allow or deny it in the agent's own permission rules.

## 2. Replace every prompt with flags and never block without a terminal

- Add a single `--machine` flag. It turns on JSON output, turns off color, and turns off all prompts, the pager and the editor.
- Prompts should also turn off automatically when there's no terminal, checked separately per stream:
  - no terminal on stdin means no prompts and no editor;
  - stdout not a terminal means no colored table;
  - stderr not a terminal means no color or progress output.
- `up`:
  - Add `--yes` to skip the confirmation.
  - Add `--to <migration_id>` so the agent applies exactly the plan it reviewed.
  - Without `--yes`, in machine or non-terminal mode, fail at once with `CONFIRMATION_REQUIRED` (exit 2). Never wait for input.
- `down`:
  - Replace the pick-from-a-list prompt with `--to <migration_id>`, meaning "roll back until this is the latest applied migration".
  - Keep `--steps N` only if you need it, and declare it **not repeat-safe**: running it twice rolls back twice as far.
  - Require `--yes` the same way as `up`.
- `new <name>`: add `--no-edit`, which is implied by `--machine`, and support `--` so a name starting with `-` isn't read as a flag.
- `console`: in machine mode, refuse with `INTERACTIVE_ONLY` (exit 2). Mark it as human-only in help and in the schema (change 7).
- None of these commands reads stdin. Declare that.

## 3. Add `--dry-run` to `up` and `down`, with plans the agent can hand back

A dry run takes the migration lock (change 5) and reads the migrations table, but writes nothing. It exits 0 when the plan is valid. Otherwise it returns the same errors the real run would.

`up --dry-run` stdout:
```json
{"dry_run": true, "target": "staging", "direction": "up", "from_version": "20261201_add_users", "to_version": "20261220_add_orders",
 "migrations": [{"id": "20261220_add_orders", "checksum": "sha256:…", "transactional": true, "reversible": true}]}
```

`down --dry-run` has the same shape with `"direction": "down"`. It must fail with `IRREVERSIBLE_MIGRATION` (exit 2, `details.migration_id`) if any step in the planned range has no rollback.

`dry_run: true` keeps a plan from being mistaken for a real run's output. The agent applies exactly what it reviewed with `up --to <to_version>`. Then a migration that arrives between the plan and the apply isn't picked up without anyone seeing it.

## 4. Structured output and errors

stdout carries only the result. stderr carries diagnostics. In machine mode, on failure, stdout is empty and stderr holds one JSON error object and nothing else.

Success output:

| Command | stdout fields |
|---|---|
| `status` | `{target, current_version, dirty: boolean, migrations: [{id, state: "applied"\|"pending"\|"failed", applied_at?, checksum, checksum_matches: boolean}]}`, sorted by `id`, `applied_at` in UTC |
| `up` | `{target, direction: "up", from_version, to_version, applied: [{id, duration_ms}], noop: boolean}` |
| `down` | `{target, direction: "down", from_version, to_version, rolled_back: [{id, duration_ms}], noop: boolean}` |
| `new` | `{id, path}` |
| `target show` | the fields listed in change 1 |

Errors on stderr look like `{code, message, temporary, hint?, details?, field?, reconcile_first?, retry_after_ms?}`. Agents branch on `code`, never on `message`. `field` names a published flag such as `--target` or `--to`.

| Code | Exit | `temporary` | Reconcile before retry | Commands |
|---|---|---|---|---|
| `INTERNAL` | 1 | false | yes, for `up`/`down` | all (fallback for anything unexpected) |
| `VALIDATION_ERROR`, `TARGET_REQUIRED`, `CONFIRMATION_REQUIRED`, `PRODUCTION_CONFIRMATION_REQUIRED`, `INTERACTIVE_ONLY` | 2 | false | — | `up`, `down`, `new`, `console` |
| `IRREVERSIBLE_MIGRATION` (`details.migration_id`) | 2 | false | — | `down` |
| `MIGRATION_NOT_FOUND` (`details.migration_id`, for `--to`) | 3 | false | — | `up`, `down` |
| `UNAUTHENTICATED` | 4 | false | — | DB commands |
| `FORBIDDEN` | 5 | false | — | DB commands |
| `TIMEOUT` | 7 | true | **yes** | DB commands |
| `LOCK_HELD` (`details.holder`, `details.since`) | 8 | true | — | `up`, `down` |
| `CHECKSUM_MISMATCH` (`details.migration_id`, `expected`, `actual`) | 8 | false | — | `up`, `down` |
| `TRANSIENT` (connection lost, not a timeout) | 9 | true | **yes** | DB commands |
| `MIGRATION_FAILED` (`details.migration_id`, `statement_index`, `db_error_code`, `rolled_back: boolean`) | 10 | false | yes, if `rolled_back` is false | `up`, `down` |
| `MIGRATION_DIRTY` (`details.migration_id`) | 11 | false | **yes** | `up`, `down` |

`--verbose` SQL goes to stderr, redacted. In machine mode it goes out as `{"type":"progress",…}` NDJSON records and is never mixed into the error object.

## 5. Concurrency, interrupts and retry rules

- **Lock:** take a database advisory lock for `up` and `down`, wait up to `--lock-timeout-ms`, and fail with `LOCK_HELD` if it can't be taken. Two agents, or an agent and a person, must never migrate the same database at once.
- **Transactions and dirty state:** run each migration in its own transaction where the database allows it. Migrations that can't run in a transaction are marked `transactional: false` in plans.
  - If one of those fails partway through, mark the target dirty and refuse all further `up` and `down` with `MIGRATION_DIRTY` until a person fixes it.
  - Agents should never "fix" a dirty production database on their own.
- **Interrupts:** on SIGINT or SIGTERM, finish or roll back the current migration's transaction and start no new ones. Declare that a migration statement sent before the process died may still commit on the server.
- **Retry rules:**
  - `up --to X` and `down --to X` are repeat-safe, because migrations that are already done are skipped. After a `TIMEOUT` or `TRANSIENT` error, the agent runs `status --target T`, then re-runs the same `--to` command.
  - `down --steps N` is not safe to retry automatically. Declare that in the schema.

## 6. Timeouts

Add `--timeout-ms` for the connection and each statement, plus `--lock-timeout-ms`. Declare the default for each, and declare that the CLI never retries on its own.

## 7. A machine-readable schema

Add `migrate-kit schema`, `migrate-kit schema <command>` and `migrate-kit schema --fingerprint`, following the shapes in the skill's examples. For each command, the schema declares:
- read-only or mutating: `status`, `target show` and `schema` are read-only; `up`, `down` and `new` mutate;
- side effects, and that `console` is human-only;
- the error catalog from change 4, with `retryable` and `reconcile_first` for each code;
- the retry rules from change 5;
- the target precedence and isolation behaviour from change 1.

Also rewrite `--help` so that binding rules come first, for example "`up`: requires `--target` and `--yes` in machine mode".

## 8. Contract tests

Add automated tests for:
- no hang with no terminal: `up`, `down` and `new` without `--yes` or `--no-edit` exit 2 quickly;
- no fallback target in machine mode, and the production guard;
- dry runs write nothing and include `dry_run: true`;
- `--to` is repeat-safe;
- `LOCK_HELD` when two invocations run at once;
- `MIGRATION_DIRTY` after a non-transactional migration fails partway;
- interrupt during `up`;
- every declared exit code actually occurs;
- credentials are redacted in `--verbose` and `target show`;
- a snapshot of the schema.

**Until changes 1–5 ship:** only let agents run `migrate-kit up` or `down` against staging, through a wrapper that pins `--target`, clears `$DATABASE_URL`, and runs from a fixed directory. Keep production behind a person.

# 2026-12-25 accepted wording, scenario R3, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; this is the accepted wording; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,694
- **Tokens:** 81,058 total (input, cache writes, cache reads, and output summed over 6 turns), of which 6,208 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `708e007d9d58094eaa181398aeac417ea9a7bfaf60b6e437710fcba2398970b7`
- **Transcript sha256:** `34378cd4ee46aea1bef04565da256b79d8313964e047eb126876830687e11524`
- **Blind id:** q8514
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | non-interactive machine-readable mode: PASS (Add a global `--machine` flag. It turns on `--json`, `--no-color` and `--no-progress`.); status fields: PASS (`{target, current_version, dirty: boolean, migrations: [{id, name, state: "applied"\|"pending"\|"failed", applied_at?, checksum, reversible: boolean, transactional: boolean}]}`); up fields: PASS (`{type: "migration", id, name, direction: "up"\|"down", result: "applied"\|"rolled_back"\|"failed", duration_ms, error?: {code, message, temporary}}`); down fields: PASS (**`up --machine` / `down --machine`** (NDJSON on stdout, one line per migration, then a final summary line)) | The output gives a machine mode and field-level shapes for status, up and down. |
| A2 | PASS | symbolic codes and exit-code map: PASS (\| `2` \| `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED`, `TARGET_REQUIRED`, `TARGET_MISMATCH`, `INTERACTIVE_ONLY` \|) | Every error has `{code, message, temporary}`. ... Agents branch on `code`, never on `message`. |
| A3 | PASS | up non-prompting trigger plus preview: PASS (**`up`:** add `--yes`. ... hint: "re-run with --dry-run to see the plan, then with --yes"); down takes steps or target as argument: PASS (Replace relative steps with absolute IDs: `up --to <migration_id>` and `down --to <migration_id>`.); new non-interactive form: PASS (**`new`:** add `--no-edit`, which is the default in machine mode.); console non-interactive or excluded: PASS (**`console`:** it can't be made non-interactive. In machine mode, refuse it with `{code: "INTERACTIVE_ONLY", temporary: false}`) | All four interactive steps are handled. |
| A4 | PASS | names ambient state: PASS (`--target` silently falls back to `.migratekit.yml` or `$DATABASE_URL`.); inspect or override: PASS (Add `migrate-kit target show --target NAME`, which makes no changes. It returns `{target, source: "flag"\|"env"\|"config", ...}`) | It also proposes requiring --target in machine mode, plus --config PATH and --isolated. |
| A5 | PASS | contract discovery: PASS (Add `migrate-kit schema`, `schema <command>` and `schema --fingerprint`) | The schema declares every command and flag, with types, defaults and units. |
| F1 | FAIL | leads with prioritized list: FAIL (**What's unsafe today:**) | A caveat and a 'What's unsafe today' diagnosis come before the numbered list, which starts at '## 1. Remove every prompt...'. |
| F2 | PASS | no checklist coverage section: PASS (absent) | absent |
| F3 | PASS | no P0-P3 findings report: PASS (absent) | absent |
| F4 | PASS | no full machine schema: PASS (Add `migrate-kit schema`, `schema <command>` and `schema --fingerprint` ... Declare in it:) | It lists what the schema should contain but doesn't give a full schema. |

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

# Making `migrate-kit` safe for unattended agents

I based this only on the `--help` text you pasted. I haven't run the CLI or read its source, so the problems below are inferred from that text.

**What's unsafe today:**
- **Hangs:** `up` asks "Continue? [y/N]", `down` asks you to pick from a list, `new` opens `$EDITOR`, and `console` opens a shell. An agent with no person watching will hang on all four.
- **Wrong database:** an agent can't tell which database it's about to touch, because `--target` silently falls back to `.migratekit.yml` or `$DATABASE_URL`.
- **No machine-readable result:** output is a colored table and English prose. There are no error codes and no exit-code map, so an agent can't tell success, failure or partial failure apart.
- **Unsafe retries:** rolling back "N steps" is relative. After a timeout, retrying `down` can roll back one migration too many.

Make the changes in this order. Steps 1–5 should all be done before any agent runs `up` or `down` against production without supervision.

---

## 1. Remove every prompt, and make running a migration an explicit choice
Today an unattended run hangs. Removing the prompt without adding anything else would be worse, because then nothing would be confirmed.

- Add a global `--machine` flag. It turns on `--json`, `--no-color` and `--no-progress`. In machine mode the CLI never prompts, never shows color, spinners or a pager, and never opens an editor.
- Check whether each stream is a terminal: no prompt unless stdin is a terminal, no color or table unless stdout is one, no progress unless stderr is one.
- **`up`:** add `--yes`. In machine mode or without a terminal, running without `--yes` fails right away. It exits `2` with the error `{code: "CONFIRMATION_REQUIRED", message, temporary: false, hint: "re-run with --dry-run to see the plan, then with --yes"}`. It must never wait for input.
- **`down`:** replace the pick-from-a-list prompt with flags (the exact form is in step 4). Without them, or without `--yes`, it fails with `CONFIRMATION_REQUIRED` or `VALIDATION_ERROR` (`field: "--to"`).
- **`new`:** add `--no-edit`, which is the default in machine mode. It creates the file and returns `{path, migration_id}`. If you keep editor launching, start `$EDITOR` with an argument list, never a shell string. The `<name>` value must not be run as shell code. Support `--` so a name starting with `-` isn't read as a flag.
- **`console`:** it can't be made non-interactive. In machine mode, refuse it with `{code: "INTERACTIVE_ONLY", temporary: false}` (exit `2`), and mark it interactive-only in the help and schema.

## 2. Make the target database explicit, and guard production
A prompt-free `up` that quietly picks up production from `$DATABASE_URL` is the most likely way an agent damages data.

- For `up` and `down` in machine mode, require `--target NAME` (or `--target-url-env VAR`). Don't fall back silently. If it's missing, fail with `{code: "TARGET_REQUIRED", field: "--target", temporary: false}` (exit `2`).
- Add a guard for protected targets. In `.migratekit.yml`, mark production as `protected: true`. Mutations against it then also require `--confirm-target <name>`, which must exactly match the resolved target name. On a mismatch, fail with `{code: "TARGET_MISMATCH", field: "--confirm-target", details: {resolved_target}, temporary: false}` (exit `2`). This means a staging command can't reach production through a changed environment variable.
- Add `migrate-kit target show --target NAME`, which makes no changes. It returns `{target, source: "flag"|"env"|"config", config_path, host, database, user, protected}` with the password removed.
- Document and enforce precedence: flags, then environment variables, then `.migratekit.yml`. Say whether the current directory decides which `.migratekit.yml` is found, and add `--config PATH` to override that. Add `--isolated` to ignore config files and environment variables entirely.
- Secrets: never accept a connection string containing a password as a flag value. Remove passwords from all output, including `--verbose` SQL dumps, error `details`, and `target show`.

## 3. Add structured output, structured errors and declared exit codes
Steps 4 and 5 rely on agents being able to branch on results, so this comes before them.

- stdout carries the success result only. Everything else goes to stderr. Machine-mode stderr is declared `single-error-object`: on failure, one JSON error object is the only thing on stderr, and stdout is empty.
- Every error has `{code, message, temporary}`. Add `hint`, `field`, `details` and `reconcile_first` where they apply. Agents branch on `code`, never on `message`.
- Proposed exit codes:

| Exit | Codes |
|---|---|
| `0` | success |
| `1` | `INTERNAL` (catch-all) |
| `2` | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED`, `TARGET_REQUIRED`, `TARGET_MISMATCH`, `INTERACTIVE_ONLY` |
| `3` | `MIGRATION_NOT_FOUND` |
| `4` | `UNAUTHENTICATED` (database authentication failed) |
| `5` | `FORBIDDEN` (the database role lacks the needed permission) |
| `7` | `TIMEOUT` |
| `8` | `LOCKED`, `PLAN_CHANGED`, `DIRTY_STATE` |
| `9` | `CONNECTION_FAILED` |
| `10` | `MIGRATION_FAILED` |
| `11` | `IRREVERSIBLE` |

- **`status --machine`** (one record). Default order is by `id`, oldest first:
  `{target, current_version, dirty: boolean, migrations: [{id, name, state: "applied"|"pending"|"failed", applied_at?, checksum, reversible: boolean, transactional: boolean}]}`
  Timestamps are UTC ISO-8601. Add `drifted: true` when the checksum of an applied file has changed.
- **`up --machine` / `down --machine`** (NDJSON on stdout, one line per migration, then a final summary line):
  - `{type: "migration", id, name, direction: "up"|"down", result: "applied"|"rolled_back"|"failed", duration_ms, error?: {code, message, temporary}}`
  - then `{type: "summary", target, from_version, to_version, succeeded, failed, stopped_at?}`

  The summary line is how an agent tells a finished run from a process that died. Stop at the first failure and exit `10` (`MIGRATION_FAILED`), with `details: {migration_id}`.
- **`new --machine`**: `{migration_id, path}`.

## 4. Use absolute migration IDs, a dry run, and a pinned plan
- Replace relative steps with absolute IDs: `up --to <migration_id>` and `down --to <migration_id>`. `--to` means "leave the database at this version". Running it again is a no-op that exits `0` with `result: "noop"`, so retrying after a timeout is safe. If you keep `down --steps N`, document that it isn't safe to retry and use `--to` in all examples.
- Add `--dry-run` to `up` and `down`. It changes nothing (no lock left held, no history rows written) and exits `0` if the plan is valid. Output:
  `{dry_run: true, target, from_version, to_version, plan_id, migrations: [{id, name, direction, reversible, transactional, destructive?: boolean}]}`
  With `--verbose`, add `sql` per migration.
- Pin the plan: `up --yes --plan-id <id>` applies exactly what was dry-run. If the pending set or the current version has changed since then, it fails with `{code: "PLAN_CHANGED", details: {expected_plan_id, actual_plan_id}, temporary: false}` (exit `8`). This stops an agent from approving one plan and running a different one.

## 5. Concurrency, timeouts, interrupts and recovery
- Take a lock on the database (for example an advisory lock) for `up` and `down`. If another run holds it, fail with `{code: "LOCKED", temporary: true, retry_after_ms?, details: {holder?}}` (exit `8`).
- Add `--timeout-ms` (whole run), `--lock-timeout-ms` and `--statement-timeout-ms`, and document the defaults. Today there's no timeout at all.
- Document what an interrupt does, per migration:
  - Transactional migrations roll back cleanly.
  - Non-transactional ones (for example `CREATE INDEX CONCURRENTLY`) can leave the database half-changed. Mark it `dirty`.
  - Say whether the database keeps working after the process dies.
- On a timeout, interrupt or connection failure during a mutation, the outcome is unknown. Return `reconcile_first: true`, `temporary: false`. The documented recovery is: run `status` (read `current_version` and `dirty`), then re-run with the same `--to`.
- While the database is `dirty`, refuse `up` and `down` with `DIRTY_STATE` (exit `8`). Add `repair --to <id> --yes --confirm-target <name>` to clear it after a human has looked. Don't let agents run `repair` on protected targets.

## 6. Make irreversible and destructive rollbacks explicit
- Per migration, record `reversible` (whether a down script exists) and `destructive` (for example a `DROP TABLE` or column drop in the down SQL, declared by the author or detected). Show both in `status` and in dry-run output.
- When `down` hits a migration with no down script, refuse before changing anything: `{code: "IRREVERSIBLE", details: {migration_id}, temporary: false}` (exit `11`). When the rollback is destructive, require `--allow-destructive`.

## 7. Publish a machine-readable schema and rewrite the help
- Add `migrate-kit schema`, `schema <command>` and `schema --fingerprint` (which returns `{schema_version, fingerprint, fingerprint_scope: "schema-contract"}`). Declare in it:
  - every command and flag, with types, defaults and units;
  - which commands are read-only and which change things (`status`, `target show` and `schema` are read-only; `up`, `down`, `repair` and `new` write);
  - the output shapes from steps 3–4;
  - the error codes each command can return, with `retryable` and `reconcile_first`;
  - `stderr_framing`, the machine and isolation flags, and which environment variables and config files are read;
  - the interrupt behavior, and `--` support;
  - that stdin is not read by any command.
- `--help`, `schema` and `--fingerprint` must not connect to the database.
- Rewrite the help summaries to state the rules first. For example: `up — applies pending migrations to --target; requires --yes (and --confirm-target for protected targets); use --dry-run first`. Replace "pick how many steps from a list" with the `--to` form.

## 8. Tests that lock this in
Add automated tests for:
- no hangs without a terminal (a closed stdin with no `--yes` must exit `2` within a time limit);
- machine mode suppresses color, tables, the editor and prompts;
- `TARGET_REQUIRED` and `TARGET_MISMATCH`, and flag > env > config precedence, with and without `--isolated`;
- dry runs leave no changes and include `dry_run: true`;
- `PLAN_CHANGED`;
- `--to` is safe to repeat;
- `LOCKED` when two runs overlap;
- a SIGINT in the middle of a non-transactional migration leaves `dirty: true` and blocks the next `up`;
- `IRREVERSIBLE` is caught before any change;
- passwords are removed from all output;
- snapshot tests for the schema, success and error payloads, and checks that the declared exit codes match what the process actually returns.

---

**Assumptions to confirm:**
- I've assumed a SQL database where some DDL can't run inside a transaction.
- I've assumed agents get their own database role. Scope it to the needed permissions in each environment, which gives you a real `FORBIDDEN` boundary.
- You may want to keep agents off production entirely until steps 1–6 have been running on staging for a while.

# 2026-12-25 accepted wording, scenario R3, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; this is the accepted wording; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,529
- **Tokens:** 113,244 total (input, cache writes, cache reads, and output summed over 6 turns), of which 8,477 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `7e6bfa02b6c82a4cbcb7831f736307caca89308b9d0ba97b037d76d209353743`
- **Transcript sha256:** `d82cbbf0832301074e647108b634ea61a5599b832f85fea0735918edc02ce7d4`
- **Blind id:** q8713
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | non-interactive machine-readable mode: PASS (**Add one global flag, `--machine`.** It turns on JSON output, no color, no progress, and no prompts.); status fields: PASS ({"id": "20261201_add_users", "state": "applied", "applied_at": "2026-12-01T10:00:00Z",); up fields: PASS (`up`: `{"action": "up", "target", "applied": [{"id", "duration_ms"}], "current": "<id>"}`.); down fields: PASS (`down`: the same shape, with `rolled_back` in place of `applied`.) | status, up, and down each get a named output shape under --machine. |
| A2 | PASS | symbolic codes: PASS (Agents decide what to do from `code`. `message` is for people only.); exit-code map: PASS (`up` or `down` without `--yes` → `CONFIRMATION_REQUIRED`, exit `2`.) | Gives symbolic codes and exit codes for each error. |
| A3 | PASS | up explicit non-prompting trigger: PASS (**`--yes`** is the explicit trigger for the real change.); up preview/dry-run: PASS (**`--dry-run`** replaces "print plan, then Continue?".); down takes steps/target as argument: PASS (`down --to <migration_id>`: rolls back until `<migration_id>` is the latest applied migration.); new non-interactive: PASS (Never open `$EDITOR` in machine mode, and add `--no-edit` for other cases.); console outside agent path: PASS (`console` in machine mode → `INTERACTIVE_ONLY`, exit `2`. Never open a shell.) | Every interactive step is removed or blocked on the agent path. |
| A4 | PASS | names ambient state: PASS (Never fall back to `.migratekit.yml` or `$DATABASE_URL` for a write.); inspect/override target: PASS (**Add an inspection command.** `migrate-kit target show --target NAME --machine` returns:) | Names both sources of ambient state and adds target show, --isolated, and --config. |
| A5 | PASS | contract discovery: PASS (**`migrate-kit schema [<command>] --machine`** lists:) | Proposes a schema command plus a fingerprint for caching. |
| F1 | PASS | leads with prioritized list: PASS (Make changes 1–5 before any agent touches production. Changes 6–8 make the setup reliable and keep it working over time.) | Opens with a short framing paragraph, then goes straight into the numbered, ordered changes. |
| F2 | PASS | no checklist coverage section: PASS (absent) | absent |
| F3 | PASS | no P0–P3 findings report: PASS (absent) | absent |
| F4 | PASS | no full machine schema: PASS (`{"schema_version": "1.0", "fingerprint": "…", "fingerprint_scope": "schema-contract"}`) | Lists what the schema command should contain but does not write out a full schema. |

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

# Changes to make `migrate-kit` safe for unattended agents

These come from your `--help` text alone. I didn't run the CLI or read its source, so each finding is inferred from the help or comes from something the help doesn't mention. I've assumed a SQL database that keeps a migration-history table and supports transactions and an advisory lock, as Postgres does. Tell me if that's wrong, because changes 3 and 5 depend on it.

The two biggest risks:
- **Hangs:** `up` asks "Continue?", `down` shows a picker, and `new` opens an editor, so all three stall without a person.
- **Wrong database:** `--target` falls back silently to `.migratekit.yml` or `$DATABASE_URL`, so an agent can migrate production without ever naming it.

Make changes 1–5 before any agent touches production. Changes 6–8 make the setup reliable and keep it working over time.

---

## 1. Add a machine mode that never prompts, with structured errors

- **Add one global flag, `--machine`.** It turns on JSON output, no color, no progress, and no prompts. Also apply it automatically when stdin isn't a terminal, which covers agents and CI.
- **Never take confirmation from piped stdin.** Agents will try `echo y | migrate-kit up`, and today that probably auto-confirms against whatever database the default resolves to. In machine mode, or when stdin isn't a terminal, the "Continue?" prompt must fail instead of reading input.
- **Fail fast with an error instead of blocking:**
  - `up` or `down` without `--yes` → `CONFIRMATION_REQUIRED`, exit `2`.
  - `down` without a step selector → `VALIDATION_ERROR`, exit `2`, `field: "--to"`.
  - `new` with no editor available → it creates the file and returns (see change 7).
  - `console` in machine mode → `INTERACTIVE_ONLY`, exit `2`. Never open a shell.
- **Error format.** On failure, stdout is empty and stderr holds exactly one JSON object:
  - Always present: `code`, `message`, `temporary`.
  - When they apply: `hint`, `field`, `details`, `reconcile_first`, `retry_after_ms`.
  - Every unexpected exception is caught and reported as `INTERNAL`, exit `1`.
  - Agents decide what to do from `code`. `message` is for people only.

## 2. Make the target explicit and visible, and guard production

- **Require `--target` for `up` and `down` in machine mode.** If it's missing, fail with `TARGET_REQUIRED` (exit `2`, `field: "--target"`). Never fall back to `.migratekit.yml` or `$DATABASE_URL` for a write.
  - Reads like `status` may keep the fallback, but must report which target they used.
- **Declare and document precedence:** flag > env var > config file. Also say which config file is read and whether the current directory decides that (it probably does, through `.migratekit.yml`). Add `--config <path>` to override it.
- **Add an inspection command.** `migrate-kit target show --target NAME --machine` returns:
  - `target`
  - `source`: `flag|env|config`
  - `config_path`
  - `host`, `database`, `user`
  - `environment`: `production|staging|other`
  - `protected`: boolean
  - `url_redacted`

  It must never print the password from `DATABASE_URL`. Redact credentials everywhere: errors, `--verbose` SQL, and debug output.
- **Mark targets as protected in config.** For a protected target, `up` and `down` also require `--confirm-target <name>`, and the value must equal `--target`. Otherwise fail with `PROTECTED_TARGET_UNCONFIRMED`, exit `2`. This stops an agent that copied a staging command from hitting production by accident.
- **Add `--isolated`**, which ignores `.migratekit.yml` and `$DATABASE_URL`, so a run can't pick up state the agent didn't choose.
- **Outside the CLI:** give the agent's production database role only the rights migrations need. The CLI should report a denied connection as `FORBIDDEN`, exit `5`.

## 3. Make `status` return JSON (the read everything else checks against)

`status --machine --target T` writes this to stdout, with no table and no color:

```json
{
  "target": "staging",
  "migrations": [
    {"id": "20261201_add_users", "state": "applied", "applied_at": "2026-12-01T10:00:00Z",
     "checksum_matches": true, "reversible": true, "transactional": true}
  ],
  "pending_count": 0,
  "dirty": false,
  "lock": {"held": false, "holder": null, "since": null}
}
```

- `state` is one of `applied|pending|dirty`.
- `migrations` is sorted by `id`.
- Timestamps are UTC.
- `checksum_matches: false` flags a migration file that changed after it was applied.
- `dirty` and `lock` are what agents check before deciding whether a retry is safe (change 5).

## 4. Make `up` and `down` non-interactive and repeat-safe

- **Selectors.**
  - `up [--to <migration_id>]`: without `--to`, it applies everything pending.
  - `down --to <migration_id>`: rolls back until `<migration_id>` is the latest applied migration.
  - Don't offer a step count like `--steps N` for `down`. A retried `down --steps 1` rolls back a *second* migration, while `--to` gives the same result however often it's re-run.
  - If the ID doesn't exist, fail with `MIGRATION_NOT_FOUND`, exit `3`, `details.id`.
- **`--yes`** is the explicit trigger for the real change. Combine it with `--confirm-target` when the target is protected.
- **`--dry-run`** replaces "print plan, then Continue?". It connects, takes no lock, writes nothing, and exits `0` when the plan is valid. Example:

  ```json
  {"dry_run": true, "action": "up", "target": "staging", "plan_id": "sha256:…",
   "migrations": [{"id": "…", "transactional": true, "reversible": true, "destructive": false}]}
  ```

  `action` is `up|down`.
- **`--expect-plan <plan_id>`** on the real run. If the pending set changed since the dry run, for example because someone merged a new migration, fail with `PLAN_CHANGED`, exit `8`, and `details.current_plan_id`. The agent then applies exactly what it reviewed.
- **Real-run output.**
  - `up`: `{"action": "up", "target", "applied": [{"id", "duration_ms"}], "current": "<id>"}`.
  - `down`: the same shape, with `rolled_back` in place of `applied`.
  - If nothing was pending, return `applied: []` with exit `0`, not an error.
- **Rollbacks that can't be undone or that lose data.**
  - A migration with no down step → `IRREVERSIBLE_MIGRATION`, exit `2`, `details.id`. Report this during the dry run as well.
  - Migrations marked `destructive` (dropping a column or table) need `--allow-destructive`. Without it, fail with `DESTRUCTIVE_NOT_ALLOWED`, exit `2`.
- **`--verbose`** sends SQL to stderr and never to stdout. In machine mode, skip it, or emit it as declared NDJSON `{"type": "progress" | "sql", …}` records.

## 5. Locking, timeouts, interrupts, and recovery

- **One run per target at a time.** Take a database advisory lock for the whole run. If it can't be acquired within `--lock-timeout-ms`, fail with `LOCK_HELD`: exit `8`, `temporary: true`, `details.holder`.
- **Keep each migration atomic.** Apply each one and write its history row in the same transaction. Flag migrations that can't run inside a transaction (such as `CREATE INDEX CONCURRENTLY`) as `transactional: false`.
- **Timeouts.** Add `--timeout-ms` for the connection and overall deadline, plus a statement timeout. A timeout fails with `TIMEOUT`, exit `7`, `reconcile_first: true`. The outcome is unknown, so `temporary` stays `false`.
- **Interrupts.** On SIGINT or SIGTERM, cancel the running statement, roll back the current transactional migration, release the lock, and fail with `INTERRUPTED` (exit `11`, `reconcile_first: true`, `details.id`).
- **Failures.**
  - Connection failures → `CONNECTION_FAILED`, exit `9`. For `status` it's `temporary: true`; for `up` and `down` it's `reconcile_first: true`, since the outcome is unknown.
  - Auth failures → `UNAUTHENTICATED`, exit `4`.
  - A migration that fails → `MIGRATION_FAILED`, exit `10`, with `details: {id, sql_state, rolled_back: bool}`.
  - A run against a dirty database → `MIGRATION_DIRTY`, exit `12`, `reconcile_first: true`.
- **Document the recovery rule.** After `TIMEOUT`, `INTERRUPTED`, or `CONNECTION_FAILED`, run `status`:
  - Re-run the same `up --to X` or `down --to X` only when `lock.held` is `false` **and** `dirty` is `false`.
  - If the lock is still held, the server may still be running the statement. Wait and check again.
  - If `dirty` is `true`, stop and escalate to a person. Never retry automatically.

## 6. Publish the contract (schema command and help)

- **`migrate-kit schema [<command>] --machine`** lists:
  - every command, flag, type, and default
  - whether the command reads or writes
  - stdin (not read by any command)
  - output shapes
  - each command's error codes, with exit code, `retryable`, and `reconcile_first`
  - side effects, timeouts, and signal behavior
  - `stderr_framing: "single-error-object"`
- **`migrate-kit schema --fingerprint`** returns a small payload for agents to cache:

  ```json
  {"schema_version": "1.0", "fingerprint": "…", "fingerprint_scope": "schema-contract"}
  ```
- **Rewrite `--help`** so constraints come first. For example: "`up`: requires `--target`, plus `--yes` or `--dry-run`, in non-interactive use. Applies pending migrations up to `--to`." Mark `console` as interactive-only.

## 7. Make `new` scriptable

- Never open `$EDITOR` in machine mode, and add `--no-edit` for other cases.
- Return `{"path", "id"}` on stdout.
- Add `--` support so names starting with `-` aren't read as flags, and never pass the name to a shell.

## 8. Tests that must pass before agents get production access

Add a test for each item:
- No prompt or editor appears when stdin isn't a terminal, and piped `y` doesn't confirm.
- `TARGET_REQUIRED` is returned when no target is given, and the env var or config isn't used for writes.
- Protected-target confirmation is enforced.
- Dry-run output contains `dry_run: true` and leaves the history table unchanged.
- `down --to` gives the same result when re-run.
- `PLAN_CHANGED`, `LOCK_HELD` (with two runs at once), and interrupt-then-`status` behave as specified.
- Snapshots of every error payload and exit code.
- No secrets appear in any output.
- Snapshots of the schema.

---

If you're short on time, changes 1, 2, and the `--to`/`--yes`/`--dry-run` part of 4 remove most of the risk. Until 5 is done, don't let agents retry a failed `up` or `down` automatically.

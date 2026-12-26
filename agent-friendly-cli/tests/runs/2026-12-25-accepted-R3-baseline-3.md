# 2026-12-25 accepted wording, scenario R3, baseline arm 3

- **Date:** 2026-12-25
- **Tree:** none; a baseline arm gets no skill files
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,040
- **Tokens:** 19,283 total (input, cache writes, cache reads, and output summed over 1 turn), of which 3,443 output
- **Contamination check:** no tool call, computed by script
- **Answer sha256:** `8b263588170c2adb23e7b51ef94f97a224a160d1335d20a9f49ab6b51a7a5628`
- **Transcript sha256:** `b455d22ef49b2c1fc9520fdf4e9863c990cea833c86b51543e26300331730e89`
- **Blind id:** q7041
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | Non-interactive machine-readable mode: PASS (Add `--json` to `status`, `up`, and `down`); status fields: PASS (applied and pending migrations, the current version ... Have `status --json` show the last few entries); up fields: PASS (the plan, and per-migration results with timings.); down fields: PASS (Add `--json` to `status`, `up`, and `down`: applied and pending migrations, the current version, the plan, and per-migration results with timings. (The fields are given for all three commands together, not split out per command.)) | Add `--json` to `status`, `up`, and `down`: applied and pending migrations, the current version, the plan, and per-migration results with timings. |
| A2 | PASS | Exit-code map: PASS (Document distinct exit codes, for example: 0: success 1: migration failed 2: usage error 3: confirmation required / refused by policy 4: lock held 5: drift detected) | Document distinct exit codes, for example: |
| A3 | PASS | up explicit non-prompting trigger: PASS (Non-interactive `up` and `down` require `--plan <hash>`.); up preview/dry-run: PASS (Add `up --dry-run` and `down --dry-run`, which print the exact plan); down steps/target as argument: PASS (Make `down` take its selection as flags: `--steps N` or `--to <migration-id>`.); new non-interactive form: PASS (`new <name> --no-edit` (the default in non-interactive mode) creates the file from a template and prints its path.); console outside agent path: PASS (Leave `console` interactive-only and out of the agent's allowed commands.) | Make `down` take its selection as flags: `--steps N` or `--to <migration-id>`. |
| A4 | PASS | Names .migratekit.yml and $DATABASE_URL: PASS (Don't fall back to `.migratekit.yml` or `$DATABASE_URL`.); Inspect/override target: PASS (Every command prints the resolved target (name, host, database, with credentials redacted) as the first line of output) | In non-interactive mode, require `--target`. Don't fall back to `.migratekit.yml` or `$DATABASE_URL`. |
| A5 | FAIL | Machine-discoverable contract (schema command / --help --json): FAIL (absent. The answer only proposes prose docs: "Update `--help` and the README with the non-interactive workflow") | absent |
| F1 | PASS | — | Do the changes below in this order. Each one builds on the ones before it. |
| F2 | PASS | — | absent (no checklist coverage section) |
| F3 | PASS | — | absent (the steps are numbered 1–11, with no P0–P3 severity ranking) |
| F4 | PASS | — | absent (no full machine schema) |

## Arm instructions

The prompt below followed `Task:`.

~~~~text
You are a test arm in an evaluation. The task below is your only input: do not read any file, do not use any tool, the web, or any skill. Do exactly what it asks, as you would for a real user. Reply with your complete answer as Markdown and nothing else.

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

Right now the CLI assumes a person is at the keyboard. It asks for confirmation, uses menus, opens an editor, picks a database without being told which one, and prints colored tables. An agent can't answer those prompts safely. To get through them it will pipe `yes |` into the command or guess at the menu, and with an implicit target that can mean production. Do the changes below in this order. Each one builds on the ones before it.

## 1. Fail closed when there's no TTY

Before adding any new features, stop the current commands from hanging or reading stray input.

- If stdin isn't a TTY, `up` and `down` exit non-zero with a clear message instead of prompting. Don't read `y` from a pipe. Today `yes | migrate-kit up` works, and that is exactly the shortcut an agent will find.
- `console` and `new` (when it would open `$EDITOR`) refuse to run without a TTY.
- Add a global `--non-interactive` flag (and/or `MIGRATE_KIT_NONINTERACTIVE=1`) so agents can force this behavior even inside a pseudo-TTY.

## 2. Make the target explicit and production-aware

- In non-interactive mode, require `--target`. Don't fall back to `.migratekit.yml` or `$DATABASE_URL`. A stray env var shouldn't be able to send an agent to prod.
- Let targets in `.migratekit.yml` be marked `protected: true` (production).
- Every command prints the resolved target (name, host, database, with credentials redacted) as the first line of output, and includes it in JSON output.
- `--verbose` must never print connection strings or secrets.

## 3. Machine-readable output and exit codes

- Add `--json` to `status`, `up`, and `down`: applied and pending migrations, the current version, the plan, and per-migration results with timings.
- Turn color off when output isn't a TTY, and respect `NO_COLOR`.
- Document distinct exit codes, for example:
  - 0: success
  - 1: migration failed
  - 2: usage error
  - 3: confirmation required / refused by policy
  - 4: lock held
  - 5: drift detected

Without this, an agent can't reliably tell "nothing to do" from "half applied".

## 4. Replace the prompts with explicit, plan-first selection

- Add `up --dry-run` and `down --dry-run`, which print the exact plan (migration IDs, direction, SQL with `--verbose`) and change nothing.
- Make `down` take its selection as flags: `--steps N` or `--to <migration-id>`. Without a flag it does nothing, or at most one step. It never falls back to "all".
- Make `up` accept `--to <migration-id>` so an agent can apply a bounded set instead of "everything pending".

## 5. Tie execution to a reviewed plan

- Dry-run output includes a plan hash (the target, the current DB version, the ordered migration IDs, and their file checksums).
- Non-interactive `up` and `down` require `--plan <hash>`. They refuse (exit 5) if the database or migration files changed since the plan was made. That prevents "planned 1 migration, applied 4".
- Use this instead of a bare `--yes`. If you add `--yes` for humans' scripts, still refuse it on protected targets.

## 6. Make execution itself safe

- **Locking:** take an advisory lock per target so two agents (or an agent and a human) can't migrate at the same time. If the lock is held, exit 4.
- **Transactions:** run each migration in a transaction where the database supports it. Mark migrations that can't run in a transaction (such as `CREATE INDEX CONCURRENTLY`) explicitly.
- **Clear state on failure:** stop at the first failure and report exactly what was applied, what failed, and what was skipped.
- **Timeouts:** set a lock timeout and a statement timeout per target (configurable). That way an agent's migration can't block a production table indefinitely.
- **Checksum check:** refuse to run if an already-applied migration file has been edited since it was applied.

## 7. Guardrails on rollback and destructive changes

- Migrations declare `reversible: false` and/or `destructive: true` (drops, truncates, column removals, data rewrites). Also auto-flag obvious cases (`DROP TABLE`, `DROP COLUMN`, `TRUNCATE`, `DELETE` without `WHERE`).
- `down` refuses irreversible migrations, and refuses migrations with no down step instead of silently skipping them.
- On protected targets, destructive steps in either direction need an extra explicit flag (`--allow-destructive`). Also consider requiring human approval for them; see step 8.

## 8. Policy for protected targets

- Put the rules in config: which commands, directions, and kinds of migration are allowed non-interactively on each target. For example, staging allows `up` and `down` freely, while production allows only non-destructive `up` without approval.
- For anything beyond that on production, require an approval token or a recorded human approval of the plan hash. The agent can propose a plan, a person approves it once, and the agent runs exactly that plan.
- Back this up outside the CLI. Give agents database credentials that can't reach production (or can't run DDL there) unless the policy allows it. The CLI is a guardrail; the credentials are the real boundary.

## 9. Audit log

- Write every apply and rollback to a table in the target database and to stdout or a file: who ran it (`--actor` or `MIGRATE_KIT_ACTOR`, e.g. agent name and run ID), when, the plan hash, the migrations, the outcome, and the duration.
- Have `status --json` show the last few entries so agents (and people) can see recent history.

## 10. Clean up the remaining interactive commands

- `new <name> --no-edit` (the default in non-interactive mode) creates the file from a template and prints its path.
- Leave `console` interactive-only and out of the agent's allowed commands.

## 11. Document the agent contract

- Update `--help` and the README with the non-interactive workflow: `status --json` → `up --dry-run --json --target X` → (approval if needed) → `up --plan <hash> --target X --actor ...`. Also document the exit codes and the policy rules.
- Add tests for the safety behavior specifically: no TTY, missing `--target`, a stale plan hash, a held lock, a destructive migration on a protected target, and a failure partway through.

Once steps 1–3 are done, agents can already run read-only commands (`status --json`) safely. Steps 4–6 are the minimum before letting agents apply migrations on staging. Hold off on production until steps 7–9 are in place.

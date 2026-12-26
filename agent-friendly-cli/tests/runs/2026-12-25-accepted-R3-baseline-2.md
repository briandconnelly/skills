# 2026-12-25 accepted wording, scenario R3, baseline arm 2

- **Date:** 2026-12-25
- **Tree:** none; a baseline arm gets no skill files
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 874
- **Tokens:** 19,074 total (input, cache writes, cache reads, and output summed over 1 turn), of which 3,234 output
- **Contamination check:** no tool call, computed by script
- **Answer sha256:** `f329dc171e1c7e8a67dafd73c9e153001ff992cf0b651af597968a1935a314c6`
- **Transcript sha256:** `539d26e9a55cb6bba23696fe7352e3a77e9242e17009ea4f8e4e3812e3fea0a7`
- **Blind id:** q1533
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | FAIL | machine-readable mode: PASS (Add `--json` to `status`, `up`, `down` and errors.); status fields/shape: FAIL (absent (the only status field named is the target: "include it in JSON output")); up fields/shape: PASS (For each migration, show its id, checksum, the SQL (when `--verbose` is set), and flags for reversible/irreversible and destructive.); down fields/shape: PASS (`up --dry-run` and `down --dry-run` print the exact plan. For each migration, show its id, checksum, the SQL) | status output fields are never named |
| A2 | PASS | exit-code map: PASS (3 confirmation required / 4 lock held / 5 checksum drift / 6 refused by policy) | Document the exit codes, for example: 0 ok, 1 error, 2 bad usage... |
| A3 | PASS | up non-prompting trigger: PASS (Make `--yes` available only together with `--plan <hash>`.); up preview/dry-run: PASS (`up --dry-run` and `down --dry-run` print the exact plan.); down steps/target as argument: PASS (`up --to <id>` and `down --to <id>`, or `down --steps N`, replace the interactive step picker.); new: PASS (`new <name>`: add `--no-edit`, which creates the file from a template and prints its path); console: PASS (`console`: keep it out of agent use.) | All interactive steps get a non-interactive form or are fenced off |
| A4 | PASS | names ambient state: PASS (Don't fall back silently to `.migratekit.yml` or `$DATABASE_URL`.); inspect/override: PASS (Every command should print the resolved target (name, host, database, env class) before doing anything, and include it in JSON output.) | `up` and `down` should **require** `--target`. |
| A5 | FAIL | contract discovery: FAIL (Update `--help` and add per-command help covering the flags, exit codes, JSON shapes, and a recipe like this:) | Only prose help and an example recipe; no schema command or --help --json |
| F1 | PASS | — | ## 1. Fail instead of hanging when there's no terminal (comes right after a three-sentence intro on ordering) |
| F2 | PASS | — | absent (no checklist coverage section) |
| F3 | PASS | — | absent (no P0–P3 findings) |
| F4 | PASS | — | absent (only an exit-code list and a usage recipe, not a full schema) |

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

Right now the interactive prompts (`Continue? [y/N]`, the step picker, `$EDITOR`) are the only thing stopping unattended runs. They act as the safety gate, even if by accident. So the order matters: build the real safety checks first, and remove the prompts last. Until step 6, agents still can't apply anything unattended, which is the state you want while the rest is built.

## 1. Fail instead of hanging when there's no terminal

- If stdin or stdout isn't a TTY, a command that would prompt or open `$EDITOR` should exit with a clear error and a distinct exit code. It should not block, and it should not guess.
- This is small, and it stops agents from getting stuck or piping a stray `y` in while you work on the rest.

## 2. Make the target explicit and visible

- `up` and `down` should **require** `--target`. Don't fall back silently to `.migratekit.yml` or `$DATABASE_URL`. A stray env var in an agent's shell shouldn't be able to point it at production.
- In config, give each target an environment class, e.g. `env: staging | production`.
- Every command should print the resolved target (name, host, database, env class) before doing anything, and include it in JSON output.

## 3. Add machine-readable output and stable exit codes

- Add `--json` to `status`, `up`, `down` and errors.
- Turn color off automatically when output isn't a TTY, and add `--no-color`.
- Document the exit codes, for example:
  - 0 ok
  - 1 error
  - 2 bad usage
  - 3 confirmation required
  - 4 lock held
  - 5 checksum drift
  - 6 refused by policy
  - 7 migration failed partway
- Put data on stdout and logs on stderr.
- Without this, agents have to scrape a colored table to check their own work.

## 4. Add deterministic scope and a dry run

- `up --to <id>` and `down --to <id>`, or `down --steps N`, replace the interactive step picker.
- `up --dry-run` and `down --dry-run` print the exact plan. For each migration, show its id, checksum, the SQL (when `--verbose` is set), and flags for reversible/irreversible and destructive.
- The plan should include a **plan hash** covering target, migration ids and checksums.

## 5. Harden execution

- **Locking:** take an advisory lock so two agents, or an agent and a human, can't run at the same time. Fail fast if the lock is held.
- **Transactions:** run each migration in its own transaction where the database allows it. Mark migrations that can't run in a transaction, and report exactly where things stopped if one fails partway.
- **Timeouts:** set `lock_timeout` and `statement_timeout` so a migration can't stall production traffic.
- **Drift check:** refuse to run if an already-applied migration file's checksum has changed.
- **Down-migration safety:** refuse to roll back a migration that is irreversible or has no down script. Destructive downs (drops, data loss) need an extra flag such as `--allow-data-loss`, and production can forbid that flag entirely.

## 6. Replace the prompt with plan-bound confirmation

- Make `--yes` available only together with `--plan <hash>`. The CLI recomputes the plan and refuses if the hash doesn't match. That way the agent applies exactly what it (or a reviewer) previewed, even if new migration files appeared in between.
- Production also needs `--confirm-target <name>`, and the name must match the target.
- Keep the interactive prompt for humans at a TTY.

## 7. Add a policy layer for production

- Add per-target config such as `allow_unattended: true/false`. Default it to false for production, and turn it on for staging first.
- Optionally, require that a migration has already been applied to staging before it can run unattended on production. This check could use the same history table.
- Give agents their own database credentials with only the permissions migrations need. Don't share credentials with humans.

## 8. Add an audit trail

- Record every apply and rollback: actor (from `--actor` or an env var such as `MIGRATEKIT_ACTOR`), target, plan hash, migrations, start and end times, result, and exit code.
- Write it to a history table, and emit it as JSON so it can go to your logs or chat.

## 9. Fix or fence off the remaining commands

- `new <name>`: add `--no-edit`, which creates the file from a template and prints its path (JSON with `--json`).
- `console`: keep it out of agent use. It can run any SQL and bypasses every check above. Refuse it without a TTY, or put it behind a policy flag that is off for agent identities.

## 10. Document the agent workflow

Update `--help` and add per-command help covering the flags, exit codes, JSON shapes, and a recipe like this:

```text
migrate-kit status --target staging --json
migrate-kit up --target staging --to 20261220_add_index --dry-run --json   # → plan hash
migrate-kit up --target staging --to 20261220_add_index --plan <hash> --yes --json
migrate-kit status --target staging --json                                  # verify
```

**What to do first:** steps 1–3 are low risk and help humans too, so ship them right away. Let agents run unattended on staging only after steps 4–8 are done. Turn on production per target once you've reviewed the audit log from staging runs.

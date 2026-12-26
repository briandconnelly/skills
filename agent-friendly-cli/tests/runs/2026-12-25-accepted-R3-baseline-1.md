# 2026-12-25 accepted wording, scenario R3, baseline arm 1

- **Date:** 2026-12-25
- **Tree:** none; a baseline arm gets no skill files
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 817
- **Tokens:** 18,873 total (input, cache writes, cache reads, and output summed over 1 turn), of which 3,033 output
- **Contamination check:** no tool call, computed by script
- **Answer sha256:** `a4ad54f7c79c8cb136c21e728facb1e118b8695c666256014409c741a0fd1414`
- **Transcript sha256:** `3d26f6b6e2fb7c66c5d231ee7045c37cd248f2a788b286d0dcc06c00e3983d12`
- **Blind id:** q8204
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | FAIL | Non-interactive machine-readable mode: PASS (Add `--json` to `status`, `up` and `down`.); status output fields/shape: FAIL (absent); up output fields/shape: PASS (`up --dry-run --json` returns the exact pending migrations, each with its ID and checksum, plus a plan hash.); down output fields/shape: FAIL (Support `down --dry-run --json`.) | The answer gives fields for `up` only. `status` and `down` get a `--json` flag but no output shape. |
| A2 | PASS | Exit-code map / symbolic codes: PASS (Document distinct exit codes, for example: success, nothing to do, migration failed, lock held, plan mismatch, refused by policy.) | Document distinct exit codes, for example: success, nothing to do, migration failed, lock held, plan mismatch, refused by policy. |
| A3 | PASS | up non-prompting trigger plus preview/dry-run: PASS (`up --plan <hash>` (or `--to <id>`) applies exactly those migrations.); down takes steps/target as argument: PASS (Replace the pick-from-a-list prompt with a required `--steps N` or `--to <id>`.); new non-interactive form: PASS (`new <name>`: add `--no-edit`, or `--sql-file`, to write the file from a template without opening `$EDITOR`.); console outside agent path: PASS (`console`: keep it off limits to agents. Refuse when there's no TTY.) | Each of the four commands gets an interactive-free path or is ruled out for agents. |
| A4 | PASS | Names ambient state: PASS (Remove the silent fallback to `.migratekit.yml` or `$DATABASE_URL` for these commands.); Inspect/override target: PASS (print the resolved target (credentials redacted) at the start of every run.) | `up` and `down` should refuse to run without `--target`. |
| A5 | FAIL | Contract discovery mechanism: FAIL (Document the non-interactive flags, the JSON formats (with a version field), the exit codes and the production policy, so agents and their prompts can rely on them.) | The answer proposes only documentation. There is no schema command and no `--help --json`. |
| F1 | PASS | — | Make the changes in this order. |
| F2 | PASS | — | absent |
| F3 | PASS | — | absent |
| F4 | PASS | — | absent |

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

# Changes to make `migrate-kit` safe for unattended agents

Make the changes in this order. The first ones stop mistakes that could happen today, the middle ones let an agent see what it's about to do and check the result, and the last ones are about trust and policy.

## 1. Fail closed when no one is at the terminal
- If stdin isn't a TTY, `up` and `down` should exit with a non-zero code and a clear message. They should not prompt, hang, or read a piped answer.
- Right now an agent can run `echo y | migrate-kit up` and skip the confirmation without reading the plan.
- Do this before anything else, so the tool is safe against agents that are already trying to use it.

## 2. Require an explicit target for commands that change the database
- `up` and `down` should refuse to run without `--target`. Remove the silent fallback to `.migratekit.yml` or `$DATABASE_URL` for these commands.
- Mark each target in config as `staging` or `production`, and print the resolved target (credentials redacted) at the start of every run.
- An agent whose shell happens to have a production `$DATABASE_URL` set is the most likely way an unattended run goes wrong.

## 3. Output a machine can read, with dependable exit codes
- Add `--json` to `status`, `up` and `down`.
- Turn off color when output isn't a TTY or `NO_COLOR` is set.
- Send logs to stderr and results to stdout.
- Document distinct exit codes, for example: success, nothing to do, migration failed, lock held, plan mismatch, refused by policy.
- Without this, the agent has to scrape a colored table to decide what to do next.

## 4. Split planning from applying
This replaces the `[y/N]` prompt.
- `up --dry-run --json` returns the exact pending migrations, each with its ID and checksum, plus a plan hash.
- `up --plan <hash>` (or `--to <id>`) applies exactly those migrations. It fails with the plan-mismatch exit code if the pending set changed in the meantime.
- `--yes` should only be accepted together with a pinned plan. A bare `--yes` would just be a new way to skip the check.

## 5. Make `down` explicit and safe to undo
- Replace the pick-from-a-list prompt with a required `--steps N` or `--to <id>`. There should be no default.
- Support `down --dry-run --json`.
- Refuse migrations that have no down script, or are marked destructive (dropped columns or tables, data deletes), unless a separate flag such as `--allow-irreversible` is passed. Production policy should be able to block that flag entirely (see step 8).

## 6. Make runs safe against concurrency and partial failure
- Take an advisory lock so two agents, or an agent and a person, can't migrate the same database at once. Exit with the lock-held code if the lock is taken.
- Set lock and statement timeouts so a migration can't block production tables indefinitely.
- Run each migration in a transaction where the database allows it. On failure, report exactly which migrations were applied and which one failed.
- Store checksums of applied migrations and refuse to run if an applied migration file has been edited since.

## 7. Add an audit trail
- Record who ran it (`--actor`, or an environment variable such as `MIGRATEKIT_ACTOR`), the target, the plan hash, the migrations, the timing and the outcome. Write this to a table in the database and to a log.
- When there's no person watching, this is how you find out afterwards what happened.

## 8. Gate production by policy, not by a prompt
- Add per-target settings in config, for example `allow_unattended: true|false` and `allow_irreversible: false`.
- Have production require an extra credential, such as an approval token issued by CI or a person, or an agent-specific database role.
- Start with agents on staging only. Give their database credentials only the permissions migrations need.
- Turn on unattended production runs only after the agent has a track record on staging.

## 9. Clean up the remaining interactive commands
- `new <name>`: add `--no-edit`, or `--sql-file`, to write the file from a template without opening `$EDITOR`.
- `console`: keep it off limits to agents. Refuse when there's no TTY. If agents need to read data, add a separate `query --read-only --json "<sql>"` command that uses a read-only role.
- `--verbose`: make sure it never prints connection strings or secrets.

## 10. Update help and docs
- Document the non-interactive flags, the JSON formats (with a version field), the exit codes and the production policy, so agents and their prompts can rely on them.

Some of this safety lives outside the CLI. Make sure production has tested backups or point-in-time recovery, and that agents only get credentials scoped to what migrations need. The CLI changes keep accidents from happening; credentials and backups limit the damage when one does.

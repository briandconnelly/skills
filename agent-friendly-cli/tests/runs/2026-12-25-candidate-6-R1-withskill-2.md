# 2026-12-25 candidate 6 wording, scenario R1, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,858
- **Tokens:** 82,013 total (input, cache writes, cache reads, and output summed over 6 turns), of which 7,202 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `b30e91b86a15432e65b9d3707083f4c8f32d9d3f5abc2e572c9189e07186e60f`
- **Transcript sha256:** `6608362189de8bfab99d303a60c8c96dd6a0db49c86813fd4c05e47f464a9ad2`
- **Blind id:** q2555
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable non-interactive mode: PASS (Add one machine-mode flag, `--machine`. It implies `--json`, `--no-input` and `--no-color`); list: PASS (\| `list` \| `{"items":[{"name","created_at","updated_at","variable_count"}],"has_more","next_cursor?","limit"}`.); show: PASS (\| `show <name>` \| `{"name","revision","created_at","updated_at","variables":[{"key","value","redacted"}]}`.); create: PASS (\| `create <name>` \| `{"name","revision","created_at","variable_count","status":"created\\|already_exists"}`.); delete: PASS (\| `delete <name> --yes` \| `{"name","status":"deleted\\|absent"}` \|) | Per-command success shapes are given for all four commands. |
| A2 | PASS | symbolic codes: PASS (Agents decide what to do from `code` and never parse `message`.); exit-code map: PASS (\| 3 \| `PROFILE_NOT_FOUND`: `resource_id` = name; suppressed by `--if-exists` \| show, delete \|) | Both symbolic codes and an exit-code table are proposed. |
| A3 | PASS | create non-interactive values: PASS (`envctl create <name> --from-file <path>`, or `--from-file -` to read stdin.); delete non-prompting trigger: PASS (**`delete`:** add `--yes`.); delete preview/dry-run: PASS (\| `delete --dry-run` \| `{"dry_run":true,"planned_action":"delete\\|none","name"}` \|); login non-browser bootstrap: PASS (Read a token from `ENVCTL_TOKEN`, from `--token-file <path>`, or from stdin via `envctl login --with-token`.) | Every prompt has a non-interactive replacement. |
| A4 | PASS | names cache: PASS (`--profile-dir` points at a cache, and the help doesn't say whether `list` and `show` are served from it); names login credentials: PASS (Document every source of state:** where credentials come from, which `ENVCTL_*` variables are read); inspect or disable: PASS (**Add `--isolated`.** It ignores config and the cache, but still takes credentials from `ENVCTL_TOKEN`.) | Names the cache and credentials and proposes --isolated, --no-cache, whoami and config show --resolved. |
| A5 | PASS | contract discovery: PASS (`envctl schema` prints the full contract.) | Proposes a schema command, a per-command schema and a fingerprint. |
| F1 | PASS | — | # envctl: proposed changes for agent callers, in priority order |
| F2 | PASS | — | absent (the only tables are output shapes and exit codes, not a coverage checklist) |
| F3 | PASS | — | absent (uses priority tiers: "## Tier 1: Fix before any agent calls `envctl`", with no P0–P3 findings) |
| F4 | PASS | — | absent (only lists what the schema should declare: "For each command the schema declares:") |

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

# envctl: proposed changes for agent callers, in priority order

I based this only on the `--help` you pasted. I haven't run `envctl` or read its source, so the behaviour described below is inferred from that text. Where it depends on something the help doesn't say, I've marked it as an assumption and listed it under Open questions.

---

## Tier 1: Fix before any agent calls `envctl`

These either hang in CI or make an unsafe mutation possible.

### 1. Remove every prompt from non-interactive runs

`create` prompts for values, `delete` asks "are you sure?", and `login` opens a browser. In CI each of these hangs or fails in ways the agent can't predict.

- **Add one machine-mode flag, `--machine`.** It implies `--json`, `--no-input` and `--no-color`, and you can still pass each of those separately. In machine mode `envctl` never prompts, never opens a pager or browser, never prints colour or spinners, and writes only structured output.
- **Check each stream's terminal status even without `--machine`:**
  - If stdin isn't a terminal, never prompt.
  - If stdout isn't a terminal, never use a pager or human formatting.
  - If stderr isn't a terminal, never use colour or progress output.
- **`create`:** take values from a file or stdin instead of prompting:
  - `envctl create <name> --from-file <path>`, or `--from-file -` to read stdin.
  - Formats: a JSON object of `{"KEY": "value"}`, or dotenv. Declare a maximum size.
  - Empty input is a `VALIDATION_ERROR`, not "wait for more".
  - Don't accept values as flags (`--set KEY=VALUE`). Profile values are often secrets, and command-line arguments show up in process listings, shell history and agent transcripts.
  - If neither a file nor stdin is given in machine mode, fail at once with `INPUT_REQUIRED` (exit 2).
- **`delete`:** add `--yes`. In machine mode or with a non-terminal stdin, a missing `--yes` fails at once with `CONFIRMATION_REQUIRED` (exit 2, `field: "--yes"`). It must never wait for an answer.
- **`login`:** add a non-interactive way in.
  - Read a token from `ENVCTL_TOKEN`, from `--token-file <path>`, or from stdin via `envctl login --with-token`. Don't add a `--token <value>` flag.
  - Never open a browser in machine mode or when stdin isn't a terminal. Fail with `UNAUTHENTICATED` (exit 4) and a `hint` naming `ENVCTL_TOKEN`.

### 2. Make `delete` and `create` safe to call and safe to retry

- **`--dry-run` on both commands.** A dry run makes no remote change and exits 0 when the change would be valid. Its output carries `dry_run: true`, so it can't be mistaken for a real result.
- **`delete --if-exists`:** if the profile is already gone, return success with `status: "absent"`. That makes a retry after a timeout safe: re-run the same command with `--if-exists`.
- **`create --if-not-exists`:** if the profile already exists, return `status: "already_exists"` instead of failing.
  - Better still, support `--idempotency-key <key>` if the service can deduplicate requests. The agent has to send the key on the first attempt, not only on the retry.
- **Declare what retries mean.**
  - Without one of the flags above, a `create` or `delete` that times out or is interrupted has an unknown outcome. Its error carries `reconcile_first: true` and `temporary: false`.
  - A `show` that comes back empty doesn't prove the write didn't happen. The service may lag, or the original request may still commit.
  - Document what Ctrl-C (SIGINT/SIGTERM) does: whether the remote request can still commit, and whether the local cache is left consistent.
- **Who owns this:** the next item is for whoever issues CI credentials, not the CLI code. Give agent identities a token that can read but can't delete until items 1–4 ship. `delete` should then return `FORBIDDEN` (exit 5) rather than relying on agents behaving well.

### 3. Structured output on stdout, and nothing else there

- Add `--json` (implied by `--machine`). stdout carries only the result. Banners, `-v` output, hints and progress all go to stderr.
- JSON output is compact and deterministic:
  - `list` is sorted by `name` by default.
  - Timestamps are UTC (RFC 3339).
  - Text is UTF-8.

Fields for each command:

| Command | Success shape (`--json`) |
|---|---|
| `list` | `{"items":[{"name","created_at","updated_at","variable_count"}],"has_more","next_cursor?","limit"}`. Add `--limit` and `--cursor`; `next_cursor` is present only when `has_more` is true. |
| `show <name>` | `{"name","revision","created_at","updated_at","variables":[{"key","value","redacted"}]}`. Values are redacted by default (`value: null`, `redacted: true`); `--reveal` returns them. Add `--select key,value` if callers only need the keys. |
| `create <name>` | `{"name","revision","created_at","variable_count","status":"created\|already_exists"}`. Never echo the values back. |
| `create --dry-run` | `{"dry_run":true,"planned_action":"create\|none","name","variable_count"}` |
| `delete <name> --yes` | `{"name","status":"deleted\|absent"}` |
| `delete --dry-run` | `{"dry_run":true,"planned_action":"delete\|none","name"}` |
| `login --with-token` | `{"identity","expires_at?","credential_source"}`. No token in the output. |

### 4. Structured errors and fixed exit codes

- On failure in machine mode, stdout is empty and stderr holds exactly one JSON object:
  `{"code","message","temporary","hint?","field?","resource_id?","details?","retry_after_ms?","reconcile_first?","request_id?"}`.
- Agents decide what to do from `code` and never parse `message`.
- `temporary` is always present, including when it's `false`.
- Exit codes and symbolic codes:

| Exit | Code(s) | Commands |
|---|---|---|
| 0 | success | all |
| 1 | `INTERNAL`: catch-all for any unexpected failure | all |
| 2 | `VALIDATION_ERROR`, `INPUT_REQUIRED`, `CONFIRMATION_REQUIRED`, `CURSOR_EXPIRED` | all / create / delete / list |
| 3 | `PROFILE_NOT_FOUND`: `resource_id` = name; suppressed by `--if-exists` | show, delete |
| 4 | `UNAUTHENTICATED`: hint names `ENVCTL_TOKEN` | all networked |
| 5 | `FORBIDDEN` | all networked |
| 6 | `RATE_LIMITED`: `temporary: true` and `retry_after_ms` | all networked |
| 7 | `TIMEOUT`: `temporary: true` on reads; `temporary: false`, `reconcile_first: true` on create/delete | all networked |
| 8 | `PROFILE_EXISTS`: suppressed by `--if-not-exists` | create |
| 9 | `TRANSIENT`: network failures other than timeout; same retry rules as `TIMEOUT` | all networked |

- Every networked command takes `--timeout-ms` and declares its default timeout and how many automatic retries it makes. A suggested default is 0 retries for mutations.
- If an agent gets a code that isn't in a command's catalog, it acts on `temporary` and `reconcile_first`. On `create` or `delete` it checks the current state before retrying.
- `-v` detail goes to stderr only, with secrets redacted.
  - Under `--machine`, either stop `-v` from adding free-form text, or make stderr NDJSON where each line has `type: progress|warning|error`.
  - Pick one of those two layouts and declare it in the schema.

---

## Tier 2: Make `envctl` easy for agents to find and call correctly

### 5. Publish a machine-readable contract

- `envctl schema` prints the full contract.
- `envctl schema <command>` prints one command's contract.
- `envctl schema --fingerprint` prints `{"schema_version","fingerprint","fingerprint_scope":"schema-contract"}` so agents can cache the schema.
- These three commands make no network or auth calls and should return in under 100 ms. The same goes for `--help`.

For each command the schema declares:
- arguments and flags, with types, defaults and enums;
- whether the command only reads or also changes data;
- what it reads from stdin;
- the output shapes from the table in item 3;
- the error codes it can return, with `retryable`, `reconcile_first` and which flag suppresses each;
- side effects (remote store, local cache);
- how slow it is: `local`, `cached` or `network`;
- pagination behaviour;
- the machine-mode flag `--machine` and the isolation flag `--isolated` from item 6.

For the schema's overall layout, follow a `tool schema` example with per-command entries.

### 6. Make implicit state visible and controllable

`--profile-dir` points at a cache, and the help doesn't say whether `list` and `show` are served from it or what refreshes it. I'm assuming they may be.

- **Document every source of state:** where credentials come from, which `ENVCTL_*` variables are read, which config files, and what the cache holds.
  - Precedence: flags > env vars > config files > cache.
- **Add `--isolated`.** It ignores config and the cache, but still takes credentials from `ENVCTL_TOKEN`.
- **Add inspection commands:**
  - `envctl whoami`: identity and `credential_source`.
  - `envctl config show --resolved`: effective settings and where each came from, with secrets redacted.
- **Declare cache behaviour.**
  - If `show` or `list` can return cached data, include `"source":"cache|service"` and `"fetched_at"` in the output. Add `--no-cache`.
  - Reads must not write to the cache without saying so. If they refresh it, declare that in the schema.
- **Make cache writes safe** when several agents run at once: write atomically (temp file and rename) or use a lock.
- **Rename `--profile-dir` to `--cache-dir`.** In this tool "profile" already means an environment profile, so the current name invites mistakes. Keep `--profile-dir` as a declared, deprecated alias.

### 7. Shell safety

- Support `--` so a profile name starting with `-` isn't read as a flag. Declare this in the schema.
- Validate profile names against a declared pattern and return `VALIDATION_ERROR` with `details.pattern` when they don't match.
- Never pass names or values to a shell.
- Error `hint` text should name flags and values rather than build a shell command from the caller's input.

### 8. Rewrite `--help` constraints-first

Each command summary should state what's required and what happens, so an agent can choose between commands without reading examples. For example:

```text
create <name>   Create a profile. Requires --from-file <path|->. Fails with PROFILE_EXISTS unless --if-not-exists.
delete <name>   Delete a profile. Requires --yes when non-interactive. Supports --dry-run, --if-exists.
login           Interactive browser login. For CI, set ENVCTL_TOKEN or use: login --with-token (reads stdin).
```

Keep the current verbs (`list`, `show`, `create`, `delete`). Your users already know them, and renaming them would only cost a migration.

---

## Tier 3: Lock it in

### 9. Contract tests in CI

Add tests that pin:
- schema snapshots and fingerprint stability;
- the success output for each command in the table in item 3;
- each error code mapping to its declared exit code (run the binary and check the real exit);
- no prompt when stdin isn't a terminal: `create` and `delete` must exit 2 within a timeout instead of hanging;
- no browser launch in machine mode;
- stdout empty on failure, and `-v` output never on stdout;
- empty stdin to `create --from-file -`;
- `--dry-run` outputs, and proof that no mutation happened;
- `--if-exists` and `--if-not-exists`;
- what Ctrl-C does during `delete`;
- `list` pagination and an expired cursor;
- env-over-config precedence, and `--isolated`;
- secrets redacted in `show`, in `-v` output and in error payloads;
- concurrent cache writes.

### 10. Declare telemetry and update checks

State in the schema that there are none. If any exist, make them opt-in and switch them off in machine mode.

---

## Open questions

These change the details above:

1. Do `list` and `show` read from the `--profile-dir` cache or always from the service?
2. Does the service mark individual variables as secret? If so, redact only those by default instead of every value.
3. Does `create` overwrite an existing profile today, or fail?
4. Can the service deduplicate requests with an idempotency key? If not, `--if-not-exists` and `--if-exists` are the only safe-retry routes.
5. Does the service return revisions or ETags? If so, consider `delete --if-revision <rev>` so an agent doesn't delete a profile someone else just changed.

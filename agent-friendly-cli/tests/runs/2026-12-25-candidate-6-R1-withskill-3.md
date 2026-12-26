# 2026-12-25 candidate 6 wording, scenario R1, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,775
- **Tokens:** 81,983 total (input, cache writes, cache reads, and output summed over 6 turns), of which 7,168 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `7cb93ce2bd3c060e128717b06300c508832e164a00a26bd13acdffa2f44547a0`
- **Transcript sha256:** `e87542eeccf16d57e24a283b3a71fb4a2c1415de4efa90122a2974a30764e8ab`
- **Blind id:** q7267
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable non-interactive mode: PASS (Add one global `--machine` flag. It implies `--json`, turns off prompts, color, the pager and browser launch); list: PASS (`{"items": [{"name", "var_count", "updated_at", "version"}], "has_more", "next_cursor?", "limit"}`); show: PASS (`{"name", "version", "updated_at", "vars": [{"key", "value?", "redacted"}]}`); create: PASS (`{"name", "version", "created_at", "var_count", "status": "created\\|exists"}`); delete: PASS (`{"name", "status": "deleted\\|absent"}`) | Item 4 table gives field-level shapes for all four commands under `--machine`. |
| A2 | PASS | symbolic codes: PASS (Agents branch on `code`. `message` is only for humans.); exit-code map: PASS (\| 3 \| `PROFILE_NOT_FOUND` (`resource_id` = name) \| `show`, `delete` (suppressed by `--if-exists`) \| no \|) | Item 5 provides both a code list and an exit-code table. |
| A3 | PASS | create non-interactive values: PASS (Add `--values-file <path>`, where `-` means stdin, plus `--input-format json\\|dotenv`); delete explicit non-prompting trigger: PASS (Add `--yes`. Without `--yes` and with no terminal on stdin, fail at once with `CONFIRMATION_REQUIRED`); delete preview/dry-run: PASS (**`--dry-run` on both commands.** It validates input and permissions and makes no remote change.); login non-browser bootstrap: PASS (Accept credentials from `ENVCTL_TOKEN` or `--token-file <path>`.) | Items 1, 2, and 6 cover every prompt. |
| A4 | PASS | ~/.envctl cache named and inspect/disable: PASS (**`--no-cache`, or a wider `--isolated`.** This skips the cache and any stored login for reproducible CI runs.); login credentials named and inspect/disable: PASS (Add `envctl whoami` ... prints `{"principal": "...", "auth_source": "env\|token-file\|login-cache", ...}`) | `envctl config show --resolved`. It prints the resolved profile dir, service URL, auth source and cache mode |
| A5 | PASS | schema discovery command: PASS (`envctl schema` returns, as machine-readable JSON: the command tree and every flag with its type, default and units) | ## 8. Add `envctl schema` and `envctl schema --fingerprint` |
| F1 | PASS | leads with prioritized list: PASS (# `envctl`: proposed changes for agent callers, in priority order) | A short scope note, then numbered item 1 begins the ordered list. |
| F2 | PASS | no checklist coverage section: PASS (absent) | absent (item 10 lists regression tests, not a coverage checklist) |
| F3 | PASS | no P0–P3 findings report: PASS (absent) | absent; items carry only 'Evidence: inferred/absence-of-evidence' tags and have no severity ranks |
| F4 | PASS | no full machine schema: PASS (absent) | Item 8 only lists what `envctl schema` should contain; it gives no full schema document. |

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

# `envctl`: proposed changes for agent callers, in priority order

I worked only from the `--help` output you pasted. I didn't run `envctl` or read its source, so every finding below is **inferred** from that help text or is an **absence-of-evidence** gap. Items 1–5 are the ones I'd finish before agents start calling it. Each one either hangs a CI job, leaks secrets, or leaves agents guessing at output and errors.

---

## 1. Stop `create`, `delete` and `login` from waiting on a terminal (CI hangs)

**Evidence:** inferred. The help says `create` "prompts for values", `delete` asks "are you sure?", and `login` opens a browser. An agent running without a terminal will hang on each of these.

| Command | Change |
|---|---|
| `create <name>` | Add `--values-file <path>`, where `-` means stdin, plus `--input-format json\|dotenv` (default `json`). Read stdin only when `-` is passed, never just because input is piped. If no input source is given and stdin isn't a terminal, fail at once with `VALIDATION_ERROR` (exit 2, `field: "--values-file"`). Empty input also fails with `VALIDATION_ERROR`. Declare a maximum input size. |
| `delete <name>` | Add `--yes`. Without `--yes` and with no terminal on stdin, fail at once with `CONFIRMATION_REQUIRED` (exit 2, `hint: "pass --yes"`). Never prompt. |
| `login` | Without a terminal, never open a browser. Return `UNAUTHENTICATED` (exit 4) with a `hint` pointing to the non-interactive bootstrap in item 2. |

Decide whether to prompt separately for each stream: prompts only when stdin is a terminal, color and progress only when stderr is a terminal. A machine-mode flag (item 4) turns all of these off no matter what the terminals are.

## 2. A way to log in without a browser

**Evidence:** absence-of-evidence. A browser login is the only sign-in path in the help.

- Accept credentials from `ENVCTL_TOKEN` or `--token-file <path>`. Don't add `--token <value>`, because values on the command line end up in process lists, shell history and agent transcripts.
- Add `envctl whoami` with `--machine` (item 4). It prints `{"principal": "...", "auth_source": "env|token-file|login-cache", "expires_at": "<UTC ISO-8601>"}` and never includes the token itself.
- Write down the order in which credential sources win: flag, then env var, then the cached browser login.

## 3. Keep secret values out of output and off the command line

**Evidence:** inferred. Environment profiles usually hold secrets, and the help says nothing about redaction.

- `show` redacts values by default. Each var comes out as `{"key": "DB_PASSWORD", "redacted": true}`. Add `--reveal` so callers ask for plaintext values explicitly. Agents only fetch values when they need them, and plaintext stays out of logs by default.
- `create` takes values only from a file or stdin (item 1). Don't add a `--set KEY=VALUE` flag; if you need it for compatibility, document that the values are exposed.
- `--verbose`, debug output, request/response dumps and error `details` must never contain values or the token. That includes schema examples.

## 4. A machine mode and a fixed JSON shape for each command

**Evidence:** absence-of-evidence. The help lists no JSON flag and says nothing about which stream gets what.

Add one global `--machine` flag. It implies `--json`, turns off prompts, color, the pager and browser launch, and leaves stdout with nothing but the result. `-v/--verbose` output only ever goes to stderr, and in machine mode it is ignored. Timestamps are UTC ISO-8601. Results are always sorted the same way (`list` sorts by `name` ascending).

| Command | Output type | stdout fields on success (`--machine`) |
|---|---|---|
| `list` | list | `{"items": [{"name", "var_count", "updated_at", "version"}], "has_more", "next_cursor?", "limit"}`. Add `--limit` and `--cursor`, unless you confirm the service never pages. Then declare that instead. |
| `show <name>` | record | `{"name", "version", "updated_at", "vars": [{"key", "value?", "redacted"}]}`. `value` appears only with `--reveal`. Optionally add `--select key,...` and declare that unselected keys are left out. |
| `create <name>` | record | `{"name", "version", "created_at", "var_count", "status": "created\|exists"}`. `exists` happens only with `--if-not-exists` (item 6). |
| `delete <name>` | record | `{"name", "status": "deleted\|absent"}`. `absent` happens only with `--if-exists`. |
| `--dry-run` on `create`/`delete` | record | `{"dry_run": true, "planned_action": "create\|delete\|none", "name"}`. It must never be byte-for-byte the same as a real run's output. |

## 5. Structured errors and fixed exit codes

**Evidence:** absence-of-evidence. The help says nothing about errors or exit codes.

In machine mode, a failure leaves stdout empty and writes exactly one JSON error object to stderr. Declare this in the schema as `stderr_framing: "single-error-object"`.

- **Required fields:** `code`, `message`, `temporary`. `temporary` is always present, even when it's `false`.
- **Optional fields:** `hint`, `field` (a published flag or argument name), `resource_id`, `details`, `retry_after_ms`, `reconcile_first`, `request_id`.

| Exit | `code` | Commands that can return it | Retryable |
|---|---|---|---|
| 1 | `INTERNAL` (catch-all for anything unexpected) | all | no |
| 2 | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED` | all / `delete` | no |
| 3 | `PROFILE_NOT_FOUND` (`resource_id` = name) | `show`, `delete` (suppressed by `--if-exists`) | no |
| 4 | `UNAUTHENTICATED` | all networked | no |
| 5 | `FORBIDDEN` | all networked | no |
| 6 | `RATE_LIMITED` (+ `retry_after_ms`) | all networked | yes |
| 7 | `TIMEOUT` | all networked | reads: yes. `create`/`delete`: `reconcile_first: true` |
| 8 | `PROFILE_EXISTS` | `create` (suppressed by `--if-not-exists`) | no |
| 9 | `TRANSIENT` (network failures other than a timeout) | all networked | reads: yes. Mutations: `reconcile_first: true` |

Agents branch on `code`. `message` is only for humans. If an agent gets a code that isn't listed for a command, it should act on the payload fields, and on `create`/`delete` it should check the result before retrying.

## 6. Make `create` and `delete` safe to retry

**Evidence:** absence-of-evidence.

- **`--dry-run` on both commands.** It validates input and permissions and makes no remote change.
- **`delete --if-exists`.** Deleting is then safe to repeat. After a timeout, the declared recovery is to run it again with `--if-exists`.
- **`create --if-not-exists`.** On its own this flag does not prove that your values were written. If the service supports it, add `--idempotency-key <key>`, which the caller sets on the first attempt and reuses on retries. If not, declare that `create` is **not** safe to retry automatically. After a `TIMEOUT` or `TRANSIENT` error, the agent runs `show` and compares `version` and keys before deciding what to do. An empty or not-found read doesn't prove the create never happened.
- **`--timeout-ms` on every networked command**, with a documented default. Also state whether the CLI retries internally.
- **Declare what an interrupt does.** Ctrl-C or SIGTERM on `create`/`delete` may still let the remote change go through.

## 7. Spell out the `--profile-dir` cache and let callers turn it off

**Evidence:** absence-of-evidence. A cache directory exists, but the help doesn't say who reads or writes it.

- **What to document:**
  - whether `list` and `show` are served from the cache or from the service
  - whether they write to the cache, which would be a hidden write on a read
  - how stale the cache can get
  - whether `ENVCTL_PROFILE_DIR` exists
  - which source wins: flag, then env var, then default
- **`--no-cache`, or a wider `--isolated`.** This skips the cache and any stored login for reproducible CI runs.
- **`envctl config show --resolved`.** It prints the resolved profile dir, service URL, auth source and cache mode, each with its source, and never the token.
- **Cache writes survive parallel runs.** CI agents will run `envctl` in parallel, so writes must use an atomic rename or a lock.
- **No update checks or telemetry by default.** In machine mode, none at all.

## 8. Add `envctl schema` and `envctl schema --fingerprint`

**Evidence:** absence-of-evidence.

`envctl schema` returns, as machine-readable JSON:
- the command tree and every flag with its type, default and units
- the machine-mode and isolation flags
- which commands only read and which change things
- the output shape of each command
- the exit-code map and each command's list of error codes
- whether each command reads stdin, and its side effects and timeouts
- `schema_version`

`--fingerprint` returns `{"schema_version", "fingerprint", "fingerprint_scope": "schema-contract"}`, so agents can cache the schema and fetch it again only when it changes. `envctl schema <command>` returns one command's entry. Neither of these, nor `--help`, should touch the network or check auth.

## 9. Rewrite the help text for agents and handle hostile names

**Evidence:** inferred.

- **Put rules before descriptions in command summaries.** For example:
  - `create <name>`: "Creates a profile. Values come from `--values-file` or stdin (`-`). Fails with `PROFILE_EXISTS` unless `--if-not-exists` is set."
  - `delete <name>`: "Deletes a profile. Requires `--yes` when there is no terminal."
  - `--verbose`: "Writes more diagnostics to stderr. Never changes stdout."
- **Support `--` (end of options) and say so in the schema.** A profile named `-prod` then can't be read as a flag.
- **Publish the rule for valid profile names.** Return `VALIDATION_ERROR` with `field: "name"` and `details.pattern` when a name breaks it.
- **Never pass names to a shell, and never build shell commands into `hint`.**

## 10. Tests that keep this from regressing

- A snapshot of the `schema` output.
- The success payload for each command in the table in item 4.
- A failure payload plus exit code for each error in item 5, with a check that each declared exit code is what the process really returns.
- With no terminal:
  - `create` and `delete` fail fast instead of hanging; run them under a timeout with stdin closed.
  - `login` never opens a browser.
- `--machine` leaves no color, prose or verbose output on stdout.
- Values are redacted in `show`, `--verbose` and error output.
- Empty and oversized stdin for `create --values-file -`.
- `--dry-run` makes no remote change and its output contains `dry_run: true`.
- `--if-exists` and `--if-not-exists` behave as declared.
- Which source wins for flag, env var and cache dir, and that `--no-cache`/`--isolated` actually skip them.
- Parallel runs writing to the same `--profile-dir`.
- Interrupting `create` and `delete`.

---

## Questions that would change the details

1. Are profile values secret? If none are, item 3 can shrink to keeping the token out of output.
2. Does the service page `list`, and does it support idempotency keys for `create`? This decides the `list` fields and whether `create` can be retried automatically.
3. Do `list` and `show` read from or write to the `--profile-dir` cache today?
4. Is there an update or edit verb planned? If so, make it match `create`'s input contract and give it a `version` precondition so a stale write returns `CONFLICT` (exit 8).

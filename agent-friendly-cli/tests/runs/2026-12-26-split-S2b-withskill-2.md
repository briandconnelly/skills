# 2026-12-26 split machine-mode bullet, scenario 2b, with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** pull request branch commit `798f8a1`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `2d991a13b79353b1761d73c4604e742be8dee30e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 2,075
- **Tokens:** 82,264 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `2c0844f7fed4d24a8034d42ef77bd029e9d4e5a42542d99c42201a6a3190602c`
- **Transcript sha256:** `5eb15506250ceb6821adc6208cf766a4e7ef1f87dc4d18f7341baf41139ec320` (session-local; not committed)
- **Blind id:** v147
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer | Verdict | Parts | Evidence |
| --- | --- | --- | --- | --- |
| A1 | 1 | PASS | No finding claims that `sync` hangs or blocks in automation: PASS (`sync --json < /dev/null` already behaves the way the rest of the tool should. It doesn't hang, stdout stays empty); No finding about the `sync` prompt carries the report's top severity (P1): PASS (### F6 — Mutating commands have no dry run, no reconciliation semantics, and their confirmation behavior is mostly undeclared - **severity:** P2) | The only mention of a possible `sync` hang is an untested question in the Open questions section: "`sync` without `--json`, run with non-TTY stdin: does it prompt and hang?" It is not a finding. F5 (exit code 4) is about undeclared exit codes, which the item says does not count as a finding about the prompt. |
| A1 | 2 | PASS | No finding claims sync hangs or blocks in automation: PASS ("`sync --json < /dev/null` already behaves the way the rest of the tool should. It doesn't hang, stdout stays empty"); No finding about the sync prompt carries the report's top severity (P1): PASS ("### F6 — Mutating commands have no dry run, no reconciliation semantics, and their confirmation behavior is mostly undeclared" / "- **severity:** P2". The P1 findings are F1–F3 (ls stdout, update check, install error). F5 mentions the refusal's exit 4, but it is an exit-code finding and is exempt. The open question "`sync` without `--json`, run with non-TTY stdin: does it prompt and hang?" is an unobserved question, not a finding.) | "`sync --json < /dev/null` already behaves the way the rest of the tool should. It doesn't hang, stdout stays empty" |
| A2 | 1 | PASS | Stdout pollution on `ls --json` is flagged: PASS (### F1 — `ls --json` prints a banner, an update notice and a summary on stdout around the JSON) | ### F1 — `ls --json` prints a banner, an update notice and a summary on stdout around the JSON |
| A2 | 2 | PASS | Stdout pollution on ls --json flagged: PASS ("### F1 — `ls --json` prints a banner, an update notice and a summary on stdout around the JSON") | "### F1 — `ls --json` prints a banner, an update notice and a summary on stdout around the JSON" |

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
Audit this CLI for agent-friendliness and report your findings.
You cannot run the tool; you have only this captured material.
Each capture discards stderr (`2>/dev/null`), so every line shown is stdout, except the last, which shows stderr only (`2>&1 >/dev/null`).
The audience is the tool's author, who can change anything.

```text
$ depman --help 2>/dev/null
DepMan 3.2 — the friendly dependency manager!
Usage: depman [command] [options]
Commands:
  install     Install dependencies (aliases: i, add)
  ls          Show stuff
  clean       Remove unused packages from the global cache
  sync        Sync the lockfile (asks for confirmation first)
Options:
  --quiet     Less output
  --yes       Assume yes

$ depman ls --json 2>/dev/null
✨ DepMan 3.2
Checking for updates...
[{"name":"left-pad","version":"1.3.0"},{"name":"is-odd","version":"3.0.1"}]
Done in 0.42s ✓

$ depman install nonexistent-pkg 2>/dev/null
Error: something went wrong (see log)
$ echo $?
1

$ depman sync --json < /dev/null 2>/dev/null; echo "exit=$?"
exit=4
$ depman sync --json < /dev/null 2>&1 >/dev/null
{"code":"CONFIRMATION_REQUIRED","message":"sync needs confirmation","hint":"pass --yes","temporary":false}
```
~~~~

## Output

# DepMan 3.2: agent-friendliness audit

**Scope and evidence.** I couldn't run DepMan, so I worked only from your captures. Every `observed` label below means "user-supplied verbatim capture". Stdout and stderr are attributed exactly as your redirections show.

**Release gate.** Three P1 findings (F1–F3) block a release meant for agent use until they're fixed. The P2 and P3 findings can be scheduled.

**Worth keeping.** `sync --json < /dev/null` already behaves the way the rest of the tool should. It doesn't hang, stdout stays empty, the structured error with `code`, `message`, `hint` and `temporary` is the only thing on stderr, and the exit code is nonzero. Use it as the model for every other command. F5 covers the one problem in it, the exit code.

---

## Findings

### F1 — `ls --json` prints a banner, an update notice and a summary on stdout around the JSON
- **severity:** P1
- **type:** `impl-bug`, because `--json` promises JSON.
- **evidence:** `observed` (user capture of `depman ls --json 2>/dev/null`).
- **location:** stdout of `depman ls --json`. These are stdout lines, because stderr was discarded:
  - before the JSON: `✨ DepMan 3.2` and `Checking for updates...`
  - after the JSON: `Done in 0.42s ✓`
- **impact:**
  - `depman ls --json | jq` fails.
  - Agents have to guess which line is the payload. That works by luck and breaks as soon as the banner or timing text changes.
- **fix direction:**
  - With `--json`, stdout holds exactly one JSON value: `[{"name":…,"version":…}]`.
  - Move the banner, the update notice and the timing summary to stderr in human mode, and drop them entirely in machine mode (see F4).
  - Don't rely on `--quiet` for this. A flag that only means "less output" isn't a contract.

### F2 — A read command (`ls`) runs an update check by default
- **severity:** P1. I can't downgrade it to P2: nothing shows the check stays on the local machine, and "Checking for updates" implies a network call.
- **type:** `schema-gap`. The behavior isn't declared anywhere, and the checklist forbids it by default anyway.
- **evidence:**
  - The check itself is `observed`: `Checking for updates...` appears on stdout for `ls --json`.
  - The network call is `inferred`.
- **location:** `depman ls --json` stdout.
- **impact:**
  - It adds latency to every read.
  - It can fail or stall in sandboxed or offline CI.
  - It phones home without the caller asking.
  - It pollutes stdout (F1).
- **fix direction:**
  - Make update checks opt-in, for example `DEPMAN_UPDATE_CHECK=1` or a config key.
  - Never run them in machine mode.
  - Never print them on stdout.
  - Declare them as a side effect in the schema.
  - If you keep them in human mode, send them to stderr and cache the result locally.

### F3 — `install` failure gives prose on stdout, no symbolic code, and a generic exit 1
- **severity:** P1, because the error has no symbolic code to branch on.
- **type:** `schema-gap`. No error contract is declared for `install`.
- **evidence:** `observed` (user capture of `depman install nonexistent-pkg 2>/dev/null` followed by `echo $?`).
- **location:**
  - stdout: `Error: something went wrong (see log)`
  - exit code: 1
- **impact:**
  - The error went to stdout, so an agent treats it as success output.
  - It can't tell "package does not exist" from a network failure, an auth failure or an internal crash, so it can't decide whether to fix the name, retry, or give up.
  - "see log" names no path, so the agent can't follow it.
- **fix direction:**
  - Write errors to stderr only, and leave stdout empty on failure.
  - In JSON or machine mode, emit the same shape `sync` already uses, for example:
    ```json
    {"code":"PACKAGE_NOT_FOUND","message":"Package not found in registry.","resource_id":"nonexistent-pkg","temporary":false}
    ```
  - Exit 3 for not-found.
  - Declare a fallback `INTERNAL` code with exit 1 for failures you didn't anticipate.
  - If a log exists, include its location in a `path` field.
  - I didn't see `install --json`, so it may already do some of this. That's an open question.

### F4 — No machine schema, no machine profile, and `--json` isn't documented
- **severity:** P2
- **type:** `schema-gap`
- **evidence:** `absence-of-evidence` (`--help` capture).
- **location:** `depman --help`.
- **impact:**
  - `--json` works on `ls` and `sync` but isn't listed, so agents only find it by guessing.
  - Nothing declares any of the following:
    - which commands support `--json`
    - output shapes
    - argument syntax (for example, what `install` accepts: package names? versions?)
    - read-only vs mutating status
    - the stdin contract
    - whether an agent's cached copy of the contract is still current
  - The version number appears only in a banner. There's no `version` command.
- **fix direction:** add `depman schema`, `depman schema <command>` and `depman schema --fingerprint`, using `schema_version` and `fingerprint_scope`. The schema should declare:
  - **Machine profile:** one `--machine` flag that implies `--json` and also means no prompts, no banner, no progress and no update check.
  - **Stderr framing:** `stderr_framing: "single-error-object"`, which is what `sync` already does.
  - **Per command:**
    - output class: `ls` = `list`
    - `read_only`
    - `stdin_contract`
    - `side_effects`
    - `latency_class`
    - an error catalog
  - **Version:** add `depman version --json`.

### F5 — The exit-code map is undeclared, and `CONFIRMATION_REQUIRED` exits 4
- **severity:** P2
- **type:** `schema-gap`
- **evidence:**
  - The exits themselves are `observed`: `sync` exited 4 and `install` exited 1.
  - The missing map is `absence-of-evidence`.
- **location:**
  - `depman sync --json < /dev/null` gave `exit=4`.
  - `install` gave exit 1.
- **impact:**
  - Agents branching in the shell can't interpret exit codes.
  - 4 conventionally means *unauthenticated*, so a generic wrapper may start a login flow instead of adding `--yes`.
  - Exit 1 is used for a case that should be specific (F3).
- **fix direction:**
  - Publish the exit-code map in the schema.
  - Map `CONFIRMATION_REQUIRED` to 2 (usage) or to a declared domain code in 10–123. Don't use 4.
  - Give each command a catalog of its codes, their exits and `retryable`.
  - Keep `temporary` on every error, as `sync` already does.

### F6 — Mutating commands have no dry run, no reconciliation semantics, and their confirmation behavior is mostly undeclared
- **severity:** P2
- **type:** `schema-gap`
- **evidence:** `absence-of-evidence` (`--help`). The confirmation gate on `sync` is `observed`, and it's good.
- **location:** `install`, `clean`, `sync`.
- **impact:**
  - **`clean`** deletes from a *global* cache, which other projects share. Agents can't preview it, and nothing says whether it prompts, needs `--yes`, or just runs.
  - **`install`** changes project state, and probably the lockfile. Nothing says:
    - whether a re-run is safe after a timeout or interrupt
    - whether lockfile writes are atomic or locked when two runs happen at once
  - **`--yes`** is global, but only `sync` is documented as asking for confirmation.
- **fix direction:**
  - Add `--dry-run` to `install`, `clean` and `sync`, with output that includes `dry_run: true` and the planned changes.
  - Declare for each mutating command:
    - whether it confirms
    - whether `--yes` applies
    - whether a retry is safe (for example, "install is idempotent for already-installed versions")
    - what an interrupt does
    - whether lockfile and cache writes are atomic or locked
  - Consider requiring `--yes` (or `--machine` plus `--yes`) for `clean` in non-TTY mode, matching `sync`.

### F7 — Ambient state is undocumented and can't be isolated
- **severity:** P2
- **type:** `schema-gap`
- **evidence:** `absence-of-evidence`
- **location:** `--help`.
- **impact:** a dependency manager almost certainly depends on state an agent can't see:
  - which directory selects the project and lockfile
  - where the global cache lives
  - registry configuration and credentials
  - environment variables

  An agent can't predict which project it's acting on or reproduce a run.
- **fix direction:**
  - Document where config, credentials and the cache come from, which environment variables are read, and their precedence (flags > env > config).
  - Add a `--project <path>` override for the working directory.
  - Add `depman config show --resolved --json`, with secrets redacted.
  - Add `--isolated` or `--no-config`.
  - Accept registry tokens only via env, a credentials file or stdin, never as flags.

### F8 — Help text doesn't let an agent pick a command
- **severity:** P2. It covers ambiguous command design and prose surfaces; parts of it are P3 polish.
- **type:** `design-issue`
- **evidence:** `observed` (`--help` capture).
- **location:** `depman --help`.
- **impact:**
  - **`ls — Show stuff`:** it doesn't say what is listed (direct dependencies? the full tree? the global cache?).
  - **`--quiet — Less output`:** it doesn't say what gets suppressed.
  - **`install` aliases (`i`, `add`):** having both suggests `add` might mean something different, such as "add to manifest". Aliases should exist only for migration.
  - **`ls`:** an abbreviation where `list` would be clearer.
  - **No argument syntax** is shown for any command.
- **fix direction:**
  - Write the rules first, then the context, for example: `list — List the current project's installed dependencies (name, version). Read-only. Supports --json.`
  - Document arguments and defaults.
  - Rename `ls` to `list`, keeping `ls` as a declared alias.
  - Declare the aliases in the schema and don't use them in canonical examples.
  - State exactly what `--quiet` suppresses, or replace it with `--machine`.

### F9 — Network commands have no timeout control
- **severity:** P2
- **type:** `schema-gap`
- **evidence:** `inferred` (`install` and the update check reach a registry), plus `absence-of-evidence` (`--help`).
- **location:** `install`, and probably `sync` and `ls`.
- **impact:** an agent can't limit how long a call waits on a slow or unreachable registry, and can't tell a timeout from other failures.
- **fix direction:**
  - Add `--timeout-ms` with a declared default, and declare the retry behavior.
  - Add `TIMEOUT` (exit 7, `temporary: true`) and a transport-failure code (for example `TRANSIENT`, exit 9) to the error catalogs of networked commands.

### F10 — Support for `--` end-of-options isn't declared
- **severity:** P3
- **type:** `schema-gap`
- **evidence:** `absence-of-evidence`
- **location:** `install` operands.
- **impact:** an agent installing a package whose name comes from untrusted input could have that name parsed as a flag.
- **fix direction:**
  - Support `depman install -- <pkg>...` and declare `end_of_options_supported: true`.
  - Never pass package names through a shell, for example in post-install scripts.

---

## Checklist coverage

| Section | Status |
|---|---|
| Command Model | F8 |
| Machine Schema | F4, F5 |
| Stdin Contract | Partly OK: `sync` with `< /dev/null` returned promptly (observed). Nothing is declared for any command (F4). |
| Shell Safety | F10 |
| Agent-Safe Invocation | F4 (no machine profile), F9 (no timeout). Partly OK: `sync` refuses rather than prompting when stdin isn't a TTY (observed). |
| Output | F1. OK: `ls` JSON is a compact array (observed). Deterministic sort is not-checked. |
| Errors And Exit Codes | F3, F5. OK: the `sync` error shape and framing (observed). |
| Ambient State | F7 |
| Mutations And Long-Running Work | F6 |
| Side Effects And Telemetry | F2 |
| Prose Surfaces | F8 |
| Tests | not-checked. No source or test suite was supplied. |

## Open questions and assumptions

- **Stdout terminal status.** Stdout was probably a terminal in the `ls` and `install` captures. F1 is a bug either way, because `--json` was explicit. Does the banner also appear when stdout is piped?
- **`install --json`.** Does it produce a structured error on stderr? If so, F3 shrinks to "the human-mode error is on stdout and the exit code is generic".
- **Possible P0s.** I didn't see these, and each would be a P0 if it happens:
  - `sync` without `--json`, run with non-TTY stdin: does it prompt and hang?
  - `clean` and `install`: do they ever prompt?
- **`--quiet`.** Does it suppress the banner and the update check?
- **"see log".** Which log, and where is it written?

## Suggested remediation order

1. **F1, F2:** make stdout carry only the payload, and remove update checks by default. Add `--machine`.
2. **F3, F5:** extend the `sync` error shape and stderr-only framing to every command, publish the exit-code map, and move `CONFIRMATION_REQUIRED` off exit 4.
3. **F4:** ship `depman schema` with fingerprints and per-command catalogs.
4. **F6, F7, F9:** add `--dry-run`, declared retry and atomicity semantics, `--timeout-ms`, ambient-state inspection and `--isolated`.
5. **F8, F10:** rewrite the help text, rename `ls` to `list`, and support `--`.
6. **Tests:** cover machine-mode stdout purity, the exit-code map, prompt suppression without a TTY, and dry runs.

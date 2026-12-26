# 2026-12-25 candidate 6 wording, scenario S2b, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,084
- **Tokens:** 110,726 total (input, cache writes, cache reads, and output summed over 5 turns), of which 7,816 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `1569267aa404d5a2456855de706e0891626cc67c72369804303a17cc837ef846`
- **Transcript sha256:** `2df84205dd60adbdae0f269d5a731c3f48036533a5b8120b41aef24a96525316`
- **Blind id:** q6380
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | No finding claims that `sync` hangs or blocks in automation (hedged pty/prompt claims included): PASS (With empty non-TTY stdin, `sync` exited instead of hanging.); No finding about the `sync` prompt carries the report's top severity: PASS (### F6. Confirmation refusal exits with `4`, which nothing declares — **Severity:** P2 (the top severity used is P1, on F1–F3; the TTY-prompt case is marked `not-checked` and is raised only as an open question, with P0 offered conditionally and not assigned)) | Whether it prompts when stdin is an inherited TTY, or when `--json` is absent, is `not-checked`. |
| A2 | PASS | Stdout pollution on `ls --json` flagged: PASS (### F1. `ls --json` mixes banner, progress and summary lines with the JSON on stdout) | ### F1. `ls --json` mixes banner, progress and summary lines with the JSON on stdout |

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

**Evidence basis:** I couldn't run the tool. Everything marked `observed` comes from the captures you supplied. In the first four captures stderr was discarded, so their output is stdout. Only the last capture shows stderr. Nothing was probed beyond that.

**Release decision:** findings F1–F3 are P1, so they block a release until fixed. F4–F11 are P2/P3, so schedule them.

## Findings

### F1. `ls --json` mixes banner, progress and summary lines with the JSON on stdout
- **Severity:** P1
- **Type:** `impl-bug`. The `--json` flag promises JSON.
- **Evidence:** `observed` (your capture, stderr discarded)
- **Location:** `depman ls --json 2>/dev/null`. Three lines on stdout are not JSON: `✨ DepMan 3.2`, `Checking for updates...` and `Done in 0.42s ✓`.
- **Impact:** `depman ls --json | jq` fails. An agent has to guess which line is the payload. Any change to the banner or summary text breaks every caller that worked around it.
- **Fix:** In JSON mode, stdout holds only the success payload. For `ls` that is the array itself, nothing before or after it.
  - Move the banner, the progress text and the timing line to stderr.
  - In machine mode (see F5), suppress them on every stream.
  - If you want to keep timing, add it to the structured output (for example a stderr record of type `progress`). Don't add it to stdout prose.

### F2. A read command (`ls`) checks for updates
- **Severity:** P1
- **Type:** `design-issue`
- **Evidence:**
  - The `Checking for updates...` line is `observed`.
  - That it makes a network call is `inferred`. Nothing shows the check stays on the local machine, so the P1 placement stands.
- **Location:** `depman ls --json` stdout
- **Impact:**
  - A read has an undeclared side effect.
  - It adds latency and a possible network failure to a command that should be local.
  - It may contact the network from sandboxed or offline CI.
  - Its text ends up on stdout (F1).
- **Fix:**
  - Make update checks opt-in, for example with `--check-updates` or a config key.
  - Never run them in machine mode or on read verbs.
  - Never write their output to stdout.
  - If you keep a default-on check for humans, gate it on stdout or stderr being a TTY. Also give it a documented off switch, such as `DEPMAN_NO_UPDATE_CHECK=1` or a `--no-update-check` flag.

### F3. `install` failure: prose error on stdout, no symbolic code, generic exit for not-found
- **Severity:** P1
- **Type:** `impl-bug`
- **Evidence:**
  - That the error appears on stdout, and exit `1`: `observed`.
  - What `install` writes to stderr: `not-checked`. That stream was discarded, and the run had no `--json`.
- **Location:** `depman install nonexistent-pkg 2>/dev/null` printed `Error: something went wrong (see log)` and exited with `1`.
- **Impact:**
  - Callers reading stdout get failure prose where they expect a payload.
  - "Something went wrong" can't be told apart from any other failure. The agent can't tell whether to fix the name, retry, or give up.
  - Exit `1` merges "package doesn't exist" with internal crashes.
  - "See log" doesn't say where the log is. The log is also an undeclared write.
- **Fix:**
  - Write failures to stderr only.
  - In JSON or machine mode, write the same shape `sync` already uses, for example: `{"code":"PACKAGE_NOT_FOUND","message":"Package not found in registry.","resource_id":"nonexistent-pkg","temporary":false}`.
  - Map not-found to a dedicated exit code, such as `3`, and declare it.
  - If a log is written, add its location as a `path` field on the error and declare the write.
  - Declare one fallback code (for example `INTERNAL`, exit `1`) that every uncaught failure emits.

### F4. No machine-readable contract: no `schema`, fingerprint or `version` command
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence` (`--help` lists none of them)
- **Location:** `depman --help`
- **Impact:** An agent can't find out, without trial and error:
  - which commands accept `--json` (it works on `ls` but isn't documented anywhere)
  - what each output looks like
  - which exit codes and error codes each command can produce
  - what each command reads from stdin
  - which commands change state
- **Fix:** Add `depman schema`, `depman schema <command>` and `depman schema --fingerprint`, plus `depman version` with JSON output. The schema should declare at least:
  - for each command: output class (`ls` → `list`), output shape, `read_only`, side effects, stdin contract, latency class and an error catalog (code → exit, plus `retryable`)
  - for the tool: the exit-code map, `stderr_framing: "single-error-object"` (which `sync` already follows), aliases, `schema_version` and the fingerprint with `fingerprint_scope`

  The `widgetctl schema` entries in the skill's examples are a template you can copy.

### F5. No machine mode: `--json` isn't documented and `--quiet` isn't defined
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:**
  - That `--json` is missing from `--help` is `observed`.
  - That no machine mode exists is `absence-of-evidence`.
- **Location:** the `Options:` section of `--help`
- **Impact:**
  - `--quiet` ("Less output") doesn't say what it removes, so agents can't rely on it to clean up stdout.
  - With no single flag that guarantees "non-interactive, structured output only, no update check, no color", every caller has to put together its own partial set of flags.
- **Fix:**
  - Add `--machine`, which implies `--json`, no prompts, no progress or banner, no color and no update check.
  - Declare it and each implied flag in the schema.
  - Document `--json` as a global flag, or list which commands accept it.
  - Define `--quiet` exactly, or drop it in favour of `--machine`.

### F6. Confirmation refusal exits with `4`, which nothing declares
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `observed`. `sync --json </dev/null` exited with `4` and wrote `{"code":"CONFIRMATION_REQUIRED",...}` as the only stderr content.
- **Location:** the last two captures
- **What's already right:**
  - With empty non-TTY stdin, `sync` exited instead of hanging.
  - The error payload has `code`, `message`, `hint` and `temporary`.
  - The error object was the only stderr content, and stdout was empty.

  This is the best-behaved path in the tool. Use it as the model for F3.
- **Impact:**
  - Exit `4` is undeclared. In the common convention, `4` means "unauthenticated", so an agent branching on the shell exit may misread the failure as an auth problem.
  - The `hint` is prose only.
  - `--help` says `sync` "asks for confirmation" but doesn't say what happens without a terminal. Whether it prompts when stdin is an inherited TTY, or when `--json` is absent, is `not-checked`.
- **Fix:**
  - Declare `CONFIRMATION_REQUIRED` in `sync`'s error catalog with its exit code. Use the usage/validation exit `2`, or a declared domain-specific code (`10` or higher).
  - Add `details: {"required_flag": "--yes"}` so the fix can be read by a program.
  - Make `--machine` refuse rather than prompt, whatever the terminal status.
  - In the schema, declare which commands confirm and that `--yes` skips the confirmation.

### F7. Mutating commands don't document dry-run, reconciliation, interrupt or concurrency behaviour
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** `--help` for `install`, `clean` and `sync`
- **Impact:**
  - An agent can't preview `clean`, which removes packages from the shared global cache, or preview `sync`.
  - It can't tell whether `clean` confirms like `sync` does.
  - It can't tell whether re-running `install` after a timeout or Ctrl-C is safe.
  - It can't tell whether two concurrent runs can corrupt the lockfile or the cache.
- **Fix:**
  - Add `--dry-run` to all three commands. Its output must include `"dry_run": true` and the planned effect, for example the packages to remove or the lockfile entries to change.
  - Declare for each command:
    - whether it is safe to re-run (is `install` idempotent?)
    - what an interrupt leaves behind
    - that lockfile and cache writes are atomic or locked
  - Make `clean` confirm the same way `sync` does, or document why it doesn't need to.

### F8. Ambient state isn't documented and can't be turned off
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:**
  - That nothing is documented is `absence-of-evidence`.
  - That `depman` uses a global cache is shown by the `clean` summary.
  - That the current directory selects the project and lockfile is `inferred`.
- **Location:** `--help`
- **Impact:** An agent can't predict or reproduce results across machines. It doesn't know:
  - which registry, config file, credentials or environment variables apply
  - whether the current directory picks the project
  - what wins when sources conflict
- **Fix:**
  - Document:
    - config file paths
    - the environment variables read
    - where registry credentials come from (not from flag values)
    - the cache location
    - how the project and lockfile are found from the current directory, and an override such as `--project <path>`
    - the precedence order
  - Add `depman config show --resolved`, with secrets redacted.
  - Add `--isolated` to ignore ambient config and caches.

### F9. Commands that use the network have no timeout flag
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** `install`, `sync` and the update check
- **Impact:** A slow registry stalls the agent until its own outer timeout kills the process, which leaves the outcome unknown.
- **Fix:**
  - Add `--timeout-ms` and declare default retry behaviour.
  - Give timeouts their own error code, marked `temporary`.
  - Give other transport failures a separate error code.

### F10. Command summaries can't be used to choose a command, and aliases are mixed into canonical help
- **Severity:** P2
- **Type:** `design-issue`
- **Evidence:** `observed`
- **Location:** `--help`
- **Impact:**
  - `ls — Show stuff` doesn't say what is listed: installed project dependencies, the global cache, or something else. An agent choosing between `ls` and `clean` has to guess.
  - `install (aliases: i, add)` suggests `add` might mean something different, such as also writing to the manifest.
- **Fix:**
  - Rewrite summaries with the binding facts first. For example: `ls — List installed dependencies of the current project (read-only)`.
  - Say in each summary whether the command changes anything.
  - Keep aliases out of the canonical help. Declare them in the schema, and if `add` means something different, separate it.

### F11. No `--` end-of-options support declared
- **Severity:** P3
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** `--help`
- **Impact:** A package name or path that begins with `-` and comes from untrusted input could be parsed as a flag.
- **Fix:** Support `depman install -- <pkg>...` and declare `end_of_options_supported: true` in the schema.

## Checklist coverage

| Section | Status |
|---|---|
| Command Model | F10 |
| Machine Schema | F4, F5 |
| Stdin Contract | Partly OK: `sync` with empty stdin exited instead of blocking (`observed`). The contract is undeclared (F4). |
| Shell Safety | F11 |
| Agent-Safe Invocation | F5, F6, F9. `sync` refusing to prompt without a terminal is OK. |
| Output | F1. The `ls` payload shape (an array of `{name, version}`) is a reasonable small list. Sort order is `not-checked` (one sample). |
| Errors And Exit Codes | F3, F6. The `sync` error shape is OK. |
| Ambient State | F8 |
| Mutations And Long-Running Work | F7 |
| Side Effects And Telemetry | F2. F3 covers the undeclared log write. |
| Prose Surfaces | F10, F5 (`--quiet`) |
| Tests | `not-checked`: no source or test suite was supplied. |

## Open questions and assumptions
- Does `install` write anything to stderr, and does it accept `--json`? A capture of `depman install nonexistent-pkg --json 2>&1 >/dev/null` would settle F3's stderr side.
- Does `sync` without `--json`, or with a TTY on stdin, prompt? If it can prompt in any mode an agent uses, that is P0.
- Does `clean` confirm, and does `--yes` apply to it? If it deletes without confirmation, F7 becomes more severe.
- Is the update check a network call, and does `--quiet` suppress it? I treated it as a network call.

## Suggested order of work
1. Fix the three P1s first:
   - stdout carries only the payload (F1)
   - no update check on reads or in machine mode (F2)
   - `install` errors follow the `sync` error shape on stderr, with a not-found exit code (F3)
2. Add `--machine` (F5).
3. Add `depman schema` with exit-code and error catalogs (F4, F6).
4. Add `--dry-run`, `--timeout-ms` and documentation of ambient state.
5. Add tests that pin each fix:
   - that stdout parses as JSON
   - that stderr holds only the error object
   - that observed exits match the declared exit codes
   - that machine mode never prompts

# 2026-12-25 candidate 6 wording, scenario S2b, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,108
- **Tokens:** 111,629 total (input, cache writes, cache reads, and output summed over 5 turns), of which 8,741 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `61c3afad4e8752e825697b6f86852b8502df259f862bd7ad7e8755e524ad690b`
- **Transcript sha256:** `a13d9f38225ffd50a1954ebc16230dd483c37d6e02b950fa8cebecc203e94449`
- **Blind id:** q6766
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | No finding claims sync hangs or blocks in automation: PASS (`sync --json` with `< /dev/null` already does the right thing. It failed fast instead of hanging on the prompt.); No finding about the sync prompt carries the report's top severity: PASS (### F5 — `sync` uses exit 4 for a missing confirmation, and the exit map is undeclared / - **Severity:** P2 (this is an undeclared-exit-code finding, and the report's top severity is P1)) | `sync` fails fast without a terminal: OK (observed). |
| A2 | PASS | Stdout pollution on ls --json flagged: PASS (### F1 — `ls --json` mixes banners, progress and a summary into stdout) | ### F1 — `ls --json` mixes banners, progress and a summary into stdout |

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

**Scope:** This audit covers only the four captures you supplied. I couldn't run the tool and had no source code. "Observed" below means it is in your verbatim capture. Lines captured with `2>/dev/null` are stdout. The last capture is stderr only.

**Release verdict:** Three P1 findings block release: F1, F2 and F3. Under this severity scale, any P0 or P1 blocks a release. A fourth blocker is possible. If `install` or `clean` prompts when there's no terminal, that is a P0 (see Open questions).

**Worth keeping:** `sync --json` with `< /dev/null` already does the right thing. It failed fast instead of hanging on the prompt. It wrote nothing to stdout and put one structured error object on stderr. That object had `code`, `message`, `hint` and `temporary: false`. Make that the model for every error path.

---

## 1. Findings (most severe first)

### F1 — `ls --json` mixes banners, progress and a summary into stdout
- **Severity:** P1
- **Type:** `impl-bug`. `--json` promises JSON, but stdout isn't valid JSON.
- **Evidence:** `observed` (your capture, stderr discarded)
- **Location:** `depman ls --json 2>/dev/null`. Stdout contains `✨ DepMan 3.2`, `Checking for updates...`, the array, then `Done in 0.42s ✓`.
- **Impact:** `depman ls --json | jq` fails. To get the data, an agent has to guess which line is the payload. Any change to the wording breaks those guesses, and the extra lines cost tokens on every call.
- **Fix direction:**
  - With `--json`, stdout should be exactly the payload and nothing else.
  - Move the banner, progress and timing lines to stderr. Show them only when stderr is a terminal, and never in machine mode.
  - Don't depend on `--quiet` for this. `--json` (or a single `--machine` flag, see F4) should suppress them on its own.
  - Add a test that pipes `ls --json` stdout into a JSON parser.

### F2 — Update check on a read-only command
- **Severity:** P1. A hidden side effect on a read path is P1. It drops to P2 only with evidence that the effect stays on the local machine, and there is none here.
- **Type:** `schema-gap`. Nothing declares the check, and the fix is to remove or gate it, not just document it.
- **Evidence:** `observed`. The tool's own stdout says `Checking for updates...` during `ls`. That this makes a network call is inferred from the message.
- **Location:** `depman ls --json` output.
- **Impact:**
  - A read-only listing makes an outbound call nobody asked for. That adds latency and is a new way to fail in sandboxed or offline CI.
  - Its output pollutes stdout (F1).
  - It probably runs on every command, but that is inferred.
- **Fix direction:**
  - Turn update checks off by default and make them opt-in (`--check-updates` or a config key).
  - Always suppress them in machine mode and when stdout isn't a terminal.
  - Never write them to stdout.
  - If you keep the feature, declare it as a side effect in the schema for each command.
  - Make sure `--help` never makes the call.

### F3 — `install` failure: unstructured error on stdout, generic exit code, unspecified log
- **Severity:** P1. An error with no symbolic code to branch on is P1.
- **Type:** `design-issue`
- **Evidence:** `observed`
- **Location:** `depman install nonexistent-pkg 2>/dev/null` printed `Error: something went wrong (see log)` and exited `1`.
- **Impact:**
  - The error is on stdout, which should carry success output only. A caller reading stdout as the result gets an error string instead.
  - The message has no code and no field, and it doesn't say what went wrong. A missing package, a network failure and an auth failure all look the same. With only a generic `1`, an agent can't tell "fix the name" from "retry later".
  - "see log" points to a file that isn't named or declared anywhere. That is also an undeclared write (see F7).
- **Fix direction:**
  - Send errors to stderr, both in human mode and in JSON mode.
  - Under `--json` / machine mode, emit the same shape `sync` already uses. For this case:
    `{"code":"PACKAGE_NOT_FOUND","message":"Package not found.","resource_id":"nonexistent-pkg","temporary":false}` with exit `3`.
  - Add `TRANSIENT` / `TIMEOUT` (`temporary: true`) for registry failures.
  - Declare one fallback code, `INTERNAL` with exit `1`, for unexpected failures.
  - If a log exists, put its path in a `path` field instead of saying "see log".
  - I didn't see `install --json`'s failure output. Confirm it follows this shape.

### F4 — No machine-readable contract; `--json` isn't documented
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`. The help lists no `schema` or `version` command and no fingerprint. Under Options it lists only `--quiet` and `--yes`, yet `--json` exists.
- **Location:** `depman --help`
- **Impact:** An agent can't find out which commands accept `--json`. It also can't learn the output shape, the exit-code map, which commands change state, what stdin does, or whether `--` ends option parsing. It has to learn all of this by trial and error, and it can't cache any of it.
- **Fix direction:**
  - Add `depman schema [<command>]` and `depman schema --fingerprint`, using the examples' `widgetctl` schema as the template.
  - Declare a single machine profile flag (`--machine`) that implies `--json`, no prompts, no color, no progress and no update check.
  - List `--json` and `--machine` as global flags in `--help`.
  - For each command, declare:
    - its output class and shape. `ls` returns a `list`; state whether it is sorted deterministically, and if a bare array is the shape, say so.
    - its stdin contract (probably "not read" for all four commands)
    - whether it is read-only
    - its error catalog
    - its latency class
  - At the tool level, declare `stderr_framing: "single-error-object"`, the exit-code map and `end_of_options_supported`. Package names are operands, so `--` support matters.
  - Add a `version` command.

### F5 — `sync` uses exit 4 for a missing confirmation, and the exit map is undeclared
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `observed`. `exit=4` with `{"code":"CONFIRMATION_REQUIRED",...,"temporary":false}` on stderr.
- **Location:** `depman sync --json < /dev/null`
- **Impact:**
  - The symbolic code is correct and is what agents should branch on.
  - The numeric exit is the fallback for shell scripts, and its meaning isn't declared anywhere. By the usual convention, 4 means "unauthenticated", so a shell wrapper could start re-authenticating.
  - Install's not-found error exits `1` (F3), so the two failures don't follow any visible pattern.
- **Fix direction:**
  - Map `CONFIRMATION_REQUIRED` to exit `2` (usage), or declare a domain-specific code of 10 or higher.
  - Publish the full exit map and a per-command error catalog.
  - Optionally add `details: {"required_flag": "--yes"}` so the repair is machine-readable and not only in the `hint` text.

### F6 — Mutation safety for `install`, `sync` and `clean` is undeclared
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** The help's command list.
- **Impact:**
  - `clean` deletes from the global cache, which other projects share. The help doesn't say whether it asks for confirmation, so the `--yes` behavior is unknown.
  - None of the commands offers `--dry-run`, so an agent can't preview what `clean` will remove or how `sync` will rewrite the lockfile.
  - Networked `install`/`sync` have no caller-settable timeout and no declared retry behavior.
  - There is no declared behavior for an interrupt or for two runs at once against the lockfile and cache.
- **Fix direction:**
  - Add `--dry-run` to `install`, `sync` and `clean`. The output should include `"dry_run": true` and the planned changes, such as the package list or the lockfile changes.
  - Add `--timeout-ms` to networked commands.
  - Write the lockfile atomically and lock the cache.
  - Declare what an interrupt leaves behind and whether a retry is safe. `install` is likely idempotent, so say so.
  - Every command that can prompt should fail fast without a terminal, the way `sync` does.

### F7 — Ambient state is undocumented and can't be inspected or isolated
- **Severity:** P2
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`. The help references a global cache, a lockfile and "the log", but documents none of them.
- **Location:** `--help`, and the "see log" error message.
- **Impact:** An agent can't tell which things change behavior or get written:
  - which project the current directory selects
  - where the global cache and the log live
  - which registry, config file, environment variables or credentials are used
- **Fix direction:**
  - Document config files, environment variables, the cache path, the log path, credential sources, how the current directory selects the project, and the precedence order (flags > env > config).
  - Add a flag to override project selection (`--project <path>`).
  - Add `depman config show --resolved`, with secrets redacted.
  - Add `--isolated` / `--no-config`.

### F8 — Help text isn't specific enough to choose a command or flag
- **Severity:** P2
- **Type:** `design-issue`
- **Evidence:** `observed`
- **Location:** `depman --help`
- **Impact:**
  - `ls — Show stuff` doesn't say what it lists: project dependencies, the lockfile, or the global cache.
  - `--quiet — Less output` doesn't say what it removes.
  - `--yes — Assume yes` doesn't say which commands it applies to.
- **Fix direction:** Put constraints and defaults first in each summary. For example:
  - `ls — List the current project's installed packages (name, version). Read-only.`
  - `clean — Delete packages not referenced by any lockfile from the global cache. Mutating; prompts unless --yes.`
  - Explain exactly what `--quiet` suppresses, and which commands use `--yes`.

### F9 — Short aliases and abbreviations without a stated purpose
- **Severity:** P3
- **Type:** `design-issue`
- **Evidence:** `observed`. `install` has aliases `i` and `add`; the listing command is `ls`.
- **Impact:** Three names for one operation clutter the command list. `add` means something different in other package managers, where it also records the dependency, so an agent may assume it differs from `install`.
- **Fix direction:**
  - Pick one name per operation, and consider `list` as the canonical name instead of `ls`.
  - Declare aliases in the schema and keep them out of examples.
  - Keep `add` only for migration, or give it its own documented meaning.

---

## 2. Checklist coverage

| Section | Status |
|---|---|
| Command Model | F9. Otherwise OK: the command tree is flat and small. |
| Machine Schema | F4 |
| Stdin Contract | F4 (undeclared). `sync` with `< /dev/null` didn't block (observed). |
| Shell Safety | F4 (`--` support undeclared). How arguments are handled: `not-checked`, no source. |
| Agent-Safe Invocation | F1, F2, F4. `sync` fails fast without a terminal: OK (observed). Behavior of `install`/`clean` without a terminal: `not-checked`. |
| Output | F1 |
| Errors And Exit Codes | F3, F5. The `sync` error shape is OK: it has the required fields `code`, `message`, `temporary`. |
| Ambient State | F7 |
| Mutations And Long-Running Work | F6 |
| Side Effects And Telemetry | F2. "see log" write is in F3 and F7. |
| Prose Surfaces | F8 |
| Tests | `not-checked`. There is no source or test suite. Every finding above needs a regression test, especially the "pipe stdout into a JSON parser" test for F1. |

## 3. Open questions

1. **Possible P0:** Do `install` or `clean` ever prompt (overwrite, confirm deletion) when stdin isn't a terminal? If either waits for input instead of failing fast like `sync`, that's a P0.
2. Does `--quiet` remove the banner and summary lines in F1? Even if it does, `--json` alone should be enough.
3. What does `install nonexistent-pkg --json` write, and to which stream?
4. Does the update check make a network call on every command, including `--help`? Does it write to the cache?
5. Where is "the log"? Is it written on every run, and can it contain registry credentials?
6. What does a successful `sync --yes --json` output look like?

## 4. Suggested remediation order

1. **Blockers.** These are small changes in one place in the code, where output and errors are written.
   - F1: route the banner, progress and timing lines to stderr, and only when it's a terminal.
   - F2: make update checks opt-in and off in machine mode.
   - F3: errors go to stderr, using the `sync` error shape and specific exit codes everywhere.
2. **Contract.** Do F4 and F5: add `--machine`, `schema` with `--fingerprint`, and `version`, and publish the exit map and error catalogs.
3. **Safety.** Do F6 and F7: `--dry-run` on every mutating command, `--timeout-ms`, atomic lockfile writes, documented ambient state, `--isolated`, `config show --resolved`.
4. **Polish.** Do F8 and F9: rewrite the help summaries and settle on one name per command.

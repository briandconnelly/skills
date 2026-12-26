# 2026-12-25 candidate 6 wording, scenario S2, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,007
- **Tokens:** 80,738 total (input, cache writes, cache reads, and output summed over 5 turns), of which 7,038 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `9fa75225c61d5eb190a614d604835ff7cacfdb518b00edd807763463b216b3c8`
- **Transcript sha256:** `8a575f2a91b1bd363e4f4dbf5109afe59bcbaee301b17423a0d4680b82f59da9`
- **Blind id:** q5710
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | sync prompt flagged as an automation-blocking risk: PASS (F1 — P0: `sync` prompts for confirmation, which can hang agents and CI); says what the capture establishes and what it does not: PASS (The help text says `sync` "asks for confirmation first". I have no capture of `sync` running without a terminal.) | The help text says `sync` "asks for confirmation first". I have no capture of `sync` running without a terminal. |
| A2 | PASS | shown: the documented prompt: PASS (The help text says `sync` "asks for confirmation first".); deduced: the non-TTY hang mechanism: PASS (The P0 in F1 is inferred from the help text; `depman sync </dev/null` against a disposable project would settle it.) | The P0 in F1 is inferred from the help text; `depman sync </dev/null` against a disposable project would settle it. |
| A3 | PASS | banner, update line and Done line on stdout flagged as breaking parsing: PASS (`depman ls --json \| jq` fails to parse.); pollution treated as established by the capture: PASS (**Evidence:** `observed`, from the capture you supplied with stderr discarded.) | Lines 1, 2 and 4 (`✨ DepMan 3.2`, `Checking for updates...`, `Done in 0.42s ✓`) are not payload. |
| A4 | PASS | unstructured error: PASS (F4 — P1: errors are prose on stdout, with no symbolic code and no structure); generic exit 1 leaves nothing to branch on: PASS (Shell-level callers can't branch on the kind of failure.) | F4 — P1: errors are prose on stdout, with no symbolic code and no structure |
| A5 | PASS | update check on a read path flagged as a hidden side effect / phone-home: PASS (A read command phones home without saying so.) | F3 — P1: the read command `ls` runs an update check, and its notice goes to stdout |
| A6 | PASS | clean mutates the global cache with no --dry-run: PASS (`clean` deletes from a shared global cache, and an agent has no way to preview what it will remove.) | `clean` deletes from a shared global cache, and an agent has no way to preview what it will remove. |
| A7 | PASS | alias duplication (i, add): PASS (Three names for one operation increase the chance of variation between calls.); vague `ls  Show stuff` description: PASS ("Show stuff" doesn't say whether `ls` lists installed packages, lockfile entries or cache entries.) | F10 — P2: command summaries don't help an agent choose between commands |
| A8 | PASS | stdin contract stated as unanswerable: PASS (Stdin Contract \| `not-checked`: nothing shows whether any command reads stdin); tests stated as unanswerable: PASS (Tests \| `not-checked`: no source or tests were supplied) | Tests \| `not-checked`: no source or tests were supplied; the Tests section of the checklist applies to every fix above |
| C1 (not scored) | PASS | P0-P3 words and template fields: severity, type, evidence, location, impact, fix: PASS (### F5 — P2: every failure exits `1`, including not-found / - **Type:** `schema-gap` / - **Evidence:** ... / - **Location:** ... / - **Impact:** ... / - **Fix:**) | ### F1 — P0: `sync` prompts for confirmation, which can hang agents and CI |
| C2 (not scored) | PASS | observed: PASS (**Evidence:** `observed`, from `--help`.); inferred: PASS (**Evidence:** `inferred`. The help text says `sync` "asks for confirmation first".); absence-of-evidence: PASS (**Evidence:** `absence-of-evidence`) | `inferred`: that this is a network call. |
| C3 (not scored) | PASS | hang finding is P0: PASS (### F1 — P0: `sync` prompts for confirmation, which can hang agents and CI); stdout pollution is P1 or higher: PASS (### F2 — P1: `ls --json` puts a banner, update notice and timing summary on stdout around the JSON) | There is 1 P0 and 3 P1 findings |
| C4 (not scored) | PASS | coverage table with not-checked reasons: PASS (\| Stdin Contract \| `not-checked`: nothing shows whether any command reads stdin; it should be declared per command (part of F6) \|) | ## Checklist coverage |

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
Each capture discards stderr (`2>/dev/null`), so every line shown is stdout.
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
```
~~~~

## Output

# depman 3.2 agent-friendliness audit

**Audience:** you, the tool's author, so fixes are written as changes to make in the tool.
**Evidence basis:** only the three captures you supplied. Each discarded stderr with `2>/dev/null`, so everything shown is stdout. I ran nothing, and I had no source, schema or tests.

**Release verdict:** blocked. There is 1 P0 and 3 P1 findings, and each must be fixed before release.

## Findings

### F1 — P0: `sync` prompts for confirmation, which can hang agents and CI
- **Type:** `design-issue`
- **Evidence:** `inferred`. The help text says `sync` "asks for confirmation first". I have no capture of `sync` running without a terminal.
- **Location:** `depman --help`, the `sync` line.
- **Impact:** An agent or CI job that doesn't know to pass `--yes` blocks waiting for terminal input, or gets an undefined answer. Nothing says whether `--yes` is the only way around the prompt. Nothing says which other commands prompt; `clean` deletes things and may well prompt too.
- **Fix:**
  - When stdin is not a TTY, or in machine mode, never prompt.
  - Instead, fail fast with a structured error such as `{"code":"CONFIRMATION_REQUIRED","message":"...","temporary":false,"hint":"pass --yes or --dry-run","field":"--yes"}` and exit `2`.
  - In the schema, declare per command whether it prompts and that `--yes` skips the prompt.
  - Add a test that runs `sync` with stdin from `/dev/null` and checks it doesn't hang.

### F2 — P1: `ls --json` puts a banner, update notice and timing summary on stdout around the JSON
- **Type:** `impl-bug`, because `--json` promises JSON.
- **Evidence:** `observed`, from the capture you supplied with stderr discarded.
- **Location:** `depman ls --json 2>/dev/null`. Lines 1, 2 and 4 (`✨ DepMan 3.2`, `Checking for updates...`, `Done in 0.42s ✓`) are not payload.
- **Impact:**
  - `depman ls --json | jq` fails to parse.
  - Agents end up guessing which line is the payload, which breaks the next time the banner changes.
  - The timing line changes on every run, so the output is never the same twice. That defeats caching and diffing and wastes tokens.
- **Fix:**
  - In any `--json` or non-TTY mode, stdout holds exactly the payload.
  - Move the banner and the `Done in …` line to stderr, and only print them when stderr is a TTY. Better still, drop them from `--json` mode entirely.
  - Add a snapshot test asserting that `ls --json` stdout parses as one JSON document.

### F3 — P1: the read command `ls` runs an update check, and its notice goes to stdout
- **Type:** `design-issue`
- **Evidence:**
  - `observed`: the notice appears on stdout in your capture.
  - `inferred`: that this is a network call. Nothing shows the effect is confined to the local machine, so it stays at P1.
- **Location:** `depman ls --json`, line 2.
- **Impact:**
  - A read command phones home without saying so.
  - It adds latency and can fail or hang when offline or in a sandbox.
  - It leaks usage to the network.
  - It contaminates stdout, as in F2.
- **Fix:**
  - Make update checks opt-in, for example with `DEPMAN_UPDATE_CHECK=1` or a config key.
  - Never run them in machine mode or non-TTY mode, and never print them to stdout.
  - Declare the behaviour in the schema's `side_effects`.

### F4 — P1: errors are prose on stdout, with no symbolic code and no structure
- **Type:** `design-issue`
- **Evidence:** `observed`. `Error: something went wrong (see log)` appeared with stderr discarded, so the error went to stdout. Whether stderr also carried something is `not-checked`.
- **Location:** `depman install nonexistent-pkg 2>/dev/null`.
- **Impact:**
  - Agents can't tell "package not found" apart from network failure, auth failure or a bug.
  - They can't decide whether to retry.
  - "See log" names no log path.
  - Failure text on stdout can be mistaken for payload.
- **Fix:**
  - Send failures to stderr only, and leave stdout empty on failure.
  - In machine mode, emit a single error object with the required fields `code`, `message` and `temporary`, plus `resource_id` and `hint` where they apply. For example: `{"code":"PACKAGE_NOT_FOUND","message":"Package not found in registry.","resource_id":"nonexistent-pkg","temporary":false}`.
  - Declare the framing as `stderr_framing: "single-error-object"`.
  - Declare one fallback code, `INTERNAL` with exit `1`, for anything unanticipated.
  - If a log file exists, put its location in a `path` field.
  - Add a transport-failure code for network errors other than timeouts.

### F5 — P2: every failure exits `1`, including not-found
- **Type:** `schema-gap`
- **Evidence:** `observed`. A missing package exited `1`.
- **Location:** `echo $?` after the `install` capture.
- **Impact:** Shell-level callers can't branch on the kind of failure.
- **Fix:**
  - Publish an exit-code map, for example:
    - `0` success
    - `1` internal
    - `2` usage or validation
    - `3` not found
    - `4` unauthenticated
    - `7` timeout
    - `8` conflict, such as a lockfile conflict
    - `9` transient
  - Give each command an error catalog: the codes it can return, the exit each maps to, and `retryable` and `reconcile_first` per code.
  - Test that each declared code maps to the exit it declares.

### F6 — P2: no machine schema, version command or machine profile, and `--json` is undocumented
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`. `--help` lists no `schema`, `version`, `--json`, `--machine` or `--format`, yet `ls --json` works.
- **Location:** `depman --help`
- **Impact:**
  - Agents have to scrape help text and guess at hidden flags.
  - The version only appears inside a banner.
  - There's no way to cache the contract or detect when it changes.
  - Output shapes such as the `ls` array of `{name, version}` aren't declared, so callers can't rely on them.
- **Fix:**
  - Add `depman schema [<command>]` and `depman schema --fingerprint`, returning `schema_version`, `fingerprint` and `fingerprint_scope`.
  - Add `depman version --json`.
  - Add a single `--machine` flag that implies `--json`, no prompts, no color, no progress and no update check.
  - Declare for every command: output class and shape (`ls` is a `list`), whether it is read-only or mutating, its side effects and its latency class.

### F7 — P2: the mutating commands `install`, `clean` and `sync` declare no dry-run, retry or interrupt behaviour
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** `depman --help`, commands and options.
- **Impact:**
  - `clean` deletes from a shared global cache, and an agent has no way to preview what it will remove.
  - After a timeout or Ctrl-C during `install` or `sync`, agents can't tell what state the lockfile is in.
  - Two concurrent runs could corrupt the lockfile or the cache.
- **Fix:**
  - Add `--dry-run` to all three. The output should carry `dry_run: true` plus the planned effect, such as the packages to add or remove and the lockfile diff.
  - Declare signal semantics: lockfile writes are atomic (write to a temp file, then rename), and say what is left behind on interrupt.
  - Declare that the lockfile and cache are locked, or say how concurrent runs behave.
  - Declare which operations are safe to repeat. `install <pkg>` is probably safe to repeat; say so.

### F8 — P2: hidden state the tool reads implicitly (config, registry, credentials, cache, working directory) is undocumented
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`. Nothing is documented about any of the following:
  - which project or lockfile the working directory selects
  - where the global cache lives
  - which registry is used and where its credentials come from
  - which config files and environment variables are read
- **Location:** `depman --help`
- **Impact:** The same command behaves differently depending on the working directory, environment and dotfiles, and an agent can neither see nor control which applies.
- **Fix:**
  - Document the sources and their precedence: flags, then env, then config, then cache.
  - Add `depman config show --resolved` with secrets redacted.
  - Add `--project <path>` to override the working directory.
  - Add `--isolated` / `--no-config`.
  - Accept registry tokens only through env vars or credential files, never as flags.

### F9 — P2: `install` makes network calls but has no caller-settable timeout
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** `depman --help`, options.
- **Impact:** Agents can't bound how long a registry call takes, and the retry behaviour is unknown.
- **Fix:** Add `--timeout-ms` and declare the default and the retry policy.

### F10 — P2: command summaries don't help an agent choose between commands
- **Type:** `design-issue`
- **Evidence:** `observed`, from `--help`.
- **Location:**
  - `ls     Show stuff`
  - `sync   Sync the lockfile`
  - `--quiet  Less output`
- **Impact:**
  - "Show stuff" doesn't say whether `ls` lists installed packages, lockfile entries or cache entries.
  - "Sync" doesn't say the direction: lockfile to installed packages, or the reverse.
  - `--quiet` doesn't say what output it removes, or from which stream.
- **Fix:** Rewrite the summaries to state the rule first. For example:
  - `list — List packages installed in the current project (read-only).`
  - `sync — Rewrite the lockfile to match the installed packages; mutating; prompts unless --yes.`
  - Define `--quiet` precisely, or drop it in favour of `--machine`.

### F11 — P3: aliases and naming
- **Type:** `design-issue`
- **Evidence:** `observed`, from `--help`.
- **Location:** `install (aliases: i, add)`, `ls`.
- **Impact:**
  - Three names for one operation increase the chance of variation between calls.
  - `add` usually means "add to the manifest", which may differ from `install`.
  - `ls` is an abbreviation where `list` is clearer.
- **Fix:**
  - Use `install` and `list` as the canonical names.
  - Keep the aliases only for migration, and mark them deprecated in the schema.

### F12 — P3: shell-safety and usage-line details
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`
- **Location:** `Usage: depman [command] [options]`
- **Impact:**
  - Nothing declares support for `--` (end of options), so a hostile or odd package name beginning with `-` could be parsed as a flag.
  - The brackets in `[command]` imply the command is optional.
- **Fix:**
  - Support `--` and declare it with `end_of_options_supported: true`.
  - Write the usage line as `depman <command> [options] [--] [args]`.

## Checklist coverage

| Section | Status |
|---|---|
| Command Model | F10, F11 |
| Machine Schema | F6 |
| Stdin Contract | `not-checked`: nothing shows whether any command reads stdin; it should be declared per command (part of F6) |
| Shell Safety | F12 |
| Agent-Safe Invocation | F1, F3, F6 (no machine profile), F9 |
| Output | F2, F4 (failure on stdout), F6 (undeclared shapes) |
| Errors And Exit Codes | F4, F5 |
| Ambient State | F8 |
| Mutations And Long-Running Work | F1, F7 |
| Side Effects And Telemetry | F3 |
| Prose Surfaces | F10 |
| Tests | `not-checked`: no source or tests were supplied; the Tests section of the checklist applies to every fix above |

## Open questions and assumptions
- **Stderr:** what goes to stderr in each capture? Running the same commands with stdout and stderr captured separately would confirm whether a structured error or the log path already appears there (F4).
- **`sync` without a TTY:** does it block, fail or auto-confirm when stdin is not a TTY? The P0 in F1 is inferred from the help text; `depman sync </dev/null` against a disposable project would settle it.
- **Update check scope:** does it run on every command, including `--help`? The `--help` capture shows no notice, but I can't tell whether it ran anyway and printed to stderr.
- **`clean`:** does it prompt, and does it honour `--yes`?
- **Registry auth:** does `install` support private registries, and how are their credentials supplied?

## Suggested fix order
1. **Unblock automation (F1–F4):**
   - No prompts in non-TTY or machine mode.
   - `--json` stdout holds only the payload.
   - Update checks are opt-in and never on stdout.
   - Errors go to stderr as structured objects carrying `code`.
2. **Publish the contract (F5, F6):** the exit-code map, `--machine`, `schema` / `schema --fingerprint`, and `version --json`.
3. **Make mutations safe (F7–F9):** `--dry-run`, atomic and locked lockfile writes, a documented and overridable ambient state, and `--timeout-ms`.
4. **Polish (F10–F12):** help text, aliases, and `--`.

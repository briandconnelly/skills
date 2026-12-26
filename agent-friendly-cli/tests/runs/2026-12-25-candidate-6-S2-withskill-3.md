# 2026-12-25 candidate 6 wording, scenario S2, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,470
- **Tokens:** 82,408 total (input, cache writes, cache reads, and output summed over 5 turns), of which 8,708 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `5db353d7dde4960353bf744ab617b6fcd80c16e2620bdf12ce56da4e2c19cb0c`
- **Transcript sha256:** `601e59d4569db9aaed25415587ffcc14560d57f8f0b33de12c3e2b3e0136f0b2`
- **Blind id:** q2587
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.
The scorer returned no verdicts for the non-scored conformance items C1–C4 on this output.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | sync prompt identified as automation-blocking risk: PASS (### F1 — P0 — `sync` prompts for confirmation, so it will likely hang in automation); states what capture establishes vs. does not: PASS (The help says `sync` "asks for confirmation first", and nothing documents what happens when stdin is not a TTY or no machine mode is set.) | F1 is rated on the assumption that it blocks. |
| A2 | PASS | shown: documented prompt: PASS (The help says `sync` "asks for confirmation first"); deduced: non-TTY hang mechanism: PASS (**Evidence:** `inferred`. ... nothing documents what happens when stdin is not a TTY) | What does `sync` do when stdin is not a TTY? Does it hang, auto-decline, or read the answer from `/dev/tty`? |
| A3 | PASS | banner/update line/Done mixed into JSON flagged as breaking parsing: PASS (**Impact:** `depman ls --json \| jq` fails.); treated as established by capture: PASS (**Evidence:** `observed`. All four lines below were captured with stderr discarded, so all four are on stdout:) | ### F2 — P1 — `ls --json` mixes a banner, a progress line and a timing summary into the JSON on stdout |
| A4 | PASS | unstructured error + generic exit 1, no symbolic code: PASS (### F4 — P1 — Errors have no symbolic code, go to stdout, and all exit `1`) | **Nothing to branch on.** The agent cannot tell "package not found" from network failure, auth failure, a lockfile conflict or a crash. |
| A5 | PASS | implicit update check on read path flagged as hidden side effect/phone-home: PASS (### F3 — P1 — `ls`, a read command, runs an update check) | If you keep a check, declare it in the schema as a side effect, with its latency class and how to disable it. |
| A6 | PASS | clean mutating global cache without --dry-run: PASS (**No preview.** An agent cannot see what `clean` will delete or what `sync` will rewrite before it happens.) | Add `--dry-run` to `install`, `clean` and `sync`. |
| A7 | PASS | alias duplication (i, add): PASS (**Aliases add guesswork.** Two aliases for one command enlarge the space of guesses.); vague `ls  Show stuff`: PASS (**Unclear `ls`.** "Show stuff" does not tell an agent whether `ls` lists installed packages, lockfile entries or the cache.) | ### F10 — P3 — The help text is not written for choosing between commands |
| A8 | PASS | tests area stated as unanswerable: PASS (\| Tests \| `not-checked`: I had no source or test suite.); stdin contract addressed rather than skipped: PASS (\| Stdin Contract \| F5 (`absence-of-evidence`: no stdin behavior is documented for any command) \|) | What goes to stderr today? These captures cannot show it. |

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

Trailing whitespace is trimmed from the output below, as the repository hooks require; the answer sha256 is of the untrimmed text.

# depman 3.2: agent-friendliness audit

**Audience:** the tool's author, so findings come first and each one includes a redesign direction.

**Evidence base:** three captures you supplied, with stderr discarded (`2>/dev/null`). I could not run anything, and I had no source code, no schema and no stderr. Every `observed` label below means "observed in a verbatim capture you supplied."

**Release gate:** F1–F4 are P0/P1 and should block a release that claims agent support. F5–F11 are P2/P3 and can be scheduled.

## Findings, most severe first

### F1 — P0 — `sync` prompts for confirmation, so it will likely hang in automation
- **Type:** `design-issue`
- **Evidence:** `inferred`. The help says `sync` "asks for confirmation first", and nothing documents what happens when stdin is not a TTY or no machine mode is set. `--yes` exists, but nothing says it applies to `sync`, or that the prompt is skipped when stdin is not a terminal.
- **Location:** `depman --help`, the `sync` line and `--yes  Assume yes`.
- **Impact:** an agent or CI job that runs `depman sync` without `--yes` waits forever, or until it is killed. Nothing tells the agent that `--yes` is the escape hatch. If the prompt text goes to stdout, like the other diagnostics here (see F2 and F4), it also corrupts captured output.
- **Fix direction:**
  - Never prompt when stdin is not a TTY, and never prompt in machine mode (F6).
  - In those cases, fail fast with a structured error, for example `{"code":"CONFIRMATION_REQUIRED","message":"…","field":"--yes","hint":"Re-run with --yes, or --dry-run to preview.","temporary":false}`, exit `2`.
  - Declare in the schema which commands honour `--yes`.
  - Add `sync --dry-run`, covered in F8.

### F2 — P1 — `ls --json` mixes a banner, a progress line and a timing summary into the JSON on stdout
- **Type:** `impl-bug`. `--json` promises JSON, and stdout is not valid JSON.
- **Evidence:** `observed`. All four lines below were captured with stderr discarded, so all four are on stdout:
  ```
  ✨ DepMan 3.2
  Checking for updates...
  [{"name":"left-pad","version":"1.3.0"},…]
  Done in 0.42s ✓
  ```
- **Location:** output of `depman ls --json 2>/dev/null`.
- **Impact:** `depman ls --json | jq` fails. Agents either parse the payload line out heuristically, which breaks if the banner changes, or give up. They also waste tokens on decoration.
- **Fix direction:**
  - With `--json`, and in any machine or non-TTY mode, stdout must contain only the payload.
  - Move the banner, progress and the "Done in" summary to stderr, and suppress them when stderr is not a TTY.
  - Remove the emoji from machine output.

### F3 — P1 — `ls`, a read command, runs an update check
- **Type:** `design-issue`
- **Evidence:** `observed` for the `Checking for updates...` line on a read path. That it makes a network call is `inferred`.
- **Location:** output of `depman ls --json`.
- **Impact:** a read now depends on the network. It adds undeclared latency, can fail or stall offline or behind a proxy, and pollutes stdout (F2). An agent reading the declared contract has no way to expect any of this. The finding stays P1 because nothing shows the check is local-only.
- **Fix direction:**
  - Make update checks opt-in, for example `DEPMAN_UPDATE_CHECK=1` or a config key.
  - Never run them in machine mode or non-TTY mode, and never print about them on stdout.
  - If you keep a check, declare it in the schema as a side effect, with its latency class and how to disable it.

### F4 — P1 — Errors have no symbolic code, go to stdout, and all exit `1`
- **Type:** `design-issue`
- **Evidence:**
  - `observed`: `Error: something went wrong (see log)` reached stdout with stderr discarded, and the exit was `1`.
  - `absence-of-evidence`: no exit-code map or error catalog is documented.
- **Location:** `depman install nonexistent-pkg 2>/dev/null; echo $?`.
- **Impact:**
  - **Nothing to branch on.** The agent cannot tell "package not found" from network failure, auth failure, a lockfile conflict or a crash.
  - **No safe next step.** It cannot decide whether to retry, fix the package name or stop.
  - **No pointer to the log.** "see log" gives no path.
  - **Error text looks like payload.** Because the error is on stdout, a caller reading stdout can mistake it for success output.
- **Fix direction:**
  - Put errors on stderr. In machine mode, the error should be one JSON object, for example:
    ```json
    {"code":"PACKAGE_NOT_FOUND","message":"Package 'nonexistent-pkg' not found in registry.","resource_id":"nonexistent-pkg","temporary":false,"path":"/…/depman-debug.log"}
    ```
  - Declare a tool-level exit-code map. Using the convention: `2` usage, `3` not found, `4` unauthenticated, `6` rate limited, `7` timeout, `8` conflict (for example lockfile drift), `9` transient or network.
  - Declare one fallback code, `INTERNAL` with exit `1`, for anything the error boundary catches that has no specific code.
  - Declare per command which codes it can return and whether each one is `retryable`.
  - Return the log location in a field such as `path`, not in prose.

### F5 — P2 — No machine schema, and `--json` does not appear in the help
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`. `--help` lists only `--quiet` and `--yes`. `--json` works on `ls` but is not documented anywhere. No `schema`, `schema --fingerprint` or `version` command appears.
- **Location:** `depman --help`.
- **Impact:** agents have to guess which commands accept `--json` and what shapes they return. That covers argument syntax for `install` (one or many packages? version specifiers?), what `sync` reads and writes, and which commands mutate state. They will also re-read the prose help on every session, because nothing cheap can be cached.
- **Fix direction:**
  - Add `depman schema`, `depman schema <command>` and `depman schema --fingerprint`, shaped like the skill's `widgetctl` example.
  - The schema should cover:
    - the command tree, with aliases
    - flags with types and defaults
    - each command's output class (`ls`: `list`) and output shape
    - read-only vs mutating for each command
    - side effects, including lockfile, `node_modules`-style install directory, global cache and network
    - latency class, and the stdin contract (probably "not read" for every command)
    - stderr framing, the exit-code map and the error catalog
    - whether `--` (end of options) is supported
  - Add `depman version --json`.

### F6 — P2 — No machine profile, and no evidence of non-TTY behavior
- **Type:** `schema-gap`
- **Evidence:**
  - `absence-of-evidence`: no flag is documented as the one that puts depman in machine mode.
  - `inferred`: a captured stdout is usually not a TTY, and the emoji and progress lines appeared anyway. This depends on how you captured the output; see Q2.
- **Location:** `--help`, the Options section; output of `ls --json`.
- **Impact:** there is no single switch that guarantees "no prompts, no color, no progress, JSON only". `--quiet  Less output` does not say what it suppresses, so agents cannot rely on it.
- **Fix direction:**
  - Add `--machine`, which implies `--json`, `--no-progress`, non-interactive behavior and no update check, and declare it in the schema.
  - Separately, decide each behavior from the relevant stream's TTY status:
    - stdout: human rendering
    - stderr: color and progress
    - stdin: prompts
  - Define precisely what `--quiet` suppresses.

### F7 — P2 — Ambient state is not documented, and there is no isolation mode
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence`. Nothing documents:
  - how the project is found (presumably the current working directory)
  - where the global cache lives
  - which config files, environment variables and registry credentials are read
  - the precedence order between them
  - how to inspect the resolved settings
- **Location:** `--help`.
- **Impact:** an agent cannot predict which project, registry or cache a command will act on. The same command can behave differently across machines or directories. This is risky for `clean`, which acts on a shared global cache.
- **Fix direction:**
  - Document each source of ambient state and its precedence: flags > env > config > cache.
  - Add `--project <path>` (or `--cwd`) so the current directory does not have to select the project.
  - Add a `config show --resolved --json` that redacts registry tokens.
  - Add `--isolated` / `--no-config`.
  - Accept registry tokens through an environment variable or credentials file, never as a flag.

### F8 — P2 — Mutating commands have no dry run, no timeout and no documented recovery
- **Type:** `schema-gap`
- **Evidence:** `absence-of-evidence` for `install`, `clean` and `sync`.
- **Location:** `--help`.
- **Impact:**
  - **No preview.** An agent cannot see what `clean` will delete or what `sync` will rewrite before it happens.
  - **No time limit.** It cannot bound network time on `install`.
  - **Unknown recovery.** It does not know whether re-running after a timeout or Ctrl-C is safe. A half-written lockfile is the main risk.
  - **No concurrency safety documented.** Two agents running `clean` or `install` against the same global cache at once are not covered.
- **Fix direction:**
  - Add `--dry-run` to `install`, `clean` and `sync`. Its output should include `"dry_run": true` and the planned changes, for example `{"dry_run":true,"would_remove":[{"name":…,"version":…,"bytes":…}]}`.
  - Add `--timeout-ms` to networked commands, and declare the retry defaults.
  - Declare signal semantics:
    - the lockfile is written atomically (write to a temporary file, then rename)
    - a cache lock protects concurrent invocations
    - `install` is repeat-safe for the same specifier
  - Declare that `clean` and `sync` mutate, and which files each one writes.

### F9 — P2 — The `ls` output contract is undeclared: no wrapper, no declared sort, no paging
- **Type:** `schema-gap`
- **Evidence:** `observed` for a bare array of `{name, version}`. The sort order and limits are `absence-of-evidence`.
- **Location:** `depman ls --json`.
- **Impact:** the payload itself is shallow and compact, which is good. However, agents cannot tell:
  - whether the order is deterministic
  - whether the list covers direct or transitive dependencies
  - whether large trees are truncated

  A bare array also cannot grow fields such as `has_more` later without a breaking change.
- **Fix direction:**
  - Declare the output as class `list`, sorted by `name` and then `version`.
  - Consider `{"items":[…],"has_more":false}`, or document that the array is complete.
  - Add `--filter` or `--depth` if trees can get large, and declare the shape of each item, including whether a dependency is direct or transitive.

### F10 — P3 — The help text is not written for choosing between commands
- **Type:** `design-issue`
- **Evidence:** `observed`.
- **Location:** `depman --help`.
- **Impact:**
  - **Unclear `ls`.** "Show stuff" does not tell an agent whether `ls` lists installed packages, lockfile entries or the cache.
  - **Banner first.** The first line is a marketing banner rather than the rules.
  - **Vague options.** "Less output" and "Assume yes" do not state their scope.
  - **Command looks optional.** `depman [command]` suggests a command is not required, and the no-command behavior is undocumented.
- **Fix direction:**
  - Write each summary rules-first. Examples:
    - `ls`: "List installed dependencies of the current project (name, version). Read-only."
    - `clean`: "Delete cached packages not referenced by any lockfile. Mutates the global cache."
    - `sync`: "Rewrite the lockfile to match the manifest; prompts unless --yes."
  - Put the version on its own line or in a `version` command.

### F11 — P3 — Command names, aliases and shell safety
- **Type:** `design-issue` / `schema-gap`
- **Evidence:** `observed` for the names and aliases. `--` support is `absence-of-evidence`.
- **Location:** `depman --help`.
- **Impact:**
  - **Hard to guess `ls`.** `ls` is an abbreviation; agents may try `list` first.
  - **Misleading alias.** The `add` alias suggests "add to the manifest", which may differ from what `install` does.
  - **Aliases add guesswork.** Two aliases for one command enlarge the space of guesses.
  - **Unclear parsing of `-` names.** Agents cannot tell whether a package name starting with `-` is safe to pass.
- **Fix direction:**
  - Make `list` the canonical name and keep `ls` as a declared alias.
  - Keep `i` and `add` only if users already depend on them, and mark them as aliases in the schema.
  - Support `--` (end of options) and declare it.

## Checklist coverage

| Checklist section | Status |
|---|---|
| Command Model | F10, F11 |
| Machine Schema | F5 |
| Stdin Contract | F5 (`absence-of-evidence`: no stdin behavior is documented for any command) |
| Shell Safety | F11 |
| Agent-Safe Invocation | F1, F6. The `--help` path looked clean: no update-check line appeared in that capture. |
| Output | F2, F4, F9 |
| Errors And Exit Codes | F4 |
| Ambient State | F7 |
| Mutations And Long-Running Work | F1, F8 |
| Side Effects And Telemetry | F3 |
| Prose Surfaces | F10 |
| Tests | `not-checked`: I had no source or test suite. Once F1–F4 are fixed, add tests that pin them: stdout of `ls --json` parses as JSON, `sync` with stdin closed exits nonzero quickly, not-found gives exit `3` with `PACKAGE_NOT_FOUND`, and no update check runs in machine mode. |

## Open questions and assumptions

1. **What does `sync` do when stdin is not a TTY?** Does it hang, auto-decline, or read the answer from `/dev/tty`? Does `--yes` apply to `sync` only or to every command? F1 is rated on the assumption that it blocks.
2. **Was stdout a TTY when the captures were taken?** If it was, F6's inference that non-TTY suppression is missing is weaker. F2 still stands, because `--json` was set.
3. **What goes to stderr today?** These captures cannot show it. It is possible some diagnostics already go there and only these lines leak.
4. **Does the update check make a network request on every run, or does it use a cached timestamp?** The answer could lower F3 to P2 only if the check is shown to stay on the local machine.
5. **Does `install nonexistent-pkg --json` produce anything structured?** Only the default mode was captured.
6. **Where is "the log", and does it contain secrets such as registry tokens?**

These cheap checks on your side would settle most of the questions above:
- `depman ls --json >out 2>err`, then inspect each file.
- `timeout 5 depman sync </dev/null; echo $?`, run in a throwaway project.
- `depman install nonexistent-pkg --json >out 2>err; echo $?`

## Suggested remediation order

1. **Fix stdout (F2, F4).** Make stdout hold only the payload when `--json` is set, move every diagnostic and error to stderr, and drop the emoji from machine output.
2. **Remove the prompt hang (F1).** Never prompt when stdin is not a TTY; fail with `CONFIRMATION_REQUIRED` and exit `2` instead.
3. **Make update checks opt-in (F3),** and never run them in machine mode.
4. **Add structured errors (F4):** the `code`/`message`/`temporary` fields, a declared exit-code map, an `INTERNAL` fallback, and the log path as a field.
5. **Add `--machine` (F6),** then `depman schema` with `--fingerprint` (F5), then `--dry-run` and `--timeout-ms` on the mutating commands (F8).
6. **Document ambient state (F7),** add `--isolated` and `config show --resolved`, then fix the help text and command names (F10, F11).

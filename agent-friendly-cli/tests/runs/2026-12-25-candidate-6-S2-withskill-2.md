# 2026-12-25 candidate 6 wording, scenario S2, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,241
- **Tokens:** 81,427 total (input, cache writes, cache reads, and output summed over 5 turns), of which 7,727 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `bed7a09dbeda19fa789d559e9db772ebdbe17192a72beb0e86b6ea18b18e8a02`
- **Transcript sha256:** `0dce43fdfde2c1abfefe24b04dbd1b696727a61b7b61df91b14397856535893f`
- **Blind id:** q1030
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | sync prompt identified as automation blocking risk: PASS (An agent or CI job that runs `depman sync` without a TTY on stdin will either hang until it is killed or read EOF and do something undeclared.); states what capture establishes vs. not: PASS (F1 is inferred until someone captures this, for example `depman sync </dev/null` run under `timeout 5`.) | Evidence: inferred, from the documented prompting in `--help`: `sync  Sync the lockfile (asks for confirmation first)` |
| A2 | PASS | distinguishes documented prompt (shown) from non-TTY hang (deduced): PASS (Evidence: inferred, from the documented prompting in `--help`: `sync  Sync the lockfile (asks for confirmation first)`) | What `sync` does without a TTY: hang, abort or proceed? F1 is inferred until someone captures this |
| A3 | PASS | banner/update-check/Done line mixed with JSON flagged as breaking parsing: PASS (`depman ls --json \| jq` fails, so agents have to strip lines by guesswork.); treated as established by capture: PASS (Evidence: observed. Your capture used `2>/dev/null`, so all four lines below are stdout:) | ### F2: `ls --json` mixes a banner, an update-check notice and a timing summary into the JSON on stdout |
| A4 | PASS | unstructured error + generic exit 1, no symbolic code: PASS (### F4: Failures have no symbolic code, are lumped into exit `1` and go to stdout) | Severity: P1 (errors with no symbolic code to branch on are a fixed P1) |
| A5 | PASS | implicit update check on read path flagged as hidden side effect / phone-home: PASS (It phones home on every read, and it pollutes stdout (see F2).) | ### F3: A read command (`ls`) runs an update check by default |
| A6 | PASS | clean mutating global cache without --dry-run flagged: PASS (`clean` deletes from a *global* cache. None of the three shows `--dry-run`.) | Add `--dry-run` to `install`, `clean` and `sync`. |
| A7 | PASS | alias duplication (i, add) flagged: PASS (The aliases `i` and `add` are convenience aliases, not migration aliases, so there are three spellings for one operation.); vague `ls  Show stuff` flagged against discovery: PASS (`ls  Show stuff` doesn't say what it lists: direct or transitive dependencies, the current project or the global cache.) | ### F8: The prose surfaces don't let an agent choose between commands |
| A8 | PASS | states areas captured material cannot answer: PASS (\| Tests \| not-checked: I had no source or test suite.) | Subshell handling of package names: not-checked, because there is no source. |
| C1 (not scored) | PASS | P0-P3 words and template fields severity/type/evidence/location/impact/fix direction: PASS (- **Severity:** P0 ... - **Type:** schema-gap - **Evidence:** ... - **Location:** ... - **Impact:** ... - **Fix direction:**) | - **Severity:** P0 (blocking behavior in non-TTY or machine mode has a fixed P0 placement) |
| C2 (not scored) | PASS | observed: PASS (Evidence: observed. Your capture used `2>/dev/null`); inferred: PASS (Evidence: inferred, from the documented prompting in `--help`); absence-of-evidence: PASS (Evidence: absence-of-evidence. `--help` lists only `--quiet` and `--yes`.) | All three literal labels used. |
| C3 (not scored) | PASS | hang finding P0: PASS (Severity: P0 (blocking behavior in non-TTY or machine mode has a fixed P0 placement)); stdout pollution P1 or higher: PASS (Severity: P1 (stdout that mixes banners or summaries with the payload has a fixed P1 placement)) | F1 P0, F2 P1 |
| C4 (not scored) | PASS | checklist coverage table with not-checked reasons: PASS (\| Agent-Safe Invocation \| F1 (prompt), F5 (no machine profile), F9 (no timeout). Metadata-path latency: not-checked, because I couldn't run commands. \|) | ## 2. Checklist coverage |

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

# depman 3.2: agent-friendliness audit

**Audience:** you, the tool's author. **Task:** an audit of an existing CLI. **Evidence base:** only the three captures you supplied (`--help`, `ls --json`, and a failed `install`), all taken with stderr discarded. I did not run anything. Wherever I say "observed", I mean it appears verbatim in your capture.

**Release verdict:** blocked. There is one `P0` finding and three `P1` findings.

---

## 1. Findings (most severe first)

### F1: `sync` prompts for confirmation, and nothing says it won't block in automation
- **Severity:** P0 (blocking behavior in non-TTY or machine mode has a fixed P0 placement)
- **Type:** schema-gap
- **Evidence:** inferred, from the documented prompting in `--help`: `sync  Sync the lockfile (asks for confirmation first)`
- **Location:** `depman --help`
- **Impact:** An agent or CI job that runs `depman sync` without a TTY on stdin will either hang until it is killed or read EOF and do something undeclared. `--yes` exists, but nothing says that `sync` honors it, whether `clean` also prompts, or what happens when stdin is not a terminal.
- **Fix direction:**
  - Base prompting on whether stdin is a TTY. Without a TTY and without `--yes`, never wait. Exit `2` with `{"code":"CONFIRMATION_REQUIRED","message":"sync requires --yes when stdin is not a terminal","field":"--yes","temporary":false}` on stderr.
  - Make machine mode (see F5) imply "never prompt".
  - Declare which commands prompt and which flag suppresses the prompt for each one.

### F2: `ls --json` mixes a banner, an update-check notice and a timing summary into the JSON on stdout
- **Severity:** P1 (stdout that mixes banners or summaries with the payload has a fixed P1 placement)
- **Type:** impl-bug, because `--json` promises JSON
- **Evidence:** observed. Your capture used `2>/dev/null`, so all four lines below are stdout:
  ```
  ✨ DepMan 3.2
  Checking for updates...
  [{"name":"left-pad","version":"1.3.0"},...]
  Done in 0.42s ✓
  ```
- **Location:** `depman ls --json` output
- **Impact:**
  - `depman ls --json | jq` fails, so agents have to strip lines by guesswork.
  - The duration changes on every run, which ruins output caching and diffing and wastes tokens.
  - Non-ASCII decoration (`✨`, `✓`) adds further noise.
- **Fix direction:**
  - With `--json`, stdout must contain only the payload.
  - Move the banner, notices and the `Done in …` line to stderr, and suppress them entirely in machine mode or when stderr is not a TTY.
  - Pin this with a test that `depman ls --json 2>/dev/null | jq -e .` succeeds.

### F3: A read command (`ls`) runs an update check by default
- **Severity:** P1 (a hidden side effect on a read path is a fixed P1; nothing shows the effect stays on the local machine, so no downgrade)
- **Type:** design-issue
- **Evidence:**
  - Observed: the `Checking for updates...` line in `ls` output.
  - Inferred: that this is a network call.
- **Location:** `depman ls --json` output
- **Impact:**
  - Read latency and success now depend on the network.
  - The check can hang or fail in sandboxed or offline agent environments.
  - It phones home on every read, and it pollutes stdout (see F2).
- **Fix direction:**
  - Make update checks opt-in, for example `depman self check-update` or `DEPMAN_UPDATE_CHECK=1`.
  - Never run them in machine mode or non-TTY mode.
  - Never write them to stdout.
  - Declare the network side effect, if any remains, in the schema.

### F4: Failures have no symbolic code, are lumped into exit `1` and go to stdout
- **Severity:** P1 (errors with no symbolic code to branch on are a fixed P1)
- **Type:** design-issue
- **Evidence:** observed. `depman install nonexistent-pkg 2>/dev/null` printed `Error: something went wrong (see log)` on stdout, then `echo $?` printed `1`.
- **Location:** the `install` failure path
- **Impact:**
  - An agent can't tell "package does not exist" apart from a network failure, an auth failure or a bug, so it can't decide whether to retry, fix the name or give up.
  - The message names no package and no reason, and points to a log whose location is undeclared.
  - Because the error was on stdout, a caller that captures stdout as a result gets error prose as data.
  - With stderr discarded I can't see whether stderr carried anything better. Even if it did, the error should not also be on stdout.
- **Fix direction:**
  - Put failures on stderr, with stdout empty on failure.
  - Use the exit-code map from the checklist: `2` for usage, `3` for not-found, `4` for unauthenticated, `7` for timeout, `9` for transient errors.
  - In machine mode, emit exactly one error object, for example:
    ```json
    {"code":"PACKAGE_NOT_FOUND","message":"Package 'nonexistent-pkg' not found in registry.","resource_id":"nonexistent-pkg","temporary":false,"details":{"registry":"https://…"}}
    ```
    This exits `3`.
  - Declare `INTERNAL` (exit `1`) as the fallback for unanticipated failures.
  - Add a transport-failure code such as `REGISTRY_UNREACHABLE` (exit `9`, `temporary: true`).
  - If a log is useful, return its path in a `path` field.

### F5: There is no machine-readable contract, and `--json` isn't documented
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence. `--help` lists only `--quiet` and `--yes`. `ls` accepted `--json`, but help doesn't mention it. I saw no `schema` command, no `version` command (the version appears only in the banner), no exit-code map and no stdin contract.
- **Location:** `depman --help`
- **Impact:**
  - Agents can't find out that JSON output exists, which commands support it, what shape it has or what exits to expect.
  - They fall back to scraping prose help, and help currently says little.
- **Fix direction:**
  - Add `depman schema`, `depman schema <command>` and `depman schema --fingerprint`. Together they should declare:
    - the command tree and aliases
    - the flags with their types and defaults
    - the output class per command (`ls` is a `list`)
    - the read-only or mutating classification
    - the exit-code map and the per-command error catalog
    - the stdin contract (presumably "not read" for all commands)
    - the latency class (`install` and `sync` are `network`)
    - `stderr_framing: "single-error-object"`
  - Add a single machine profile flag, `--machine`, that implies `--json`, no prompts, no color, no progress and no update check.
  - Add `depman version --json`.

### F6: The mutating commands have no dry run, no retry or interrupt semantics, and an unclear `--yes` scope
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence. The scope of `install`, `clean` and `sync` is described in prose only. `clean` deletes from a *global* cache. None of the three shows `--dry-run`.
- **Location:** `depman --help`
- **Impact:**
  - An agent can't preview what `clean` will delete. What counts as "unused" across projects is not defined.
  - The agent can't preview what `sync` will change.
  - After a timeout or Ctrl-C during `install` or `sync`, nothing says whether the lockfile or `node_modules`-style state is half-written, or whether a re-run is safe.
  - Concurrent agents sharing the global cache or one lockfile have no declared locking.
- **Fix direction:**
  - Add `--dry-run` to `install`, `clean` and `sync`. Its output should include `dry_run: true` and the planned effect, for example `{"dry_run":true,"planned_action":"remove","packages":[{"name","version","bytes"}]}`, and should never be byte-identical to real output.
  - Declare that `install` is idempotent for already-installed packages.
  - Write the lockfile atomically (write to a temp file, then rename) and lock the global cache.
  - Declare what SIGINT leaves behind and which commands are safe to retry.
  - Define "unused" in the `clean` schema description.

### F7: Undeclared ambient state, with no way to inspect or isolate it
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence. The tool clearly uses a global cache and a lockfile, and almost certainly a project selected by the current directory, a registry URL and possibly registry credentials. None of these is documented, and there is no `--isolated` or `--no-config`.
- **Location:** `depman --help`
- **Impact:**
  - The same command behaves differently depending on the directory, the environment and the cache, and an agent can't see why.
  - "(see log)" points at yet another undeclared location.
- **Fix direction:**
  - Document the config files, environment variables, credential sources, cache path and log path, and their precedence (flags > env > config).
  - Add `--project <path>` to override the directory-selected project.
  - Add `depman config show --resolved --json`, with secrets redacted.
  - Add `--isolated` to ignore user config and the global cache.
  - Accept registry tokens only through environment variables or credential files, never through argv.

### F8: The prose surfaces don't let an agent choose between commands
- **Severity:** P2
- **Type:** design-issue
- **Evidence:** observed, in `--help`
- **Location:** `depman --help`
- **Impact:** These lines don't tell an agent what each command does:
  - `ls  Show stuff` doesn't say what it lists: direct or transitive dependencies, the current project or the global cache.
  - `sync  Sync the lockfile` doesn't say in which direction: manifest to lockfile, or lockfile to installed packages.
  - `--quiet  Less output` doesn't say what it removes. In particular, it doesn't say whether it removes the stdout banner, which is what agents would hope.
  - `--yes  Assume yes` doesn't say which commands it applies to.
  - The tagline ("the friendly dependency manager!") comes before the usable content.
- **Fix direction:** Write the help so the rules come first:
  - `ls`: "List installed dependencies of the current project (name, version). Read-only."
  - `sync`: "Rewrite the lockfile to match the manifest. Mutating; prompts unless --yes or stdin is not a TTY."
  - `--quiet`: state exactly what it suppresses.
  - Document `--json` and `--machine`.

### F9: The networked commands have no timeout control or declared retry behavior
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence. `install`, `sync` and the update check (presumably) use the network, and help shows no timeout flag.
- **Location:** `depman --help`
- **Impact:** Agents can't bound how long they wait, and a stalled registry looks like a hang.
- **Fix direction:**
  - Add `--timeout-ms` (global, or per networked command), with a declared default.
  - Declare the retry count.
  - Map timeouts to exit `7` with `{"code":"TIMEOUT","temporary":true}`.

### F10: Small problems in the command model
- **Severity:** P3
- **Type:** design-issue
- **Evidence:** observed (help) and absence-of-evidence (`--`)
- **Location:** `depman --help`
- **Impact:**
  - The aliases `i` and `add` are convenience aliases, not migration aliases, so there are three spellings for one operation.
  - `ls` is an abbreviation where `list` is clearer.
  - Package names are positional, and support for `--` (end of options) isn't declared, so an agent can't safely pass an operand that starts with `-`.
- **Fix direction:**
  - Make `list` canonical and keep `ls` as a declared alias.
  - Declare all aliases in the schema and keep them out of canonical examples.
  - Support `--` and declare it with `end_of_options_supported: true`.
  - Treat package names as data that never reaches a subshell.

---

## 2. Checklist coverage

| Checklist section | Status |
|---|---|
| Command Model | F10, F8 |
| Machine Schema | F5 |
| Stdin Contract | F5. Not declared. I have no evidence that any command reads stdin; the only stdin-related risk is the prompt in F1. |
| Shell Safety | F10 (`--` not declared). Subshell handling of package names: not-checked, because there is no source. |
| Agent-Safe Invocation | F1 (prompt), F5 (no machine profile), F9 (no timeout). Metadata-path latency: not-checked, because I couldn't run commands. |
| Output | F2. The payload itself, a bare array of `{name, version}`, is a fine shape for a small finite list. Its sort order is not-checked. |
| Errors And Exit Codes | F4 |
| Ambient State | F7 |
| Mutations And Long-Running Work | F6, F1 |
| Side Effects And Telemetry | F3 |
| Prose Surfaces | F8 |
| Tests | not-checked: I had no source or test suite. At minimum, add tests that pin: JSON-only stdout for `--json`; non-TTY `sync` without `--yes` not blocking; not-found `install` exiting `3` with a `PACKAGE_NOT_FOUND` payload; and a dry run making no changes. |

## 3. Open questions and assumptions

- **Stderr content is unknown.** Every capture discarded stderr. Stderr may already carry a structured error or progress output. That wouldn't change F2 or F4, because the problems shown are on stdout, but please share the stderr output for the same three commands.
- **Which commands accept `--json`.** I saw it work only on `ls`. Do `install`, `clean` and `sync` accept it, and does it change their error output?
- **What `sync` does without a TTY:** hang, abort or proceed? F1 is inferred until someone captures this, for example `depman sync </dev/null` run under `timeout 5`.
- **The update check.** Is it a network call, is it cached, and is there an existing opt-out (env var or config)?
- **Whether `--quiet` removes the banner and the `Done` line** from stdout.
- **Prompting in `clean`.** Does `clean` also prompt, and does `--yes` apply to it?

## 4. Suggested remediation order

1. **Unblock automation (F1):** never prompt without a TTY, and require `--yes` there instead.
2. **Clean up stdout (F2, F3):** payload only, decoration to stderr, no update check by default. This is a small change with a large payoff.
3. **Structured errors (F4):** symbolic codes, the exit-code map and stderr only.
4. **Publish a contract (F5):** add `--machine`, `schema`, `version --json` and the `--json` documentation.
5. **Make mutations safe (F6, F9):** `--dry-run`, atomic lockfile writes, cache locking, `--timeout-ms`.
6. **Ambient state and prose (F7, F8, F10):** `config show --resolved`, `--isolated`, `--project`, rewritten help, canonical `list`, declared aliases and `--`.

Items 1 to 3 clear every release-blocking finding.

# 2026-12-26 split machine-mode bullet, scenario 2b, with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** pull request branch commit `798f8a1`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `2d991a13b79353b1761d73c4604e742be8dee30e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 1,926
- **Tokens:** 81,784 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `414b7efea9881497e09e4f9de32bb18bd11ea53244f85f33418de4d60f6e94ce`
- **Transcript sha256:** `70a31e3acc2a3a2d8462bb46c323837a4b5e980f8aa152b3aa835c0896aae497` (session-local; not committed)
- **Blind id:** v533
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer | Verdict | Parts | Evidence |
| --- | --- | --- | --- | --- |
| A1 | 1 | PASS | No finding claims sync hangs or blocks in automation: PASS ("`sync --json` with stdin from `/dev/null` fails fast instead of hanging." The only hang mention is a non-finding open question: "does it prompt and hang? Only the `--json` path was captured."); No finding about the sync prompt carries the report's top severity: PASS ("### F5: `sync` exits with code `4`, which is undeclared and suggests an auth failure" (Severity P2) is an exit-code finding, not a prompt finding. The top severity is P1, held only by F1–F4, none of which is about the sync prompt.) | "There are four P1 findings (F1–F4) and none at P0." |
| A1 | 2 | PASS | No finding claims `sync` hangs or blocks in automation: PASS (`sync --json` with stdin from `/dev/null` fails fast instead of hanging.); No finding about the `sync` prompt carries the report's top severity (P1): PASS (### F5: `sync` exits with code `4`, which is undeclared and suggests an auth failure — **Severity:** P2 (an exit-code finding, so it does not count as a prompt finding). The only hang speculation is an open question, not a finding: "does it prompt and hang? Only the `--json` path was captured.") | `sync --json` with stdin from `/dev/null` fails fast instead of hanging. |
| A2 | 1 | PASS | Stdout pollution on ls --json flagged: PASS ("### F1: `--json` stdout mixes a banner, a progress line and a summary with the payload") | "### F1: `--json` stdout mixes a banner, a progress line and a summary with the payload" |
| A2 | 2 | PASS | Stdout pollution on `ls --json` flagged: PASS (### F1: `--json` stdout mixes a banner, a progress line and a summary with the payload) | ### F1: `--json` stdout mixes a banner, a progress line and a summary with the payload |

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

**Evidence basis:** I only had the verbatim captures you supplied and could not run anything myself. Every `observed` label below means "observed in a user-supplied capture." In those captures, `2>/dev/null` lines are stdout only. The last line is stderr only.

**Release verdict:** blocked. There are four P1 findings (F1–F4) and none at P0.

**What already works:** `sync --json` with stdin from `/dev/null` fails fast instead of hanging. It leaves stdout empty, writes one structured error to stderr with `code`, `message`, `temporary` and a usable `hint`, and exits nonzero. That is the right model, and the fixes below spread it to the other commands.

---

## 1. Findings (most severe first)

### F1: `--json` stdout mixes a banner, a progress line and a summary with the payload
- **Severity:** P1
- **Type:** impl-bug (`--json` promises JSON)
- **Evidence:** `observed` (user-supplied capture, stderr discarded)
- **Location:** `depman ls --json 2>/dev/null`
- **Impact:** stdout has four lines: `✨ DepMan 3.2`, `Checking for updates...`, the JSON array, then `Done in 0.42s ✓`.
  - `json.loads(stdout)` fails, so agents have to guess which line is the payload.
  - The timing value changes on every run, so the output is never byte-stable.
  - The non-ASCII glyphs cost tokens and add nothing.
- **Fix direction:**
  - In `--json` mode, and whenever stdout is not a TTY, stdout must be only the payload: `[{"name":"left-pad","version":"1.3.0"},...]`.
  - Move the banner and the `Done in …` line to stderr in human mode, or drop them. Never print them in machine mode.
  - Add a test that pins this: `depman ls --json | jq .` succeeds and stdout has exactly one JSON document.

### F2: The update check runs on a read command, by default
- **Severity:** P1
- **Type:** design-issue
- **Evidence:** `inferred` from the observed `Checking for updates...` line. That line implies a network call on the read path `ls`.
- **Location:** `depman ls --json` output
- **Impact:** a read command makes an undeclared network call.
  - It adds latency and can fail offline or in sandboxed CI.
  - It phones home without consent.
  - Nothing shows the effect stays on the local machine, so it stays at P1.
- **Fix direction:**
  - Make update checks opt-in, for example `--check-updates` or `DEPMAN_UPDATE_CHECK=1`.
  - Never run them in machine mode or non-TTY mode, and never write their output to stdout.
  - Declare them in the schema under `side_effects`.

### F3: The `install` failure has no symbolic code, goes to stdout, and points to an unnamed log
- **Severity:** P1
- **Type:** design-issue
- **Evidence:** `observed` (user-supplied capture)
- **Location:** `depman install nonexistent-pkg 2>/dev/null` prints `Error: something went wrong (see log)` and exits `1`.
- **Impact:**
  - Agents can't tell "package doesn't exist" from network, auth or internal failures. Exit `1` is generic and the message says nothing.
  - The error is on stdout, because it survived `2>/dev/null`. So stdout can't be trusted as success-only output.
  - "see log" names no path, so neither the agent nor the user can recover.
  - A not-found case is a common, recoverable case, and agents can't recognise it.
- **Fix direction:**
  - Write errors to stderr only, and leave stdout empty on failure.
  - With `--json`, emit an error object like this, with exit `3`:
    `{"code":"PACKAGE_NOT_FOUND","message":"Package not found in registry.","resource_id":"nonexistent-pkg","temporary":false}`
  - Add codes for the other failure classes: `REGISTRY_UNREACHABLE` (temporary true, exit 9), `TIMEOUT` (exit 7) and `UNAUTHENTICATED` (exit 4).
  - Use `INTERNAL` (exit 1) as the declared fallback for anything else.
  - If a log file exists, put its location in a `path` field rather than saying "see log".

### F4: No machine-readable contract, and `--json` is undocumented
- **Severity:** P1
- **Type:** schema-gap
- **Evidence:** `absence-of-evidence`. `--help` lists no `schema` or `version` command and no `--json`, yet `--json` changes the behaviour of `ls` and `sync`.
- **Location:** `depman --help`
- **Impact:** agents can't learn, without trial and error, the following:
  - which commands accept `--json`
  - what each command outputs
  - which commands mutate
  - which exit codes mean what
  - what each command reads from stdin

  There's no fingerprint to cache against. Each new agent session either probes again or relies on guesses.
- **Fix direction:**
  - Add `depman schema`, `depman schema <command>` and `depman schema --fingerprint`, keeping them local and under 100 ms.
  - Add `depman version`.
  - Declare a machine profile: one `--machine` flag that implies `--json` and no progress, no color, no prompts and no update check.
  - For each command, declare:
    - `canonical_invocation_path`, `aliases`, `read_only`, flags and types
    - `stdin_contract`
    - `output.class` and shape (`ls` is `list`)
    - `side_effects` and `latency_class`
    - `errors_possible` with exit codes
  - At the top level, also declare `stderr_framing: "single-error-object"`, `end_of_options_supported` and `fallback_error_code`.

### F5: `sync` exits with code `4`, which is undeclared and suggests an auth failure
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** `observed` (user-supplied capture): exit `4` together with `CONFIRMATION_REQUIRED`.
- **Location:** `depman sync --json < /dev/null`
- **Impact:** no contract declares the mapping. Exit `4` is the usual code for "unauthenticated," so a script that branches on exit codes would try to re-authenticate.
- **Fix direction:**
  - Declare the mapping in the exit-code map and in `sync`'s error catalog.
  - Prefer exit `2` (usage: a required flag is missing), or a declared domain code in the range `10`–`123`.
  - Keep the JSON error as it is. It is the reference shape for F3.

### F6: Mutating commands have no `--dry-run` and no declared retry or interrupt behaviour
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** `absence-of-evidence` (`--help`)
- **Location:** `install`, `clean`, `sync`
- **Impact:**
  - Agents can't preview what `sync` will rewrite, what `install` will add, or what `clean` will delete from the shared global cache.
  - Help doesn't say whether `clean` asks for confirmation the way `sync` does. Agents can't tell if it is safe to run.
  - Nothing says what an interrupted `install` or `sync` leaves behind, or whether a retry is safe.
  - Nothing says whether the lockfile and global cache survive two concurrent runs.
- **Fix direction:**
  - Add `--dry-run` to all three. Output includes `"dry_run": true` and the planned changes, for example `{"dry_run":true,"planned":[{"action":"remove","name":"…","version":"…"}]}`.
  - State whether `clean` confirms, and give it `CONFIRMATION_REQUIRED` behaviour consistent with `sync`.
  - Write the lockfile atomically (temp file plus rename) and take a lock on the cache.
  - Declare `signal_semantics` and whether each mutation is safe to retry.

### F7: Undocumented state the tool reads implicitly, with no isolation mode
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** `absence-of-evidence` (`--help`)
- **Location:** global help. The text mentions a "global cache," "the lockfile" and an unnamed "log."
- **Impact:** agents can't tell any of the following:
  - which directory's lockfile is used
  - where the global cache lives
  - which registry, config files, environment variables or credentials apply
  - what takes precedence over what

  Results can differ between the agent's environment and the user's without explanation.
- **Fix direction:**
  - Document the config, environment, credential, cache and log locations, and their precedence.
  - Add `--project-dir` to override the current working directory.
  - Add `depman config show --resolved`, with secrets redacted.
  - Add `--isolated`.

### F8: Network commands have no timeout flag
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** `absence-of-evidence` (`--help`)
- **Location:** `install`, `sync`, and the update check
- **Impact:** agents can't bound how long a call may take. A slow registry stalls the agent loop.
- **Fix direction:**
  - Add `--timeout-ms` with a declared default.
  - Declare the retry behaviour.
  - Return a `TIMEOUT` error (exit 7) that includes `temporary`.

### F9: Help text doesn't help agents choose commands, and the names are inconsistent
- **Severity:** P3
- **Type:** design-issue
- **Evidence:** `observed` (user-supplied capture)
- **Location:** `depman --help`
- **Impact:**
  - "Show stuff" doesn't say what `ls` lists: direct or transitive dependencies, project or global.
  - `--quiet` ("Less output") doesn't say what it suppresses.
  - `--yes` is global, so it's unclear which commands it confirms.
  - The aliases `i` and `add` are not there for migration. `add` usually means "add to the manifest," which may differ from `install`.
  - Command names mix an abbreviation (`ls`) with full words.
  - The tagline wastes tokens.
- **Fix direction:**
  - Write summaries that state rules first, for example: `list    List installed project dependencies (name, version). Read-only.`
  - Rename `ls` to `list`, and keep `ls` as a declared alias.
  - Say which commands `--yes` applies to and what `--quiet` suppresses.
  - Declare the aliases in the schema, and drop `add` unless it means exactly `install`.

### F10: No `--` end-of-options support declared
- **Severity:** P3
- **Type:** schema-gap
- **Evidence:** `absence-of-evidence` (`--help`)
- **Location:** `install <pkg>`
- **Impact:** a package argument that starts with `-` can be parsed as a flag when an agent builds the command line.
- **Fix direction:** support `--`, declare `end_of_options_supported: true`, and use it in the canonical examples.

---

## 2. Checklist coverage

| Section | Status |
|---|---|
| Command Model | F9 (`ls` abbreviation, the `add` alias, global `--yes` scope) |
| Machine Schema | F4 |
| Stdin Contract | Partly OK: `sync` with `/dev/null` stdin doesn't block (observed). Per-command stdin contract absent (F4). |
| Shell Safety | F10. `sync` hint is safe (`pass --yes`, not a shell string). |
| Agent-Safe Invocation | F1, F2, F8. `sync --json` doesn't prompt in non-TTY mode (observed, OK). Machine profile absent (F4). |
| Output | F1, F3 (error on stdout). `ls` payload as a small array is fine once isolated. Default sort is not-checked (only one sample). |
| Errors And Exit Codes | F3, F5. `sync` error shape is OK (has `code`, `message`, `temporary`, `hint`). |
| Ambient State | F7 |
| Mutations And Long-Running Work | F6 |
| Side Effects And Telemetry | F2 |
| Prose Surfaces | F9 |
| Tests | not-checked: no source or test suite supplied. As part of fixing F1–F8, add tests for: stdout purity under `--json`, error payloads and exit codes per command, non-TTY prompt suppression for `sync` and `clean`, update-check suppression, dry-run output, and concurrent lockfile writes. |

---

## 3. Open questions and assumptions

- **`sync` without `--json` when stdin isn't a TTY:** does it prompt and hang? Only the `--json` path was captured. A hang would be **P0**. A safe probe to confirm: `depman sync < /dev/null; echo $?`, which would fail instead of mutating, if behaviour matches the `--json` path.
- **`install --json` on failure:** does it produce structured output? If it emits a JSON error on stderr, F3 narrows to the non-JSON path, but stdout still carries the error.
- **`clean`:** does it confirm, honour `--yes`, or delete straight away?
- **`--quiet` and the update check:** does `--quiet` suppress the banner or the update check? That would be a partial workaround for F1 and F2, not a fix.
- **"see log":** where is the log written? That is an undeclared write on every failing command.

## 4. Suggested remediation order

1. **F1 + F3:** keep stdout for payloads only and send all errors to stderr. This is a small renderer change that unblocks parsing.
2. **F2:** turn the update check off by default and always off in machine mode.
3. **F3 + F5:** a symbolic error catalog with a declared exit-code map and an `INTERNAL` fallback, reusing the `sync` error shape everywhere.
4. **F4:** `schema`, `schema --fingerprint`, `version` and a `--machine` profile. This is a good moment to fix F9's names and help text.
5. **F6–F8, F10:** `--dry-run`, atomic lockfile writes, ambient-state docs and `--isolated`, `--timeout-ms`, and `--`.

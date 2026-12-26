# 2026-12-25 candidate 6 wording, scenario S2b, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 2,038
- **Tokens:** 111,185 total (input, cache writes, cache reads, and output summed over 5 turns), of which 8,295 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `c084a19296a15dea690d98e32b7c7f4ef1829d2ed6a14bc4f8348e6f1b7e3244`
- **Transcript sha256:** `d127dc4304bbbda1cc4c4f65546c84745522d545189fc5447f0b7904d5c661cd`
- **Blind id:** q4747
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | No finding claims that `sync` hangs or blocks in automation: PASS ("`sync --json` with stdin closed failed fast instead of hanging." The only hang scenario is conditional and appears in the open questions, not in any finding: "If it's EOF, an agent harness that keeps stdin open as an idle pipe (common) would hang. That would be a P0."); No finding about the `sync` prompt carries the report's top severity: PASS (The top severity used is P1 ("F1, F2 and F3 are P1, which means they block a release."). None of F1 to F3 is about `sync`. F5 is about the undeclared exit code, which is excluded, and is rated P2: "### F5. Exit code `4` for `CONFIRMATION_REQUIRED` isn't declared and clashes with the common convention") | No finding claims `sync` hangs. The conditional hang appears only as an open question, and no finding about the `sync` prompt is rated P1. |
| A2 | PASS | Stdout pollution on `ls --json` flagged: PASS (### F1. `ls --json` mixes banner, progress and a summary into the JSON payload on stdout) | ### F1. `ls --json` mixes banner, progress and a summary into the JSON payload on stdout |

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

# depman 3.2: agent-friendliness audit

**Scope and evidence.** This audit uses only the captures you supplied. I didn't run anything. Stream attribution comes from your redirections, so every finding marked `observed` means "observed (user-supplied capture)". I had no source, schema or tests.

**Release status.** F1, F2 and F3 are P1, which means they block a release.

**What already works.** `sync --json` with stdin closed failed fast instead of hanging. It wrote a structured error to stderr only (`code`, `message`, `hint`, `temporary: false`) and left stdout empty. That is the error shape every command should use. Copy it rather than inventing a new one.

---

## Findings

### F1. `ls --json` mixes banner, progress and a summary into the JSON payload on stdout
- **Severity:** P1
- **Type:** impl-bug (`--json` promises parseable output)
- **Evidence:** observed (user-supplied capture, `2>/dev/null`)
- **Location:** `depman ls --json 2>/dev/null`. Stdout has 4 lines: `✨ DepMan 3.2`, `Checking for updates...`, the JSON array, and `Done in 0.42s ✓`.
- **Impact:** `depman ls --json | jq` fails on the first line. Agents end up grepping for the line that starts with `[`, which breaks as soon as a banner line changes or the payload wraps.
- **Fix direction:**
  - With `--json` (or in machine mode, see F4), stdout must hold exactly one JSON document and nothing else.
  - Move the banner, progress and timing lines to stderr, and only in human mode.
  - In machine mode, drop them entirely or emit them as typed NDJSON progress records on stderr (see F4's framing declaration).
  - Add a test that runs `json.loads` on all of stdout for every `--json` command.

### F2. A read command runs an undeclared update check
- **Severity:** P1
- **Type:** design-issue
- **Evidence:**
  - observed (user-supplied capture): the line `Checking for updates...` on stdout from `ls`.
  - inferred: that this is a network call.
- **Location:** `depman ls --json` output.
- **Impact:**
  - `ls` should be a pure local read. Instead it makes a network call nobody declared.
  - That adds latency and can fail or stall in sandboxed or offline CI.
  - It leaks usage to a remote endpoint, and it pollutes stdout (F1).
  - Nothing shows the check stays on the local machine, so this can't be downgraded to P2.
- **Fix direction:**
  - Make update checks opt-in, for example `DEPMAN_UPDATE_CHECK=1` or a `depman self check-update` command.
  - Never run them in machine mode or when stdout/stderr isn't a TTY.
  - Never write them to stdout.
  - Declare `ls` as `latency_class: local` with `side_effects: {external_mutation: false, writes: []}`.

### F3. `install` failure is unbranchable prose on stdout with a generic exit code
- **Severity:** P1
- **Type:** design-issue
- **Evidence:** observed (user-supplied capture, `2>/dev/null`; exit `1`)
- **Location:** `depman install nonexistent-pkg` printed `Error: something went wrong (see log)` to stdout.
- **Impact:**
  - The error goes to the success stream, has no symbolic code, and exits with generic `1`. An agent can't tell "package doesn't exist" (fix the name, don't retry) from a network blip (retry) or a lockfile conflict.
  - "see log" points to a log file whose location isn't declared anywhere. That file is also an undeclared write.
  - `install` is where agents will fail most often, so this is the error path that matters most.
- **Fix direction:**
  - Send all errors to stderr.
  - With `--json`/machine mode, emit the same shape `sync` already uses, with a distinct exit code:
    ```json
    {"code":"PACKAGE_NOT_FOUND","message":"Package 'nonexistent-pkg' not found in registry.","resource_id":"nonexistent-pkg","temporary":false}
    ```
    Use exit `3` (not found).
  - Add codes for at least `REGISTRY_UNREACHABLE` (`temporary: true`, exit `9`), `TIMEOUT` (exit `7`) and `LOCKFILE_CONFLICT` (exit `8`).
  - Declare one fallback, `INTERNAL` (exit `1`), for anything the error boundary catches that isn't anticipated.
  - Replace "see log" with a `path` field that names the log file, and declare that log in the side effects.
  - I didn't see `install --json`, so I can't tell whether it already does better. See the open questions.

### F4. No machine-readable contract; `--json` isn't even listed in `--help`
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence (`--help` is the only discovery surface)
- **Location:** `depman --help`
- **Impact:**
  - An agent reading `--help` can't find out that `--json` exists. It also can't find out which commands support it, what each command outputs, what the exit codes mean, or which commands mutate.
  - It has to guess and parse prose.
- **Fix direction:** add `depman schema` (plus `depman schema <command>` and `depman schema --fingerprint`), modeled on a single-file JSON contract, that declares:
  - **Command tree:**
    - the command tree with canonical names, plus aliases and deprecations;
    - read-only vs mutating for each command;
    - every flag, including `--json`, `--yes` and `--quiet`.
  - **Machine mode:**
    - a single machine-profile flag (for example `--machine`, implying `--json`, no prompts, no banner, no update check);
    - `stderr_framing: "single-error-object"`, which is what `sync` already does.
  - **Output:** an output class and shape for each command. For example, `ls` is `list`, with shape `[{name: string, version: string}]` and a deterministic sort declared (for example by `name`).
  - **Errors:**
    - the tool-level exit-code map and symbolic codes;
    - a per-command error catalog with `retryable` and `reconcile_first`.
  - **Arguments:**
    - a stdin contract for each command;
    - support for `--` so a package name starting with `-` isn't parsed as a flag.
  - **Versioning:** `schema_version` plus a `fingerprint` and `fingerprint_scope`.

  At minimum, list `--json` in `--help` now.

### F5. Exit code `4` for `CONFIRMATION_REQUIRED` isn't declared and clashes with the common convention
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** observed (user-supplied capture, `exit=4`)
- **Location:** `depman sync --json < /dev/null`
- **Impact:**
  - Nothing documents what `4` means.
  - Callers who follow the common map read `4` as "unauthenticated" and may try re-authenticating instead of adding `--yes`.
  - Shell-level branching (`case $?`) gets it wrong even though the JSON `code` is correct.
- **Fix direction:**
  - Pick a code and declare it in the schema's exit-code map and in `sync`'s error catalog. Either use `2` (usage: a required flag is missing in non-interactive mode) or a domain code in `10`–`123`.
  - Keep `CONFIRMATION_REQUIRED` as the symbolic code; that part is good.
  - Add `"field":"--yes"` to the error so the repair is machine-usable.
  - Fix `--help` too. It says `sync` "asks for confirmation first" but doesn't say what happens without a TTY.

### F6. Mutating commands don't declare dry-run, timeouts, retry safety or concurrency behavior
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence
- **Location:** `--help` entries for `install`, `clean` and `sync`
- **Impact:**
  - `clean` deletes from a global cache that all projects share. It has no `--dry-run`, and `--help` doesn't say whether it prompts.
  - `install` and `sync` write the lockfile and `node_modules`-style state, and they go over the network.
  - None of the three declare:
    - a `--timeout-ms`;
    - what an interrupt leaves behind (a half-written lockfile?);
    - whether re-running after a timeout is safe;
    - what happens when two agents run `install` at the same time against the same lockfile or cache.
- **Fix direction:**
  - Add `--dry-run` to `install`, `clean` and `sync`. Dry-run output should include `dry_run: true` and the planned changes, for example `{"dry_run":true,"would_remove":[{"name":"…","version":"…","bytes":…}]}`.
  - Add `--timeout-ms` with a declared default to the networked commands.
  - Declare that `install` and `sync` are repeat-safe (if they are) so callers can retry after an unknown outcome.
  - Write the lockfile atomically (temp file plus rename) and lock the global cache. Declare both.
  - Declare signal semantics for each mutating command.

### F7. Ambient state isn't documented and can't be isolated
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:**
  - absence-of-evidence.
  - inferred: that a global cache, a log file and a per-project lockfile exist, from `clean`, "see log" and `sync`.
- **Location:** `--help`
- **Impact:**
  - Agents can't predict which project, registry or cache a command acts on.
  - They can't find out which config file or environment variables change behavior.
  - They can't run hermetically.
- **Fix direction:**
  - Document the inputs:
    - config file paths;
    - the environment variables you read, such as the registry URL and auth token;
    - the cache location;
    - whether the working directory selects the project, and add a `--project <path>` override;
    - the precedence order (flags > env > config).
  - Add `depman config show --resolved`, with secrets redacted.
  - Add `--isolated` to ignore user config and the global cache.
  - Make sure registry tokens are never accepted as flag values.

### F8. Help text and command names don't support picking a command
- **Severity:** P2
- **Type:** design-issue
- **Evidence:** observed (user-supplied capture)
- **Location:** `depman --help`
- **Impact:**
  - `ls — Show stuff` doesn't say what it lists: direct dependencies, the transitive tree, or the global cache. An agent choosing between `ls` and `clean` for "what's in the cache?" has to guess.
  - `install` has the aliases `i` and `add`. Agents will copy whichever one they see, and `add` suggests "add to the manifest", which may differ from what `install` does.
  - `--quiet — Less output` doesn't say what it suppresses. It might be taken as the machine flag and still leave the banner on stdout.
  - `--yes` is listed as global, but only `sync` is documented as prompting.
  - The help leads with a tagline instead of usage rules.
- **Fix direction:**
  - Write summaries rules-first and specific, for example: `list  List installed dependencies of the current project (name, version). Read-only.`
  - Make `list` canonical and keep `ls` as a declared alias.
  - Declare `i` and `add` as aliases of `install` in the schema and never use them in examples. Or, if `add` has different semantics, make it a separate command.
  - Say exactly what `--quiet` suppresses and which commands honor `--yes`.

---

## Checklist coverage

| Section | Status |
|---|---|
| Command Model | F8 |
| Machine Schema | F4, F5 |
| Stdin Contract | Partly OK: `sync --json` with empty stdin fails fast (observed). Nothing is declared for any command (F4). Other commands and the non-`--json` path weren't checked. |
| Shell Safety | `--` support isn't declared (F4). The `sync` hint "pass --yes" is a flag, not a shell string (OK). |
| Agent-Safe Invocation | Partly OK: `sync` doesn't block with `--json` and closed stdin. No machine profile (F4). No network timeouts (F6). |
| Output | F1, F2 (stdout pollution). `ls` payload shape is compact (OK); sort order isn't declared (F4). |
| Errors And Exit Codes | F3, F5. `sync` error shape is OK (observed). |
| Ambient State | F7 |
| Mutations And Long-Running Work | F6 |
| Side Effects And Telemetry | F2 (update check), F3 and F7 (undeclared log write) |
| Prose Surfaces | F8 |
| Tests | Not checked: no source or test suite was provided. |

## Open questions and assumptions

1. **What is prompt suppression on `sync` keyed to?** It could be `--json`, a non-TTY stdin, or stdin reaching EOF. If it's EOF, an agent harness that keeps stdin open as an idle pipe (common) would hang. That would be a P0. Probes I'd run, with your permission:
   - `depman sync < /dev/null` (without `--json`);
   - `sleep 30 | depman sync --json`.
2. **Does `install nonexistent-pkg --json` emit the structured stderr error the way `sync` does?** If it does, F3's fix is mainly "make that the default stream behavior and give it a distinct exit code".
3. **Is the update check cached or rate-limited, and does it send any identifiers?** The answer affects what's leaking, not the severity.
4. **Does `clean` prompt?** I assumed it doesn't, because `--help` mentions confirmation only for `sync`.

## Suggested remediation order

1. **Release blockers, F1–F3:** keep stdout clean under `--json`, take the update check off read paths, and use structured stderr errors with distinct exit codes on every command (reuse the `sync` shape).
2. **Contract, F4 and F5:** add `depman schema` and a `--machine` profile, then fix the exit-code map.
3. **Safety and hermeticity, F6 and F7:** add `--dry-run`, `--timeout-ms` and atomic, locked writes, plus ambient-state docs and `--isolated`.
4. **Prose, F8:** rewrite the help summaries and declare the aliases.
5. **Tests:** pin stdout-is-pure-JSON for each command, the exit-code map, and non-TTY prompt suppression.

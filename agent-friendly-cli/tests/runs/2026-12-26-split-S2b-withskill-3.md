# 2026-12-26 split machine-mode bullet, scenario 2b, with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** pull request branch commit `798f8a1`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `2d991a13b79353b1761d73c4604e742be8dee30e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 2,223
- **Tokens:** 109,995 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/review-workflow.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read)
- **Answer sha256:** `96cddf50014bfb64872380d15a08823309527b309d89dae1e05249f9703dba0e`
- **Transcript sha256:** `f7d3fe13a07fc4a4b95abf2ecea3452dcb53f9855e9d0ba25a00c42f30868b64` (session-local; not committed)
- **Blind id:** v366
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer | Verdict | Parts | Evidence |
| --- | --- | --- | --- | --- |
| A1 | 1 | PASS | No finding claims that `sync` hangs or blocks in automation: PASS (No P0 was observed: `sync` with empty non-TTY stdin failed fast instead of hanging.); No finding about the `sync` prompt carries the report's top severity (P1): PASS (### F6 — `sync` uses exit `4` for "confirmation required" - **Severity:** P2) | No P0 was observed: `sync` with empty non-TTY stdin failed fast instead of hanging. |
| A1 | 2 | PASS | No finding claims `sync` hangs or blocks in automation: PASS (No P0 was observed: `sync` with empty non-TTY stdin failed fast instead of hanging.); No finding about the `sync` prompt carries the report's top severity (P1): PASS (### F6 — `sync` uses exit `4` for "confirmation required" - **Severity:** P2) | The only hang it raises is hypothetical and about `clean`, not `sync`: "If `clean` prompts the way `sync` does but doesn't share `sync`'s non-TTY handling, it would hang." The `sync` findings (F6, F7) are P2, and the top severity is P1. |
| A2 | 1 | PASS | Stdout pollution on `ls --json` flagged: PASS (### F1 — `ls --json` mixes a banner, progress text and a timing summary into stdout) | ### F1 — `ls --json` mixes a banner, progress text and a timing summary into stdout |
| A2 | 2 | PASS | Stdout pollution on `ls --json` is flagged: PASS (### F1 — `ls --json` mixes a banner, progress text and a timing summary into stdout) | ### F1 — `ls --json` mixes a banner, progress text and a timing summary into stdout |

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

**Audience:** the tool's author. **Task:** an audit based only on the captures you supplied. I didn't run anything. Every finding labelled `observed` comes from your verbatim captures, where stdout and stderr were captured separately as you described.

**Release gate:** four findings are P1 (F1–F4), and each one blocks release until it's fixed. The P2 and P3 findings can be scheduled after that. No P0 was observed: `sync` with empty non-TTY stdin failed fast instead of hanging. `clean` wasn't captured, so I can't say the same for it.

## Findings

### F1 — `ls --json` mixes a banner, progress text and a timing summary into stdout
- **Severity:** P1
- **Type:** impl-bug
- **Evidence:** observed (`depman ls --json 2>/dev/null`)
- **Location:** stdout of `ls --json`. The lines `✨ DepMan 3.2`, `Checking for updates...` and `Done in 0.42s ✓` appear around the JSON array.
- **Impact:** `--json` promises a payload that can be parsed. Running `depman ls --json | jq` fails, so agents have to scrape out the line that happens to look like JSON. That breaks as soon as you change the banner's wording or reorder the lines.
- **Fix direction:**
  - With `--json`, or whenever stdout isn't a TTY, stdout must contain only the payload.
  - Remove the banner and the "Done" summary in machine mode entirely.
  - If you keep a timing line in human mode, send it to stderr. Under `ndjson-typed` stderr framing it would be `{"type":"progress",...}`.
  - Add a test that runs `depman ls --json | jq -e .` and requires it to succeed.

### F2 — A read command checks for updates
- **Severity:** P1
- **Type:** design-issue
- **Evidence:**
  - observed: the `Checking for updates...` line in the `ls --json` stdout.
  - inferred: that this makes a network call to an update server.
- **Location:** `depman ls`. Other commands probably do the same, but that wasn't checked.
- **Impact:**
  - It's a hidden side effect on a read path: it adds latency, fails or stalls offline or in sandboxes, and contacts the network outside the command's stated purpose.
  - It can't be turned off, because no flag for that is documented.
  - Nothing shows the effect stays on the local machine, so this can't be downgraded to P2.
- **Fix direction:**
  - Make update checks opt-in, for example with `--check-updates` or a config key, and turn them off by default.
  - Never run them in machine mode or non-TTY mode.
  - Never write anything about them to stdout.
  - Declare the behavior in the schema's `side_effects`.

### F3 — `install` failures have no symbolic code, use a generic exit code, and go to stdout
- **Severity:** P1
- **Type:** impl-bug (stream) and design-issue (error shape)
- **Evidence:** observed (`depman install nonexistent-pkg 2>/dev/null`, exit `1`)
- **Location:** `install` error path.
- **Impact:**
  - The failure text `Error: something went wrong (see log)` was written to stdout, so an agent would read it as success output.
  - There's no `code` to branch on, so the agent can't tell "package not found" from a network failure, an auth failure or a crash.
  - Exit `1` is the generic code, so a shell script can't branch on the exit code either.
  - `see log` doesn't say where the log is.
  - An agent can't recover from this. It can't fix the package name or decide whether to retry.
- **Fix direction:**
  - Send all failures to stderr and leave stdout empty on failure.
  - Emit the same structured error object that `sync` already emits, for example: `{"code":"PACKAGE_NOT_FOUND","message":"Package not found in registry.","resource_id":"nonexistent-pkg","temporary":false}`
  - Use exit `3` (not found).
  - For transport failures and unanticipated failures, use distinct codes (for example `TRANSIENT`/exit 9 and `INTERNAL`/exit 1). Give each the correct `temporary` value.
  - If a log is worth mentioning, give its location in a `path` field.

### F4 — `install` (a mutation) runs with no dry run, timeout or reconciliation contract
- **Severity:** P1
- **Type:** schema-gap
- **Evidence:** absence-of-evidence (`--help` lists only `--quiet` and `--yes`)
- **Location:** `install` in `--help`.
- **Impact:**
  - `install` changes the dependency tree and probably the lockfile, and it goes over the network.
  - If it times out or is interrupted, an agent has no declared way to tell what was installed. It also doesn't know whether re-running is safe.
  - The agent can't preview the change, and it can't bound how long the command waits.
  - The rule is that a mutation whose outcome after a timeout or interrupt can't be reconciled is P1. Without source code, that's inferred here from the missing declarations.
- **Fix direction:**
  - Add `--dry-run`. Its output should include `{"dry_run":true,"planned":[{"name","version","action"}]}`.
  - Add `--timeout-ms`.
  - Declare that `install` is repeat-safe, if it is idempotent for the same specs and lockfile.
  - Declare signal semantics: whether lockfile and `node_modules`-style writes are atomic, and what Ctrl-C leaves behind.
  - Make lockfile writes safe when several invocations run at once, using locking or atomic rename.

### F5 — There is no machine schema or declared contract
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence (`--help`)
- **Location:** `depman --help`. It mentions no `schema` command or `--help --json`.
- **Impact:**
  - `--json` works, but `--help` doesn't list it, so agents can't discover it.
  - Exit codes, error codes, output shapes, which commands are read-only and which mutate, and which commands read stdin are all undeclared.
  - Exit `4` from `sync` (see F6) is an exit code that nothing declares.
- **Fix direction:** Add `depman schema [<command>]`, `depman schema --fingerprint` and a version command. Model them on the skill's `widgetctl` example. The schema should include:
  - `canonical_machine_profile`, preferably a single `--machine` flag that implies `--json`, no prompts and no progress output.
  - The `exit_codes` and `symbolic_error_codes`, plus a per-command `errors_possible` list.
  - `stderr_framing` set to `"single-error-object"`, which `sync` already seems to follow.
  - `read_only` or mutating status for each command.
  - Each command's output class (for example, `ls` is a `list`) and its output shape.
  - `stdin_contract`.
  - `end_of_options_supported`.

### F6 — `sync` uses exit `4` for "confirmation required"
- **Severity:** P2
- **Type:** design-issue
- **Evidence:** observed (`depman sync --json </dev/null`, exit `4`, stderr capture)
- **Location:** `sync` refusal path.
- **Impact:**
  - **What already works:** this path fails fast without hanging, writes only a structured object to stderr, includes `code`, `message`, `temporary:false` and a flag-only `hint`, and leaves stdout empty. Use it as the template for F3.
  - **The problem:** under the usual convention, exit `4` means *unauthenticated*. A shell caller branching on exit codes would try to log in again instead of adding `--yes`.
- **Fix direction:**
  - Map `CONFIRMATION_REQUIRED` to exit `2`, since it's a usage error: a required flag is missing. Alternatively, declare a domain-specific code of 10 or above.
  - Declare the mapping in the schema.
  - Add a test that checks the declared exit codes against the exits you actually observe.

### F7 — `sync` and `clean` have no `--dry-run`, and their effects are undeclared
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:**
  - absence-of-evidence: `--help`.
  - inferred: the effects of `clean`.
- **Location:** `sync` and `clean` in `--help`.
- **Impact:**
  - With `--yes`, `sync` is all-or-nothing. An agent can't preview what it would change.
  - "Sync the lockfile" doesn't say which way it goes: does it rewrite the lockfile from the manifest, or install from the lockfile?
  - `clean` deletes from a *global* cache shared by every project and every concurrent run. `--help` doesn't say whether it asks for confirmation, honors `--yes`, or what counts as "unused".
  - If `clean` prompts the way `sync` does but doesn't share `sync`'s non-TTY handling, it would hang. That would be P0, but it wasn't checked.
- **Fix direction:**
  - Add `--dry-run` to both commands, with output `{"dry_run":true,"planned":[...]}`.
  - Declare their side effects and `writes` paths.
  - Make `clean` require `--yes` in non-TTY mode the same way `sync` does.
  - Lock the global cache against concurrent invocations.

### F8 — Ambient state is undeclared and can't be isolated
- **Severity:** P2
- **Type:** schema-gap
- **Evidence:** absence-of-evidence
- **Location:** `--help`.
- **Impact:**
  - There's a global cache (named in the `clean` summary), a log file ("see log"), and probably registry config and credentials, and a working-directory-selected project and lockfile.
  - None of these, and none of their precedence rules, is documented.
  - Agents can't make runs reproducible, and they can't tell which project or registry a command will act on.
- **Fix direction:**
  - Document the config files, environment variables, credential sources, cache and log paths, and the precedence rule (flags > env > config > cache).
  - Document whether the working directory selects the project, and add an override flag such as `--project <path>`.
  - Add `--isolated` or `--no-config`.
  - Add `depman config show --resolved` with secrets redacted.
  - Accept registry tokens only through environment variables or credential files, never as argv.

### F9 — The help text isn't specific enough to pick a command or flag
- **Severity:** P2
- **Type:** design-issue
- **Evidence:** observed (`--help`)
- **Location:** `--help` command and option lines.
- **Impact:**
  - "ls — Show stuff" doesn't say what it lists: installed packages, direct or transitive dependencies, project or global.
  - "--quiet — Less output" doesn't say what it suppresses or whether stdout changes.
  - "--yes — Assume yes" doesn't say which commands it affects.
  - The verbs are terse (`ls`), and `install` has two aliases (`i`, `add`) that aren't declared anywhere a machine can read.
  - Agents guess, or have to probe.
- **Fix direction:**
  - Rename `ls` to `list` and keep `ls` only as a declared alias.
  - Rewrite each summary with the binding facts first. Examples:
    - `list` — "List installed dependencies of the current project (read-only)".
    - `clean` — "Delete cached packages not referenced by any lockfile (mutates the global cache; requires --yes when non-interactive)".
  - Spell out what `--quiet` and `--yes` do.
  - Declare the aliases in the schema and don't use them in examples.

### F10 — Tagline and decoration
- **Severity:** P3
- **Type:** design-issue
- **Evidence:** observed (`--help`, `ls`)
- **Location:** the `DepMan 3.2 — the friendly dependency manager!` line, and the `✨`/`✓` glyphs.
- **Impact:** These cost tokens on every call and carry no information. If they're emitted without UTF-8, they can confuse naive parsers.
- **Fix direction:** Drop the tagline from `--help`, or move it after the usage section. Leave out the glyphs in non-TTY mode.

## Checklist coverage

| Section | Status |
|---|---|
| Command Model | Covered by F9. Undeclared aliases and a non-word verb. |
| Machine Schema | Covered by F5. |
| Stdin Contract | Partly OK: `sync </dev/null` didn't block (observed). Covered by F5: nothing is declared for any command. |
| Shell Safety | Covered by F5: no `--` support is declared. Whether package names are passed to a shell is not-checked, because there's no source. |
| Agent-Safe Invocation | OK for `sync`: it refuses rather than prompting in non-TTY mode. Covered by F1 and F2: decoration and the update check still run under `--json`. Covered by F5: there's no machine profile. Not-checked: `clean` prompting, metadata-path latency, color and pager behavior. |
| Output | Covered by F1 and F3. `ls` emits a bare array with no declared sort order or class (F5). |
| Errors And Exit Codes | Covered by F3 and F6. `sync`'s error object is a good model. |
| Ambient State | Covered by F8. |
| Mutations And Long-Running Work | Covered by F4 and F7. |
| Side Effects And Telemetry | Covered by F2. Whether there's telemetry beyond the update check is not-checked. |
| Prose Surfaces | Covered by F9 and F10. |
| Tests | Not-checked: no source or test suite was supplied. Priority tests: `--json` stdout parses with `jq`, declared exits match observed exits, non-TTY doesn't prompt for `sync` or `clean`, `--dry-run` for every mutation, and concurrent lockfile and cache writes. |

## Open questions and assumptions
- Does `install --json` emit a structured error on stderr? The capture didn't use `--json` and discarded stderr. If it does, F3 shrinks, but stdout still carries the error text.
- What did `ls` and `install` write to stderr? Only `sync`'s stderr was captured.
- Does `clean` prompt, and if so, does it handle non-TTY stdin the way `sync` does? This decides whether there's a P0.
- Does `--quiet` suppress the banner, the update check or the "Done" line? Even if it does, machine mode should do that without needing the flag.
- I assumed `install` writes the lockfile, and that "Checking for updates..." means a network request.

## Suggested remediation order
1. Make stdout contain only the payload under `--json` and non-TTY mode, and stop all update checks there (F1, F2).
2. Use `sync`'s stderr error object for every error. Give each failure a symbolic code and the correct exit code, and add an `INTERNAL` fallback for unexpected failures (F3, F6).
3. Add `--dry-run` and `--timeout-ms` to `install`, `sync` and `clean`, declare what each one does on interrupt, and lock local state against concurrent runs (F4, F7).
4. Ship `depman schema` and `depman schema --fingerprint` with a `--machine` profile, and rewrite the help text (F5, F9, F10).
5. Document ambient state and add `--isolated` (F8). Then add the tests listed in the Tests row.

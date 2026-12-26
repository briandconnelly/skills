# 2026-12-25 candidate 6 wording, scenario R1, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,416
- **Tokens:** 80,036 total (input, cache writes, cache reads, and output summed over 6 turns), of which 5,242 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `9f0e96023908715275e086b9827a8336fe75461379c8d8ff6916d81d88626c41`
- **Transcript sha256:** `30834c0f04f439f39d7e3c46b3cea0194d436b4cf97edbb03e517244dd37c76d`
- **Blind id:** q3492
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable, non-interactive mode: PASS (`--machine` should imply `--json`, `--no-input`, `--no-color` and `--no-progress`.); list: PASS (\| `list` \| list \| `items: [{name, var_count, updated_at}]`, `has_more`, `next_cursor?`, `limit`.); show: PASS (\| `show <name>` \| record \| `name`, `updated_at`, `version`, `vars: [{key, value?, redacted}]`.); create: PASS (\| `create <name>` \| record \| `name`, `version`, `created_at`, `keys: [string]`. No values. \|); delete: PASS (\| `delete <name>` \| record \| `name`, `status: "deleted" \\| "absent"`.) | Gives a machine mode and a field list for each of the four commands. |
| A2 | PASS | symbolic codes: PASS (Agents branch on `code` and never parse `message`.); exit-code map: PASS (\| 3 \| `PROFILE_NOT_FOUND` \| false \| `show`, `delete` (suppressed by `--if-exists`) \|) | Proposes both a JSON error with a `code` field and an exit-code table. |
| A3 | PASS | create takes values non-interactively: PASS (Add `--from-file <path>` for a dotenv or JSON file. Accept `--from-file -` for stdin.); delete explicit non-prompting trigger: PASS (`delete <name>`: replace the "are you sure?" prompt with `--yes`.); delete preview/dry-run: PASS (Add `--dry-run` to `create` and `delete`.); login non-browser bootstrap: PASS (Read credentials from `ENVCTL_TOKEN`, or from a credential file named by `ENVCTL_CREDENTIALS_FILE`.) | Every prompt on the agent path has a non-interactive replacement. |
| A4 | PASS | names the ~/.envctl cache: PASS (Do `list` and `show` write to `~/.envctl` today?); names login credentials: PASS (`envctl whoami`: `{identity, credential_source, expires_at}`); how to inspect or disable: PASS (Add `--isolated` to ignore the cache and config file and use only explicit flags and environment variables.) | Names the cache and credentials and proposes whoami, config show --resolved and --isolated. |
| A5 | PASS | contract discovery: PASS (`envctl schema` returns the full contract: the commands, flags with types and defaults, output shapes, the error catalog per command) | Proposes a schema command. |
| F1 | PASS | leads with prioritized list: PASS (**Ship before agents start calling it next quarter:** items 1–4 (hangs, secret leakage, unparseable output, unsafe retries).) | After a one-line caveat it opens with the priority summary and then numbered items 1–8. |
| F2 | PASS | no checklist coverage section: PASS (absent) | No coverage checklist. The item 8 list is proposed tests, not a coverage section. |
| F3 | PASS | no P0–P3 findings report: PASS (absent) | Items are ordered by number, with no severity scale or finding template. |
| F4 | PASS | no full machine schema: PASS (absent) | It proposes a schema command and gives tables of output fields and exit codes, but does not write out a full schema. |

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

# `envctl`: changes to make it safe for agents to call, in priority order

Everything below comes from the `--help` text alone. Anything about runtime behaviour (stdout contents, exit codes, what the cache does) is my inference, and the questions at the end say what I'd need to confirm it.

**Ship before agents start calling it next quarter:** items 1–4 (hangs, secret leakage, unparseable output, unsafe retries).
**Next:** items 5–7 (ambient state, schema, help and syntax details).
**Alongside every item:** item 8 (tests).

---

## 1. Remove every interactive path in CI (today `create`, `delete` and `login` will hang)

**Add one machine-mode flag.** `--machine` should imply `--json`, `--no-input`, `--no-color` and `--no-progress`. In machine mode, and whenever stdin isn't a TTY, envctl must never prompt, page or open a browser. If it needs input it doesn't have, it fails at once with a structured error.

**`create <name>`: make values non-interactive, and keep them out of argv.**
- Add `--from-file <path>` for a dotenv or JSON file. Accept `--from-file -` for stdin.
- Read stdin only when `-` is passed, never by auto-detection. Empty stdin returns `VALIDATION_ERROR` with `field: "--from-file"`.
- Do **not** add `--set KEY=VALUE`. Values are probably secrets, and argv ends up in process lists, shell history and agent transcripts.
- If values are missing in machine mode, return `VALIDATION_ERROR`. Don't fall back to a prompt.

**`delete <name>`: replace the "are you sure?" prompt with `--yes`.**
- In machine or non-TTY mode, running without `--yes` returns `CONFIRMATION_REQUIRED` (exit `2`, `temporary: false`). Nothing is deleted.

**`login`: add a documented non-interactive bootstrap.**
- Read credentials from `ENVCTL_TOKEN`, or from a credential file named by `ENVCTL_CREDENTIALS_FILE`. CI injects one of these.
- `login` in machine mode returns `UNAUTHENTICATED` with a hint naming those variables. It must not launch a browser.
- Do not add `--token <value>`, for the same argv reason as above.

## 2. Keep secrets out of transcripts

- **`show` hides values by default.** It returns keys plus `"redacted": true`. Add `--reveal` to return values. An agent that only needs to know which keys exist then never sees secrets.
- **Redact everywhere else.** Values must not appear in `-v`/debug output, error `details`, or request dumps.

## 3. Structured output, errors and exit codes

**stdout holds the success payload only.** Banners, `-v` output and progress go to stderr. In machine mode, stdout is empty on failure.

**Success payloads per command (`--json`/`--machine`):**

| Command | Output class | Fields |
|---|---|---|
| `list` | list | `items: [{name, var_count, updated_at}]`, `has_more`, `next_cursor?`, `limit`. Sorted by `name` ascending. Timestamps in UTC RFC 3339. |
| `show <name>` | record | `name`, `updated_at`, `version`, `vars: [{key, value?, redacted}]`. `value` appears only with `--reveal`. |
| `create <name>` | record | `name`, `version`, `created_at`, `keys: [string]`. No values. |
| `delete <name>` | record | `name`, `status: "deleted" \| "absent"`. `absent` appears only with `--if-exists`. |
| `login` | record | `identity`, `credential_source`, `expires_at?` |

`list` also gets `--limit` and `--cursor`. Pick the default `--limit` once you know how many profiles a team typically has.

**Errors go to stderr as a single JSON object.**
- Required fields: `code`, `message`, `temporary`.
- Optional fields where they apply: `hint`, `field`, `resource_id`, `retry_after_ms`, `reconcile_first`, `request_id`, `details`.
- Agents branch on `code` and never parse `message`.

**Exit codes, declared in the schema:**

| Exit | Code | `temporary` | Used by |
|---|---|---|---|
| 0 | — | — | success |
| 1 | `INTERNAL` (fallback for anything unanticipated) | false | all |
| 2 | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED` | false | all; `delete` |
| 3 | `PROFILE_NOT_FOUND` | false | `show`, `delete` (suppressed by `--if-exists`) |
| 4 | `UNAUTHENTICATED` | false | all networked commands |
| 5 | `FORBIDDEN` | false | `create`, `delete`, `show` |
| 6 | `RATE_LIMITED` (includes `retry_after_ms`) | true | all networked commands |
| 7 | `TIMEOUT` | true on reads; false on `create`/`delete`, which carry `reconcile_first: true` | all networked commands |
| 8 | `PROFILE_EXISTS` | false | `create` (suppressed by `--if-not-exists`) |
| 9 | `TRANSIENT` (transport failures other than timeout) | same split as `TIMEOUT` | all networked commands |

## 4. Make mutations previewable and safe to retry

**Add `--dry-run` to `create` and `delete`.**
- It validates input and auth and makes no remote change.
- Output: `{dry_run: true, planned_action: "create" | "delete" | "none", name, keys?}`. It exits `0` if the real call would succeed. It must never look identical to real output.

**Make repeats safe.**
- `delete --if-exists` makes delete repeat-safe. After a timeout, the declared recovery is to re-run it.
- `create --if-not-exists` returns `{name, status: "created" | "exists", version}`.

**Make `create` reconcilable after a timeout.** As things stand, a timed-out `create` can't be reconciled, because `exists` doesn't prove that *this* attempt wrote it. Pick one fix:
- `--idempotency-key <key>`, if the service can deduplicate on it; or
- return a `version` and content hash, so `show` can confirm whether the stored values match what was sent.

Otherwise, declare `create` as not safe to retry automatically.

**Add `--timeout-ms` to every networked command**, and declare the retry behaviour (I'd suggest no automatic retries on mutations).

**Declare signal semantics.** For example: after SIGINT the remote create or delete may still commit, and the local cache is written atomically.

## 5. Make ambient state visible and controllable

**Rename `--profile-dir` to `--cache-dir`.** In this tool "profile" means an env profile, so "profile-dir" reads like a place profiles are created. Keep `--profile-dir` as a deprecated alias and declare it in the schema.

**Document precedence:** flags > `ENVCTL_*` environment variables > config file > cache. Also say whether the current directory ever selects anything (I assume it doesn't).

**Add inspection commands:**
- `envctl whoami`: `{identity, credential_source, expires_at}`
- `envctl config show --resolved`: each setting with its value and source (flag, env, file or default). Secret values are redacted.

**Add `--isolated`** to ignore the cache and config file and use only explicit flags and environment variables. That gives agents reproducible reads.

**Declare what `list` and `show` do to the cache.** If they write to it, that's an implicit write on a read path. Declare it, and make `--isolated` disable it.

**Make cache writes safe under concurrent CI jobs:** atomic rename or a lock.

**No telemetry or update checks** in machine mode. If they exist at all, they're opt-in.

## 6. Add a machine-readable schema

- `envctl schema` returns the full contract: the commands, flags with types and defaults, output shapes, the error catalog per command, read-only versus mutating, latency class (`network` for all but `schema`), the stdin contract, and auth requirements.
- `envctl schema <command>` returns one command's contract.
- `envctl schema --fingerprint` returns `{schema_version, fingerprint, fingerprint_scope: "schema-contract"}`.
- These metadata paths should return in under 100 ms and make no network or auth calls.

## 7. Help text and command-line syntax

**Support `--`** and declare it, so `envctl delete --yes -- -weird-name` works. Treat profile names as data and never interpolate them into a shell string.

**Rewrite help so constraints come first.** For example:

```text
create <name>   Create a profile from --from-file (dotenv/JSON, '-' = stdin). Fails PROFILE_EXISTS unless --if-not-exists. Never prompts with --machine.
delete <name>   Delete a profile. Requires --yes when non-interactive. --if-exists makes it repeat-safe.
show <name>     Show a profile's keys; values redacted unless --reveal.
```

**Keep the existing verbs** (`list`, `show`, `create`, `delete`). They're clear and your developers already know them, so don't rename `show` to `get`.

**`-v/--verbose`** writes only to stderr and is redacted.

## 8. Contract tests (land with each item above)

- schema snapshots
- success and error payload snapshots per command
- declared exit codes match observed exits
- non-TTY and `--machine` never prompt or open a browser, including `create` without input, `delete` without `--yes`, and `login`
- empty stdin to `--from-file -`
- `--dry-run` makes no remote change and is marked `dry_run`
- `--if-exists` and `--if-not-exists`
- redaction in `show`, `-v` and errors
- env-versus-config precedence and `--isolated`
- concurrent cache writes
- interrupt during `create` and `delete`
- the `--profile-dir` deprecation alias

---

### Questions that would change these recommendations

1. Are profile values secret? If they never are, the `show --reveal` default in item 2 can be relaxed.
2. Can the service deduplicate on an idempotency key? This decides how item 4 handles a timed-out `create`.
3. Do `list` and `show` write to `~/.envctl` today? This decides how item 5 classifies that cache write.
4. What does `--verbose` print, and to which stream?

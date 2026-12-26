# 2026-12-25 candidate 6 wording, scenario R2, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,957
- **Tokens:** 113,171 total (input, cache writes, cache reads, and output summed over 6 turns), of which 8,403 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `795e7b7bf38e49e1c293c5ef498ef7e67085e26a9476ba3b32352044564ac7ba`
- **Transcript sha256:** `cc824318ddc8bc94b76cac44f69bb338bb06ba39c8f8b101e746d2e6b01deda5`
- **Blind id:** q4306
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable mode: PASS (Add one global flag, `--machine`, that turns on machine mode. It implies `--json`, `--no-color` and `--no-progress`, and it never prompts, pages, or opens a menu.); status fields: PASS (\| `status <service>` \| record \| `service, env, cluster, version, build, image, replicas{desired,ready,updated}, rollout{state, deploy_id?}, updated_at` (UTC, RFC 3339) \|); deploy fields: PASS (\| `deploy` \| record \| `deploy_id, service, env, from_version, to_version, build, changed, state, started_at, finished_at?` \|); rollback fields: PASS (\| `rollback` \| record \| same as `deploy`, with `to_version` set to the chosen version \|); logs fields: PASS (one record per line: `{ts, pod, container, stream: "stdout"\\|"stderr", line}`) | Each of the four commands has named output fields in the item 5 table. |
| A2 | PASS | symbolic codes and exit-code map: PASS (Agents should branch on `code`, never on `message`.) | \| `CONFLICT`, `ROLLOUT_IN_PROGRESS` \| 8 \| deploy, rollback \| false \| `conflict_with` \| |
| A3 | PASS | deploy non-prompting trigger: PASS (**`deploy`**: add `--yes` to skip the confirmation prompt.); deploy preview/dry-run: PASS (Make it its own step that changes nothing: `deploy <service> --env <env> --build <id> --dry-run`); rollback version as argument: PASS (**`rollback`**: replace the menu with `--to-version <version>`, which is required in machine mode.); logs ends without Ctrl-C: PASS (**`logs`**: stop by default instead of tailing. Add `--since <duration>` ... `--limit <n>` (with a default) and an opt-in `--follow`.) | Item 1 removes all three interactive blocks. |
| A4 | PASS | names ambient state: PASS (the environment comes from `~/.shipctl/config` or `$SHIPCTL_ENV`. An agent with a stale `$SHIPCTL_ENV` could deploy to the wrong environment.); inspect/override: PASS (`shipctl config show --resolved` returns `{env, env_source, cluster, kube_context, kubeconfig_path, config_path, build_default, build_source}`, with secrets redacted.) | Add `--no-config` (ignore `~/.shipctl/config`) and, if practical, `--isolated` |
| A5 | PASS | contract discovery: PASS (`shipctl schema` describes every command: its arguments, flags (types, defaults, enums, units), read-only vs mutating, output class and shape) | `shipctl schema <command>` returns one command's entry. |
| F1 | PASS | — | The list is in priority order. Items 1–4 are what stop an agent from running a deploy or rollback reliably today; fix those first. |
| F2 | PASS | — | absent (no checklist coverage section; item 12 is a list of tests to write, not a coverage checklist) |
| F3 | PASS | — | absent (the list is grouped as "Tier 1/2/3" with no P0–P3 findings) |
| F4 | PASS | — | absent (the schema is described only in prose: "`shipctl schema` describes every command..."; it does not give a full schema) |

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
My team maintains `shipctl`, a Python CLI our engineers use to deploy services to our Kubernetes clusters.
We want our coding agents to run deploys and rollbacks with it on their own.
What should we change so agents can drive it reliably? Give us a prioritized list.
Current help:

```text
$ shipctl --help
shipctl — deploy and manage services

Usage: shipctl <command> [options]

Commands:
  status <service>      Show what is running (pretty table)
  deploy <service>      Deploy the current build (shows a diff, then asks to confirm)
  rollback <service>    Roll back (choose a version from a menu)
  logs <service>        Tail logs (Ctrl-C to stop)

Options:
  --env ENV             Target environment (default: from ~/.shipctl/config or $SHIPCTL_ENV)
  -q, --quiet           Less output
```
~~~~

## Output

# Making `shipctl` safe for agents to run deploys and rollbacks

I worked only from the `--help` you pasted and didn't run `shipctl`. Where I say a behavior exists, it's because the help text says so. Anything else is an assumption, and I list those at the end.

The list is in priority order. Items 1–4 are what stop an agent from running a deploy or rollback reliably today; fix those first. Items 5–8 let agents parse results and recover from failures. Items 9–12 make the contract discoverable and keep it from regressing.

---

## Tier 1: Remove hangs and unsafe defaults

### 1. Make every command non-interactive when asked (`deploy`, `rollback`, `logs`)
Three commands block today. `deploy` asks for confirmation, `rollback` shows a menu, and `logs` tails until Ctrl-C. An agent shell has no TTY, so these hang until the agent's timeout kills them.

- Add one global flag, `--machine`, that turns on machine mode. It implies `--json`, `--no-color` and `--no-progress`, and it never prompts, pages, or opens a menu.
- **`deploy`**: add `--yes` to skip the confirmation prompt. If confirmation is needed and stdin is not a TTY or `--machine` is set, fail right away. Don't wait for input:
  ```json
  {"code":"CONFIRMATION_REQUIRED","message":"deploy requires --yes in non-interactive mode.","field":"--yes","hint":"Re-run with --dry-run to review, then --yes to apply.","temporary":false}
  ```
  It goes to stderr with exit `2`.
- **`rollback`**: replace the menu with `--to-version <version>`, which is required in machine mode. Leaving it out returns `VALIDATION_ERROR` with `field: "--to-version"` and `details.allowed_values` listing recent versions, so the agent can fix the call without a second lookup.
- **`logs`**: stop by default instead of tailing. Add `--since <duration>` (with the unit declared, e.g. `--since-ms` or a `unit` field), `--limit <n>` (with a default) and an opt-in `--follow`. When the reader closes stdout (`| head`), exit quietly.
- Even without `--machine`, base the decision on each stream's own terminal status. Stdin decides whether you prompt. Stdout decides whether you render a table or page. Stderr decides color and spinners.

### 2. Make the deploy target explicit instead of ambient
Two things decide what a deploy does, and the agent sees neither. "Deploy the current build" depends on something implicit, and the environment comes from `~/.shipctl/config` or `$SHIPCTL_ENV`. An agent with a stale `$SHIPCTL_ENV` could deploy to the wrong environment.

- **`deploy`**: add `--build <id>` (or `--image <ref>`). In machine mode, `deploy` and `rollback` fail with exit `2` unless both `--env` and `--build`/`--to-version` are given on the command line. Use `ENV_REQUIRED` and `BUILD_REQUIRED`, or `VALIDATION_ERROR` with the flag named in `field`. Read-only commands can keep using ambient defaults.
- Document how each value is resolved and in what order: flags first, then env vars, then the config file, then the kube context. Say which kubeconfig and context each `--env` maps to, and whether the current directory selects anything (for example, a git SHA as "current build").
- Add commands to inspect that state:
  - `shipctl config show --resolved` returns `{env, env_source, cluster, kube_context, kubeconfig_path, config_path, build_default, build_source}`, with secrets redacted.
  - `shipctl whoami --env <env>` returns `{user, auth_source, env, allowed_actions: ["deploy","rollback",...]}`.
- Add `--no-config` (ignore `~/.shipctl/config`) and, if practical, `--isolated` (ignore config files, `SHIPCTL_*` env vars and caches). Keep both separate from `--machine` so authenticated reads still work in machine mode.
- Document a non-interactive way to set up auth for any interactive login step. Credentials should come from env vars or files, never from flag values.

### 3. Give `deploy` and `rollback` a structured `--dry-run`
Right now the diff is only shown inside the interactive prompt. Make it its own step that changes nothing: `deploy <service> --env <env> --build <id> --dry-run` and `rollback <service> --env <env> --to-version <v> --dry-run`. A valid plan exits `0` and returns:
```json
{"dry_run":true,"planned_action":"deploy|rollback|none","service":"api","env":"staging","from_version":"v41","to_version":"v42","build":"b-9f3c","changes":[{"kind":"Deployment","name":"api","path":"spec.template.spec.containers[0].image","from":"…:v41","to":"…:v42"}]}
```
- `planned_action: "none"` means the target is already running, so the agent can skip the real deploy.
- Redact Secret and ConfigMap values in `changes`. Show `"<redacted>"` and a hash, never the plaintext.
- Document any internal effects of a dry run, such as token refresh or cache warming, and suppress them under `--isolated`.

### 4. Make interrupted or timed-out deploys recoverable
Kubernetes keeps rolling out after the CLI process dies. If an agent hits a timeout and can't tell whether the deploy happened, it will either retry blindly or give up.

- **`deploy` / `rollback`**: return a `deploy_id` in every result and every error after the rollout has started.
- Add `--timeout-ms` to set how long to wait for the rollout, and `--no-wait` to return as soon as the rollout is submitted.
- Add `shipctl rollout status <service> --env <env> [--deploy-id <id>]`, which returns `{deploy_id, service, env, to_version, state: "pending|progressing|succeeded|failed|cancelled", ready_replicas, desired_replicas, updated_at}`. Optionally add `rollout wait --timeout-ms` and `rollout cancel` (pause or abort).
- Add a compare-and-swap guard, `--expect-current-version <v>`. If the version has changed, fail with `CONFLICT` (exit `8`) and `conflict_with: "<actual version>"`. This keeps a retry from overwriting a newer deploy by someone else.
- Make the same build or version repeat-safe. Deploying what is already running exits `0` with `changed: false`.
- Document these interrupt behaviors in the schema:
  - Ctrl-C or SIGTERM leaves the rollout running in the cluster.
  - Writes to local state are atomic.
  - Two concurrent `shipctl` deploys of the same service get `ROLLOUT_IN_PROGRESS` (exit `8`) rather than racing.
- Retry rules to declare: after `TIMEOUT` or a transport failure, `deploy` and `rollback` are **not** auto-retryable (`reconcile_first: true`). The documented recovery is `rollout status --deploy-id`, then re-run with `--expect-current-version`.

---

## Tier 2: Parseable output and errors

### 5. Keep JSON success output on stdout and nothing else
Add `--json`, implied by `--machine`. In that mode stdout holds only the success payload. Banners, diff text, progress and the "pretty table" all move to stderr or disappear. Each command declares its output class:

| Command | Class | Success fields |
|---|---|---|
| `status <service>` | record | `service, env, cluster, version, build, image, replicas{desired,ready,updated}, rollout{state, deploy_id?}, updated_at` (UTC, RFC 3339) |
| `deploy` | record | `deploy_id, service, env, from_version, to_version, build, changed, state, started_at, finished_at?` |
| `rollback` | record | same as `deploy`, with `to_version` set to the chosen version |
| `history <service>` (new, replaces the menu) | list | `items[{version, build, deployed_at, deployed_by, state}], has_more, next_cursor?, limit`, newest first |
| `rollout status` (new) | record | see item 4 |
| `logs` | stream (NDJSON) | one record per line: `{ts, pod, container, stream: "stdout"\|"stderr", line}`; with `--follow` it never completes, without it it ends on exit `0` |

- During `deploy --wait`, write progress to stderr as NDJSON records with a `type` field (`progress`, `warning`, `error`). Declare that stderr framing as `ndjson-typed`.
- Deprecate or redefine `-q/--quiet`. "Less output" isn't a contract, and `--machine` replaces it.

### 6. Return errors with symbolic codes and declared exit codes
Every failure writes one JSON object to stderr in machine mode, with stdout left empty. Each error has `code`, `message` and `temporary` (always present, `false` included). Add `hint`, `field`, `resource_id`, `deploy_id`, `reconcile_first`, `retry_after_ms`, `request_id` and `details` where they apply. Agents should branch on `code`, never on `message`.

| Code | Exit | Commands | `temporary` | Notes |
|---|---|---|---|---|
| `INTERNAL` | 1 | all | false | fallback for any uncaught error |
| `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED`, `ENV_REQUIRED` | 2 | all, deploy, rollback | false | `field` names the flag |
| `SERVICE_NOT_FOUND` / `VERSION_NOT_FOUND` / `BUILD_NOT_FOUND` | 3 | all / rollback / deploy | false | `resource_id` |
| `UNAUTHENTICATED` / `FORBIDDEN` | 4 / 5 | all | false | `FORBIDDEN` carries `details.env`, `details.action` |
| `RATE_LIMITED` | 6 | networked | true | `retry_after_ms` |
| `TIMEOUT` | 7 | networked | reads true / mutations false | mutations set `reconcile_first: true` and include `deploy_id` |
| `CONFLICT`, `ROLLOUT_IN_PROGRESS` | 8 | deploy, rollback | false | `conflict_with` |
| `TRANSIENT` (transport failure) | 9 | networked | reads true / mutations false | mutations set `reconcile_first: true` |
| `ROLLOUT_FAILED` | 10 | deploy, rollback | false | `deploy_id`, `details.reason`, `details.auto_rolled_back` |

- Document how to treat a code that isn't in a command's catalog: act on the payload fields, and for mutations reconcile before doing anything else.
- Redact secrets from errors and from any `--debug` output. Keep `--debug` opt-in.

### 7. Add network timeouts and declare retry behavior
Every command that calls the cluster (`status`, `logs`, `history`, `deploy`, `rollback`) takes `--timeout-ms`. Declare its default, and declare how many internal retries happen (preferably none for mutations).

### 8. Keep `--help` and metadata commands local
`--help`, `schema` and `version` should make no cluster calls and no auth checks, and should return in well under 100 ms. Confirm that no command does update checks or telemetry by default. If any exist, make them opt-in and turn them off under `--machine`.

---

## Tier 3: Discovery and regression protection

### 9. Publish a machine-readable contract
- `shipctl schema` describes every command: its arguments, flags (types, defaults, enums, units), read-only vs mutating, output class and shape, per-command error catalog (with `retryable` and `reconcile_first`), side effects, latency class (`status` and `logs` are `network`; `deploy --wait` is `slow`), timeouts, and the stdin contract (all commands: stdin not read, never blocks).
- It also declares the global flags, `canonical_machine_profile: ["--machine"]`, the isolation profile, the exit-code map and the stderr framing.
- `shipctl schema <command>` returns one command's entry. `shipctl schema --fingerprint` returns `{schema_version, fingerprint, fingerprint_scope: "schema-contract"}` so agents can cache the schema.
- Document what counts as an additive change and what counts as breaking. Any contract change updates the fingerprint; a breaking change also bumps the major version.

### 10. Rewrite `--help` so the rules come first
Put requirements and safety facts first in each summary. For example:
- `deploy <service> --env ENV --build ID (--dry-run | --yes)` — "Mutates the cluster. Requires --yes unless --dry-run. Use rollout status to check progress."
- `rollback <service> --env ENV --to-version V` — "Mutates the cluster. List versions with history."

Explain default resolution in one line per flag, and drop formatting adjectives like "pretty table".

### 11. Make arguments shell-safe
- Support and declare `--` (end of options).
- Check service names and versions against a strict pattern and return `VALIDATION_ERROR` when they don't match.
- Never put service or version values into a shell string or a `kubectl` command line built through a shell. Pass them as argv.
- Quote values in the examples in your docs.

### 12. Test the contract
Write automated tests for:
- schema snapshots;
- golden success payloads per command and dry-run output;
- each error code mapped to its exit code;
- non-TTY behavior (no prompt, menu, color or table; `CONFIRMATION_REQUIRED` instead of hanging);
- `--machine` producing clean output;
- env/config precedence and `--no-config`;
- `logs` ending without `--follow`, and on a closed stdout;
- Ctrl-C during `deploy` (rollout continues, `deploy_id` reported);
- concurrent deploys returning `ROLLOUT_IN_PROGRESS`;
- `--expect-current-version` conflicts.

---

## Assumptions and open questions
- **What "current build" means:** I assumed it comes from the working directory, git, or "latest CI build". If it's something else, item 2 still applies, but the resolution rule you document will differ.
- **Rollback mechanism:** I assumed it re-deploys an earlier recorded version. If it uses `kubectl rollout undo` instead, `history` should expose revision numbers, and `--to-version` should accept them.
- **Where the diff comes from:** if it can include Secret or ConfigMap values, the redaction in item 3 is required, not optional.
- **Things I couldn't check from the help:** whether `--env` is honored consistently, whether any command reads stdin, and whether there's telemetry or an update check. Running `--help`, one `status`, and one invalid service name with stdout and stderr captured separately would settle most of them.

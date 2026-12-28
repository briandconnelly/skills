# 2026-12-25 candidate 6 wording, scenario R2, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,659
- **Tokens:** 111,985 total (input, cache writes, cache reads, and output summed over 6 turns), of which 7,222 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `d4d90ff698d1aa72a179e62fc8f16ae6084ae9127f02a3990b4e5e951e9a5bea`
- **Transcript sha256:** `04155a5e401b4a7c4aacecaa7b44d6b4dbdfbfb2345c6aea96944f5252b23eec`
- **Blind id:** q7013
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable mode: PASS (`--machine` implies `--format json` and `--no-progress`, plus no prompts, no colour, no pager and no tables.); status: PASS (\| `status <service>` \| one record \| `service, env, cluster, namespace, revision, image_digest, build_id, replicas_desired, replicas_ready, rollout_status: ...); deploy: PASS (\| `deploy <service>` \| one record \| `deployment_id, service, env, cluster, namespace, previous_revision, revision, image_digest, status: ...); rollback: PASS (\| `rollback <service>` \| one record \| same fields as `deploy`, plus `rolled_back_from_revision` \|); logs: PASS (per line: `{ts, pod, container, stream: "stdout"\\|"stderr", message}`; at the end, `{type: "summary", returned, truncated: boolean, next_since?}`) | Result shapes by command: table gives fields for all four commands |
| A2 | PASS | symbolic codes and exit-code map: PASS (Agents branch on `code`, not on the English message. ... \| 2 \| `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED` \|) | ### 5. Structured errors and a fixed exit-code map |
| A3 | PASS | deploy non-prompting trigger: PASS (**`deploy`:** add `--yes`. If `--yes` is missing in machine mode, or stdin isn't a terminal, fail straight away instead of prompting.); deploy preview/dry-run: PASS (### 3. `--dry-run` on `deploy` and `rollback`, returning the plan as data); rollback version argument: PASS (**`rollback`:** pick the version with a flag, `--to-revision <n>`, instead of a menu.); logs ends without Ctrl-C: PASS (return a bounded batch by default, using `--since <RFC3339\|duration>` and `--limit <n>`. Make `--follow` opt-in, and give it `--max-duration-ms` so it always ends.) | ### 1. Remove every interactive wait |
| A4 | PASS | names ambient state: PASS (Today `--env` silently falls back to `~/.shipctl/config` or `$SHIPCTL_ENV`); inspect/override: PASS (`shipctl config show --resolved` ... `--isolated`: ignore `~/.shipctl/config` and `SHIPCTL_ENV`, so everything must be given as flags.) | ### 9. Let agents inspect and switch off hidden state |
| A5 | PASS | contract discovery: PASS (### 8. `shipctl schema`, `schema <command>` and `schema --fingerprint`) | Publish the full contract as JSON so agents don't have to work it out from prose. |
| F1 | PASS | — | ## Tier 1: things that hang agents or let them change the wrong thing (follows a short 3-line preamble) |
| F2 | PASS | — | absent — no checklist coverage section; tables present are result shapes and exit codes |
| F3 | PASS | — | absent — uses Tier 1/2/3 groupings of changes, not P0–P3 findings |
| F4 | PASS | — | absent — schema item lists what it should cover: "It should cover: - the command tree and every flag (type, default, unit)" without giving a full schema |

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

# Making `shipctl` safe for agents to drive: prioritized changes

I based this on the `--help` text alone. I haven't run `shipctl` or read its source, so each item describes behaviour I inferred from the help or found missing from it. Where I show fields and payloads, they're a proposed contract for you to adjust, not something I observed.

Tiers 1 and 2 block agent use; don't let agents deploy or roll back on their own until those are done. Tier 3 can be scheduled after.

---

## Tier 1: things that hang agents or let them change the wrong thing

### 1. Remove every interactive wait
Three commands currently wait on a person:
- `deploy` asks for confirmation.
- `rollback` asks the user to pick from a menu.
- `logs` runs until Ctrl-C.

An agent has no terminal, so it will either hang or fail in confusing ways.

- **`deploy`:** add `--yes`. If `--yes` is missing in machine mode, or stdin isn't a terminal, fail straight away instead of prompting. The error is `CONFIRMATION_REQUIRED`, exit `2`, with `hint` "re-run with --yes or --dry-run".
- **`rollback`:** pick the version with a flag, `--to-revision <n>`, instead of a menu. If the flag is missing in machine mode, fail with `VALIDATION_ERROR`, exit `2`, `field: "--to-revision"`, and put the valid revisions in `details.allowed_values`. Also add a way to list revisions (item 7).
- **`logs`:** return a bounded batch by default, using `--since <RFC3339|duration>` and `--limit <n>`. Make `--follow` opt-in, and give it `--max-duration-ms` so it always ends.
- **Terminal detection:** decide this separately for each stream. When a stream isn't a terminal, turn off its prompts, pager, colour, spinners and table formatting.

### 2. Make the target explicit for anything that changes state
Today `--env` silently falls back to `~/.shipctl/config` or `$SHIPCTL_ENV`, and "the current build" is never defined. An agent working on staging can therefore deploy to prod, or deploy whatever build happens to be in its working directory.

- **Machine mode:** `deploy` and `rollback` require an explicit `--env`. Without it they fail with `VALIDATION_ERROR`, `field: "--env"`. Humans can keep the default.
- **`deploy`:** add `--build <build-id|image-digest>`. If "current build" stays as a default, the schema must say exactly where it comes from: the working directory, git HEAD, or a CI variable.
- **Every result says where it acted:** include `env`, `cluster`, `namespace` and `kube_context` in all results and dry-run plans, so the agent can confirm the target before acting.

### 3. `--dry-run` on `deploy` and `rollback`, returning the plan as data
The diff `deploy` prints today is the safety check an agent needs, but only as a printout. Make it the dry-run result.

- **Behaviour:** no changes in the cluster, and exit `0` when the plan is valid.
- **Payload:** `{dry_run: true, planned_action: "deploy"|"rollback"|"none", service, env, cluster, namespace, from_revision, from_image_digest, to_revision?, to_image_digest, changes: [{kind, name, namespace, change: "create"|"update"|"delete", fields_changed: [string]}], secrets_redacted: true}`.
- **Unchanged deploys:** `planned_action: "none"` means the requested digest is already running. This is also what makes retrying a deploy safe (item 6).
- **Redaction:** hide `Secret` data and env values matching credential patterns in every diff, log line and debug dump.

---

## Tier 2: things agents can't reliably parse, branch on or recover from

### 4. A single `--machine` flag
- **What it turns on:** `--machine` implies `--format json` and `--no-progress`, plus no prompts, no colour, no pager and no tables. The other flags still exist and can be used on their own.
- **stdout:** only the result. Banners, "Deploying…" lines and summaries go to stderr.
- **stderr:** use `ndjson-typed` framing, so stderr is one JSON object per line, each with a `type` of `progress`, `warning` or `error`. Deploys are long and need progress lines, so this fits better than allowing only a single error object.
- **Replace `-q`:** its meaning isn't defined anywhere. Keep it as a human alias if you like, but agents should use `--machine`.
- **Formats:** timestamps in UTC RFC3339, numbers that don't depend on locale, and lists in a fixed order.

Result shapes by command:

| Command | Result type | Fields |
|---|---|---|
| `status <service>` | one record | `service, env, cluster, namespace, revision, image_digest, build_id, replicas_desired, replicas_ready, rollout_status: "progressing"\|"complete"\|"failed"\|"paused", deployed_at, deployed_by, last_deployment_id` |
| `deploy <service>` | one record | `deployment_id, service, env, cluster, namespace, previous_revision, revision, image_digest, status: "complete"\|"progressing"\|"unchanged", started_at, finished_at?, replicas_ready, replicas_desired` |
| `rollback <service>` | one record | same fields as `deploy`, plus `rolled_back_from_revision` |
| `logs <service>` | NDJSON stream | per line: `{ts, pod, container, stream: "stdout"\|"stderr", message}`; at the end, `{type: "summary", returned, truncated: boolean, next_since?}` so the agent can tell a finished batch from a dead process |

### 5. Structured errors and a fixed exit-code map
Agents branch on `code`, not on the English message. Write the error object to stderr. Required fields are `code`, `message` and `temporary` (always present, even when `false`). Recommended fields are `hint`, `reconcile_first`, `retry_after_ms`, `field`, `resource_id`, `details` and `request_id`.

| Exit | Codes |
|---|---|
| 0 | success |
| 1 | `INTERNAL` (catch-all for anything unexpected) |
| 2 | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED` |
| 3 | `SERVICE_NOT_FOUND`, `REVISION_NOT_FOUND`, `BUILD_NOT_FOUND` |
| 4 | `UNAUTHENTICATED` (kube credentials expired) |
| 5 | `FORBIDDEN` (RBAC) |
| 7 | `TIMEOUT` |
| 8 | `DEPLOY_IN_PROGRESS`, `REVISION_CHANGED` (see item 6) |
| 9 | `TRANSIENT` (API server unreachable or other network failure) |
| 10 | `ROLLOUT_FAILED` (pods crash-looping or readiness failed; `details: {revision, replicas_ready, replicas_desired, failing_pods}`) |
| 11 | `ROLLOUT_UNKNOWN` (gave up waiting; outcome not known; `reconcile_first: true`) |

For `deploy` and `rollback`, `TIMEOUT`, `TRANSIENT` and `ROLLOUT_UNKNOWN` must carry `temporary` (whether retrying could help) and `reconcile_first: true`. That way an agent checks the current state before trying again, instead of blindly deploying twice.

### 6. Make deploys recoverable after a timeout, interrupt or concurrent change
A deploy is long-running work on a remote system. Today an agent can't tell what happened if the process dies partway through.

- **Return an ID:** every deploy or rollback, including one started with `--no-wait`, returns a `deployment_id`.
- **Waiting:** `--wait` is the default. It's bounded by `--timeout-ms` (declare the default), and when the limit is hit it exits `11` `ROLLOUT_UNKNOWN`. Add `shipctl wait <deployment_id> --timeout-ms <n>` and `shipctl status <service> --deployment <id>` so the agent can check the outcome later. Add `shipctl cancel <deployment_id>` if your rollout mechanism can abort.
- **Safe retries:** deploying a digest that's already running returns `status: "unchanged"` and exit `0`, so repeating a deploy is harmless. Add `--expect-revision <n>`: if the live revision has changed, fail with `REVISION_CHANGED`, exit `8`. This stops a retry from overwriting someone else's newer deploy.
- **Overlapping deploys:** if two deploys target the same service and env at once, fail with `DEPLOY_IN_PROGRESS`, exit `8`, with `details.deployment_id` set to the running one. Don't race them.
- **Document interrupts:** state that remote rollouts continue if the CLI is killed, and that any local state writes are atomic.

### 7. Make rollback targets discoverable
Add `shipctl history <service> --env <env> [--limit n] [--cursor c]`. It returns `{items: [{revision, image_digest, build_id, deployed_at, deployed_by, status, current: boolean}], has_more, next_cursor?, limit}`, newest first. The agent then runs `rollback <service> --to-revision <n> --expect-revision <current> --yes`.

---

## Tier 3: contract gaps and cost (schedule after the blockers)

### 8. `shipctl schema`, `schema <command>` and `schema --fingerprint`
Publish the full contract as JSON so agents don't have to work it out from prose. It should cover:
- the command tree and every flag (type, default, unit)
- whether each command is read-only or changes state
- side effects
- error codes per command, with `retryable` and `reconcile_first`
- the exit-code map
- the `--machine` flag
- stdin behaviour (probably "not read" everywhere)
- `--` end-of-options support
- result shapes
- `schema_version`, plus a `fingerprint` and `fingerprint_scope` so agents can cache it

These metadata commands should return in under 100ms with no cluster calls.

### 9. Let agents inspect and switch off hidden state
- `shipctl config show --resolved`: the resolved env, cluster, kube context and namespace, and where each value came from. Redact secrets.
- `shipctl whoami`: the cluster identity and RBAC subject in use.
- `--isolated`: ignore `~/.shipctl/config` and `SHIPCTL_ENV`, so everything must be given as flags.
- Document the precedence order (flags > env > config file) and every variable and file read, including kubeconfig.
- Credentials come only from env, files or the keychain, never from flag values.

### 10. Caller-settable timeouts on every networked command
`status`, `history`, `logs`, `deploy` and `rollback` take `--timeout-ms`. The schema states the default and the retry behaviour for each.

### 11. Rewrite the help text with rules first
Each summary should lead with what the command changes and what it needs. For example: "deploy — CHANGES CLUSTER STATE. Requires --env, --build, --yes (or --dry-run). Waits for rollout up to --timeout-ms." Also:
- Remove "asks to confirm", "choose from a menu" and "Ctrl-C to stop".
- Quote example values.
- Document `--`.
- Declare any telemetry or update check, and make sure it's off in machine mode.

### 12. Contract tests
Make CI fail when any of these break:
- schema snapshots
- JSON result and error snapshots per command
- exit codes matching what's declared
- no prompts or table output when stdin and stdout aren't terminals, or under `--machine`
- `--dry-run` making no cluster changes and always including `dry_run: true`
- `--env` being required in machine mode
- `REVISION_CHANGED`, `DEPLOY_IN_PROGRESS` and `ROLLOUT_UNKNOWN` behaviour
- interrupt during a rollout
- config and env precedence, and `--isolated`
- `logs` always ending and emitting its summary line
- secret redaction in diffs and logs

---

## Until tiers 1 and 2 ship
If agents must run `shipctl` before these fixes land:
- Allow `status` only.
- Run it with `--env` set explicitly, `</dev/null`, and wrapped in `timeout`.
- Treat any non-zero exit as "stop and escalate to a human".

Keep `deploy`, `rollback` and `logs` with humans until then.

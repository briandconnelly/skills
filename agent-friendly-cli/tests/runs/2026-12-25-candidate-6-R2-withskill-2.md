# 2026-12-25 candidate 6 wording, scenario R2, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,494
- **Tokens:** 110,718 total (input, cache writes, cache reads, and output summed over 6 turns), of which 5,954 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/review-workflow.md`, `references/contract-checklist.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `ee119600012bd3afc25e2bb95fc2cc620b0fc7c3f64aebcbe3581605d614d49b`
- **Transcript sha256:** `d3248331748bd233d2fa09593f6949c86271c5bbd875f6f053ecf84af34ddce3`
- **Blind id:** q5545
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| A1 | PASS | machine-readable mode: PASS (Add a `--machine` flag that turns on JSON output, no prompts, no color or pager, and no spinner.); status: PASS (`status <service>`: one record with `service`, `env`, `version`, `build`, `deploy_id`, `state` (`healthy\|progressing\|degraded\|failed`), `replicas_ready`, `replicas_desired` and `updated_at`.); deploy: PASS (`deploy --yes` and `rollback --yes`: `deploy_id`, `service`, `env`, `from_version`, `to_version` and `state`.); rollback: PASS (`deploy --yes` and `rollback --yes`: `deploy_id`, `service`, `env`, `from_version`, `to_version` and `state`.); logs: PASS (`logs <service>`: NDJSON, one `{ts, pod, container, stream, line}` record per log line.) | Proposed output per command: |
| A2 | PASS | symbolic codes and exit-code map: PASS (\| `2` \| `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED` \|) | Required fields are `code`, `message` and `temporary`. |
| A3 | PASS | deploy non-prompting trigger plus dry-run: PASS (`shipctl deploy <service> --dry-run` returns the diff and changes nothing. / `shipctl deploy <service> --yes` deploys.); rollback takes version as argument: PASS (Replace the rollback menu with `shipctl rollback <service> --to-version <version> --yes`.); logs ends without Ctrl-C: PASS (By default, return a bounded batch controlled by `--since <duration>` and `--limit`, then exit `0`.) | Remove every prompt from `deploy` and `rollback`, and add non-interactive equivalents. |
| A4 | PASS | names ambient state: PASS (`--env` falls back silently to `~/.shipctl/config` or `$SHIPCTL_ENV`.); inspect or override: PASS (Add `shipctl config show --resolved`. ... Add `--isolated` (or `--no-config`) to ignore the config file and `$SHIPCTL_ENV`.) | In machine mode, make `--env` required for `deploy` and `rollback`. |
| A5 | PASS | contract discovery: PASS (Add `shipctl schema` and `shipctl version`. The schema is a machine-readable contract.) | each command's arguments, flags, types and defaults |
| F1 | PASS | — | The changes are ordered by how much each one stops agents from running deploys and rollbacks on their own. |
| F2 | PASS | — | absent (no checklist coverage section; the contract-test list is a recommendation, not a coverage checklist) |
| F3 | PASS | — | absent (uses Tier 1–3 groupings of recommendations, not P0–P3 findings): "## Tier 1 — Without these, agents will hang or deploy the wrong thing" |
| F4 | PASS | — | absent (the schema's contents are only described): "The schema is a machine-readable contract. It covers:" |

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

# Making `shipctl` safe for agents to deploy and roll back

Everything below comes from the `--help` you pasted. I haven't run `shipctl` or read its source, so any behavior I describe beyond the help text is my inference from it. The changes are ordered by how much each one stops agents from running deploys and rollbacks on their own.

## Tier 1 — Without these, agents will hang or deploy the wrong thing

**1. Remove every prompt from `deploy` and `rollback`, and add non-interactive equivalents.**
`deploy` asks for confirmation and `rollback` shows a menu. In CI or an agent's shell these will hang or fail in unpredictable ways.
- Add a `--machine` flag that turns on JSON output, no prompts, no color or pager, and no spinner. Also skip prompts on your own whenever stdin is not a TTY.
- Split `deploy`'s "show diff, then confirm" into two explicit steps:
  - `shipctl deploy <service> --dry-run` returns the diff and changes nothing.
  - `shipctl deploy <service> --yes` deploys.
- If neither `--yes` nor `--dry-run` is given and it can't prompt, fail straight away with `CONFIRMATION_REQUIRED` (exit `2`).
- Replace the rollback menu with `shipctl rollback <service> --to-version <version> --yes`. Leaving out `--to-version` in machine mode is a `VALIDATION_ERROR` with `field: "--to-version"`.
- Add a read command that lists the versions an agent can choose from: `shipctl history <service>`. Its fields are in item 5.

**2. Stop letting hidden state choose the environment and the build for a mutation.**
`--env` falls back silently to `~/.shipctl/config` or `$SHIPCTL_ENV`. An agent whose shell has a leftover `SHIPCTL_ENV=prod` will deploy to prod without ever writing "prod". "The current build" is also implicit (I assume it means the working directory or git HEAD).
- In machine mode, make `--env` required for `deploy` and `rollback`. If it's missing, fail with `VALIDATION_ERROR` and `field: "--env"`.
- Add `--build <id>` (an image digest or build ID) so the agent names exactly what it is deploying. Document what "current build" resolves from today and which flag overrides it.
- Document the precedence as flags > `$SHIPCTL_ENV` > config file. Also document where Kubernetes credentials and context come from (a kubeconfig, I assume) and which kube context each `--env` maps to.
- Add `shipctl config show --resolved`. It returns the resolved `env`, the `source` of each value (`flag|env|config`), `cluster`, `kube_context`, `namespace` and `identity`, with secrets redacted.
- Add `--isolated` (or `--no-config`) to ignore the config file and `$SHIPCTL_ENV`.
- Add a non-interactive way to set up credentials, plus `shipctl whoami` returning `identity` and `allowed_envs`. That lets an agent check its access before a deploy fails.

**3. Make deploys and rollbacks safe to retry when the outcome is unknown.**
A deploy can time out or be killed partway through a Kubernetes rollout. The agent then can't tell whether to retry, wait, or roll back.
- Every `deploy` and `rollback` returns a `deploy_id`.
- Add `--idempotency-key <key>`. A retry that reuses the same key within the deduplication window returns the original `deploy_id` and does not start a second rollout.
- Add `--wait` with `--timeout-ms`. Without `--wait`, return as soon as the rollout is accepted.
- Add `shipctl deploy status <deploy-id>` returning:
  - `deploy_id`
  - `service`
  - `env`
  - `state`: one of `pending|progressing|succeeded|failed|rolled_back|cancelled`
  - `version`
  - `started_at` and `finished_at` (UTC)
  - `replicas_ready` and `replicas_desired`
  - `error` (optional, a structured error)
- Document what Ctrl-C or SIGTERM does: does the rollout keep going in the cluster? Mark `TIMEOUT` and `TRANSIENT` on these two commands as `reconcile_first: true`, meaning "check `deploy status` before you retry".
- Prevent overlapping deploys. Return `DEPLOY_IN_PROGRESS` (exit `8`) with `conflict_with: <deploy_id>` when a deploy is already running for that service and env.
- Add `--if-current <version>` to `rollback`. If someone deployed in the meantime, it fails with `PRECONDITION_FAILED` (exit `8`) instead of overwriting their deploy.

**4. Give every failure a structured error and a meaningful exit code.**
Right now an agent has to read English to tell "service doesn't exist" from "auth expired" from "rollout failed".
- In machine mode, write the error as one JSON object on stderr, leave stdout empty, and exit nonzero.
- Required fields are `code`, `message` and `temporary`. Recommended fields are `hint`, `field`, `resource_id`, `conflict_with`, `retry_after_ms`, `reconcile_first`, `details` and `request_id`.
- Proposed exit-code map:

| Exit | Code(s) |
|---|---|
| `0` | Success |
| `1` | `INTERNAL` (fallback for anything unanticipated) |
| `2` | `VALIDATION_ERROR`, `CONFIRMATION_REQUIRED` |
| `3` | `SERVICE_NOT_FOUND`, `VERSION_NOT_FOUND`, `DEPLOY_NOT_FOUND` |
| `4` | `UNAUTHENTICATED` |
| `5` | `FORBIDDEN` (for example, no prod access) |
| `7` | `TIMEOUT` |
| `8` | `DEPLOY_IN_PROGRESS`, `PRECONDITION_FAILED` |
| `9` | `TRANSIENT` (cluster or API unreachable) |
| `10` | `ROLLOUT_FAILED` (domain-specific; `details` carries `deploy_id`, `failed_pods`, `reason`, and whether it was `auto_rolled_back`) |

- Validation errors put repair data in `details`, for example `details.allowed_values` for `--env`.

## Tier 2 — So agents can parse output reliably and know what to expect

**5. Add JSON output for each command, and keep stdout for the result only.**
`status` currently prints a "pretty table". Banners, diffs, progress and spinners all belong on stderr, or should be suppressed in machine mode. Machine output uses UTC timestamps, a stable sort order and compact JSON. Proposed output per command:
- `status <service>`: one record with `service`, `env`, `version`, `build`, `deploy_id`, `state` (`healthy|progressing|degraded|failed`), `replicas_ready`, `replicas_desired` and `updated_at`.
- `deploy --dry-run`: `dry_run: true`, `service`, `env`, `from_version`, `to_version`, `build`, and `changes` as a list of `{kind, name, action: create|update|delete}`. Exit `0` if the deploy is valid. Its output must never look identical to a real deploy's output.
- `deploy --yes` and `rollback --yes`: `deploy_id`, `service`, `env`, `from_version`, `to_version` and `state`. With `--wait`, the final `state` appears and `ROLLOUT_FAILED` is the error on failure.
- `history <service>`: `items` as a list of `{version, build, deploy_id, deployed_at, deployed_by, state}`, plus `has_more`, `next_cursor` and `limit`, with `--limit` and `--cursor` flags.
- `logs <service>`: NDJSON, one `{ts, pod, container, stream, line}` record per log line.

**6. Make `logs` finish on its own by default.**
"Ctrl-C to stop" doesn't work for an agent.
- By default, return a bounded batch controlled by `--since <duration>` and `--limit`, then exit `0`. Declare the duration's unit, for example `--since-ms` or a documented format.
- Make following opt-in with `--follow`, and add `--timeout-ms` to cap how long it follows.
- Truncation must be explicit. When the batch was cut short, end with a trailer record such as `{"type":"summary","truncated":true,"returned":N}`.
- If the reader closes stdout (for example `| head`), exit quietly.

**7. Add `shipctl schema` and `shipctl version`.**
The schema is a machine-readable contract. It covers:
- each command's arguments, flags, types and defaults
- whether it is read-only or mutating
- its output shape and per-command error list, including `retryable` and `reconcile_first`
- the exit-code map
- the ambient state it reads
- whether the command is `async`, and its latency and timeout defaults
- `canonical_machine_profile: ["--machine"]`
- `stderr_framing: "single-error-object"`

Also add `shipctl schema --fingerprint` returning `schema_version`, `fingerprint` and `fingerprint_scope`, so agents can cache the schema. Make sure `--help` and `schema` run quickly and offline, with no cluster or auth calls. Use the `widgetctl` schema in the skill's examples as the template.

## Tier 3 — Fewer surprises and lower token cost

**8. Rewrite `--help` so the rules come first.**
- Each command's summary should say up front whether it changes anything and what it requires. For example: `deploy <service> --env ENV --yes|--dry-run  Mutates the cluster. Requires --env in machine mode.`
- Replace `-q, --quiet  Less output`, which is vague. Say exactly what it suppresses, or remove it in favor of `--machine`.

**9. Add `--timeout-ms` to every command that talks to the cluster, and document retries.**
Say what the default timeout is and whether `shipctl` retries internally.

**10. Handle hostile input safely.**
Support `--` (end of options) so a value starting with `-` can't be read as a flag. Never pass service names or versions to a subshell. Never put shell commands built from the caller's input in `hint`.

**11. Check reads for hidden side effects.**
Make sure `status`, `history` and `logs` don't write caches, check for updates or send telemetry. If they do, document it and turn it off in machine mode.

**12. Add contract tests.**
Pin these with tests:
- schema snapshots
- JSON payloads for each command
- error payloads and their exit codes
- no prompts in machine mode or non-TTY, and no table or color on stdout there
- that `--dry-run` doesn't change anything
- `--env` precedence and `--isolated`
- idempotency-key replay
- interrupt behavior during a rollout
- `DEPLOY_IN_PROGRESS` when two deploys run at once
- that `logs` ends on its own without `--follow`

## Questions for you
- What exactly is "the current build" resolved from today?
- Does a failed rollout roll itself back automatically?
- Does the rollout keep going in the cluster if `shipctl` is killed?

The answers decide what goes in `deploy status`'s `state` values and what the interrupt documentation says.

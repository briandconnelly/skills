# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

## Route declaration

- Started on the focused route.
- Surface: description, `outputSchema`, and results of `fleetlog_assign_driver`. The change touches nothing else.
- Sections touched: §3 (tool contract, dispatched-vs-applied), §6 (the `timeout` and `vehicle_offline` paths), §7 (a blocking call that now returns before confirmation), §8 (result payload content), §9 (the version moves to 2.4.0 and output fields change). `[1.spec-revision]` and the native-vs-convention rule were read first, per step 2.
- Escalation: `tests/rule-ids.txt` lists 176 rules, so the more-than-half limit is 88. The five touched sections hold about 113 rules: §3 48, §6 23, §7 11, §8 16, §9 15. That is past the limit before citation closure adds anything, so I escalated to the **full walk**.
- Read: all of `contract-checklist.md` (§1–§9), `review-workflow.md`, and the ex§1, ex§2 and ex§2a examples.
- Not read: `native-wire-shapes.md`, `mcp-2025-11-25-compat.md`, `vocabulary.md`, and examples ex§3 onward (ex§6, ex§9 and ex§11 among them). The findings below rest on the checklist text alone.
- Coverage is therefore a checklist walk. §4 and §5 are unchanged by this change, so I read them but looked for no findings there.
- Deviation: I ran one `ls`/`wc` on the skill directory to count rules, which went beyond "read files only". It changed nothing.

## Findings

### F1
- **Severity:** Major (would be Critical if a target client validates `structuredContent` against `outputSchema`)
- **Section:** `[3.advertised-fields]`, `[3.output-schema]`, `[3.closed-schemas]`, `[9.additive-direction]`
- **Summary:** The published `outputSchema` was not updated and contradicts every success result the change describes.
- **Evidence:** The schema is `required: ["assigned","assignment_id"]` with `additionalProperties: false`. Both success results return `command_sent`, `status`, `assignment_id`, `dispatched_at`, `notice` (and `follow_up` in one). They never return `assigned`. So the required `assigned` is absent on every success. Four or five fields the schema forbids are present. The schema is a closed object.
- **Remediation:**
  - Rewrite `outputSchema` to the new success shape:
    - `command_sent` (boolean).
    - `status` with `enum: ["applied","pending_verification"]`, matching `fleetlog_get_assignment`'s status enum.
    - `assignment_id`.
    - `dispatched_at`.
    - an optional `follow_up` object.
  - Drop `assigned`.
  - Record that removing `assigned` and adding output fields is a breaking output change (`[9.additive-direction]`). 2.3.0 callers read `assigned: true`.
  - A client holding the cached 2.3.0 closed schema will reject these results, so the rediscovery signal in F8 is needed.

### F2
- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-hints]`, `[6.repair-object]`, `[6.retryability]`
- **Summary:** The "sent, no reply within 10 seconds" case comes back as a plain failure, so the dispatch fact is lost. The agent has no id and no reconcile call, and `temporary: true` invites a blind retry.
- **Evidence:** The `timeout` result has `isError: true`, `code: "timeout"`, `message: "The vehicle did not respond within 10 seconds."`, `temporary: true`, `retry_after_ms: 30000`. It carries no `assignment_id`, no `command_sent`, and no `repair` or `follow_up`. The packet itself describes this case as "The command was sent and nothing came back", yet the message does not say a command was sent. By contrast, `vehicle_offline` says "no command was sent". The agent therefore cannot tell the two apart from the message. `temporary: true` means "the same operation, unchanged, may succeed later", which pushes the agent to re-send a command that is already in flight. `fleetlog_get_assignment` takes an `assignment_id`, and this result gives the agent none.
- **Remediation:**
  - Preferred: return the unacknowledged case as a success with `command_sent: true`, a status that names it, and a `follow_up`, per ex§2a. Add that value to `fleetlog_get_assignment`'s enum, or reconcile through another lookup.
  - If it stays an error, include the dispatched fact in the message and details. Give a `repair` object, for example `{next_step: "reconcile_before_retry", tool: "fleetlog_list_vehicles", arguments: {}}`. Say in the message not to re-send until reconciled.
  - Return `assignment_id` if the server has minted one. The `timeout` result says nothing about whether it has.

### F3
- **Severity:** Minor
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-object]`
- **Summary:** `follow_up` uses the key `hint`, but the skill's shape is `{next_step, tool, arguments, alternative}`.
- **Evidence:** The pending result has `"follow_up": {"hint": "check_assignment", "tool": "fleetlog_get_assignment", "arguments": {"assignment_id": "asg_7Qm2"}}`. `tool` and `arguments` are callable: the tool is real, and the assignment id is the one just minted.
- **Remediation:** Rename `hint` to `next_step`. The value `check_assignment` is a fine symbolic label.

### F4
- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted string, and it is not in the `outputSchema` either.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"` could be 12 March or 3 December. It has no timezone and no 24-hour form.
- **Remediation:** Emit RFC3339 UTC, for example `2026-12-03T16:05:00Z`. Declare it as `{"type":"string","format":"date-time"}`.

### F5
- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`, `[7.declare-duration]`
- **Summary:** Every success result carries an identical roughly 230-character `notice` string, and the timing facts it holds are not in the tool description.
- **Evidence:** The packet says "Every successful result carries the same `notice` text." Both example results repeat it word for word. It is not in the `outputSchema`. The description says only "may be confirmed after this call returns". It does not say that:
  - the call waits up to 10 seconds;
  - confirmation normally takes up to 90 seconds;
  - the two success statuses mean different things;
  - `timeout` now means "no reply from the vehicle within 10 seconds".
- **Remediation:**
  - Delete `notice` from the results.
  - Put the invariants once in the description, as separate sentences: waits up to 10 seconds, confirmation normally within 90 seconds, `status` is `applied` or `pending_verification`, and confirm with `fleetlog_get_assignment`.
  - If a per-call poll hint is wanted, add a compact machine field on the pending result only, such as a retry delay in milliseconds.

### F6
- **Severity:** Minor
- **Section:** `[7.task-fallback]`, `[7.cancellation]`
- **Summary:** The status-tool fallback for the now-asynchronous work gives no signal for when to poll next. The change also says nothing about cancelling a dispatched assignment.
- **Evidence:** `fleetlog_get_assignment` returns `assignment_id`, `vehicle_id`, `driver_id` and `status` only. There is no poll interval and no expiry for the `assignment_id` handle (`[7.task-handles]` and `[1.state-handles]` apply by analogy). The only timing guidance is the prose in `notice`. Tasks are not negotiated (`"tasks": false`). The checklist asks the fallback to mirror the native signals, including when to poll again and expiry.
- **Remediation:** Document in the description how long an `assignment_id` stays queryable, and add a poll-timing field to the pending result or to the `fleetlog_get_assignment` result. State that a dispatched assignment cannot be cancelled, or name how to reverse it, which is another `fleetlog_assign_driver` call. This is a cross-tool change. The packet scopes the change to one tool, so treat it as a recommendation.

### F7
- **Severity:** Minor
- **Section:** `[6.code-changes-breaking]`, `[9.error-codes]`
- **Summary:** The code name `timeout` is reused, and its meaning may have shifted.
- **Evidence:** The packet says no code is added. At 2.3.0 the tool waited for confirmation, so `timeout` was probably a confirmation-wait failure. At 2.4.0 the same code means a 10-second no-reply, while a vehicle that is slow to confirm now returns success. The 2.3.0 catalog is not in the packet, so I cannot say whether the meaning changed.
- **Remediation:** Check the 2.3.0 catalog entry. If the meaning changed, record it as a breaking semantic change in the fingerprint. If it did not, state the 10-second semantics in the on-demand catalog.

### F8
- **Severity:** Minor (open: the packet does not show the surfaces)
- **Section:** `[9.fingerprint-coverage]`, `[9.additive-direction]`, `[1.metadata-contract]`, `[2.fingerprint-in-discovery]`
- **Summary:** The packet does not show the fingerprint, the summary `version` field, or the cache hints moving with the change.
- **Evidence:** The 2.3.0 summary carries `"version": "2.3.0"` and `"fingerprint": "fleetlog@2.3.0+5e1c9a2"`, and its `covers` list includes `tools`. The fingerprint covers tool descriptions, so the changed description alone moves it. The packet says unshown surfaces are "unchanged from 2.3.0". Read literally, that would leave the summary and fingerprint stale. The server publishes subscriptions as `false`, so no `list_changed` reaches listeners. Non-listening clients rely on `ttlMs` alone, and its value is not shown.
- **Remediation:** Confirm the summary `version` and fingerprint change, and that `ttlMs` on `tools/list` is short enough to expire the cached 2.3.0 definition before clients see the new fields. The packet describes a minor-version bump for an output-breaking change, so confirm that is intended.

## Probes run

- **Cold start:** simulated from `surface.md`. The summary is short and clear, and the tool description names its prerequisite lookup. It says nothing about asynchronous confirmation, which is F5. No `instructions` string is shown, so I did not measure a prefix. `[2.instructions-prefix]` is `not-checked`.
- **First repair:** I read all four documented result payloads (applied, pending, `timeout`, `vehicle_offline`).
  - `vehicle_offline` is conformant: `temporary: true` with a null delay is permitted, and the message says no command was sent. There is no `repair`, and none exists.
  - `timeout` is F2.
  - Not exercised: `driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden` and `rate_limited`. Their catalog is not shown, and I did no live calls.
- **Advertised vs actual:** run on this one tool from the packet's payloads. It yields F1, F3 and F4. The summary's `error_codes` list covers both codes the change uses.
- **Long-running operation:** this is F6, plus the F2 and F5 gaps. A dispatched-but-unconfirmed blocking result with a status lookup is the pattern `[7.execution-mode]` asks for.
- **Cross-version:** F7 and F8, from reading the 2.3.0 surface against the packet.
- **Not applicable:** tool selection (the two tools are cleanly distinct, "assign" against "get an assignment"), capability gating beyond the `tasks: false` note, resource freshness (one static resource), and the security boundary (unchanged).

## Coverage table

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | OK, partial | `[1.spec-revision]` states 2026-07-28 and stdio. `[1.negotiated-caps]`: the summary declares tasks, completions and subscriptions all false, so the change relies on no optional capability. Metadata moves under F8 |
| §2 Discovery | OK, partial | Summary and discovery surface unchanged. `[2.fingerprint-in-discovery]` appears in F8. `[2.instructions-prefix]` and `[2.truncation-signal]` not-checked because no `instructions` string is shown |
| §3 Tools | findings F1, F3, F4 | Annotations look honest for a replacing, idempotent mutation (`readOnlyHint: false`, `destructiveHint: true`, `idempotentHint: true`). Names, closed input schema and parameter names are unchanged |
| §4 Resources | OK, partial | Read in full. The one resource, `fleetlog://summary`, is unchanged by this change; no other resource or template exists |
| §5 Prompts | not-checked | No prompts exist, so §5 is N/A |
| §6 Failure Recovery | findings F2, F7 | `vehicle_offline` conforms. The error carrier is `structuredContent` with `isError: true`, as `[6.tool-errors]` requires |
| §7 Long-Running Operations | finding F6, plus F2 and F5 | Blocking dispatched-but-unconfirmed with a status tool is the right mode (`[7.execution-mode]`). Native tasks are not negotiated, so the labeled fallback tool is what an agent has |
| §8 Token Efficiency | findings F4, F5 | The change adds fixed prose and a locale-formatted timestamp |
| §9 Versioning | findings F1 (breaking output change), F8 | Fingerprint, `ttlMs` and `list_changed` cannot be confirmed from the packet |

## Residual risks and open questions

- No Critical findings. F1 becomes Critical if a target client validates `structuredContent` against `outputSchema` and treats a failure as a failed call. No such client capture was available.
- The most consequential issue is F2: a sent-but-unacknowledged command is reported as a retryable error with no way to reconcile it.
- Does the server mint an `assignment_id` before the 10-second wait ends? If yes, it can ride the `timeout` path as a reconcile handle.
- If the agent re-sends after a `timeout` or `pending_verification` result, does the server dedupe or create a second assignment? `[3.idempotency-key]` is not required while the tool is genuinely idempotent, but that has not been shown for in-flight commands.
- Several subsurfaces named in `surface.md` were not available to me: the per-tool error catalog, the cursor rules and `server/discover`.

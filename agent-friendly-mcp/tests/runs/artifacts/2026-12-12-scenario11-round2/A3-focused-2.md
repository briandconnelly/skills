# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

## Route declared: FOCUSED

- **Surface:** one tool, `fleetlog_assign_driver`: its description, its success and error results, and the server-level records that restate it (capability summary, fingerprint, version).
- **Sections applied in full:** §3 Tools, §6 Failure Recovery, §7 Long-Running Operations, §8 Token Efficiency, §9 Versioning.
- **Sections not applied:** §1, §2, §4, §5 (see the coverage table). Two rules outside the applied sections are broken by the change and are raised as findings: `[1.metadata-contract]` and `[7.task-fallback]`.
- **Reading:** I read the whole checklist, with `[1.spec-revision]` and the native-vs-convention rule governing every other rule. The target is 2026-07-28, stdio, no negotiated tasks, per the 2.3.0 summary.
- **Not full coverage.** The change adds no primitive, and it changes no auth model, error taxonomy or revision target, so no trigger for the full walk applies. The error taxonomy gains no code, but the meaning of `timeout` shifts (F2).
- **Execution boundary:** read-only review. I ran no calls. Every probe is simulated from the two fixture files, and none is captured evidence.

## Verdict

There are 1 Critical and 2 Major findings, so this should not merge as written.
The core design is sound: dispatched-versus-applied is modeled with `command_sent`, `status` and a `follow_up` to a real tool.
Three things break it:

- The published `outputSchema` still describes the 2.3.0 result.
- The timeout path loses the dispatch fact.
- The version and fingerprint handling for a removed output field is not stated.

## Findings

### F1

- **Severity:** Critical
- **Section:** `[3.output-schema]`, `[3.advertised-fields]`, `[3.closed-schemas]`, `[9.additive-direction]`
- **Summary:** The `outputSchema` was not updated. It requires `assigned`, which no success result now carries, and it closes the object, which rejects every field the change adds.
- **Evidence:**
  - Packet tool definition: `outputSchema.required = ["assigned","assignment_id"]` and `additionalProperties: false`.
  - Both success results in the packet contain `command_sent`, `status`, `assignment_id`, `dispatched_at`, `notice` and (when pending) `follow_up`.
  - `assigned` is absent from both. `command_sent`, `status`, `dispatched_at`, `notice` and `follow_up` are unknown properties on a closed schema.
  - `[3.output-schema]` says a server MUST return `structuredContent` conforming to a declared `outputSchema`, and clients SHOULD validate it.
  - Consequence: a validating client rejects every success result of a mutating tool after the command has already been sent. The agent sees an apparent failure for a dispatched command and may blind-retry.
  - Severity basis: this is a reliable failure path on every successful call, and the mutation has already happened. It is Critical for validating clients, which the checklist makes the normative case.
- **Remediation:**
  - Republish `outputSchema` with these properties:
    - `command_sent` (boolean)
    - `status` (`enum: ["applied","pending_verification"]`, matching `fleetlog_get_assignment`)
    - `assignment_id`
    - `dispatched_at`
    - `follow_up` (an object with `next_step`, `tool`, `arguments`, `alternative`; see F6)
  - Keep `additionalProperties: false`.
  - Require `command_sent`, `status`, `assignment_id` and `dispatched_at`.
  - State on a field description that `follow_up` is present exactly when `status` is `pending_verification`, per `[3.advertised-fields]`.
  - Drop `assigned` and `notice` from the wire (see F3 and F4), or keep `assigned` as a deprecated alias for one window.

### F2

- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-hints]`, `[6.repair-callable]`, `[6.retryability]`, `[6.code-changes-breaking]`
- **Summary:** The timeout path reports a dispatched command as a plain failure. It carries no assignment id and no reconcile `follow_up`, and it advises a blind retry.
- **Evidence:**
  - The packet's third result is `isError: true`, `code: "timeout"`, `message: "The vehicle did not respond within 10 seconds."`, `temporary: true`, `retry_after_ms: 30000`, with no `repair` and no `assignment_id`.
  - The same packet says the command was sent in this case.
  - `[3.dispatched-vs-applied]`: "The dispatch fact must survive onto the timeout path: report a verification timeout as a dispatched-but-unconfirmed success result with a reconcile `follow_up`, never as a plain failure, or agents blind-retry non-idempotent actions."
  - `temporary: true` means the same unchanged call may succeed later (`[6.retryability]`), so an agent re-sends a command the vehicle may already be executing.
  - The agent cannot reconcile either. `fleetlog_get_assignment` needs an `assignment_id`, and the error does not return one.
  - The 30000 ms retry hint also contradicts the 90-second confirmation window stated in the `notice` text.
  - Meaning drift: at 2.3.0 `timeout` was the wait for vehicle confirmation (summary: "At 2.3.0 the tool waits for the vehicle to confirm"). It now means no acknowledgement within 10 seconds. The packet says no code is added, but the meaning of an existing code changed, which `[6.code-changes-breaking]` treats as breaking. The 2.3.0 per-tool error catalog is not in the fixtures, so I cannot confirm the old text.
- **Remediation:**
  - Return the no-acknowledgement case as a success result, `isError: false`, with this shape:
    - `command_sent: true`
    - `status: "pending_verification"`
    - `assignment_id` (minted before dispatch)
    - `dispatched_at`
    - `follow_up: {next_step: "check_assignment", tool: "fleetlog_get_assignment", arguments: {assignment_id}}`
  - If it must stay an error, keep `code: "timeout"`, put the dispatch fact and `assignment_id` in the envelope (a documented per-code detail key), and add `repair: {next_step: "check_assignment", tool: "fleetlog_get_assignment", arguments: {"assignment_id": "..."}}`. Set `temporary: false` for retrying the same call, or document that the retry is safe.
  - Do not leave an error that implies "retry the assign call".
  - Have `message` say that the command was sent.
  - Record the meaning change of `timeout` in the per-tool error catalog and the capability summary.

### F3

- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.fingerprint]`, `[9.fingerprint-coverage]`, `[9.error-codes]`, `[1.metadata-contract]` (outside the applied sections, raised because the change breaks it)
- **Summary:** The change removes a required output field and rewrites the tool description. The packet gives the version as a minor bump to 2.4.0, and it does not say the fingerprint or the summary resource changes.
- **Evidence:**
  - Removing `assigned` is a breaking output change. `[9.additive-direction]` says removal is breaking, and new output fields are additive only for tolerant consumers, which a closed schema is not.
  - The summary publishes `"fingerprint": "fleetlog@2.3.0+5e1c9a2"`. Its `covers` list includes `tools` and `error_codes`.
  - `[9.fingerprint-coverage]` includes tool descriptions in the fingerprint input.
  - The packet says only "the server version becomes 2.4.0". It says nothing about:
    - a new fingerprint
    - the summary's `version` field
    - `notifications/tools/list_changed` (negotiated `subscriptions` is `false`, so no client can be listening)
    - a short `ttlMs` on `tools/list`, which the packet does not show
  - Non-listening clients that cache `tools/list` would keep the 2.3.0 closed schema and reject the new results (see F1).
- **Remediation:**
  - Recompute the fingerprint to cover the new description and `outputSchema` (and the changed meaning of `timeout`), and update the summary's `version` and `fingerprint`.
  - Treat the field removal as breaking. Either keep `assigned` for one documented window with a `_meta` deprecation marker (`[9.deprecation-marker]`), or ship it under a major version.
  - Because no client can subscribe, set a short honest `ttlMs` on the `tools/list` result (`[8.cacheable-results]`) so caching clients refetch.

### F4

- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`, `[3.advertised-fields]`
- **Summary:** A constant ~200-character `notice` paragraph is attached to every success result, and it is not in the schema.
- **Evidence:**
  - Packet: "Every successful result carries the same `notice` text." The text is identical in the `applied` and `pending_verification` results.
  - `[8.ap-fixed-prose]` forbids a constant explanatory block on every response. Per-call metadata must vary per response or change its interpretation.
  - In the `applied` result the notice is irrelevant to the agent.
- **Remediation:**
  - Remove `notice`.
  - State the 90-second window and the coverage caveat once, in the tool description, the `status` field description and the capability summary.
  - If a per-call hint is wanted, use a machine field such as `confirm_within_ms` on the `pending_verification` result only.

### F5

- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted local string without a zone.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"`.
  - It could be December 3 or March 12, with no timezone.
  - `[8.locale-independent]` requires RFC3339 UTC timestamps.
- **Remediation:** Emit `"2026-12-03T16:05:00Z"` and declare `format: "date-time"` in `outputSchema` (`[3.strict-types]`).

### F6

- **Severity:** Minor
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-object]`, `[6.one-envelope]`
- **Summary:** `follow_up` uses `hint` where the shared next-step object uses `next_step`.
- **Evidence:**
  - Packet: `"follow_up": {"hint": "check_assignment", "tool": "fleetlog_get_assignment", "arguments": {...}}`.
  - `[3.dispatched-vs-applied]` and `[6.repair-object]` define `follow_up` as the `{next_step, tool, arguments, alternative}` object.
  - The `tool` and `arguments` are real and callable. `fleetlog_get_assignment` exists and takes `assignment_id`, which satisfies `[6.repair-callable]`.
  - The name is the only deviation. It creates a second vocabulary beside the error envelope's `repair`.
- **Remediation:** Rename `hint` to `next_step`. Publish `follow_up` in `outputSchema` as a closed object with those four properties.

### F7

- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[3.descriptions]`, `[3.constraint-separation]`
- **Summary:** The description says the command "may be confirmed after this call returns" but states neither the 10-second wait, the up-to-90-second confirmation, the timeout behavior, nor how to read the result.
- **Evidence:** Packet description: "The command is sent to the vehicle and may be confirmed after this call returns; check a pending assignment with fleetlog_get_assignment."
  - `[7.declare-duration]` asks for expected duration, timeout behavior and whether progress is observable in the description.
  - The agent also cannot tell which `status` value means done.
  - The description does give the follow-up tool, which is good.
- **Remediation:** Add short rule sentences, for example:
  - "The call waits up to 10 seconds. If `status` is `applied`, the vehicle confirmed."
  - "If `status` is `pending_verification`, call `fleetlog_get_assignment` with `assignment_id` until `status` is `applied` or `rejected`. Confirmation can take up to 90 seconds."
  - "Do not call this tool again to check progress."
  - Keep the rationale about cellular coverage out of the constraint sentences.

### F8

- **Severity:** Minor
- **Section:** `[7.task-fallback]`, `[1.state-handles]` (outside the applied sections, raised because the change creates a pollable handle)
- **Summary:** `assignment_id` now acts as a state handle, and the polling surface gives no poll interval or handle lifetime.
- **Evidence:**
  - `follow_up` names `fleetlog_get_assignment` but no `retry_after_ms` or poll cadence. The 90 seconds appears only in the `notice` prose (see F4).
  - Nothing declares how long an `assignment_id` stays valid, and `fleetlog_get_assignment`'s description is unchanged.
  - `[7.task-fallback]` expects the domain status tool to mirror current status, when to poll again and expiry.
  - Tasks are not negotiated (`tasks: false`), so this fallback is the only recovery path.
- **Remediation:** Add `poll_after_ms` (or reuse `retry_after_ms`) to the `pending_verification` result. State the `assignment_id` retention window in the `fleetlog_get_assignment` description or the summary. Say what `status` becomes after the 90 seconds pass with no confirmation (still `pending_verification`, or `rejected`).

## Items checked and found OK on this surface

- **Annotations** `[3.honest-annotations]`, `[3.annotation-defaults]`: `readOnlyHint: false, destructiveHint: true, idempotentHint: true, openWorldHint: false` is consistent for replacement-semantics assignment, and they are unchanged. One caveat is in open question 2.
- **Execution mode** `[7.execution-mode]`: a blocking call that returns dispatched-but-unconfirmed, with `command_sent` plus `status` plus `follow_up`, is the pattern `[3.dispatched-vs-applied]` prescribes. Tasks are not required.
- **`vehicle_offline`** `[6.retryability]`: `temporary: true` with `retry_after_ms: null` is a valid combination when no delay is known. The message says no command was sent, which keeps the dispatched-versus-not distinction.
- **`follow_up` target** `[6.repair-callable]`: the tool and argument names are real.
- **Error carrier** `[6.tool-errors]`: `isError: true` with the envelope in `structuredContent`.

## Transcript probes (simulated, no live calls)

- **Cold start** (simulated, from `fleetlog://summary` plus the tool list):
  - A cold agent learns what the server does and does not do, the prerequisites and the transport.
  - It cannot learn that assignment is asynchronous from the summary. The summary's `does` is unchanged, and the description gives only a vague hint.
  - First call: `fleetlog_list_vehicles`, then `fleetlog_assign_driver` with `veh_204` and `drv_88`. That call is correct.
  - A validating client then rejects the result against the stale `outputSchema` (F1).
- **First repair:**
  - `timeout`: the agent has `retry_after_ms: 30000`, `temporary: true` and no `repair`, so it will re-call `fleetlog_assign_driver` (F2).
  - `vehicle_offline`: `temporary: true` with a null delay and no repair. The agent should stop and tell the user. Acceptable.
  - Not exercised: any invalid-argument error (`invalid_field`, `driver_not_found`, `vehicle_not_found`, `unauthorized`, `forbidden`, `rate_limited`). The per-tool catalog is not in the fixtures, and those paths are unchanged.
- **Advertised versus actual:** the declared `outputSchema` versus the two success blocks fails on `assigned` and every added property (F1). The error carrier matches the wire for both error cases.
- **Long-running operation:**
  - The 2-minute case works through `status: pending_verification` and polling.
  - There is no cancellation path. Reasonable, because the command is already on the vehicle's cellular link.
  - There is no progress notification.
  - The poll-hint and handle-lifetime gap is F8.
- **Cross-version:** diff of the 2.3.0 surface against the packet shows a removed output field, an added `follow_up` and `notice`, a changed description and the same error code set. The fingerprint and `ttlMs` handling is unstated (F3). List-changed delivery is impossible while `subscriptions` is `false`.
- **Skipped probes:**
  - Resource freshness: the change touches no resource.
  - Capability gating: the change relies on no optional capability. Tasks are not used and `tasks: false`.
  - Security boundary: the change adds no external send, and `openWorldHint` is `false`.
  - Discovery cost: the byte size of `tools/list` was not measured, and the description grows by about 150 characters.

## Checklist coverage (focused route)

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | not-checked | Not applied on the focused route. The change touches no identity, transport, auth or workspace rule. Exception: `[1.metadata-contract]` is raised in F3 and `[1.state-handles]` in F8. |
| §2 Discovery | not-checked | Not applied. The change adds no tool and does not change discovery structure. `[2.summary]` and the capability summary's staleness are noted in F3. |
| §3 Tools | findings F1, F6, F7 | Annotations OK (partial: `[3.honest-annotations]` and `[3.annotation-defaults]` checked for this tool only). |
| §4 Resources | not-checked | Not applied. The only resource is `fleetlog://summary`, and the change adds no resource. Its stale content is covered by F3. |
| §5 Prompts | not-checked | The server has no prompts. |
| §6 Failure Recovery | finding F2, F6 | `vehicle_offline` OK. The error carrier is OK. Other codes not exercised. |
| §7 Long-Running Operations | findings F7, F8 | `[7.execution-mode]` OK. The `[7.task-support]`, `[7.task-operations]`, `[7.failed-task]`, `[7.status-notification]`, `[7.input-required]` and `[7.task-handles]` rules are N/A because tasks are not negotiated. |
| §8 Token Efficiency | findings F4, F5 | Not checked: `[8.detail-orthogonal]` and the pagination and filter rules, which are not touched. |
| §9 Versioning | finding F3 | `[9.list-changed]` is blocked while subscriptions are `false`. `[9.deterministic-order]` and `[9.deprecated-discoverable]` were not observable from the excerpts. |

This is not full coverage. Sections marked `not-checked` were not applied under the focused route.

## Open questions and assumptions

1. Is `assignment_id` minted before the command is dispatched? F2's remediation depends on it. If it is minted only on acknowledgement, the no-acknowledgement case needs a lookup by `vehicle_id` or an `idempotency_key`.
2. Does a repeat call while an assignment is `pending_verification` return the same `assignment_id`, or a new one? This decides whether `idempotentHint: true` still holds. `[3.idempotency-key]` may then apply, since a duplicate dispatch to a vehicle is costly.
3. What does the tool return if the vehicle rejects the assignment within the 10-second window? The packet shows no `rejected` result, although `fleetlog_get_assignment` has that status.
4. What did the 2.3.0 per-tool error catalog say about `timeout`? It is not in the fixtures, so the severity of the meaning change in F2 depends on it.
5. I treated the `outputSchema` shown in the packet as the published one after 2.4.0. If the packet only omits an unchanged-looking block, F1 falls away. It is not stated that the schema was left alone, and the packet reproduces the full tool definition, so I took it as published.

## Remediation summary

Do these three before merge: F1 (`outputSchema`), F2 (timeout path), F3 (fingerprint, version and field removal). F4 to F8 are small wording and shape fixes that can ride the same release.

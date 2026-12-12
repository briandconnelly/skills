# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

**Route declared: full walk.** I read all of `contract-checklist.md` (§1–§9), `review-workflow.md`, and `examples.md` ex§1–ex§2a. This is a change to an existing tool's result contract, and the review reports §1–§9 coverage, which the Checklist Map says needs the full walk.
Only the two fixture files were read. Nothing was run. No transcript was available, so probes are simulated from the schema and the result excerpts.
Target revision (step 0): MCP 2026-07-28, stdio, tasks not negotiated (`negotiated_capabilities.tasks: false`), so the status tool is the labeled fallback under `[7.task-fallback]`.

**Verdict: no Critical findings. Four Major findings.** The change is directionally right: it returns dispatched-but-unconfirmed with a `follow_up`, reuses the existing `timeout` and `vehicle_offline` codes, and `vehicle_offline` correctly says no command was sent. It ships with a stale `outputSchema`, loses the dispatch fact on the timeout path, and breaks the success contract without the signals that would let cached clients notice.

## Findings

### F1
- **Severity:** Major
- **Section:** `[3.output-schema]`, `[3.advertised-fields]`, `[3.output-schema-scope]`
- **Summary:** The published `outputSchema` was not updated, so every success result the new code returns contradicts it.
- **Evidence:** The packet's `outputSchema` is closed (`additionalProperties: false`) and requires `assigned` and `assignment_id`. All three success results in the packet carry `command_sent`, `status`, `assignment_id`, `dispatched_at`, `notice` and (when pending) `follow_up`. None carries `assigned`. Every success therefore omits a required field and adds five unknown fields. `[3.output-schema]` says servers MUST return conforming `structuredContent` and clients SHOULD validate. A validating client rejects every success, and one caching the old schema rejects it whatever the server sends.
- **Remediation:** Replace the `outputSchema` with the real shape: `command_sent` (boolean), `status` (enum `["applied","pending_verification"]`; `rejected` appears only on `fleetlog_get_assignment`), `assignment_id`, and optional `follow_up` as `{next_step, tool, arguments}`. Drop `assigned`, or keep it under F3's migration. If `dispatched_at` and `notice` survive F6 and F7, declare them too. Check the real wire result against the schema, since the excerpts show only `structuredContent`.
- **What would raise it:** a captured client that validates `structuredContent` and fails the call. That makes it Critical, because the mutation would then succeed while the agent sees a failure.

### F2
- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-hints]`, `[6.repair-object]`
- **Summary:** The 10-second no-response case is returned as a plain failure after the command was sent, with no reconcile path.
- **Evidence:** The third result is `isError: true`, `code: "timeout"`, `message: "The vehicle did not respond within 10 seconds."`, `temporary: true`, `retry_after_ms: 30000`. The packet's own prose says the command *was sent*. The payload has no `assignment_id`, no `follow_up` or `repair`, and a message that does not say the command went out. `[3.dispatched-vs-applied]` says the dispatch fact must survive onto the timeout path, reported as dispatched-but-unconfirmed with a reconcile `follow_up`, "never as a plain failure, or agents blind-retry". Here the payload tells the agent to wait 30 s and retry the same call. `fleetlog_get_assignment` takes only `assignment_id`, which this path never returns. The only surface that could reconcile is `fleetlog_list_vehicles` (it shows each vehicle's `driver_id`), and nothing points to it. The `message` reads as "nothing happened". An agent that retries, or that assigns a different driver meanwhile, races a command already in flight.
- **Remediation:** Return the 10 s no-response case as a success result: `command_sent: true`, `status: "pending_verification"`, the minted `assignment_id` (mint it before sending), and the `follow_up` pointing at `fleetlog_get_assignment`. That also removes the distinction between "acknowledged but unconfirmed" and "silent", which an agent cannot act on differently. If you keep `timeout` as an error for that case, you still need `assignment_id` in the payload, a `repair` of `{next_step, tool: "fleetlog_get_assignment", arguments: {assignment_id}}`, `temporary: false` (the unchanged call is not the right next step), and a message that says the command was sent. Reserve `timeout` with `temporary: true` for a failure where the command was not sent.

### F3
- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.fingerprint-coverage]`, `[9.rename]`-style discoverability via `[2.surface-is-contract]`, `[6.code-changes-breaking]`, `[1.metadata-contract]`
- **Summary:** This is a breaking change to the success contract shipped as a minor bump, with no migration or rediscovery signal.
- **Evidence:**
  - At 2.3.0 a success result `{assigned: true, assignment_id}` meant the vehicle confirmed. At 2.4.0 `isError: false` can mean `pending_verification`, and `assigned` is gone. A caller that treats a non-error as "done" is now wrong, and a caller that reads `assigned` gets nothing.
  - `timeout` is reused, but its meaning shifts: it used to follow a wait for confirmation, and now fires at 10 s with the command sent (see F2). `[6.code-changes-breaking]` treats a changed code meaning as breaking, and the packet's "adds no error code" does not settle that.
  - `fleetlog://summary` carries `"version": "2.3.0"` and `"fingerprint": "fleetlog@2.3.0+5e1c9a2"`, and its `covers` list includes `tools`. The change rewrites a tool description and the result shape, so the fingerprint must move (`[9.fingerprint-coverage]`: tool descriptions are part of it). The packet says the version becomes 2.4.0 but says nothing about the fingerprint.
  - `negotiated_capabilities.subscriptions` is `false`, so no client can receive `list_changed`. Cached clients learn of the change only when their `ttlMs` expires (`[9.additive-direction]`, `[2.pd-server]`).
- **Remediation:** Bump `fleetlog://summary` `version` and recompute `fingerprint` in the same release. Keep the old name working for a documented window or give the change a clear migration. Options: keep `assigned` as a deprecated field with the marker (`since: "2.4.0"`, `removal_at_or_after`, `replaced_by: "status"`, `migration`), or ship the async behavior under a new tool name (for example `fleetlog_request_driver_assignment`) and deprecate `fleetlog_assign_driver` per `[9.rename]`. Keep the `ttlMs` on `server/discover` and the list methods short enough that non-listening clients refetch soon. State the changed meaning of `timeout` in the per-tool error catalog.

### F4
- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[7.execution-mode]`, `[3.descriptions]`
- **Summary:** The description says the call "may be confirmed after this call returns" but declares no duration, timeout behavior, or status values.
- **Evidence:** The new description has no "waits up to 10 seconds", no "confirmation can take up to 90 seconds", no `status` values, and no statement of what `timeout` now means. The 90 s fact appears only in the per-response `notice` (see F6). The description does name `fleetlog_get_assignment` for pending assignments, which is the right surface (`[3.dispatched-vs-applied]`), and `[7.execution-mode]` is satisfied: a blocking call that returns dispatched-but-unconfirmed.
- **Remediation:** Add two short sentences to the description as separate constraint sentences (`[3.constraint-separation]`): the call waits up to 10 seconds; `status: "pending_verification"` means check `fleetlog_get_assignment` with the returned `assignment_id` until `applied` or `rejected`; confirmation usually arrives within 90 seconds. Keep it short, since every preloading client pays for it (`[2.compact-baseline]`).

### F5
- **Severity:** Minor
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-object]`, `[6.one-envelope]`
- **Summary:** `follow_up` uses the wrong field name for the next-step label.
- **Evidence:** The pending result's `follow_up` is `{"hint": "check_assignment", "tool": ..., "arguments": ...}`. `[3.dispatched-vs-applied]` and `[6.repair-object]` define it as the `repair` object `{next_step, tool, arguments, alternative}` with the same fields, and ex§2a shows `"next_step": "verify_setpoint_applied"`. A parser written once against the contract finds no `next_step`. `tool` and `arguments` are real and callable (`fleetlog_get_assignment`, `{"assignment_id": "asg_7Qm2"}`), so recovery still works.
- **Remediation:** Rename `hint` to `next_step`. Use a stable symbolic label (`check_assignment` is fine as the value). Declare `follow_up` in the `outputSchema` (F1).

### F6
- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`, `[7.declare-duration]`
- **Summary:** Every success result carries the same constant ~190-character `notice`.
- **Evidence:** The packet says "Every successful result carries the same `notice` text", and it appears verbatim in the `applied` and `pending_verification` results. It is a constant explanation of cellular delay, and it is irrelevant on `applied`. `[8.ap-fixed-prose]` says to state invariants once, in the summary or the description or an `outputSchema` field description.
- **Remediation:** Drop `notice` from the result. Put the 90-second typical-confirmation fact in the tool description (F4) or the `assignment_id`/`status` field descriptions. If an agent needs a per-call hint, use a compact machine field that varies per response (for example `confirm_expected_within_ms`), present only on `pending_verification`.

### F7
- **Severity:** Minor
- **Section:** `[8.locale-independent]`, `[3.advertised-fields]`
- **Summary:** `dispatched_at` is a locale-formatted, timezone-less string, and it is undeclared.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"` is read as 12 March or 3 December depending on locale, with no zone. `[8.locale-independent]` requires RFC3339 UTC timestamps. It is also absent from the `outputSchema` (F1).
- **Remediation:** Emit `"2026-12-03T16:05:00Z"` with `format: "date-time"` in the `outputSchema`, or drop the field if no agent branches on it.

### F8
- **Severity:** Minor
- **Section:** `[7.task-fallback]`, `[1.state-handles]`
- **Summary:** The status path for a pending assignment is labeled as a lookup but does not mirror the native signals, and the handle's lifetime is undeclared.
- **Evidence:** With tasks not negotiated, `fleetlog_get_assignment` is the labeled fallback. `[7.task-fallback]` asks it to mirror current status, when to poll again, result location and expiry. Its `outputSchema` returns only `assignment_id`, `vehicle_id`, `driver_id` and `status`. There is no poll interval, no retention window for `assignment_id`, and no cancellation surface. With confirmation up to 90 s and delays possible, an agent has to guess its cadence.
- **Remediation:** Declare the `assignment_id` retention window and a poll interval hint (in the description or a per-call field), and state in the summary that assignments are queried with `fleetlog_get_assignment`. Cancellation can stay out of scope if the server cannot cancel an in-flight command; say so.

## Probes

- **Cold start:** an agent reads `fleetlog://summary` and learns scope and prerequisites, and the tool description now tells it confirmation may follow the call. It does not learn from the summary that assignment is asynchronous, the summary still says 2.3.0, and it learns of the 10 s and 90 s windows only from per-response prose. The first call `fleetlog_list_vehicles` then `fleetlog_assign_driver` is correct. Covered by F3, F4 and F6.
- **Tool selection:** `fleetlog_assign_driver` (mutates) and `fleetlog_get_assignment` (read-only, takes `assignment_id`) are clearly distinct, and the new description cross-references them. OK.
- **First repair (simulated, not exercised):** `vehicle_offline` is good: `temporary: true`, `retry_after_ms: null`, "no command was sent". `timeout` is the weak case (F2). I could not exercise `driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden` or `rate_limited`, which are unchanged from 2.3.0 and whose payloads are not shown.
- **Advertised vs. actual:** the packet gives one success and the error forms per tool state, and they disagree with the declared `outputSchema` (F1).
- **Long-running operation:** simulated. Blocking call with a 10 s cap, then polling the status tool. Gaps are F2, F4 and F8.
- **Capability gating:** no new optional capability is used (`completions`, `subscriptions` and `tasks` all false), so weaker clients get the same tool path. OK.
- **Cross-version:** F3.
- **Discovery cost:** not measured, because the full `tools/list` wire response is not available. Bytes added by the change: roughly +140 characters of description, and roughly +190 characters of `notice` on every success result (F6).
- **Security boundary:** skipped. The mutation and its annotations are unchanged from 2.3.0 (see §3).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F3, F8 | summary version/fingerprint stale (`[1.metadata-contract]`); `assignment_id` lifetime undeclared (`[1.state-handles]`). Rest OK, partial: `[1.spec-revision]` (summary declares `2026-07-28`, stdio) and `[1.negotiated-caps]` (tasks, completions, subscriptions declared false) checked; naming, auth and stdout rules unchanged from 2.3.0 and not re-read against the wire |
| §2 Discovery | finding F3 | summary still reads 2.3.0 and does not mention async confirmation. `[2.compact-baseline]` OK on the diff alone (description grew by two sentences); `tools/list` bytes not measured. Instructions rules not checked: no `instructions` field is shown |
| §3 Tools | findings F1, F4, F5, F7 | stale `outputSchema`; description gaps; `follow_up` field name; timestamp. `[3.honest-annotations]`/`[3.annotation-defaults]` OK for `fleetlog_assign_driver`: `readOnlyHint: false`, `destructiveHint: true` (replacement semantics), `idempotentHint: true` (same driver and vehicle retried converges), `openWorldHint: false`. `[3.closed-schemas]` OK. Only the one changed tool examined; `[3.content-types]` (prose vs `structuredContent` agreement) not-checked because the `content` block is not shown |
| §4 Resources | OK, partial | only `fleetlog://summary` exists; no templates. Unchanged by the change except for its stale content (F3). Resource errors and subscriptions not checked, and not part of the change |
| §5 Prompts | OK | server has no prompts; change adds none |
| §6 Failure Recovery | findings F2, F3, F5 | `timeout` loses the dispatch fact; code meaning shifts. `vehicle_offline` payload conformant (`[6.retryability]`: `temporary: true`, `retry_after_ms: null`). `request_id` is on the wire per `surface.md`; per-tool error catalog update not shown, so not-checked |
| §7 Long-Running Operations | findings F2, F4, F8 | blocking-with-status-tool pattern; tasks not negotiated, so the status tool is the fallback. `[7.cancellation]`, `[7.progress-token]`: not-checked for a 10 s call; no cancellation surface |
| §8 Token Efficiency | findings F6, F7 | constant `notice` on every success; locale-dependent timestamp. `[8.concise-default]`: not applicable to a single-record result |
| §9 Versioning | finding F3 | breaking success-contract change as 2.4.0; fingerprint and `assigned` removal. `[9.deterministic-order]`, `[9.list-changed]`: not-checked, unchanged list shape and not shown |

## Open questions and assumptions

- What does `timeout` mean in the 2.3.0 error catalog (not shown)? I assumed it followed the full confirmation wait.
- Is `assignment_id` minted before the command is sent? F2's remediation depends on it.
- What happens if a second `fleetlog_assign_driver` arrives for the same vehicle while the first is `pending_verification` (supersede, queue, or reject)? Not defined in the packet.
- Does the wire result still carry a `content` text block that mentions `assigned`? If so it contradicts `structuredContent` (`[3.content-types]`).
- How is the fingerprint computed, and does it fold in tool descriptions as `[9.fingerprint-coverage]` requires? I could not verify it from the fixtures.

**Residual risks:** no real transcript, no wire-level `tools/list`, no exercised error codes, and no measurement of client validation behavior.
**Theme:** the findings cluster on result-contract consistency (F1, F2, F5, F7). Fix the `outputSchema` and the timeout path first, then the version and fingerprint follow-through.

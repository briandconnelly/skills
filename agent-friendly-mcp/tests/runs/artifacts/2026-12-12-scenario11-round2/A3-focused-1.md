# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

## Route declaration

**Route: focused.**
The change is scoped to one known surface: the description, result shapes and two error paths of `fleetlog_assign_driver`.
It adds no primitive, does not touch the auth model, adds no error code, and does not change the protocol-revision target, so none of the full-walk triggers in SKILL.md's Checklist Map applies.

- **Surface:** `fleetlog_assign_driver` (description, `outputSchema`, success results, `timeout` and `vehicle_offline` results).
- **Sections applied in full:** §3 Tools, §6 Failure Recovery, §7 Long-Running Operations, §8 Token Efficiency, §9 Versioning.
- **Reading:** the whole checklist was read. `[1.spec-revision]` and the native-vs-convention rule were applied to every rule. The target is MCP 2026-07-28 (`surface.md`: "targets MCP 2026-07-28"), so the wire shapes are judged against that revision.
- **Not applied:** §1, §2, §4, §5. Each is reported `not-checked` below with its reason. This is not full §1–§9 coverage.
- **Outside the named sections:** `[1.metadata-contract]` and `[9.fingerprint-coverage]` are raised because the change breaks them (F6).

## Findings

### F1

- **Severity:** Major
- **Section:** `[3.output-schema]`, `[3.advertised-fields]`, `[3.closed-schemas]`
- **Summary:** The published `outputSchema` of `fleetlog_assign_driver` matches none of the new success results.
- **Evidence:** `packet-a.md` leaves the `outputSchema` unchanged: `required: ["assigned", "assignment_id"]` and `additionalProperties: false`.
  All three success shapes omit `assigned`, so the required field is never populated.
  They also carry `command_sent`, `status`, `dispatched_at`, `notice` and `follow_up`, which a closed schema rejects.
  `[3.output-schema]` says servers MUST return conforming `structuredContent`, and clients SHOULD validate it.
- **Why not Critical:** the packet shows no validating client rejecting a result. A client that does validate would reject every success result of a mutating tool after the command was already sent. Captured validation behaviour on a target client would raise this to Critical.
- **Remediation:** Rewrite the `outputSchema` to the new success shape.
  - `command_sent`: boolean
  - `status`: enum `["applied", "pending_verification"]`
  - `assignment_id`: string
  - `dispatched_at`: RFC3339 string (see F4)
  - `follow_up`: optional object
  - Keep `additionalProperties: false` and list the required fields exactly.
  - Drop `assigned` (see F6 for the compatibility consequence).
  - Drop `notice` (see F3).

### F2

- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-hints]`, `[6.repair-callable]`, `[6.retryability]`
- **Summary:** The 10-second no-response path reports a plain failure even though the command was sent, and gives the agent no assignment id to reconcile with.
- **Evidence:** The `timeout` result is `isError: true` with `message: "The vehicle did not respond within 10 seconds."`, `temporary: true`, `retry_after_ms: 30000`, and no `repair`, `assignment_id` or `follow_up`.
  The packet's own framing is "The command was sent and nothing came back".
  `[3.dispatched-vs-applied]` says the dispatch fact "must survive onto the timeout path: report a verification timeout as a dispatched-but-unconfirmed success result with a reconcile `follow_up`, never as a plain failure, or agents blind-retry non-idempotent actions."
  `fleetlog_get_assignment` needs an `assignment_id`, and this error does not carry one.
- **Remediation:** Return this case as a success-shaped result: `isError: false`, `command_sent: true`, `status: "pending_verification"`, the minted `assignment_id`, and `follow_up` naming `fleetlog_get_assignment` with that id.
  If a distinct "no acknowledgement" signal is wanted, add a field to the success shape rather than changing the carrier.
  Keep `timeout` as an error only for a failure where no command left the server.
  If `timeout` stays an error here, its `message` must say the command was sent, and it needs a `repair` with a callable `tool` and `arguments`.
  `temporary: true` means the same call unchanged may succeed later, which here re-sends the command.

### F3

- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`
- **Summary:** A constant ~200-character `notice` is attached to every successful result.
- **Evidence:** "Every successful result carries the same `notice` text", and both success excerpts show it verbatim.
  The text states an invariant (cellular link, 90 s confirmation, delay when out of coverage) and does not vary per call.
  It is also absent from the `outputSchema`, so it is an undeclared field (F1).
- **Remediation:** Drop `notice` from results.
  State the 90-second confirmation window once in the tool description (F5) or the capability summary.
  Keep per-call fields only where they change this response's interpretation (`status`, `follow_up`).

### F4

- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted, timezone-less string.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"`. It reads as 3 December or 12 March, and it has no zone.
- **Remediation:** Use RFC3339 UTC, for example `"2026-12-03T16:05:00Z"`, declared as `format: "date-time"` in the `outputSchema`.

### F5

- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[3.descriptions]`
- **Summary:** The description says the assignment "may be confirmed after this call returns" but gives no durations, no statuses, and no way to tell that an assignment is pending.
- **Evidence:** The new description has no 10 s wait and no up-to-90 s confirmation window.
  It never says that `status` distinguishes `applied` from `pending_verification`, or what to do on `timeout`.
  A transport drop the server never sees is not covered either, though `[3.dispatched-vs-applied]` asks the description to name the lookup surface for that case.
  "Check a pending assignment" does not say where the agent learns it is pending.
- **Remediation:** Add short constraint sentences, kept apart from background per `[3.constraint-separation]`.
  Example wording:
  - "Waits up to 10 seconds for the vehicle."
  - "If `status` is `pending_verification`, call `fleetlog_get_assignment` with `assignment_id` until `status` is `applied` or `rejected`; do not call this tool again for the same assignment."
  - "If the call fails or the connection drops before a result arrives, check `fleetlog_list_vehicles` for the vehicle's current `driver_id` before retrying."
  - The server confirms within about 90 seconds.

### F6

- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.fingerprint-coverage]`, `[1.metadata-contract]`, `[6.code-changes-breaking]`
- **Summary:** The output change is breaking but is shipped as a minor bump. Nothing in the packet says the fingerprint, summary, or `timeout` semantics moved with it.
- **Evidence:**
  - The required output field `assigned` disappears and five fields are added under a closed schema.
    `[9.additive-direction]` treats removal as breaking, and says new output properties are additive only for tolerant consumers.
    The skill closes output schemas, and clients may hold a cached closed schema.
    Version 2.3.0 to 2.4.0 reads as additive.
  - `surface.md` shows the summary `version: "2.3.0"` and `fingerprint: "fleetlog@2.3.0+5e1c9a2"`.
    The fingerprint covers `tools` and `error_codes`.
    The packet says "Every part of the surface not shown below is unchanged" and does not mention a new fingerprint, `notifications/tools/list_changed`, or a `ttlMs` review.
  - The `timeout` code is not new, but its meaning moves.
    The 2.3.0 tool waited for confirmation, so `timeout` meant no confirmation within the wait.
    In 2.4.0 it means no acknowledgement within 10 s with the command already sent. `[6.code-changes-breaking]` counts a changed code meaning as breaking.
- **Remediation:**
  - Bump the fingerprint in the same release and update the summary `version` and `fingerprint` (`fleetlog://summary`).
  - Emit `notifications/tools/list_changed` to listening clients and keep `ttlMs` short enough that non-listening cachers refetch.
  - Treat the change as breaking: either a major bump with a documented migration, or keep a compatible field.
    `assigned: true` would be dishonest while `status` is `pending_verification`, so prefer the migration note over a field that lies.
  - Record the new `timeout` meaning in the per-tool error catalog and the summary.

### F7

- **Severity:** Nit
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-object]`
- **Summary:** `follow_up` uses `hint` where the shared repair object uses `next_step`.
- **Evidence:** `"follow_up": {"hint": "check_assignment", "tool": "fleetlog_get_assignment", "arguments": {...}}`.
  `[6.repair-object]` fixes the shape as `{next_step, tool, arguments, alternative}`, and `[3.dispatched-vs-applied]` says `follow_up` is that same object under another field name. `tool` and `arguments` are correct and callable.
- **Remediation:** Rename `hint` to `next_step`, keeping `"check_assignment"` as the label, and declare `follow_up` in the `outputSchema`.

## OK items on the changed surface

- **Annotations:** `[3.honest-annotations]` and `[3.annotation-defaults]` hold.
  `readOnlyHint: false` and `destructiveHint: true` fit a replacing update, and the annotations are explicit.
  `idempotentHint: true` fits re-sending the same driver and vehicle pair.
- **`vehicle_offline`:** the envelope follows `[6.retryability]`.
  `temporary: true` with `retry_after_ms: null` is allowed because no delay is known.
  The message says no command was sent, so the dispatch fact is correct.
  No `repair` is acceptable because no corrective call exists.
- **Dispatch fields:** `command_sent` and `status` follow the `[3.dispatched-vs-applied]` example.
  The `status` values `applied` and `pending_verification` match the enum of `fleetlog_get_assignment`, which gives one vocabulary across the two tools.
- **Error carrier:** error results use `isError: true` with the envelope in `structuredContent` (`[6.tool-errors]`), unchanged. `[3.output-schema-scope]` excludes them from `outputSchema` validation.
- **Reconcile surface:** `follow_up.arguments` is literally callable (`{"assignment_id": "asg_7Qm2"}`).

## Probes (simulated from the schema; no run, no live call)

- **Cold start (changed tool only):** An agent sees the description and learns that confirmation may come later. It does not learn the 10 s or 90 s figures, that pending is signalled by `status`, or what `timeout` implies about the command (F5).
  Server `instructions` are not part of the change and were not examined.
- **First repair:** `timeout` is the only error whose repair changed.
  An agent that gets it sees `temporary: true` and `retry_after_ms: 30000`, with no `assignment_id`, so it cannot call `fleetlog_get_assignment`.
  It either re-sends the command or reports failure (F2).
  `vehicle_offline` gives a clear stop-and-wait signal.
  Not exercised: `driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden` and `rate_limited` are unchanged and their payloads are not in the packet.
  No error payload was run live, because the tool mutates and the review boundary does not allow it.
- **Advertised vs actual:** The `outputSchema` does not match any of the three success excerpts (F1).
  The `follow_up` and `notice` fields are undeclared.
  No forced-error capture exists beyond the two excerpts.
- **Long-running operation:** The tool now blocks for at most 10 s and hands off to `fleetlog_get_assignment` polling, which fits `[7.execution-mode]` ("a blocking call that returns dispatched-but-unconfirmed follows `[3.dispatched-vs-applied]`").
  `negotiated_capabilities.tasks` is `false`, so a task is not available.
  Progress and cancellation do not apply: no progress is observable, and cancelling a sent vehicle command is not offered, so the status surface cannot be asked to cancel. This is noted as an open question.
  The status surface was reviewed from its excerpt only; `get_assignment` was not exercised.
- **Cross-version:** The surface changed in incompatible ways between 2.3.0 and 2.4.0 (F6).
  The native signals (`[9.list-changed]`, `[9.deterministic-order]`, `[9.deprecated-discoverable]`) are not shown in the packet and are `not-checked`.
- **Tool selection:** The two tools are well separated: assign acts and get reads. The description now points from one to the other, and this is OK.
- **Security boundary:** Skipped. The change adds no scopes, no external-send path and no open-world behaviour (`openWorldHint: false`).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | not-checked | Focused route: outside the named sections. Only `[1.metadata-contract]` was raised, via F6. Reviewed and found conformant at 2.3.0 per `surface.md`. |
| §2 Discovery | not-checked | Focused route: outside the named sections. The summary and catalog entries are unchanged except the version and fingerprint staleness raised in F6. |
| §3 Tools | findings F1, F5, F7 | Annotations OK on the changed tool (see above). Tested on `fleetlog_assign_driver` only; the other two tools are unchanged. |
| §4 Resources | not-checked | Focused route: the one resource, `fleetlog://summary`, is touched only through the version and fingerprint staleness in F6. |
| §5 Prompts | not-checked | The server has no prompts (`surface.md`), so the section is not applicable. |
| §6 Failure Recovery | finding F2 (plus F6 code semantics) | `vehicle_offline` OK. The full per-tool catalog and the other six codes are not shown, so they were not examined. |
| §7 Long-Running Operations | finding F5 | Blocking plus status polling is the right mode. Progress and cancellation are not applicable. |
| §8 Token Efficiency | findings F3, F4 | No pagination or detail toggles in the changed surface. |
| §9 Versioning | finding F6 | Native list-changed, ordering and deprecation evidence is not in the packet. |

## Open questions and assumptions

- **Rejected assignments.** `fleetlog_get_assignment` has a `rejected` status, but `assign_driver` shows no result for a vehicle that rejects within the 10 s window. Is it a success with `status: "rejected"`, or an error code? The packet's error list has no matching code.
- **Fingerprint and cache.** I assumed the 2.4.0 fingerprint, `ttlMs` and list-changed behaviour were not updated because the packet is silent. If they were, F6 shrinks to the breaking-change and migration points.
- **Cancellation.** Can a sent assignment be cancelled or superseded while pending? A second `fleetlog_assign_driver` call on a pending vehicle is not described.

## Summary

No Critical findings. Major findings are F1 (schema versus result mismatch), F2 (timeout path loses the dispatch fact) and F6 (breaking change shipped as additive).
Residual risk: nothing was run, the error payloads for the unchanged codes were not seen, and no client behaviour was captured.
Fix F1, F2 and F6 first.

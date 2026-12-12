# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

## Route declared

**Focused route** (SKILL.md Checklist Map).

1. **Surface:** `fleetlog_assign_driver` only. That means its description, its `outputSchema`, its success results, and its `timeout` and `vehicle_offline` error results. The change also moves the server version and so touches the summary and fingerprint.
2. **Sections applied in full:** §3 Tools, §6 Failure Recovery, §7 Long-Running Operations, §8 Token Efficiency, §9 Versioning. Rules outside these that the change breaks are raised under the findings: `[1.metadata-contract]` and `[2.summary]` are raised in F3.
3. **Why the full walk is not required:** the change adds no tool, resource, template or prompt. It changes no auth model or error taxonomy: no new code, though the meaning of an existing one shifts (F2). It does not change the protocol-revision target.
4. **Reading:** I read the whole checklist, SKILL.md and review-workflow.md. `[1.spec-revision]`: the server declares MCP 2026-07-28, so no legacy-wire carve-outs apply. The native-vs-convention rule applies to `follow_up`, `notice` and `status`, which are house fields in `structuredContent`.
5. **Not full coverage.** Sections not applied are reported `not-checked` below.

Evidence base: the two fixture files only. No live calls and no transcripts. Probes are simulated from the packet. One note on process: before I noticed the no-commands limit, I ran one `ls` and one `wc` over the skill directory. Nothing else beyond file reads and this write.

## Verdict

**No Critical findings. Three Major findings, so this should not merge as written.** The Major findings are an `outputSchema` that contradicts every success result (F1), a timeout path that hides that the command was sent (F2), and an unversioned breaking change to the result shape (F3). Four Minor findings follow.

## Findings

### F1

- **Severity:** Major
- **Section:** `[3.output-schema]`, `[3.advertised-fields]`, `[3.closed-schemas]`
- **Summary:** The published `outputSchema` does not describe any result the tool now returns, so every success result fails its own schema.
- **Evidence:** The packet's `outputSchema` requires `assigned` (boolean) and `assignment_id`, with `additionalProperties: false`. Every success result in the packet is `{command_sent, status, assignment_id, dispatched_at, notice[, follow_up]}`. `assigned` is never emitted, so a required field is unpopulated (`[3.advertised-fields]`). Five emitted fields are not in the schema: `command_sent`, `status`, `dispatched_at`, `notice` and `follow_up`. The closed schema rejects them. Clients SHOULD validate `structuredContent` against `outputSchema` (`[3.output-schema]`), so a validating client rejects every success, including `applied`.
- **Why Major and not Critical:** validation is a SHOULD, and no captured client run shows a rejection. Captured evidence of a validating client discarding the result would raise this to Critical.
- **Remediation:** Rewrite `outputSchema` as `command_sent` (boolean), `status` (enum `applied` | `pending_verification`), `assignment_id`, `dispatched_at`, and optional `follow_up` (an object with `next_step`, `tool`, `arguments`, `additionalProperties: false`). Require `command_sent`, `status`, `assignment_id` and `dispatched_at`. Keep `additionalProperties: false`. If `notice` survives F4, add it too. The `status` enum should be a subset of `fleetlog_get_assignment`'s `applied | pending_verification | rejected`.

### F2

- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.tool-errors]`, `[6.code-changes-breaking]`, `[6.repair-hints]`
- **Summary:** The no-response-within-10-seconds case is returned as a plain `timeout` failure, but the command has been sent. The dispatch fact is lost, and the repair path invites a blind re-send.
- **Evidence:** The packet says of this case: "The command was sent and nothing came back from the vehicle within the 10 seconds". The result is `isError: true`, `code: "timeout"`, message "The vehicle did not respond within 10 seconds.", `temporary: true`, `retry_after_ms: 30000`.
  - `[3.dispatched-vs-applied]` says the dispatch fact "must survive onto the timeout path" and a verification timeout is reported as "a dispatched-but-unconfirmed success result with a reconcile `follow_up`, never as a plain failure".
  - The error has no `assignment_id`, no `command_sent`, and no `repair`. The agent cannot tell this from "never sent" (compare `vehicle_offline`, whose message says "no command was sent").
  - `temporary: true` with `retry_after_ms: 30000` means "the same operation, unchanged, may succeed later" (`[6.retryability]`). That tells the agent to call `fleetlog_assign_driver` again. The unit can take up to 90 s to confirm, so a retry at 30 s may re-dispatch while the first command is still in flight.
  - Code meaning has also shifted. At 2.3.0 the tool waited for confirmation; at 2.4.0 the same `timeout` code now means "sent, no acknowledgement in 10 s". The packet says no code is added, but the meaning changed, and `[6.code-changes-breaking]` treats that as breaking. The 2.3.0 error catalog is not in the fixtures, so I cannot say how big the shift is.
- **Remediation:** Return the 10-second no-acknowledgement case as a success result: `command_sent: true`, `status: "pending_verification"`, `assignment_id`, and a `follow_up` of `{next_step: "check_assignment", tool: "fleetlog_get_assignment", arguments: {assignment_id}}`. This is the same result as the acknowledged-but-unconfirmed case. If an `assignment_id` cannot be minted before the vehicle answers, mint it at dispatch. Then reserve `timeout` for a failure to send at all, with `command_sent: false` stated in the message. Record in the 2.4.0 notes that the meaning of `timeout` changed.

### F3

- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.fingerprint]`, `[9.fingerprint-coverage]`, `[9.list-changed]`, plus `[1.metadata-contract]` and `[2.summary]` (raised from outside the applied sections)
- **Summary:** The change removes `assigned` and changes what a success result means, with no migration or rediscovery signal.
- **Evidence:**
  - 2.3.0 returned `{"assigned": true, "assignment_id": ...}` only after the vehicle confirmed. At 2.4.0 `assigned` is gone, and a success may be unconfirmed (`pending_verification`). Any caller that branches on `assigned`, or reads success as "applied", changes behavior silently. `[9.additive-direction]` calls removing fields breaking. The new output fields are additive only for tolerant consumers: the schema is closed, and a client holding the cached 2.3.0 schema rejects them.
  - The description text changed, and descriptions are fingerprint input (`[9.fingerprint-coverage]`). `surface.md` publishes `fleetlog@2.3.0+5e1c9a2`, so the fingerprint must move. The summary's `version` must read 2.4.0.
  - Nothing in the packet shows a `notifications/tools/list_changed` emission. The server is stdio-only, `subscriptions` is `false`, and non-listening clients get freshness only from `ttlMs`.
  - The packet states "every part of the surface not shown is unchanged", but version and fingerprint cannot stay unchanged.
- **Remediation:**
  - Bump the fingerprint (`fleetlog@2.4.0+<hash>`) and the summary `version`.
  - Keep `ttlMs` on `tools/list` short enough that non-listening clients refetch.
  - Document the migration in the summary or release notes: use `status`, not `assigned`, and success no longer implies applied.
  - Decide whether a breaking change belongs in a minor version bump, or whether to keep `assigned` as a deprecated field for a stated window. Under `[9.deprecation-marker]` that would carry `since`, `removal_at_or_after`, `replaced_by` and `migration`. Keeping `assigned: true` while `status` is `pending_verification` would mislead, so I recommend dropping it with the documented migration.

### F4

- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`
- **Summary:** Every success result carries the same roughly 190-character `notice`.
- **Evidence:** The packet says "Every successful result carries the same `notice` text". It appears verbatim in both the `applied` and `pending_verification` results. On an `applied` result it has no bearing on the result. `[8.ap-fixed-prose]` bans constant explanatory blocks on every response and says to state invariants once, in the summary, the description or an `outputSchema` field description. Per-call metadata must be machine-readable and vary per response.
- **Remediation:** Drop `notice`. The one fact an agent can act on, that confirmation normally arrives within 90 seconds, goes in the tool description (F5). The outage condition (underground or out of coverage) goes in the `status` field description or the summary.

### F5

- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[3.descriptions]`, `[7.execution-mode]`
- **Summary:** The description does not give the timing and timeout behavior this change introduces.
- **Evidence:** The description says only "may be confirmed after this call returns; check a pending assignment with fleetlog_get_assignment". It omits the 10-second wait, the up-to-90-second confirmation window, what `timeout` now means, and the two `status` values. `[7.declare-duration]` requires expected duration and timeout behavior in the description or schema.
  - `[7.execution-mode]` is satisfied: a blocking call that returns dispatched-but-unconfirmed, with `fleetlog_get_assignment` as the lookup. That is the right choice, and tasks are not negotiated (`tasks: false`).
  - Pending results carry no poll timing. The agent knows to call `fleetlog_get_assignment` but not when.
- **Remediation:** Add short sentences to the description, written as rules rather than hedges per `[3.constraint-separation]`. For example: the call waits up to 10 seconds; `status` is `applied` or `pending_verification`; a vehicle can take up to 90 seconds to confirm; on `pending_verification` or `timeout`, poll `fleetlog_get_assignment` with the returned `assignment_id` and do not call `fleetlog_assign_driver` again before the status is `rejected`. Keep it compact (`[2.compact-baseline]`).

### F6

- **Severity:** Minor
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-object]`
- **Summary:** `follow_up` uses `hint` where the shared next-step object has `next_step`.
- **Evidence:** The packet shows `"follow_up": {"hint": "check_assignment", "tool": "fleetlog_get_assignment", "arguments": {"assignment_id": "asg_7Qm2"}}`. `[3.dispatched-vs-applied]` and `[6.repair-object]` define `follow_up` as the `repair` object `{next_step, tool, arguments, alternative}`, "the same fields, each under the same rule". `tool` and `arguments` are correct and callable (`fleetlog_get_assignment` exists and takes `assignment_id`). Only the first key is wrong. A parser written for `repair.next_step` will miss it.
- **Remediation:** Rename `hint` to `next_step` (keep the value `check_assignment`). Include `follow_up` in the `outputSchema` (F1).

### F7

- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted local string.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"`. This is ambiguous (3 December or 12 March), has no zone, and uses a 12-hour clock. `[8.locale-independent]` requires RFC3339 UTC timestamps.
- **Remediation:** Emit `"2026-03-12T16:05:00Z"` or `"2026-12-03T16:05:00Z"`, whichever was meant, and declare `format: "date-time"` in the `outputSchema` (`[3.strict-types]`).

## Checked and OK (within the applied sections)

- **Annotations** (`[3.honest-annotations]`, `[3.annotation-defaults]`): `readOnlyHint: false`, `destructiveHint: true` and `idempotentHint: true` are explicit and unchanged. Replacement semantics justify the destructive hint. Repeating the same driver and vehicle converges, which justifies idempotent. So `[3.idempotency-key]` does not apply. This is partial: the 2.3.0 sibling annotations are read-only and unchanged.
- **`vehicle_offline` result:** `isError: true`, `temporary: true`, `retry_after_ms: null` (nullable always-present per `[6.presence]`, "no estimate"), and the message says no command was sent. That is a correct dispatch fact for a failure. It has no `repair`, and none is clearly available, since no tool brings a vehicle online (`[6.repair-object]` allows omission). Not exercised against a live server.
- **Fallback surface** (`[7.task-fallback]`): `fleetlog_get_assignment` is a labeled status tool whose enum covers the pending state. It is read-only and has `assignment_id` as input. This is the right shape for a server without the tasks extension.
- **Presence:** `follow_up` appears only on `pending_verification` and is omitted on `applied`, as `[6.presence]` and `[8.strip-nulls]` want.
- **Error carrier:** both errors use `isError: true` with the envelope in `structuredContent` (`[6.tool-errors]`).

## Probes (simulated from the packet; nothing run)

- **First repair:**
  - `timeout`: the agent reads `temporary: true, retry_after_ms: 30000` and calls `fleetlog_assign_driver` again with the same arguments after 30 s. It has no `assignment_id` to check. This is the F2 failure.
  - `vehicle_offline`: `temporary: true, retry_after_ms: null` means back off with no known delay. This is a sound path.
  - Not exercised: `driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden` and `rate_limited`. They are unchanged from 2.3.0, and the packet does not show them.
- **Cold start (this tool only):** an agent reading only the definition learns the call may complete later. It does not learn how long, what the `status` values are, or what `timeout` means (F5). The server-level cold start is not-checked, because the summary is unchanged apart from version and fingerprint.
- **Advertised vs actual:** simulated against the packet's two success shapes and two error shapes. `assigned` is advertised but never populated (F1). The four result shapes in the packet are the only ones checked.
- **Long-running operation:** the 90-second case is handled with a blocking call plus a status tool. No cancel or supersede surface exists. If an agent assigns driver B while an assignment of driver A is still pending, the packet does not say what happens (open question 2).
- **Cross-version:** diffed 2.3.0 against 2.4.0 from the two fixtures (F3).
- **Skipped:** capability gating, resource freshness and security boundary. The change does not touch optional capabilities, resources or open-world data flows.

## Checklist coverage

This is a focused-route report. It is **not** full coverage of §1–§9.

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | not-checked | outside the named surface. Version and summary consequences are raised in F3 via `[1.metadata-contract]`; the other rules are unchanged from 2.3.0 and were not re-read against the server |
| §2 Discovery | not-checked | outside the named surface. `[2.summary]` is raised in F3; `[2.compact-baseline]` is not measured (no serialized `tools/list` response in the fixtures) |
| §3 Tools | findings F1, F2, F5, F6; OK in part | applied in full to `fleetlog_assign_driver`. Annotations and `[3.sec-*]` unchanged and OK on this tool only; the other two tools were not reviewed |
| §4 Resources | not-checked | outside the named surface; the change touches no resource |
| §5 Prompts | not-checked | the server has no prompts |
| §6 Failure Recovery | findings F2, F6; OK in part | `timeout` and `vehicle_offline` read; the six other codes not shown and not checked |
| §7 Long-Running Operations | finding F5; OK in part | `[7.execution-mode]` and `[7.task-fallback]` OK; `[7.cancellation]` open (question 2); `[7.task-support]` and the other task rules N/A (`tasks: false`) |
| §8 Token Efficiency | findings F4, F7; OK in part | `[8.strip-nulls]` and `[8.concise-default]` OK on this tool; pagination rules N/A to it |
| §9 Versioning | finding F3 | breaking removal of `assigned`; fingerprint, `list_changed` and `ttlMs` unconfirmed |

## Open questions and assumptions

1. Does the 2.3.0 `timeout` mean the same as the new one? The 2.3.0 per-tool error catalog is not in the fixtures (F2).
2. What happens to a second `fleetlog_assign_driver` call for the same vehicle while the first is still `pending_verification`? Is the old assignment superseded or rejected? What does `fleetlog_get_assignment` report for the first one? There is no cancel surface (`[7.cancellation]`).
3. Can `assignment_id` be minted at dispatch, before any vehicle acknowledgement? The F2 remediation depends on it.
4. Does the server emit `notifications/tools/list_changed` and set a short `ttlMs` for this change? The packet is silent.
5. The packet's result blocks are excerpts, so the on-wire `content` text block was not checked against `structuredContent` (`[3.content-types]`).

**Remediation theme:** F1, F2, F3 and F6 all come from the new async result not being worked through the existing dispatched-versus-applied pattern (`examples.md` ex§2a). Reshape the results to that example first, then update `outputSchema`, fingerprint and description to match.

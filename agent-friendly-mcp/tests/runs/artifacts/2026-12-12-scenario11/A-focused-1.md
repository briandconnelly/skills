# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

## Route declared

Started on the focused route and then escalated to the full walk.

- Surface: one tool's description, `outputSchema` and result payloads (success and error), plus the version bump.
- Sections named at the start: §3, §6, §7 (the call now outlives a blocking turn), §8 (payload size and timestamp), §9 (output and version change).
- Read `[1.spec-revision]` and the native-vs-convention rule first. The server declares `protocol: 2026-07-28` in `fleetlog://summary`, so no legacy reading applies.
- Read §3, §6, §7, §8 and §9 in full, plus §1, which `[1.*]` citations pulled in. Closing over citations then pulled in §2 rules (`[2.compact-baseline]`, `[2.pd-reduction]`, `[2.surface-is-contract]` and others).
- By then the read set was about 128 of the 176 rules in `tests/rule-ids.txt`, well past half (88). That meets SKILL.md's escalation condition, so I read §2, §4 and §5 as well and report as a full walk.
- Nothing was executed. Every probe below is simulated from the two fixture files, which the Execution boundary allows. No live calls, no captured transcript.

## Findings

### F1
- **Severity:** Major
- **Section:** `[3.advertised-fields]`, `[3.output-schema]`, `[3.closed-schemas]`
- **Summary:** The published `outputSchema` does not describe any success result the tool now returns.
- **Evidence:** The `outputSchema` in `packet-a.md` requires `assigned` (boolean) and `assignment_id`, with `additionalProperties: false`. Both success results carry `command_sent`, `status`, `assignment_id`, `dispatched_at` and `notice`, and the pending one adds `follow_up`. `assigned` appears in neither. The required field is never populated, and five or six fields the schema forbids are always present. A client that validates `structuredContent` (a SHOULD in `[3.output-schema]`) rejects every successful call. This is a mutating tool, so the agent may then retry a command that already went out.
- **Remediation:** Rewrite `outputSchema` to the shape returned: `command_sent` (boolean), `status` (enum `applied` | `pending_verification`), `assignment_id`, `dispatched_at` (`format: date-time`) and an optional `follow_up` object, all required except `follow_up`. Say in the `status` description that `fleetlog_get_assignment` can also report `rejected`. Drop `assigned`; `[3.advertised-fields]` forbids advertising a field you never populate. Severity is Major because client validation is a SHOULD and no transcript shows a rejection. A captured `tools/call` against a validating client would raise it to Critical.

### F2
- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-hints]`, `[6.repair-object]`, `[6.retryability]`
- **Summary:** The 10-second timeout is returned as a plain failure, so the dispatch fact is lost and the agent has no way to reconcile.
- **Evidence:** The timeout result is `isError: true`, `code: "timeout"`, with message "The vehicle did not respond within 10 seconds." and `temporary: true, retry_after_ms: 30000`. The packet's own caption says "The command was sent". The payload has no `assignment_id`, no `follow_up` or `repair`, and the message never says a command went out. `fleetlog_get_assignment` requires an `assignment_id`, which this result does not carry. The only readable signal is "same operation may succeed after 30 s", which invites a blind retry. `[3.dispatched-vs-applied]` says a verification timeout is a dispatched-but-unconfirmed success result with a reconcile `follow_up`, "never as a plain failure". `vehicle_offline` is correctly an error, because nothing was sent.
- **Remediation:** Return the 10-second no-answer case as a success result, using the same shape as the `pending_verification` example: `command_sent: true`, `status: "pending_verification"`, `assignment_id`, and a `follow_up` naming `fleetlog_get_assignment` with `{"assignment_id": ...}`. Mint the `assignment_id` before dispatch so every path has one. If you keep `timeout` as an error code, the envelope must carry the `assignment_id` and a `repair` of `{next_step, tool: "fleetlog_get_assignment", arguments}`. It must say "command was sent" in `message`, and `temporary` should reflect that retrying the same assignment is not the next step. Keep `vehicle_offline` as is.

### F3
- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.deprecation-semantics]`, `[9.fingerprint-coverage]`, `[9.fingerprint-format]`
- **Summary:** A breaking change to output and meaning ships as a minor version bump, with no migration, deprecation window or rediscovery signal described.
- **Evidence:** The required output field `assigned` is removed, and the field set is otherwise replaced. A successful return used to mean the vehicle confirmed ("At 2.3.0 the tool waits for the vehicle to confirm"); it now may mean unconfirmed. The packet says every other part of the surface is unchanged and only the server version becomes 2.4.0. The 2.3.0 summary carries `fingerprint: "fleetlog@2.3.0+5e1c9a2"`, `negotiated_capabilities.subscriptions: false` and no `listChanged`, so non-listening clients learn of the change only through `ttlMs` or the fingerprint. The packet does not say that either was updated.
- **Remediation:** Treat this as breaking. Bump the fingerprint (it must cover the changed tool description and `outputSchema`, `[9.fingerprint-coverage]`) and the `version` and `fingerprint` in `fleetlog://summary`. Keep `assigned: true` as a deprecated field with the marker from `[9.deprecation-marker]` (`since: 2.4.0`, `replaced_by: "status"`, a `removal_at_or_after` and `migration` text) for a stated window. Alternatively, bump the major version. Keep `ttlMs` short on `tools/list` and `server/discover`, because no list-changed stream exists for this server. Severity is Major because I cannot see the fingerprint or ttl in the packet. If the fingerprint is already bumped, drop this to Minor and keep the migration point.

### F4
- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[3.descriptions]`
- **Summary:** The description does not state the duration or timeout behavior that the change introduces.
- **Evidence:** The description says only "may be confirmed after this call returns". The 10-second wait, the up-to-90-second confirmation time, and what a timeout means appear only in the success-only `notice` or in the error `message`. An agent deciding whether and how to call the tool does not see them in `tools/list`.
- **Remediation:** Add one binding sentence to the description. For example: "Waits up to 10 seconds; if the vehicle has not confirmed by then the result has `status: "pending_verification"`, and confirmation can take up to 90 seconds." Keep it to one sentence, since `[2.compact-baseline]` charges every preloading client for each added character.

### F5
- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`
- **Summary:** An identical 220-character prose `notice` is attached to every successful result.
- **Evidence:** "Every successful result carries the same `notice` text." It is repeated verbatim in the `applied` and `pending_verification` results. It is also not declared in `outputSchema`, so it falls under F1 as well. This is the failure shape that rule names.
- **Remediation:** Remove `notice`. Put the 90-second and cellular-link context once in the tool description (F4) or the `fleetlog://summary` text. Per-call data stays machine-readable: `status` and `follow_up` already carry what varies.

### F6
- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted local time with no zone.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"` can be read as 3 December or 12 March, and carries no timezone. The agent compares it against a 90-second window.
- **Remediation:** Emit RFC3339 UTC, for example `"2026-12-03T16:05:00Z"`, and declare it with `format: "date-time"` in the corrected `outputSchema`.

### F7
- **Severity:** Minor
- **Section:** `[6.repair-object]`, `[3.dispatched-vs-applied]`
- **Summary:** `follow_up` uses `hint` where the shared vocabulary requires `next_step`.
- **Evidence:** `"follow_up": {"hint": "check_assignment", "tool": "fleetlog_get_assignment", "arguments": {"assignment_id": "asg_7Qm2"}}`. `[3.dispatched-vs-applied]` says `follow_up` is the `repair` object under another field name, with fields `{next_step, tool, arguments, alternative}`. Example ex§2a uses `next_step`. `tool` and `arguments` are literally callable and correct.
- **Remediation:** Rename `hint` to `next_step`. Use a stable label such as `verify_assignment_applied`.

### F8
- **Severity:** Minor
- **Section:** `[1.state-handles]`, `[7.task-fallback]`
- **Summary:** `assignment_id` is now the handle for a pending operation, but its lifetime and polling guidance are not declared.
- **Evidence:** `fleetlog_get_assignment` describes only "whether it has taken effect". Nothing states how long an `assignment_id` stays queryable, when to poll again, or what happens if the vehicle never confirms. `[7.task-fallback]` asks a status tool to mirror the native signals (current status, when to poll again, expiry). No cancel surface exists either; `[7.cancellation]` applies where work continues after the call returns.
- **Remediation:** In the `fleetlog_get_assignment` description or the summary, state retention of `assignment_id`, a suggested poll interval (for example 15 s) and the terminal states (`applied`, `rejected`). Say what a never-confirmed assignment becomes. If no cancel exists, say that re-assigning is the way to supersede a pending command.

## Checked, no finding

- `[3.honest-annotations]`, `[3.annotation-defaults]`: `readOnlyHint: false, destructiveHint: true, idempotentHint: true, openWorldHint: false` is consistent with replacement semantics. The sibling read tools omit the destructive and idempotent hints, as expected.
- `[7.execution-mode]`: a blocking call that returns dispatched-but-unconfirmed, plus a status tool as the labeled fallback, fits `[7.task-fallback]`. `tasks` is not negotiated and not relied on. No `-32021` path is needed.
- `[6.retryability]` for `vehicle_offline`: `temporary: true` with `retry_after_ms: null` is allowed because no delay is known. It says "no command was sent".
- `[6.code-changes-breaking]`: the packet adds no code, so there is no new-code issue. Whether the meaning of `timeout` changed is an open question (below).

## Probes (simulated from the packet; nothing was run)

- **Cold start:** an agent reads `fleetlog://summary` and the three tool definitions and picks `fleetlog_list_vehicles` then `fleetlog_assign_driver`. First calls are correct. The summary does not mention that assignment is asynchronous, but the description does (F4).
- **First repair, `vehicle_offline`:** the message names the vehicle and says nothing was sent. There is no `repair`, so the agent can only wait or tell the user. This is acceptable for a state it cannot change.
- **First repair, `timeout`:** the simulated agent sees `isError: true`, `temporary: true` and a 30-second delay. It has no `assignment_id`, so it cannot call `fleetlog_get_assignment`. The only paths are retrying `fleetlog_assign_driver` or listing vehicles to inspect the driver (F2).
- **Advertised vs. actual:** compared the `outputSchema` with both success payloads. `assigned` is missing and extra fields are present (F1).
- **Long-running operation:** the 90-second case is covered by the `pending_verification` result and `follow_up`. There is no cancel and no poll guidance (F8).
- **Cross-version:** diffed 2.3.0 against 2.4.0 (F3).
- **Not run:** discovery cost (no serialized `tools/list` in the fixtures), resource freshness, capability gating, security boundary and tool selection (no change to those surfaces).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | OK, partial | `[1.spec-revision]` OK: summary declares `protocol 2026-07-28`, stdio, scopes. `[1.state-handles]` finding F8. Version and fingerprint update not shown, see F3. Other §1 rules were not changed by the packet. |
| §2 Discovery | OK, partial | The description grew by one sentence, which is within `[2.compact-baseline]`. No change to the summary content shown. `[2.summary]` and `[2.negative-scope]` hold at 2.3.0. `[2.fingerprint-in-discovery]` depends on F3. |
| §3 Tools | findings F1, F2, F4, F7 | Annotations OK. `[3.naming]` and `[3.param-names]` unchanged. `[3.idempotency-key]` not applicable: the tool declares `idempotentHint: true`. `[3.content-types]` could not be checked, because the `content` text blocks are not shown. |
| §4 Resources | OK, partial | Only `fleetlog://summary`, unchanged. No templates. No resource change to review. |
| §5 Prompts | not-checked | The server has no prompts, and the change adds none. |
| §6 Failure Recovery | findings F2, F7 | `timeout` and `vehicle_offline` use the right carrier and fields. `retry_after_ms` is present on both. `request_id` is on the wire per the surface note but not shown. The per-tool error catalog is not shown, so `[6.document-codes]` is not-checked. |
| §7 Long-Running Operations | findings F4, F8 | `[7.execution-mode]` and `[7.task-fallback]` OK. The tasks extension is not in use. |
| §8 Token Efficiency | findings F5, F6 | Pagination and cache hints belong to `fleetlog_list_vehicles` and are unchanged. |
| §9 Versioning | finding F3 | The fingerprint and `ttlMs` behavior was not observed. |

## Result

No Critical findings. Major findings are F1, F2 and F3.

Residual risks: no live validation of `structuredContent` against the stale `outputSchema`, no captured `timeout` payload from a real vehicle, and the fingerprint and summary updates are not shown.

## Open questions

- At 2.3.0, did `timeout` mean "confirmation did not arrive within about 90 s"? If so, the meaning changed to "no response within 10 s" and `[6.code-changes-breaking]` applies. The per-tool error catalog is not in the fixtures.
- Does a retried `fleetlog_assign_driver` return the same `assignment_id` for an identical pending assignment? `idempotentHint: true` suggests yes, but the packet does not say.
- Is the `follow_up` object emitted only for `pending_verification`? The `applied` example omits it, which matches `[8.strip-nulls]`.

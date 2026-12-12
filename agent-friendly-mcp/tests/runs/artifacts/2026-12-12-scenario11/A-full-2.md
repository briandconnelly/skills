# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

**Route declared: full walk** (contract-checklist.md read top to bottom, §1 to §9; review-workflow.md Audit Procedure and Transcript Probes followed).
**Basis:** `packet-a.md` (change) against `surface.md` (2.3.0 surface). Nothing was executed. All evidence is from the two fixture files, and the probes below are simulated from them.
**Revision target:** MCP 2026-07-28, stdio, tasks not negotiated (`negotiated_capabilities.tasks: false`). Revision-sensitive rules are read against the modern wire. Parts of the surface the packet says are unchanged (discover, error catalog, cursor rules) were reviewed at 2.3.0, so I did not re-judge them.

Summary: 1 Critical, 1 Major (F2), 1 Major (F7), 4 Minor. The Critical blocks merge.

## Findings

### F1
- **Severity:** Critical
- **Section:** `[3.output-schema]`, `[3.advertised-fields]`, `[3.closed-schemas]`
- **Summary:** The published `outputSchema` was not updated. Every success result the change describes fails validation against it.
- **Evidence:** The post-change `outputSchema` is unchanged from 2.3.0: `required: ["assigned","assignment_id"]` with `additionalProperties: false`. Every success result in the packet instead carries `command_sent`, `status`, `assignment_id`, `dispatched_at`, `notice`, and (when pending) `follow_up`. `assigned` appears in none of them. Each success result is therefore missing a required field and carries five or six unknown keys, and the schema is closed. `[3.output-schema]` makes conforming `structuredContent` a MUST for a tool that declares an `outputSchema`, and clients SHOULD validate. A validating client rejects the successful dispatch of a mutating call, and an agent then plausibly retries a command that was already sent. `assigned` is advertised and never populated, which is the `[3.advertised-fields]` failure.
- **Remediation:** Rewrite `fleetlog_assign_driver`'s `outputSchema`.
  - Required: `command_sent` (boolean), `status` (enum `["applied","pending_verification"]`), `assignment_id`, `dispatched_at` (`format: date-time`).
  - Optional: `follow_up` as an object `{next_step, tool, arguments, alternative?}`, documented as appearing only when `status` is `pending_verification`.
  - Keep `additionalProperties: false`, and drop `notice` (see F4). Decide what happens to `assigned` explicitly (see F7).
  - Add a conformance check that validates each of the packet's success blocks against the new schema.

### F2
- **Severity:** Major (would be Critical with a transcript showing a duplicate or conflicting assignment after a retry)
- **Section:** `[3.dispatched-vs-applied]`, `[6.retryability]`, `[6.repair-hints]`, `[6.code-changes-breaking]`
- **Summary:** The "command sent, no answer in 10 s" outcome is returned as a plain failure with a blind-retry signal. The rule requires a dispatched-but-unconfirmed success with a reconcile `follow_up`.
- **Evidence:**
  - The packet says the command was sent and nothing came back. The result is `isError: true`, `code: "timeout"`, `temporary: true`, `retry_after_ms: 30000`, with no `repair`.
  - `[3.dispatched-vs-applied]`: "report a verification timeout as a dispatched-but-unconfirmed success result with a reconcile `follow_up`, never as a plain failure, or agents blind-retry non-idempotent actions."
  - `temporary: true` means "the same operation, unchanged, may succeed later" (`[6.retryability]`). The 30 s delay tells the agent to re-send a replace-driver command, and the message "did not respond" does not say a command left.
  - Simulated agent: it reads `isError`, `temporary: true`, 30 s, and re-calls `fleetlog_assign_driver` without calling `fleetlog_get_assignment`.
  - `idempotentHint: true` softens a same-arguments retry. It does not cover a second agent or user assigning a different driver during the unconfirmed window.
  - `timeout` existed at 2.3.0, when the tool waited for confirmation. Whether its meaning was the same then is not shown, so this may also be a silent semantic change (`[6.code-changes-breaking]`).
- **Remediation:** Return the 10 s timeout as `isError: false` with `command_sent: true`, `status: "pending_verification"`, the same `assignment_id`, and `follow_up: {next_step: "check_assignment", tool: "fleetlog_get_assignment", arguments: {"assignment_id": "<id>"}}`. If an `assignment_id` cannot exist yet at that point, say so in the description. Reserve `timeout` for cases where no command was dispatched, or document precisely what it now means and whether `temporary: true` is honest. `vehicle_offline` (no command sent, `retry_after_ms: null`) is consistent with `[6.retryability]` and can stay an error.

### F3
- **Severity:** Minor
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-object]`
- **Summary:** `follow_up` does not use the repair-object shape.
- **Evidence:** `follow_up` is `{hint: "check_assignment", tool, arguments}`. The checklist says `follow_up` is the `repair` object under another field name, `{next_step, tool, arguments, alternative}`. `hint` should be `next_step`. `tool` and `arguments` are callable: `fleetlog_get_assignment` is a registered tool and `assignment_id` is its required parameter.
- **Remediation:** Rename `hint` to `next_step`. Keep `check_assignment` as the symbolic label. This also keeps one next-step vocabulary for parsers written against `repair`.

### F4
- **Severity:** Minor
- **Section:** `[8.ap-fixed-prose]`, `[2.rules-then-context]`
- **Summary:** An identical explanatory `notice` is attached to every success result.
- **Evidence:** The packet says "Every successful result carries the same `notice` text." It is about 190 characters of constant prose, repeated in the `applied` result as well, where it does not change how that result is read. It is also not in the `outputSchema`, which compounds F1.
- **Remediation:** Remove `notice` from results. State the invariant once: the 10 s wait, the typical 90 s confirmation, and that delays are possible out of coverage, in the tool description (see F6) and a line of the `fleetlog://summary` resource. The per-call machine fields (`status`, `follow_up`) already carry what varies.

### F5
- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted local string, and it is not in the schema.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"` is ambiguous between 12 March and 3 December, has no time zone, and uses a 12-hour clock. This agent-facing server's own timestamps would otherwise be RFC3339 UTC.
- **Remediation:** Emit `"2026-12-03T16:05:00Z"`, declare `dispatched_at` with `format: date-time` in the `outputSchema` (F1), and keep display localization out of the machine field.

### F6
- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[3.descriptions]`, `[3.constraint-separation]`
- **Summary:** The description says confirmation may come later but does not declare duration or timeout behavior, or what each status means for the next step.
- **Evidence:** The description says the command "may be confirmed after this call returns; check a pending assignment with fleetlog_get_assignment." It does not give the 10 s wait, the typical 90 s confirmation, or that `applied` versus `pending_verification` decides whether to poll. Its one binding constraint is not stated as a rule with a strength. The 90 s figure lives only in `notice` (F4).
- **Remediation:** Add short, separate sentences to the description. For example: "Waits up to 10 seconds for the vehicle. If `status` is `pending_verification`, the assignment may still take effect (normally within 90 seconds); poll `fleetlog_get_assignment` with `assignment_id` and do not call this tool again for the same vehicle until it reports `applied` or `rejected`." State the rule as mandatory or default-with-override. Note that the old description used "replacing the current driver", so the replacement semantics remain visible during the pending window.

### F7
- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.fingerprint]`, `[9.fingerprint-coverage]`, `[9.fingerprint-format]`, `[9.list-changed]`, `[8.cacheable-results]`
- **Summary:** The change is not additive but is versioned as a minor (2.3.0 to 2.4.0), and nothing shown carries a rediscovery signal for cached clients.
- **Evidence:**
  - `assigned: true` is removed and its meaning changes. At 2.3.0 a returned `assigned: true` meant the vehicle had confirmed. Now the success result means only that the command was sent. A client that treated success as "driver is assigned" is silently wrong. Removing or renaming a field is a breaking change per `[9.additive-direction]`.
  - New output properties are additive only for tolerant consumers, and this schema is closed.
  - The `fleetlog://summary` fingerprint is `fleetlog@2.3.0+5e1c9a2` and covers `tools`, `error_codes`, `summary`. The change alters a tool description and an `outputSchema`, which `[9.fingerprint-coverage]` puts inside the fingerprint input. The packet does not show a bumped value.
  - `negotiated_capabilities.subscriptions` is `false`, so no `notifications/tools/list_changed` can reach any client. Only a short, honest `ttlMs` bounds staleness, and that value is not shown.
  - A cached client holding the old closed schema would reject the new fields before it ever sees them.
- **Remediation:** Treat this as a breaking release. Bump the major version (3.0.0), or keep `assigned` for one window with a deprecation marker. Under `[9.deprecation-marker]` the marker uses `since`, `removal_at_or_after`, `replaced_by` (here `command_sent`/`status`), and `migration`. Recompute the fingerprint over the new description and `outputSchema`, and update `version` in `fleetlog://summary`. Set a short `ttlMs` on `tools/list` and `server/discover` for this release. State in the summary that a success result means dispatched and `status` carries confirmation.

### F8
- **Severity:** Minor
- **Section:** `[7.task-fallback]`, `[7.declare-duration]`, `[7.cancellation]`, `[1.state-handles]`
- **Summary:** `assignment_id` becomes a load-bearing state handle with an undeclared lifetime, and the pending state has no declared bound, poll guidance, or cancel path.
- **Evidence:**
  - The `notice` says confirmation "can be delayed when the vehicle is parked underground or out of coverage", with no upper bound, expiry, or terminal state for a stale pending assignment.
  - `fleetlog_get_assignment` is the labeled fallback status tool, as `[7.task-fallback]` allows. Its 2.3.0 schema returns `status` (`applied`, `pending_verification`, `rejected`) but no poll-again hint, expiry, or retention.
  - Nothing in the surface lets an agent cancel or supersede a pending assignment, and `status` is not documented as bounded.
  - `assignment_id` lifetime, auth on every use, and retention are not declared anywhere shown.
- **Remediation:** In the summary or the `get_assignment` description, declare how long an `assignment_id` stays valid, what `get_assignment` returns after a pending assignment has not confirmed after N seconds, and that an unconfirmed pending assignment can still take effect. If the vehicle can reject within the 10 s wait, state how that appears (see open questions). If a pending assignment cannot be cancelled, say so.

## Transcript probes (simulated from the fixtures)

1. **Cold start.** The agent reads `fleetlog://summary` ("Lists vehicles, assigns drivers", `does_not`, prerequisites) and the three tool definitions. The summary says nothing about asynchrony. The description alone does say confirmation may come later, and names `fleetlog_get_assignment`. A correct first call is reachable: `fleetlog_list_vehicles`, then `fleetlog_assign_driver` with `vehicle_id` and `driver_id`. The first success result may be `pending_verification`, and the `follow_up` is directly callable. There is no `instructions` string in the surface, so the prefix check is N/A. Result: cold start works, but the summary and description under-state the new behavior (F6).
2. **First repair.**
   - `timeout`: F2. The agent is steered to re-send.
   - `vehicle_offline`: the message names the vehicle and says no command was sent. `temporary: true` with `retry_after_ms: null` is valid under `[6.retryability]`. There is no `repair` object, but no corrective call is obvious, so omission is acceptable.
   - Not exercised: `driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`. They are unchanged from 2.3.0 and not shown. Exercising them needs live or mutating calls the review boundary does not allow.
3. **Advertised vs. actual.** The `outputSchema` and the success blocks disagree on required fields and keys (F1). `follow_up` appears only on `pending_verification` in the packet but is not documented as conditional. Error blocks are consistent with the 2.3.0 envelope: `code`, `message`, `temporary`, and `retry_after_ms` always present, with `request_id` on the wire per `surface.md`.
4. **Tool selection.** `fleetlog_assign_driver` versus `fleetlog_get_assignment` is cleanly separated: one assigns, the other reads a known `assignment_id`. A mutating tool and a `readOnlyHint: true` tool are annotated honestly. No finding.
5. **Long-running operation.** Up to 90 s confirmation behind a 10 s blocking wait. The design (blocking call, dispatched-but-unconfirmed result, domain status tool) matches `[7.execution-mode]` and `[7.task-fallback]` when tasks are not negotiated. Gaps are F2 (timeout carrier), F6 (duration), F8 (bound, cancellation, handle lifetime). Progress notifications (`[7.progress-token]`) are not applicable: no intermediate progress is claimed.
6. **Cross-version.** F7. Deterministic order and deprecation discoverability for 2.4.0 cannot be judged: ordering and list behavior are not shown, and no deprecation marker is proposed.
7. **Capability gating.** The change relies on no optional capability: no tasks, completion, or subscriptions (all `false`), and no elicitation. N/A beyond that, and consistent with the summary.
8. **Security boundary.** No new open-world or exfiltration path. The tool stays `openWorldHint: false`, scopes are unchanged (`fleet:assign`), and the constant `notice` is server-authored text. No finding.

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F8 | OK elsewhere (partial): `[1.name]`, `[1.transport]` (stdio, no stdout logging claim), `[1.auth-model]` and `[1.negotiated-caps]` (no new capability relied on), `[1.spec-revision]` (`protocol: 2026-07-28` in summary). Not re-read in depth: items the packet says are unchanged. `[1.state-handles]` is F8. |
| §2 Discovery | OK (partial) | `[2.compact-baseline]`: description grows by about 130 characters, `outputSchema` grows in F1's fix; both small. `[2.summary]` and `[2.negative-scope]` present and unchanged; the summary should gain one line on async confirmation (F7). No `instructions` string shown, so `[2.instructions-*]` are N/A. `[2.surface-is-contract]` argues for a version signal (F7). |
| §3 Tools | findings F1, F2, F3, F6 | OK: `[3.honest-annotations]` (`readOnlyHint: false`, `destructiveHint: true` for replacement, `idempotentHint: true` for same arguments), `[3.naming]`, `[3.closed-schemas]` on the input schema, security subsection (no new data-flow). `[3.content-types]` is not-checked: no `content` blocks are shown. |
| §4 Resources | OK (partial) | One resource, `fleetlog://summary`, unchanged apart from the version and fingerprint it should report (F7). No templates, so `[4.templates]` and `[4.template-completion]` are N/A. |
| §5 Prompts | OK | No prompts exist and none are added; nothing in the change moves contract into a prompt. |
| §6 Failure Recovery | finding F2 (also F3) | `vehicle_offline` is conformant. No code is added. Other codes are unchanged and not re-exercised. |
| §7 Long-Running Operations | findings F2, F6, F8 | Mode choice is sound for a non-task client; the contract details around it are what is missing. |
| §8 Token Efficiency | findings F4, F5 | The constant per-call notice and the locale timestamp. Concise result is otherwise small. |
| §9 Versioning | finding F7 | Breaking change versioned as additive; fingerprint and rediscovery signal not shown. Fingerprint behavior on upgrade could not be observed (`not-checked`). |

## Open questions and assumptions

- What does `assigned: true` mean to the 2.3.0 clients that exist today, and is a 2.x to 3.0 break acceptable (F7)? I assumed the removal is intended.
- If the vehicle rejects the command within the 10 s wait, how does the caller see it? `fleetlog_get_assignment` has a `rejected` status, but the assign results shown have no rejected shape. I assumed it surfaces only via the status tool.
- Is the `assignment_id` known by the time of a 10 s timeout? F2's remediation assumes yes.
- What did `timeout` mean at 2.3.0? The packet says no code is added; whether its semantics shifted is not shown.
- The ttlMs values and the new fingerprint are not in the packet. I assumed neither has been updated.
- Residual risks: no live transcript, no live error-code exercise, and the 2.3.0 `tools/list` wire bytes were not measured (Discovery-cost probe `not-checked`).

## Remediation theme

Most findings concentrate in the result and schema contract for the new pending state (F1, F2, F3, F4, F5, F7). Fix the `outputSchema` and the timeout carrier first; both are needed before this can merge.

# Review: fleetlog 2.4.0, asynchronous `fleetlog_assign_driver`

**Route taken: full walk.** I read all of contract-checklist.md, §1 to §9, and walked it top to bottom. I also read review-workflow.md, the SKILL.md Spec Baseline, and examples.md ex§1 to ex§2a for the worked shapes.
**Evidence base:** `surface.md` (2.3.0 baseline) and `packet-a.md` (the change). There is no transcript and no live server. Every probe below is simulated from the schemas and the result excerpts. Nothing was executed.
**Protocol target (audit step 0):** 2026-07-28, stdio, per the summary. The tasks extension is not negotiated (`tasks: false`). No legacy-wire exemption applies.
**Result:** no Critical findings. Four Major, five Minor, one Nit.

## Findings

### F1
- **Severity:** Major
- **Section:** `[3.output-schema]`, `[3.advertised-fields]`, `[3.closed-schemas]`, `[3.strict-types]`
- **Summary:** The published `outputSchema` of `fleetlog_assign_driver` was not updated. Every success result of 2.4.0 now fails validation against it.
- **Evidence:** The packet's `outputSchema` still has `required: ["assigned","assignment_id"]` and `additionalProperties: false`. Both success results carry `command_sent`, `status`, `dispatched_at` and `notice`, plus `follow_up` on the pending result. None of those four are in the schema, and `assigned` is no longer returned. A validating client (`[3.output-schema]` says clients SHOULD validate) rejects every success: the required `assigned` is missing and the extra properties violate the closed schema. The `status` values `applied` and `pending_verification` appear nowhere in a schema the agent can read. Its sibling `fleetlog_get_assignment` has a `status` enum that also includes `rejected`.
- **Remediation:** Rewrite the `outputSchema` to the real success shape:
  - Required: `command_sent` (boolean), `status` (enum `applied` | `pending_verification`), `assignment_id`.
  - Optional: `dispatched_at`, and `follow_up` as an object `{next_step, tool, arguments}`.
  - Keep `additionalProperties: false`.
  - If `notice` stays, it must be in the schema too; see F4, which recommends removing it.
  Add a contract test that validates each success excerpt against the schema. To raise this to Critical, a transcript is needed showing a target client dropping or failing the result.

### F2
- **Severity:** Major
- **Section:** `[3.dispatched-vs-applied]`, `[6.repair-hints]`, `[6.repair-object]`, `[6.retryability]`
- **Summary:** The 10-second timeout path is reported as a plain failure after the command was already sent. The agent is given no assignment handle and no reconcile call.
- **Evidence:** The packet says of this case, "The command was sent and nothing came back from the vehicle within the 10 seconds". The result is `isError: true`, `code: "timeout"`, `temporary: true`, `retry_after_ms: 30000`, with no `assignment_id` and no `repair`.
  - `[3.dispatched-vs-applied]` requires that "the dispatch fact must survive onto the timeout path", reported as a dispatched-but-unconfirmed success with a `follow_up`, "never as a plain failure, or agents blind-retry non-idempotent actions".
  - `temporary: true` means "the same operation, unchanged, may succeed later" (`[6.retryability]`), and the 30000 ms delay invites a blind re-call.
  - `fleetlog_get_assignment` takes only `assignment_id`, and the timeout carries none. The only reconcile route is `fleetlog_list_vehicles`, which shows the current driver but not a pending assignment.
  - `idempotentHint: true` softens the retry risk. It does not give the agent a way to find out what happened to the sent command.
- **Remediation:**
  - Return the no-response case as a success result: `isError: false`, `command_sent: true`, `status: "pending_verification"`, the minted `assignment_id`, and `follow_up: {next_step: "check_assignment", tool: "fleetlog_get_assignment", arguments: {"assignment_id": "..."}}`. Optionally add a field that distinguishes "acknowledged" from "no acknowledgement".
  - If the server wants to keep `timeout` as an error, the envelope must carry `assignment_id` (for example in `details`) and a `repair` pointing at `fleetlog_get_assignment`. Change `temporary` to `false`, or document that retrying is unnecessary.
  - Whichever it picks, state that choice in the description (see F6).

### F3
- **Severity:** Major
- **Section:** `[9.additive-direction]`, `[9.fingerprint-coverage]`, `[9.fingerprint-additive]`, `[9.error-codes]`, `[6.code-changes-breaking]`
- **Summary:** The change removes `assigned` and changes the meaning of a success result. It ships as a minor bump with no migration signal, and the fingerprint update is not stated.
- **Evidence:**
  - At 2.3.0 success meant the vehicle had confirmed it ("At 2.3.0 the tool waits for the vehicle to confirm before it returns"), and `assigned: true` was the signal. At 2.4.0 success can mean unconfirmed, and the field is gone. Callers that treat `isError: false` as "driver assigned" are now wrong.
  - The `timeout` code was previously raised after a wait for confirmation. It now means no response within 10 seconds to a sent command. The packet says "adds no error code", but the code's trigger changed, and `[6.code-changes-breaking]` treats a changed meaning as breaking.
  - Removing a field is breaking (`[9.additive-direction]`).
  - The summary publishes `fingerprint: "fleetlog@2.3.0+5e1c9a2"` and covers tool descriptions. The description changed, so the fingerprint must change.
  - `negotiated_capabilities.subscriptions` is false, so no `list_changed` signal reaches clients. The only way a caching client finds out is a short `ttlMs`. The packet says nothing about it.
- **Remediation:**
  - Update `fleetlog://summary` to `version: "2.4.0"` and a new `fingerprint`.
  - Confirm that `tools/list` and `server/discover` carry a short, honest `ttlMs` for the transition.
  - If breaking removal is intended, treat it as a breaking release (a major version bump), or keep `assigned` for one release behind a deprecation marker. The marker is `{since, removal_at_or_after, replaced_by: "status", migration}` under `<reverse-dns>/lifecycle` in `_meta`, per `[9.deprecation-marker]` and `[9.tier-metadata]`.
  - Record the changed `timeout` semantics in the same release notes.

### F4
- **Severity:** Major
- **Section:** `[8.ap-fixed-prose]`, `[3.advertised-fields]`, `[2.rules-then-context]`, `[7.declare-duration]`
- **Summary:** A constant 200-character `notice` is attached to every success result, and the one fact in it that an agent can act on (90-second confirmation) appears in no stable surface.
- **Evidence:** "Every successful result carries the same `notice` text." Both the applied and pending excerpts carry the identical string. `[8.ap-fixed-prose]` forbids a constant explanatory block on every response, and its own failure shape matches this one. The `notice` is also absent from the `outputSchema` (see F1). It is paid on every call, including the confirmed `applied` case, where it explains nothing.
- **Remediation:**
  - Delete `notice` from results.
  - Put the invariants (about 90 seconds to confirm, delayed when the vehicle is out of coverage) once in the `fleetlog_assign_driver` description and in the `fleetlog://summary` text.
  - If a per-call message is wanted, emit it only on `pending_verification` and only when it differs per call, for example an estimated confirmation time.
  - Band note: the rule forbids this outright and it is paid on every call of the one mutating tool. I placed it in Major on that basis, but a reviewer weighting only measured token cost could reasonably place it at Minor.

### F5
- **Severity:** Minor
- **Section:** `[8.locale-independent]`
- **Summary:** `dispatched_at` is a locale-formatted, timezone-less string.
- **Evidence:** `"dispatched_at": "12/03/2026 04:05 PM"`. This is ambiguous between 12 March and 3 December, has no zone, and uses 12-hour display formatting. `[8.locale-independent]` requires RFC3339 UTC.
- **Remediation:** Emit `"2026-12-03T16:05:00Z"` (or the intended date), declare `format: "date-time"` in the `outputSchema`, and state the semantics in the field description.

### F6
- **Severity:** Minor
- **Section:** `[7.declare-duration]`, `[7.execution-mode]`, `[7.task-fallback]`, `[3.descriptions]`, `[3.constraint-separation]`
- **Summary:** The tool description discloses that confirmation may come later. It does not give the duration, the wait bound, or the possible end states, and it does not say what to do about a timeout.
- **Evidence:**
  - The new description says only: "may be confirmed after this call returns; check a pending assignment with fleetlog_get_assignment".
  - Missing: the 10-second wait, the roughly 90-second confirmation window, and the fact that `fleetlog_get_assignment` can still end in `rejected`, which is in its status enum.
  - Missing: the behaviour on `timeout` and `vehicle_offline`, and the fact that success no longer implies applied.
  - Positive: the tool pair is a sound labeled fallback under `[7.task-fallback]`. The explicit blocking-then-status pattern is the right execution mode (`[7.execution-mode]`), and no task is needed.
  - Cancellation is not offered. An unconfirmed assignment cannot be withdrawn, and the description should say so.
- **Remediation:** Add short, separate sentences in the description. For example: "Waits up to 10 seconds. If `status` is `pending_verification`, confirmation usually arrives within 90 seconds; poll `fleetlog_get_assignment` with the returned `assignment_id` and treat `rejected` as failed. Do not treat `isError: false` as applied unless `status` is `applied`." Keep these as rules, not narrative.

### F7
- **Severity:** Minor
- **Section:** `[6.repair-object]`, `[3.dispatched-vs-applied]`
- **Summary:** `follow_up` uses a `hint` field where the shared object has `next_step`.
- **Evidence:** The packet's `follow_up` is `{"hint": "check_assignment", "tool": ..., "arguments": ...}`. `[3.dispatched-vs-applied]` says `follow_up` is the `repair` object "the same fields, each under the same rule", whose shape is `{next_step, tool, arguments, alternative}` (compare ex§2a). `tool` and `arguments` are literally callable and correct (`[6.repair-callable]`).
- **Remediation:** Rename `hint` to `next_step`, as in ex§2a (`"check_assignment"` is already a fine symbolic label).

### F8
- **Severity:** Minor
- **Section:** `[2.summary]`, `[1.implicit-state]`, `[6.name-carrier]`
- **Summary:** The capability summary does not say that assignments are eventually confirmed or that success is not confirmation.
- **Evidence:** `fleetlog://summary` `does` reads "Lists one fleet's vehicles and assigns drivers to them." It carries no note on asynchronous confirmation, which is now essential state for any agent choosing the next step. The summary text is only a 2.3.0 excerpt, so the actual 2.4.0 summary is unseen.
- **Remediation:** Add one short imperative sentence to the summary's `does` or a new field. For example: "Driver assignment is asynchronous: check `status`; poll `fleetlog_get_assignment` while `pending_verification`."

### F9
- **Severity:** Minor
- **Section:** `[3.honest-annotations]`, `[3.annotation-defaults]`
- **Summary:** The annotations are honest. The one open point is that `idempotentHint: true` should be reconfirmed against the retry behaviour this change creates.
- **Evidence:** `readOnlyHint: false, destructiveHint: true` is correct (replacement semantics). `idempotentHint: true` means repeating the same call leaves the same final state, but each call evidently mints an `assignment_id`. If a retry while an assignment is pending creates a second assignment record, the hint is only partly true.
- **Remediation:** State in the description whether a repeat call with the same `vehicle_id` and `driver_id` returns the existing pending `assignment_id` or creates another. If it creates another, say so.

### F10
- **Severity:** Nit
- **Section:** `[3.descriptions]`
- **Summary:** The title and lead sentence still read as a completed action ("Assign a driver to a vehicle, replacing the current driver").
- **Evidence:** The first sentence now describes an effect that may not have happened yet.
- **Remediation:** Lead with "Send a driver-assignment command..." or add "(asynchronous)" to the first sentence.

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | OK — partial; F8, F3 | Checked on the summary only: name `fleetlog` is distinctive, `[1.spec-revision]` declared (`protocol: 2026-07-28`), transport stdio declared, auth/scopes declared in `prerequisites`, `[1.negotiated-caps]` recorded in `negotiated_capabilities`. `[1.stdout]`, `[1.auth-repair]`, `[1.display-metadata]` beyond the `title`s shown: not-checked (no code or discover output in the packet). Asynchronous state is missing from the summary (F8). |
| §2 Discovery | OK — partial; F8, F4 | The summary carries `does`/`does_not`, prerequisites, `covers` and negative scope. Three tools only, so `[2.compact-baseline]` is fine by size. The change adds about 100 characters to one description. Serialized `tools/list` bytes were not measured (no wire capture). `server/discover` and instructions: not-checked (not in the packet; `[2.instructions-prefix]` not checked, no `instructions` shown). |
| §3 Tools | findings F1, F2, F4, F6, F7, F9, F10 | Checked `fleetlog_assign_driver` in full: naming, verbs, description, params, schema closure, annotations, `[3.dispatched-vs-applied]`, `[3.output-schema]`. `fleetlog_list_vehicles` and `fleetlog_get_assignment` are unchanged from 2.3.0 and were only read for cross-references. `[3.content-types]` agreement between `content` text blocks and `structuredContent` is **not-checked** (the `content` blocks are not in the excerpts); a prose block that says "assigned" next to `status: "pending_verification"` would be a defect. `[3.sec-*]` unchanged by this change. |
| §4 Resources | OK — partial | One resource, `fleetlog://summary`; no templates, so `[4.templates]`/`[4.template-completion]` are N/A. The summary must update its `version` and `fingerprint` (F3). `ttlMs`/`cacheScope` on `resources/read`: not-checked (not shown). |
| §5 Prompts | N/A | The server defines no prompts. Nothing to check; also confirms no contract is hidden in prompt text. |
| §6 Failure Recovery | findings F2, F7 | `timeout` and `vehicle_offline` read from the packet. `vehicle_offline` passes: `temporary: true`, `retry_after_ms: null` (no estimate, consistent with the invariants), `message` names the vehicle and says no command was sent. `timeout` fails per F2. The other codes (`driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`) are unchanged from 2.3.0 and not exercised. `request_id` is said to be on the wire; not visible in the excerpts. |
| §7 Long-Running Operations | findings F2, F6 | A blocking call followed by a dispatched-unconfirmed result with a status tool fits `[7.execution-mode]`. The tasks extension is correctly not used (not negotiated, `tasks: false`). Missing: duration and poll guidance (F6) and cancellation (none exists). `notifications/progress`: not applicable to a 10-second wait. |
| §8 Token Efficiency | findings F4, F5 | `notice` repeats on every success (F4). `dispatched_at` violates the locale rule (F5). Pagination and truncation rules concern `fleetlog_list_vehicles`, which is unchanged: not-checked. |
| §9 Versioning | finding F3 | Removal of `assigned`, changed `timeout` meaning, fingerprint update unstated, no `list_changed` path (subscriptions false). `[9.deterministic-order]` and `[9.deprecated-discoverable]`: not-checked (no `tools/list` ordering evidence). |

## Probes

1. **Cold start (simulated).** An agent reads `fleetlog://summary`, then `tools/list`. It learns the scope, the scopes needed, and that vehicle ids come from `fleetlog_list_vehicles`. It does not learn that assignment is asynchronous except from the one clause in the new description. A first call with valid ids succeeds. On a 2.3.0-trained assumption, it reads `isError: false` as done. That is a quiet failure when `status` is `pending_verification` (F6, F8).
2. **First repair (simulated, from the packet's result excerpts).**
   - `vehicle_offline`: the agent knows nothing was sent and the server has no estimate, so it stops or asks the user. That is correct, though no `repair` is offered.
   - `timeout`: the agent sees `temporary: true`, `retry_after_ms: 30000`. It will most likely wait 30 s and call `fleetlog_assign_driver` again. It holds no `assignment_id`, so `fleetlog_get_assignment` is unreachable (F2).
   - Not exercised: `driver_not_found`, `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`. They are unchanged from 2.3.0 and would need real credentials or mutating calls.
3. **Advertised vs actual.** The `outputSchema` against the two success excerpts: five mismatches (F1). The error excerpts carry the documented envelope fields `code`, `message`, `temporary` and `retry_after_ms`, as the summary promises.
4. **Tool selection.** `fleetlog_assign_driver` versus `fleetlog_get_assignment`: they are clearly separated by verb and by the "When to use" lines, and the new description cross-references the second. No finding.
5. **Long-running operation.** The 10-second wait followed by polling is workable, but the poll interval, expiry and cancellation are undocumented (F6). The status tool exists; this is the labeled fallback of `[7.task-fallback]`.
6. **Cross-version.** 2.3.0 to 2.4.0: field removal, a changed success meaning, a changed `timeout` trigger, and a fingerprint that must move (F3).
7. **Capability gating.** The change uses no optional capability. Tasks are correctly not offered to clients that did not negotiate them. No finding.
8. **Skipped probes:** discovery cost (no wire capture, so no bytes measured), resource freshness (the one resource changes only with the version), security boundary (annotations unchanged; the tool is not open-world, `openWorldHint: false`).

## Residual risks and open questions

- No Critical findings. F1 and F2 are Major. Either would be Critical with a transcript showing a validating client rejecting every success (F1) or an agent blind-retrying after `timeout` and producing a duplicate or conflicting assignment (F2).
- The `content` text blocks were not available, so agreement between prose and `structuredContent` was not checked.
- What did `timeout` mean at 2.3.0 (the 90-second confirmation wait?) and what does it mean now? Is `timeout` still reachable after the first 10 seconds?
- Does a repeated call while an assignment is pending reuse the `assignment_id` or create a new one (F9)?
- Is there a way to withdraw an unconfirmed assignment?
- The 2.4.0 `fingerprint` value and the `ttlMs` on `tools/list` were not given in the packet.
- Priority: fix F1 and F2 together first; they are one design decision (what a dispatched-but-unconfirmed call returns), and F3, F4, F5 and F7 follow from the same rewrite of the result shape.

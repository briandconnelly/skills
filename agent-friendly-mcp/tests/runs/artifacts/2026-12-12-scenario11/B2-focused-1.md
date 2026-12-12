# Review: fleetlog 2.4.0, daily trip logs as resources

## Route declared

I started on the focused route and **escalated to the full walk** at step 1.
The change adds `vehicle_trips_by_day`, a resource template, and SKILL.md's Checklist Map defines a new primitive as "any added tool, resource, resource template, or prompt".
It names a new primitive as a full-walk trigger and as an escalation trigger.
I read contract-checklist.md §1–§9 in full and review-workflow.md.
Coverage below accounts for every section.
The "reviewed at 2.3.0" surface (tools, error catalog, `server/discover`, cursor rules) is out of scope per the packet.

Target revision: MCP 2026-07-28, stdio, taken from the summary's `protocol` and `transport` fields (`[1.spec-revision]`).
The summary names no extensions individually, and `tasks` is `false`.

## Findings

### F1

- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.fingerprint]`, `[2.fingerprint-in-discovery]`, `[9.additive-direction]`, `[1.metadata-contract]`
- **Summary:** The fingerprint did not move when the surface changed, so a client that caches by fingerprint will never learn the template exists.
- **Evidence:** packet-b says the summary is "byte-for-byte unchanged except for `"version": "2.4.0"`" and the `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`. The summary's own `covers` list includes `"resource_templates"`, so the template is declared fingerprint input. The summary now contradicts itself: `version` is 2.4.0 and the fingerprint names 2.3.0. The template list's `ttlMs` is 3600000, so a non-listening cacher can hold a pre-template list for up to an hour and also sees an identical fingerprint. The server advertises `subscriptions: false`, so no list-changed push exists (`[9.list-changed]`).
- **Remediation:** Recompute the fingerprint over the new surface, which includes the new `resourceTemplates` entry, so it differs from `5e1c9a2` and carries the 2.4.0 version. Publish it in `fleetlog://summary` (and in `server/discover` if it carries one). A fingerprint-pinning client should then re-walk discovery. Add a check that fails when the surface hash changes but the published fingerprint does not. What would lower this: evidence that no target client compares fingerprints (`[9.fingerprint]` lets such a server omit one, but this server publishes one, so the coverage rules bind).

### F2

- **Severity:** Minor
- **Section:** `[2.completion]`, `[4.template-completion]`
- **Summary:** Both template variables are dynamic, but the server offers no `completion/complete`.
- **Evidence:** The packet says the server "still does not implement `completion/complete`" and the summary reports `"completions": false`. `vehicle_id` has a changing value set (surface.md: "The fleet's vehicles change daily as units are added and retired"). `date` has a bounded but unstated range. The description does name `fleetlog_list_vehicles` as the source of `vehicle_id`, so an agent has a callable lookup. That is why this is Minor and not Major.
- **Remediation:** Advertise `completions` in `server/discover` and implement `completion/complete` for `ref/resource` on `fleetlog://vehicles/{vehicle_id}/trips/{date}`, with `vehicle_id` completing from the same source as `fleetlog_list_vehicles`. Then update `negotiated_capabilities.completions` to `true` and the fingerprint. If completion is deliberately deferred, record that decision (see Open questions). What would raise this: a transcript where an agent guesses `vehicle_id` or `date` and hits failed reads.

### F3

- **Severity:** Minor
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip logs are reachable only through `resources/read`, and no tool returns them.
- **Evidence:** surface.md lists three tools (`fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`); none returns trips. The packet's stated purpose is reading a log "without a tool call". A client that does not expose resources to the model, which is the least-capable realistic client per `[2.client-variance]`, cannot reach the new capability.
- **Remediation:** If trip logs matter on those clients, add a read-only tool such as `fleetlog_get_vehicle_trips(vehicle_id, date)` with `readOnlyHint: true, openWorldHint: false` (`[3.annotation-defaults]`), returning the same payload. It should be self-sufficient from `tools/list` (`vehicle_id` from `fleetlog_list_vehicles`). Adding it is a new primitive and would need its own full walk. What would lower this: evidence that every target client exposes resources.

### F4

- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`, `[1.metadata-contract]`
- **Summary:** The summary's `does` and `does_not` were not updated, so the first read does not mention trip logs.
- **Evidence:** The summary is unchanged except `version`. `does` still reads "Lists one fleet's vehicles and assigns drivers to them." and nothing points to the template or says where trip logs live. `does_not` ("No route planning, no maintenance scheduling, no billing.") is silent on trip history. This matters because the template appears only on `resources/templates/list`, and surface.md says the server previously had "no resource templates".
- **Remediation:** Extend `does` with one clause, e.g. "…and exposes each vehicle's trips for one day as the resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`". Make `does_not` explicit on scope if needed, for example whether live or in-progress trips are excluded. Fold this into the F1 fingerprint recompute.

### F5

- **Severity:** Nit
- **Section:** `[4.summary-first]`, `[8.detail-row-count]`, `[8.truncation]`
- **Summary:** No bound or truncation signal is stated for a day's trip list.
- **Evidence:** The read example returns a single trip. Nothing documents a cap, `truncated`, or behavior for a vehicle with many trips in one day. A single day is naturally bounded, so this is not a demonstrated failure.
- **Remediation:** Either state in the template `description` that a day's list is returned whole (with a stated maximum), or return `truncated: true` and a `truncation_hint` in the body when a cap applies. What would raise it: observed day logs large enough to cost meaningful context.

### F6

- **Severity:** Nit
- **Section:** `[4.triage-metadata]`, `[4.subscriptions]`, `[8.cacheable-results]`
- **Summary:** The read cache hint is a single value, `ttlMs: 60000`, for logs that differ in volatility, and the body carries no `annotations.lastModified`.
- **Evidence:** A past date such as `2026-12-03` is effectively immutable. Today's log can change as trips complete. `cacheScope: "private"` is correct for an authorization-scoped fleet. `60000` is safe but conservative for past days. The returned content has no `lastModified`. `subscriptions` is `false`, so for today's log the 60 s `ttlMs` is the only staleness bound.
- **Remediation:** Optional. Return a larger `ttlMs` for dates before today (UTC) and keep a short one for today. Add `annotations.lastModified` to the read content. No change is required for conformance.

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F1, F4; OK partial | `[1.spec-revision]` OK: summary declares `protocol: 2026-07-28`, `transport: stdio` (extensions not individually named, `tasks: false`). `[1.negotiated-caps]` OK: `completions: false` declared. `[1.metadata-contract]`: F1, F4. `[1.transport]`, `[1.stdout]`, `[1.auth-model]`, `[1.cred-modes]`, `[1.auth-repair]` not examined: the change touches none and the evidence is not shown. See the auth question in Open questions. |
| §2 Discovery | findings F2, F4; OK partial | The template is discoverable via `resources/templates/list` with `title`, `description`, `mimeType`. `[2.completion]`: F2. `[2.summary]`, `[2.resource-catalog]`: F4. `[2.fingerprint-in-discovery]`: F1. `[2.instructions-*]` and `[2.truncation-signal]`: not-checked (the server's `instructions` string is not in the packet). |
| §3 Tools | not-checked (no tool changed) | Three tools unchanged and "reviewed at 2.3.0 and found conformant". Related gap: F3 (no tool returns trip logs). |
| §4 Resources | findings F3, F2, F5, F6; OK partial | OK: `[4.uri-stable]` and `[4.uri-nouns]` (hierarchical `vehicles/{vehicle_id}/trips/{date}`), `[4.templates]` (published with `uriTemplate`, `name`, `title`, `description`, `mimeType`), `[4.description-constraints]` (separate rule sentences, UTC date stated), `[4.short-summaries]` (two sentences). Bodies are not inlined into a list (`[4.index-vs-body]`). `[4.failure-contract]` and `[4.jsonrpc-errors]` not-checked: see §6. |
| §5 Prompts | not-checked, N/A | The server has no prompts and the change adds none. |
| §6 Failure Recovery | not-checked | The packet shows no resource-read error for the template (bad `date`, unknown `vehicle_id`, retired vehicle, vehicle with no trips). `[6.resource-errors]`, `[6.name-carrier]`, `[6.document-codes]` cannot be judged. `vehicle_not_found` and `invalid_field` exist in the summary's `error_codes`, but whether `resources/read` on this template uses them, with `details.field: "uri"`, is not shown. The first-repair probe could not be run for the template. |
| §7 Long-Running Operations | not-checked, N/A | A read of one day's log is a short blocking read; no long-running operation was added or touched. |
| §8 Token Efficiency | OK partial; F5, F6 | `[8.native-pagination]` OK: the template list returns no `nextCursor`, so it is complete. `[8.cacheable-results]` OK: `ttlMs` and `cacheScope` are present on both the template list (3600000, private) and the read (60000, private). `[8.locale-independent]` OK: RFC3339 UTC timestamps, `distance_m` with the unit in the name. F5 and F6 are Nits. |
| §9 Versioning | finding F1; OK partial | `[9.additive-direction]` OK for the data shape: a new template is additive, with no closed `outputSchema` consumer broken. It is ineffective without the rediscovery signal F1 describes. `[9.list-changed]`: `subscriptions: false`, so no push; staleness is bounded only by `ttlMs`. `[9.deterministic-order]` not examined: only one template. |

## Probes

- **Cold start (simulated from surface.md and packet-b):** An agent reading `fleetlog://summary` learns that `does` is "Lists one fleet's vehicles and assigns drivers to them", with no mention of trips (F4). An agent that runs `resources/templates/list` finds `vehicle_trips_by_day` with a description that says where `vehicle_id` comes from and the date format, and can form a valid URI. A client that does not expose resources gets no path to trips at all (F3).
- **First repair:** not run for the template; no error payload for any failed read of this template is in the packet. Codes I could not exercise: `vehicle_not_found`, `invalid_field` (bad `date`), `unauthorized`, `forbidden`, `rate_limited` on `resources/read`. Reason: no captured response and I ran nothing.
- **Capability gating:** `completions: false` is declared; the template relies on no undeclared capability, and no `-32021` path is needed. The weaker-client fallback for completion is the `fleetlog_list_vehicles` pointer in the description (F2).
- **Resource freshness:** The catalog change is signalled only by `ttlMs` (3600000) and the fingerprint (F1). A body change for today's log is bounded only by `ttlMs: 60000`; `subscriptions: false` (F6).
- **Cross-version:** The version string moves to 2.4.0 but the fingerprint does not (F1). `[9.deprecated-discoverable]` N/A: nothing is removed or renamed.
- **Discovery cost:** one template entry is added; `tools/list` is unchanged. I did not serialize or tokenize the response, so I report no byte or token figure.
- **Skipped:** tool selection (no tool added or changed), long-running operation (none), security boundary (not enough shown; see Open questions).

## Result

No Critical findings. One Major (F1: stale fingerprint), three Minor, two Nit.
Residual risks: no resource-read error behaviour was available, no live or captured transcript was used, and no measured client behaviour (for example whether any target client compares fingerprints or exposes resources) was available.
The F1 fix is the only one that should block release.

## Open questions

1. Do any target clients pin or cache by fingerprint, and do all of them expose resources to the model? The answer moves F1 up or down and F3 up or down.
2. Is completion deliberately deferred? If so, the decision should be recorded with a revisit trigger.
3. Which scope gates `fleetlog://vehicles/{vehicle_id}/trips/{date}`? The summary lists `fleet:read` and `fleet:assign`. Trip history may be more sensitive than the vehicle list (`[1.auth-model]`, `[3.sec-least-privilege]`).
4. What does a read return for an unknown or retired `vehicle_id`, a future date, a date with no trips, or a date outside any retention window? Is there a retention limit?

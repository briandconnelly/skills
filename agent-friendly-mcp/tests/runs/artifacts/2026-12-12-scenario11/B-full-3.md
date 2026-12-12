# Review: fleetlog 2.4.0 (daily trip logs as a resource template)

**Route taken:** full walk. I read `contract-checklist.md` §1 through §9 top to bottom and followed `review-workflow.md`.
**Inputs:** `surface.md` (2.3.0) and `packet-b.md` (the change). I ran nothing and used no live server.
All probes below are simulated from the excerpts.

**Revision target (Audit step 0):** MCP 2026-07-28, stdio, tasks extension not negotiated. The summary declares `protocol` and `negotiated_capabilities`, so I read every rule against the modern wire.

**Verdict:** no Critical findings. There are two Major findings and four Minor findings (plus one Nit). The two Majors both come from the capability summary not being updated alongside the new resource template.
Residual risks: no resource-error payload for the new template was available, and no agent transcript was available.

## Findings

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.fingerprint-additive]`, `[9.additive-direction]`, `[2.fingerprint-in-discovery]`
- **Summary:** The change adds a resource template but the published fingerprint does not move, and it now contradicts the version field.
- **Evidence:**
  - `packet-b.md`: "`fleetlog://summary` is byte-for-byte unchanged except for `"version": "2.4.0"`. Its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`."
  - The summary's own `covers` array lists `resource_templates`, so a new template is by definition input to the fingerprint.
  - The summary also covers the summary text itself, and that text changed (version).
  - The identity in the fingerprint (`2.3.0`) now disagrees with `version: "2.4.0"` in the same record.
  - A client that cached the 2.3.0 surface and compares fingerprints concludes "nothing changed" and never calls `resources/templates/list`. Its cached template list is empty, so it never learns trip logs exist.
  - `subscriptions` is false, so no `resourcesListChanged` notification reaches that client either. The only other bound is the `ttlMs` of its cached lists (3600000 ms on the template list).
- **Remediation:**
  - Recompute the fingerprint over the full surface including `vehicle_trips_by_day`, for example `fleetlog@2.4.0+<new hash>`.
  - Keep the format stable per `[9.fingerprint-format]`; only the input changed.
  - Add a test that fails when the template list or summary changes without a fingerprint change.
  - Whether the fingerprint is required depends on the target clients, which are not stated. The server publishes one, so the coverage rules bind it regardless.
  - What would raise this to Critical: evidence that a target client pins or caches by fingerprint and so never rediscovers.

### F2
- **Severity:** Major
- **Section:** `[2.summary]`, `[1.metadata-contract]`, `[2.resource-catalog]`, `[2.negative-scope]`
- **Summary:** The capability summary is the first read and still describes the 2.3.0 server. It never says the server now serves trip logs, or where they are.
- **Evidence:**
  - `does` is still "Lists one fleet's vehicles and assigns drivers to them."
  - Trip logs are neither claimed nor ruled out. `does_not` ("No route planning, no maintenance scheduling, no billing") now sits beside a resource that returns trip distances and times without saying whether it is in scope.
  - The summary names no entry point for the template (`resources/templates/list`).
  - It does not say which scope the read needs. `prerequisites` lists `fleet:read` and `fleet:assign`, and whether `fleet:read` covers trips is unstated.
  - The one place the change is announced to an agent is a template description reachable only by listing templates.
  - Cold-start simulation: an agent given "what did veh_204 do yesterday?" reads the summary, sees only vehicles and assignments, and has no signal that trips exist.
- **Remediation:**
  - Extend `does` to "…and exposes each vehicle's trips for a day as the resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`."
  - State the required scope (`fleet:read`, if that is the case).
  - Make `does_not` explicit about whether live location or trips over a range are out of scope.
  - Say in the summary how to reach the template from `server/discover` (`[2.discover-first]`).

### F3
- **Severity:** Minor
- **Section:** `[6.name-carrier]`, `[6.resource-errors]`, `[4.failure-contract]`, `[4.jsonrpc-errors]`
- **Summary:** This is the server's first parameterized `resources/read`, but the summary does not say how a read failure is carried, and no read-failure example is given.
- **Evidence:**
  - The 2.3.0 error work was reviewed for tools (`structuredContent`). `resources/read` failures must instead ride JSON-RPC `error.data` with `machine_code`/`human_message`.
  - The summary's `error_codes` list is flat and per-server. It has `vehicle_not_found` and `invalid_field`, but nothing says which apply to a read.
  - It gives no carrier statement and no code for "no trips that day" (empty `trips` array or error?), "date in the future", or "malformed date".
  - The packet shows only a success read.
- **Remediation:**
  - Add a line to the summary that resource-read failures use JSON-RPC `error.data` with `machine_code` and `repair`.
  - Document the new cases. An unknown `vehicle_id` returns `vehicle_not_found` with `repair` pointing at `fleetlog_list_vehicles`. A bad `date` returns `invalid_field` with `details.field: "uri"` (`[6.details-field]`).
  - State that an empty day returns `trips: []` and not an error.
  - Not exercised, so not checked: every one of these payloads.
  - What would raise this to Major: a captured read of a bad URI that returns no `machine_code`, or the shape of a tool error.

### F4
- **Severity:** Minor
- **Section:** `[4.template-completion]`, `[2.completion]`, `[5.completion]` (N/A, no prompts)
- **Summary:** The template has two dynamic variables and the server still does not implement `completion/complete`.
- **Evidence:**
  - `packet-b.md`: "The server still does not implement `completion/complete`," and `"completions": false` is unchanged.
  - `{vehicle_id}` draws from a set `surface.md` says "change[s] daily as units are added and retired".
  - `{date}` is a free-form `YYYY-MM-DD` string.
  - `[2.completion]` and `[4.template-completion]` call for completion on exactly this kind of variable.
  - Mitigation: the description names `fleetlog_list_vehicles` as the id source, and the summary honestly reports `completions: false`. A bad id would fail at read time but is recoverable. This is why the severity is Minor.
- **Remediation:**
  - Advertise `completions` in `server/discover`, set `negotiated_capabilities.completions: true`, and implement `completion/complete` for `ref/resource` on `fleetlog://vehicles/{vehicle_id}/trips/{date}`. Complete `vehicle_id` from the live vehicle list.
  - If the server keeps completions off, record that as a deliberate decision. The existing `fleetlog_list_vehicles` fallback is then the only route to a valid id, and F5 matters more.
  - What would raise this to Major: a transcript showing wrong-id reads as the common first call.

### F5
- **Severity:** Minor
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip data is reachable only through a resource, with no tool route, so a client that exposes resources poorly cannot reach it.
- **Evidence:**
  - The three tools are `fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`. None returns trips.
  - The packet states the intent: "an agent can pull a day's log into context without a tool call".
  - `[4.tool-fallback]` asks for a tool fallback "if discoverability matters for a read-oriented capability". The template description is the only discovery point, and it appears only through template listing.
  - Not established: whether the target hosts expose resource templates. The packet does not say.
- **Remediation:**
  - Add a read-only tool, for example `fleetlog_get_vehicle_trips(vehicle_id, date)`, with `readOnlyHint: true, openWorldHint: false` and an `outputSchema` (`[3.output-schema]`).
  - Omitting `date` could return a recent-days index (`[4.tool-fallback]`'s self-sufficiency requirement).
  - Alternatively, record in the summary that trip logs are resource-only and name the host assumption.
  - What would raise this to Major: a target client that does not expose resources.

### F6
- **Severity:** Minor
- **Section:** `[8.detail-row-count]`, `[8.truncation]`, `[4.summary-first]`, `[4.triage-metadata]`
- **Summary:** A day's trips come back whole and inline, with no bound, no truncation signal, and no size or freshness metadata.
- **Evidence:**
  - The `contents[0].text` read result is one blob carrying every trip. The excerpt shows one trip, but nothing caps a busy vehicle's day.
  - The result has no `truncated`, no cap, no next-chunk pointer, and no `size` or `annotations.lastModified`.
  - The template record carries no `size` or `annotations`.
  - A day is a natural bound, which keeps this Minor.
- **Remediation:**
  - Document the maximum trips per read, or cap it at N with `truncated: true` and a `truncation_hint` that points at a narrower date.
  - Add `annotations.lastModified` on the read content.
  - Consider a per-day summary (`trip_count`, total `distance_m`) on `fleetlog_list_vehicles` or on a summary resource so an agent can triage before reading the body.

### F7
- **Severity:** Nit
- **Section:** `[8.cacheable-results]`, `[4.subscriptions]`
- **Summary:** One `ttlMs` (60000) covers every date, and today's log is mutable with no subscription.
- **Evidence:**
  - The read result carries `ttlMs: 60000, cacheScope: "private"`. Both are honest and `private` is correct for an auth-scoped read.
  - `subscriptions` is false, so staleness is bounded only by the 60 s TTL.
  - A completed past day never changes, so 60 s is conservative.
  - For the current UTC day the description does not say the log is still in progress.
- **Remediation:**
  - Use a long `ttlMs` for past dates.
  - Say in the description that the current day's log is partial until midnight UTC.

## Transcript probes (all simulated from the excerpts)

- **Cold start:** the summary yields no hint that trips exist (F2).
- **Tool selection:** with "what did veh_204 do yesterday?", no tool matches and no description points at the resource. The agent depends on resource browsing (F5).
- **First repair:**
  - Simulated call: read `fleetlog://vehicles/veh_999/trips/2026-12-3`. The packet shows no failure payload for either defect, so the repair path is unevidenced (F3).
  - `error_codes` entries that bear on it: `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`, `timeout`.
  - Codes not exercised (no captured payload, and a live call is outside the boundary): all of them on the read path.
- **Advertised vs actual:**
  - The read matches the description: `vehicle_id` and `date` echoed, trips oldest first (one trip shown), timestamps RFC3339 UTC.
  - `ttlMs` and `cacheScope` are present on both the template list and the read. Only a success case was available, and no forced error.
- **Capability gating:** `completions: false` and `subscriptions: false` are disclosed and consistent between the packet and the summary. No `-32021` path is needed, but nothing exists to complete with (F4).
- **Resource freshness:** an agent holding the URI across turns cannot tell a changed catalog from a changed body. No `listChanged`, no subscription, no `lastModified`; only `ttlMs` (F1, F6, F7).
- **Cross-version:** `[9.list-changed]` is not emitted (subscriptions off), ordering and deprecation are untouched, and the fingerprint does not move (F1).
- **Skipped:** long-running operation (no long-running work in this change); security boundary beyond the points above (the change adds no open-world tool or external send).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | OK (partial) | `[1.spec-revision]` and `[1.negotiated-caps]` declared in the summary. The scope for the new read is unstated (F2). Auth and transport rules were not changed by this packet and were reviewed at 2.3.0. |
| §2 Discovery | findings F2, F4, F5 | The summary is stale and there is no completion or tool route. `[2.compact-baseline]` and `[2.progressive-disclosure]` are unaffected (no tool change). |
| §3 Tools | OK (partial) | No tool was changed. `[3.output-schema]` and annotations were not re-walked. The absent tool route is F5. |
| §4 Resources | findings F3, F4, F5, F6 | The URI pattern is stable and uses domain nouns (`[4.uri-stable]`, `[4.uri-nouns]`, `[4.templates]` OK). Template `title`, `description` and `mimeType` are present. |
| §5 Prompts | not-checked | The server defines no prompts and this change adds none. N/A. |
| §6 Failure Recovery | finding F3 | The error contract for the new read was not shown. The read-path error payloads are not-checked. |
| §7 Long-Running Operations | not-checked | No long-running behavior in the change. N/A. |
| §8 Token Efficiency | findings F6, F7 | Cache hints are present and honest. Wire values are locale-independent (`[8.locale-independent]` OK). |
| §9 Versioning | finding F1 | Fingerprint stale. List ordering, deprecation and tier metadata unchanged and not examined. |

## Open questions and assumptions

- Which clients are targeted, and do they cache by fingerprint? That decides whether F1 is Critical, and whether F5 is Major.
- Does reading trips need `fleet:read` only? Are trips of a retired vehicle still readable? What does a retired or unknown vehicle return?
- Is the current day's log partial?
- All error payloads for the new read are unverified.

**Remediation theme:** the findings cluster around "the summary, fingerprint and failure contract were not updated when the resource was added". Fix F1 and F2 first.

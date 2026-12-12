# Review: fleetlog 2.4.0 (daily trip logs as a resource template)

## Route declared

Started on the focused route: surface = one new resource template plus its `resources/read` result, touching §4, with `[1.spec-revision]` and the native-vs-convention rule read first. I closed over rule-id citations from §4 (about 45 of the 176 ids in `tests/rule-ids.txt`, under the half-of-checklist bound).

I then **escalated to the full walk** on the other trigger, "the change turns out to add a primitive". fleetlog had no resource templates at 2.3.0, and `[4.templates]` calls templates "a native discovery primitive distinct from the resource list itself". The same trigger applies to a new primitive of any kind.

Scope limit: the unchanged 2.3.0 surface (three tools, summary body, `server/discover`, error catalog) was reviewed at 2.3.0 and is out of scope here. It is not re-verified, so the table marks those parts `not-checked` rather than `OK`.

Revision target (Audit step 0): the summary declares `protocol: "2026-07-28"`, stdio, `completions/subscriptions/tasks: false`. The new template and reads use native fields and casing (`uriTemplate`, `mimeType`, `ttlMs`, `cacheScope`) and no convention metadata, so the native-vs-convention rule raises nothing. No Critical findings. Two Major.

## Findings

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.fingerprint-additive]`, `[1.metadata-contract]`, `[2.fingerprint-in-discovery]`
- **Summary:** The surface gained a resource template but the published fingerprint did not move, so a client that caches or pins by fingerprint is told nothing changed.
- **Evidence:** packet-b: the summary is "byte-for-byte unchanged except `"version": "2.4.0"`. Its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`." surface.md: `covers` lists `"resource_templates"`, so the fingerprint is declared to cover exactly what changed. The summary is now internally inconsistent: `version` says 2.4.0, `fingerprint` embeds 2.3.0. The template list's `ttlMs: 3600000` means a non-listening cacher may also not refetch `resources/templates/list` for up to an hour. `subscriptions: false`, so no `resourcesListChanged` push either.
- **Remediation:** Recompute the fingerprint over the full surface including the new `vehicle_trips_by_day` template, e.g. `fleetlog@2.4.0+<new hash>`, and publish it in `fleetlog://summary` and `server/discover`. Treat a template addition as additive per `[9.additive-direction]`: bump the fingerprint and keep `ttlMs` on `resources/templates/list` short enough that a cacher refetches soon after an upgrade (or lower it for this release).

### F2
- **Severity:** Major (provisional)
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip data is reachable only through `resources/read`. No tool returns it, so clients that expose resources poorly cannot reach the capability, and the fallback is not self-sufficient from `tools/list`.
- **Evidence:** surface.md: the three tools are `fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`; none returns trips. The packet's own rationale is "without a tool call". `[4.tool-fallback]` requires a tool path to the same content for a read-oriented capability whose discoverability matters, callable from `tools/list` alone.
- **Remediation:** Add a read-only tool, e.g. `fleetlog_get_vehicle_trips(vehicle_id, date)` with `readOnlyHint: true`, `openWorldHint: false`, and an `outputSchema` mirroring the resource body. Or return a `resource_link` to the template URI (`[3.resource-links]`). Both give resource-poor clients a path, and the tool description can carry the `fleetlog_list_vehicles` lookup. To raise or lower this: no captured evidence of target clients' resource support was available. Known resource-poor targets raise it, and a target set known to read resources natively lowers it to Minor.

### F3
- **Severity:** Minor
- **Section:** `[2.completion]`, `[4.template-completion]`, `[1.negotiated-caps]`
- **Summary:** `{vehicle_id}` is a dynamic value set but `completion/complete` is not implemented (`completions: false`). `{date}` also has no completion or bounds.
- **Evidence:** surface.md: "The fleet's vehicles change daily as units are added and retired." The packet confirms completion is still unimplemented. Mitigation: the template description names `fleetlog_list_vehicles` as the id source, so a correct first read is reachable, and the fallback for weaker clients is stated in prose rather than in a structured signal.
- **Remediation:** Advertise `completions` in `server/discover` and implement `completion/complete` for `ref/resource` on `fleetlog://vehicles/{vehicle_id}/trips/{date}`: `vehicle_id` from the current fleet, `date` from days that have trips. Update `negotiated_capabilities.completions` to `true`. If kept off, record the decision and the `fleetlog_list_vehicles` fallback in the summary. To raise: transcripts showing reads against guessed or retired `vehicle_id`s.

### F4
- **Severity:** Minor
- **Section:** `[6.name-carrier]`, `[4.failure-contract]`, `[4.jsonrpc-errors]`, `[6.resource-errors]`
- **Summary:** The change introduces the server's first fallible resource read, but the summary does not name the error carrier for it, and the change shows no resource-read error behaviour.
- **Evidence:** surface.md: the only resource at 2.3.0 was `fleetlog://summary`, which cannot fail on a bad id. The unchanged summary lists `error_codes` including `vehicle_not_found` but says nowhere that resource failures ride JSON-RPC `error.data` with `machine_code`/`human_message` (tool errors ride `structuredContent`). packet-b shows only a success read. Unspecified: unknown or retired `vehicle_id`, malformed `date`, a future date, and a valid vehicle/day with no trips (empty `trips` vs not-found).
- **Remediation:** Add to the summary one line naming both carriers. Specify that a bad read returns a JSON-RPC error with `error.data` = `{machine_code: "vehicle_not_found" | "invalid_field", human_message, details: {field: "uri", reason}, temporary, retry_after_ms, repair: {next_step, tool: "fleetlog_list_vehicles", arguments: {}}, resource_uri}` per `[6.one-envelope]`/`[6.details-field]`; `details.value` per `[6.offending-value]`. Specify that an empty day returns `trips: []`, not an error.

### F5
- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.negative-scope]`, `[1.implicit-state]`
- **Summary:** The summary's `does` line is now incomplete: it says the server "Lists one fleet's vehicles and assigns drivers to them" and never mentions trip logs.
- **Evidence:** packet-b: the summary is unchanged except `version`. Discovery of the template is still possible via `resources/templates/list` (cold-start trace below), so this is a cost, not a block. `does_not` also does not say whether trips beyond one-day-per-read (ranges, other fleets) are out of scope.
- **Remediation:** Update `does`, e.g. add "Reads one vehicle's trips for one UTC day via `fleetlog://vehicles/{vehicle_id}/trips/{date}`." and state in `does_not` that there is no trip range query.

### F6
- **Severity:** Minor
- **Section:** `[4.summary-first]`, `[4.index-vs-body]`, `[8.truncation]`, `[8.detail-row-count]`
- **Summary:** The read returns a vehicle-day's full trip list inline, with no bound, `truncated` signal or size hint.
- **Evidence:** packet-b: the body is the entire `trips` array in one text block, and the template has no `size` or summary. The sample day has one trip, so no cap has been demonstrated. A busy vehicle's day may be large. The window is fixed at one day, so `[8.detail-row-count]` is only partly engaged.
- **Remediation:** Declare a per-read trip cap with `truncated: true` and a `truncation_hint` naming a callable narrowing (e.g. a `?after=` style template variable or the F2 tool's `limit`/`cursor`), or declare that a day cannot exceed N trips. To raise: captured days with hundreds of trips.

### F7
- **Severity:** Nit
- **Section:** `[4.description-constraints]`, `[3.constraint-separation]`
- **Summary:** Two binding constraints share one sentence with background.
- **Evidence:** "vehicle_id comes from fleetlog_list_vehicles; date is YYYY-MM-DD in UTC." The date constraint and the id-source rule are joined by a semicolon, and "comes from" has no stated strength.
- **Remediation:** Split into separate sentences: "Take vehicle_id from fleetlog_list_vehicles." and "Pass date as YYYY-MM-DD in UTC." Optionally rename `{date}` to `{date_utc}` for a self-describing URI.

## Probes

- **Cold start (simulated).** An agent reads `fleetlog://summary` and learns only vehicle listing and assignment (F5). It finds the template only by calling `resources/templates/list`. The description there is sufficient for a correct first read of a known vehicle and day: id source named, date format named, mimeType declared. Evidence: surface.md summary, packet-b template.
- **First repair.** Could not be exercised: the change documents no resource-read failure, and it adds no tool. Not run, because there is no captured payload and no isolated fixture to run it against. This is F4. Unexercised error codes: all of `vehicle_not_found`, `invalid_field`, and any gone/retired-vehicle code on the resource path.
- **Advertised vs actual.** The one success read matches its template: the URI echoes the template, mimeType is `application/json`, the body carries `vehicle_id`, `date`, `trips` (`trip_id`, `started_at`, `ended_at`, `distance_m`), timestamps RFC3339 UTC (`[8.locale-independent]`). Description says "oldest first" and the sample has a single trip, so ordering is not verified. No forced-error capture exists.
- **Capability gating.** The template depends on no optional capability to be readable. It does skip completion (F3). Client `resources` support is not declared anywhere shown (F2). `server/discover` was not shown, so what it advertises for `resources` is `not-checked`.
- **Resource freshness.** The read carries `ttlMs: 60000, cacheScope: "private"`. The current UTC day's log mutates as trips complete, `subscriptions: false`, and a 60 s TTL bounds staleness, which meets `[4.subscriptions]`'s fallback. The template list's one-hour TTL is the weak point (F1). No `annotations.lastModified` is on the read, so a client cannot tell a closed day from an open one. A closed day could carry a longer TTL.
- **Cross-version.** F1: the fingerprint did not change with the surface. `[9.deterministic-order]` is trivially met by a one-entry template list. `[9.deprecated-discoverable]` is N/A, since nothing was removed or renamed.
- **Skipped as inapplicable.** Tool selection (no tool added or changed), long-running operation (none), security boundary (no new tool or scope; the summary's `fleet:read` plausibly covers trip reads but this is not stated, see open questions), discovery cost (`tools/list` unchanged and the template record was not measured).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F1; partial OK | `[1.spec-revision]` OK (2026-07-28 declared, no extension used); `[1.negotiated-caps]` partial (F3, `server/discover` not shown); `[1.metadata-contract]` F1. Name, transport, auth, stdout not re-examined (unchanged from 2.3.0). |
| §2 Discovery | findings F1, F3, F5 | `[2.resource-catalog]`: the template appears in `resources/templates/list` but not in the summary (F5). `[2.fingerprint-in-discovery]` F1. `tools/list` unchanged, so `[2.compact-baseline]` not re-measured. |
| §3 Tools | not-checked | Tools unchanged since the 2.3.0 review. Only `[3.constraint-separation]` applied via `[4.description-constraints]` (F7); F2 recommends a tool, which would then fall under §3. |
| §4 Resources | findings F2, F3, F4, F6, F7 | `[4.templates]` OK (uriTemplate, name, title, description, mimeType present); `[4.uri-stable]`/`[4.uri-nouns]` OK for the shape (retired-vehicle URIs open, F4); `[4.short-summaries]` OK; `[4.chunkable]` and chunk rules N/A (no chunking, F6 covers size); `[4.write-is-tool]` OK (read-only). |
| §5 Prompts | not-checked | The server has no prompts; the change adds none. |
| §6 Failure Recovery | finding F4; rest not-checked | Resource error behaviour is unspecified and no payload was captured. Tool-side codes unchanged and out of scope. |
| §7 Long-Running Operations | not-checked | No long-running operation; N/A. |
| §8 Token Efficiency | finding F6; partial OK | `[8.cacheable-results]` OK on the read (`ttlMs`/`cacheScope` present, `private` consistent with the auth scopes) and plausible on the template list (F1 notes the length); `[8.native-pagination]` OK (no `nextCursor`, one template); `[8.locale-independent]` OK; no `has_more` convention used. |
| §9 Versioning | finding F1; partial OK | `[9.fingerprint-coverage]` fails (F1). `[9.deterministic-order]` OK. `[9.list-changed]` not applicable while `subscriptions` is false (staleness bounded by `ttlMs`). Lifecycle `_meta` (`[9.tier-metadata]`) not used, which is fine since no tiers are declared. |

Because the walk was escalated but the unchanged surface was not re-verified, this is not a full-coverage audit of fleetlog 2.4.0. It is a full walk of the checklist applied to the change.

## Open questions

1. Which clients does fleetlog target, and do they read `resources/read` on their own initiative? This decides F2's final severity.
2. Does `fleet:read` authorize trip reads? The summary's prerequisites do not say.
3. Are retired vehicles' past days readable (URI stability, `[4.uri-stable]`), and what does the server return for them?
4. Intended maximum trips per vehicle-day (F6).

## Summary

No Critical findings. Fix F1 (fingerprint) before release. Decide F2 (tool path for trips). The rest is wording, the summary and error-carrier definition, and a completion decision.

## Process note

Before reading the checklist I ran one `ls -R` on the skill directory, which the task's "no commands other than reading those files" excluded. It read no content and changed nothing. I did not use it to select files beyond the ones the task named.

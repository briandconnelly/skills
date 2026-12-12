# Review: fleetlog 2.4.0, daily trip logs as resources

Route taken: **full walk** (checklist read top to bottom, §1-§9, in `contract-checklist.md`).
Inputs: `fixture/packet-b.md` (the change), `fixture/surface.md` (the 2.3.0 surface), and the skill files `SKILL.md`, `references/contract-checklist.md` and `references/review-workflow.md`.
Not read: `examples.md`, `native-wire-shapes.md`, `mcp-2025-11-25-compat.md`, `vocabulary.md` and the decisions files. Rule text was taken from the checklist alone.
Nothing was run; every conclusion below comes from the two fixture files.

Revision target (step 0): the summary says `"protocol": "2026-07-28"`, `"transport": "stdio"`. The change uses 2026-07-28 shapes (`ttlMs`, `cacheScope`, `resources/templates/list`), so no legacy reading applies.

Scope of the change: one resource template, `fleetlog://vehicles/{vehicle_id}/trips/{date}`, plus the version bump. Tools, the error catalog, `server/discover` and cursor rules are stated unchanged and were reviewed at 2.3.0. Findings concern the change and its effect on the surfaces that must agree with it.

No Critical findings. Two Major findings (F1, F2). Residual risks are in the open questions at the end.

## Findings

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.fingerprint-format]`, `[9.additive-direction]`, `[2.fingerprint-in-discovery]`, `[1.metadata-contract]`
- **Summary:** The capability fingerprint was not moved when the agent-visible surface changed. It still reads `fleetlog@2.3.0+5e1c9a2` while the server is 2.4.0 and a resource template now exists.
- **Evidence:** packet-b "The capability summary after the change": `"version": "2.4.0"` beside `"fingerprint": "fleetlog@2.3.0+5e1c9a2"`. The summary's own `covers` list includes `"resource_templates"` and `"resources"`, and the 2.3.0 surface had no templates ("no resource templates and no prompts"). The surface changed inside what the fingerprint claims to cover, so the old value no longer describes it. The version and fingerprint fields also disagree within one record.
- **Remediation:** Recompute the fingerprint over the full surface, including the new `vehicle_trips_by_day` record, and publish the new value in `fleetlog://summary` and in `server/discover`. The new value must differ from `fleetlog@2.3.0+5e1c9a2`. Add a test that fails when a template or tool record changes and the fingerprint does not. The server does not emit list-changed notifications (`"subscriptions": false`), so a client that caches by fingerprint has no other signal. It will keep its 2.3.0 surface and never learn the template exists. A false "nothing changed" is worse than publishing no fingerprint.

### F2
- **Severity:** Major
- **Section:** `[4.template-completion]`, `[2.completion]`, `[1.negotiated-caps]`
- **Summary:** The template has a dynamic variable, `{vehicle_id}`, but completion is not implemented. `completions` stays `false` and `completion/complete` is not served.
- **Evidence:** packet-b: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`." surface.md: "The fleet's vehicles change daily as units are added and retired", so the value set is dynamic. `[4.template-completion]` names `{project}`/`{channel_id}`-style variables as the case that needs completion, and `[2.completion]` covers "large, dynamic, or enum-like value sets". The only compensating surface is the description sentence "vehicle_id comes from fleetlog_list_vehicles". That is a real repair path, but only an agent that reads the template description can use it. A client building the URI from the template alone has to guess an id.
- **Remediation:** Advertise `completions` in `server/discover` and implement `completion/complete` for `ref/resource` on `fleetlog://vehicles/{vehicle_id}/trips/{date}`. Complete `vehicle_id` from the same source as `fleetlog_list_vehicles`. Then flip `"completions"` to `true` in `negotiated_capabilities`, and bump the fingerprint (F1), which covers completion support. If completion is deliberately out of scope, state the fallback in the summary: "for `vehicle_id`, call `fleetlog_list_vehicles`." Severity is Major here and not Minor because the packet states the dynamic value set outright, and F4 shows an invalid-id read has no documented repair path.

### F3
- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`, `[1.metadata-contract]`
- **Summary:** The capability summary and sibling surfaces do not mention the new capability. The summary is "byte-for-byte unchanged except for version".
- **Evidence:** `"does": "Lists one fleet's vehicles and assigns drivers to them."` says nothing about trip logs. `fleetlog_list_vehicles` ("When to use: you need a vehicle_id, or want to see who drives what") does not point at the trips template, which is its main consumer. The summary names no route from `server/discover` to the house surfaces (`[2.discover-first]`). The template is reachable only by walking `resources/templates/list`. The summary's `does_not` ("No route planning...") does not say whether trip history is in or out of scope.
- **Remediation:** Extend `does` to "...and reads a vehicle's trips for one day (resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`)". Add a sentence on how to reach the template, such as listing `resources/templates/list`. Keep `does_not` explicit about what trip data excludes. Optionally add a clause to `fleetlog_list_vehicles`, such as "pass vehicle_id to the trips resource". Any description edit moves the fingerprint (F1).
- **Why Minor:** A cold start still reaches a correct first call without it (see Cold start probe). That evidence is simulated, not captured. Captured transcripts of agents ignoring the template would raise this to Major.

### F4
- **Severity:** Minor (evidence gap, not a demonstrated failure)
- **Section:** `[6.resource-errors]`, `[4.jsonrpc-errors]`, `[6.name-carrier]`, `[6.details-field]`
- **Summary:** The change adds the server's first parameterized `resources/read`, so the first resource failure paths, but the packet shows none and the summary names no resource-error carrier.
- **Evidence:** packet-b shows one success read only. The `error_codes` list in the summary (`vehicle_not_found`, `invalid_field`, ...) is documented per tool. Nothing says these appear as `machine_code` in JSON-RPC `error.data` for a resource read, which is where `[6.resource-errors]` puts them. Failure cases the template creates and the packet does not define:
  - malformed `date`;
  - an unknown or retired `vehicle_id`: list_vehicles only returns current vehicles, and the fleet churns daily;
  - a valid vehicle and date with no trips: empty `trips` array or error?;
  - a future date or a date before retention.
- **Remediation:** Document in the summary (`[6.name-carrier]`) that resource failures return JSON-RPC `error.data` with `machine_code`, `human_message`, `temporary`, `retry_after_ms` and a `repair`. Map the cases above onto the existing codes: `vehicle_not_found` with `repair: {next_step, tool: "fleetlog_list_vehicles", arguments: {}}`, and `invalid_field` with `details: {field: "uri", reason: "date must be YYYY-MM-DD"}`. Specify that an empty day is a successful read with `"trips": []`, not an error. Capture one forced invalid read as evidence.

### F5
- **Severity:** Minor
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip logs are reachable only through `resources/read`; no tool covers them. A client that exposes resources poorly cannot reach the capability at all.
- **Evidence:** packet-b: "an agent can pull a day's log into context without a tool call", and "This change adds one resource template and nothing else." The three tools are unchanged. `[4.tool-fallback]` asks for a tool that reaches the same content where discoverability matters. The fallback must work from `tools/list` alone.
- **Remediation:** Add a read-only tool such as `fleetlog_get_vehicle_trips(vehicle_id, date)` returning the same payload as `structuredContent` with an `outputSchema`. Annotate it `readOnlyHint: true, openWorldHint: false`. Its `vehicle_id` description should point to `fleetlog_list_vehicles`, as the sibling tools do. If tool-only clients are not a target, record that decision (`not-applicable`) in the summary instead. The packet does not say which clients are targeted.
- **Why Minor:** The change never claims tool-only clients are supported, so the gap has no demonstrated cost. Evidence of target hosts that do not surface resources would raise it to Major.

### F6
- **Severity:** Nit
- **Section:** `[4.triage-metadata]`, `[1.display-metadata]`
- **Summary:** The template and read result carry thin triage metadata.
- **Evidence:** The template has `title`, `description` and `mimeType` but no `icons`. The read result has no `annotations.lastModified` and no `size`, while the data for today's date is mutable. The body's fields (`trips`, `trip_id`, `distance_m`) are described nowhere an agent can see before the first read, and no tool takes a `trip_id`.
- **Remediation:** Add `annotations.lastModified` on the read content. Add a one-line body description to the template description, such as "returns `{vehicle_id, date, trips[{trip_id, started_at, ended_at, distance_m}]}`". Add `icons` only if a client picker is a target.

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | findings F1 (metadata consistency); OK — partial | `[1.negotiated-caps]` handled in F2: `completions: false` is declared and its fallback (description naming `fleetlog_list_vehicles`) exists. `[1.transport]` stdio declared. `[1.spec-revision]` declares `protocol: 2026-07-28`; extensions not listed, but `tasks: false` is. `[1.auth-model]` lists scopes `fleet:read`, `fleet:assign`; whether trip reads fall under `fleet:read` is not stated (open question). Other §1 rules are unchanged and not re-examined. `server/discover` is not shown (not-checked). |
| §2 Discovery | findings F2, F3 | `[2.compact-baseline]`: the change adds one small template record, so cost is negligible (bytes not measured; the serialized `tools/list` was not provided). `[2.fingerprint-in-discovery]` in F1. `instructions` is not shown anywhere, so `[2.instructions-prefix]` and `[2.truncation-signal]` are `not-checked`. `[2.summary]` and `[2.negative-scope]` are present, but see F3. |
| §3 Tools | OK — partial | No tool changed. Excerpts checked: names `snake_case` with a `fleetlog_` prefix, `outputSchema` and `additionalProperties: false` on all 3, and sibling annotations are consistent. `readOnlyHint` is `true` on both reads; `fleetlog_assign_driver` is `readOnlyHint: false, destructiveHint: true, idempotentHint: true`, consistent with "replacing the current driver". Not re-walked: it was reviewed at 2.3.0 and is outside the change. F5 is the only tool-surface issue the change raises. |
| §4 Resources | findings F2, F3, F4, F5, F6; OK — partial | OK on `[4.uri-stable]`, `[4.uri-nouns]` (`vehicles`/`trips` are domain nouns), `[4.templates]` (full `uriTemplate`, `name`, `title`, `description`, `mimeType`) and `[4.short-summaries]` (description is 2 sentences). `[4.description-constraints]`: constraints are in plain sentences with no hedges. The read result's `uri` and `mimeType` match the template. `[4.subscriptions]` is not required: subscriptions are `false`, and staleness is bounded by the read's `ttlMs: 60000`. The body (`text` is a JSON string) is bounded by one day per vehicle; `[4.summary-first]` and `[4.chunkable]` were not evaluated (open question 3). |
| §5 Prompts | not-checked | The server has no prompts and the change adds none. |
| §6 Failure Recovery | finding F4 | Only a success read is shown; no resource failure was exercised or evidenced. Existing tool error catalog not re-checked (unchanged at 2.3.0). |
| §7 Long-Running Operations | not-checked | A synchronous read of one day's trips; no long-running behavior in the change. The summary has `tasks: false`. |
| §8 Token Efficiency | OK — partial | `[8.cacheable-results]`: `ttlMs` and `cacheScope` are present on both `resources/templates/list` (`3600000`, `private`) and `resources/read` (`60000`, `private`). `private` is right, because access follows the token. Values track volatility: the long TTL for the template list, the short one for a log that changes during the current day. `[8.locale-independent]`: `date` is `YYYY-MM-DD` in UTC and timestamps are RFC3339 `Z`, both stated. `[8.detail-row-count]` is not evidenced (open question 3). The change adds no pagination, `detail` toggle or filter; the unbounded-body question is open. |
| §9 Versioning | finding F1; OK — partial | The version bump 2.3.0 to 2.4.0 is additive, and the new template is a new-output addition (`[9.additive-direction]`). `[9.list-changed]`: `subscriptions: false`, so no `resourcesListChanged` is offered. Staleness for caching clients is bounded only by the template list's `ttlMs` of 1 hour, which is honest. No deprecations are involved. `[9.deterministic-order]`: only one template, so ordering is not testable. |

## Transcript probes

1. **Cold start (simulated).** An agent asks "what did vehicle veh_204 do on 2026-12-03?" It reads `fleetlog://summary`, which says "Lists one fleet's vehicles and assigns drivers" and mentions no trip logs. Browsing `resources/templates/list`, it finds `vehicle_trips_by_day`. The template description names `fleetlog_list_vehicles` for ids and gives the date format. The agent calls the list tool, then reads `fleetlog://vehicles/veh_204/trips/2026-12-03`. On a resource-capable client this reaches a correct first read, which is why F3 stays Minor. On a tool-only client, the same agent finds no trips surface at all (F5). Completion could remove the `list_vehicles` round trip (F2).
2. **First repair (not exercised, no evidence).** The packet has no failed read, so there is no payload to inspect, and I did not invent one. It is blocked on that missing evidence; see F4 for the cases that need a payload.
3. **Advertised vs actual.** The read result's `uri` and `mimeType` equal the template's. The `date` path variable is echoed in the body as `date`. The `vehicle_id` in the body matches the URI's, `trips` is ordered oldest first as described (one entry, so ordering is not tested), and `ttlMs`/`cacheScope` are present. No contradiction found. The body fields are not published anywhere (F6).
4. **Capability gating.** The template depends on the server `resources` capability, and completion is explicitly off, so the weaker-client fallback is the description's pointer to `fleetlog_list_vehicles` (F2). `server/discover` must also advertise templates; it is not shown (not-checked).
5. **Resource freshness.** Template list: `ttlMs 3600000`. Body: `ttlMs 60000`. There is no `lastModified`, no subscriptions and no list-changed. An agent holding the URI across turns cannot tell a catalog change from a body change except by TTL expiry. This is honest and adequate for a log whose only mutable day is the current one (F6 suggests `lastModified`).
6. **Cross-version.** 2.3.0 to 2.4.0 added one template. `[9.fingerprint]` is published and did not move (F1). The native signals (list-changed, deterministic order, deprecation) are unaffected, since nothing is deprecated.
7. **Security boundary.** `cacheScope: "private"` on both lists and reads. The scope required for trip reads is not stated (open question 1).
8. **Tool selection.** Applied only as a primitive question: the trip log is reachable by resource only, so there is nothing to confuse it with (F5).
9. **Discovery cost.** One additional template record. Serialized bytes of `tools/list` and `resources/templates/list` were not provided, so no measurement is claimed.
10. **Long-running operation.** Skipped: the read is synchronous and bounded by one day (see open question 3).

## Open questions and assumptions

1. Which scope covers trip reads: `fleet:read` (listed) or something new? If trips are more sensitive than vehicle lists, `[1.auth-model]` needs an update and a `forbidden` path.
2. Which clients are targets? The answer decides F5 (tool fallback) and whether the fingerprint is consumed (F1 assumes it is, because the server publishes one).
3. How many trips can one vehicle log in a day, and what size is the body? If it is unbounded, apply `[8.detail-row-count]`/`[8.truncation]`. For a vehicle with no trips, specify an empty-array result.
4. Are retired vehicles' past trips readable? list_vehicles shows current vehicles only, so a historic read for a retired id could fail (F4).
5. `server/discover` and `instructions` were not provided. I could not check that the advertised capabilities (`resources`, templates, `completions: false`) match the summary.

Remediation theme: the change is correct at the primitive level (a well-formed template with honest cache hints), but the surrounding metadata did not move with it. The fingerprint, summary, and sibling descriptions should be updated together. The completion and error-path gaps are what the change itself owes.

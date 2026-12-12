# Review: fleetlog 2.4.0, daily trip logs as a resource template

## Route declared

I started on the **focused route** (Checklist Map steps 1-2: surface = resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`; read `[1.spec-revision]` and the native-vs-convention rule).
I then **escalated to the full walk**: the change adds a resource template, and SKILL.md defines a new primitive as "any added tool, resource, resource template, or prompt, whether or not the server already has others of that kind", which requires the full walk.
I read contract-checklist.md §1-§9 top to bottom, review-workflow.md, and native-wire-shapes.md.
I did not read examples.md, design-workflow.md, the compat doc, or `tests/`.
Coverage below is of the change plus the 2.3.0 excerpts in surface.md. Parts surface.md calls "reviewed at 2.3.0 and found conformant" (`server/discover`, per-tool error catalog, cursor rules) were not re-reviewed.

Protocol target (step 0): MCP 2026-07-28, stdio, tasks and completions and subscriptions all `false` in `negotiated_capabilities`. No legacy-compat reading applies.

## Findings

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.additive-direction]`, `[2.fingerprint-in-discovery]`, `[1.metadata-contract]`
- **Summary:** A new resource template shipped without moving the published capability fingerprint, and the fingerprint still names 2.3.0 while the server reports 2.4.0.
- **Evidence:** packet-b.md, "The capability summary after the change": `fleetlog://summary` is unchanged except `"version": "2.4.0"`; `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`. surface.md's own `covers` list includes `"resource_templates"`, so the template is by the server's own disclosure inside the fingerprint input. The fingerprint is published (voluntarily; stdio-only) so the rules for publishers bind. A client that pinned or cached on `fleetlog@2.3.0+5e1c9a2` sees "nothing changed" and skips rediscovery, so it never learns `resources/templates/list` now returns an entry. The only other bound is `ttlMs: 3600000` on the templates list, up to an hour of staleness for a client that never re-lists. `subscriptions: false` means no `resourcesListChanged` push is available (so `[9.list-changed]` cannot be met by notification; the honest `ttlMs` is the remaining bound).
- **Remediation:** Recompute the fingerprint over the 2.4.0 surface (e.g. `fleetlog@2.4.0+<new hash>`) and publish it in `fleetlog://summary` and any `server/discover` carrier of it. Treat "template added, fingerprint unchanged" as a release-gate failure. Consider lowering `ttlMs` on `resources/templates/list` for this release window.

### F2
- **Severity:** Minor
- **Section:** `[2.completion]`, `[4.template-completion]`
- **Summary:** `{vehicle_id}` is a large, dynamic value set but the server does not implement `completion/complete`.
- **Evidence:** surface.md: "The fleet's vehicles change daily as units are added and retired." packet-b.md: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`." The template description does name a callable lookup (`fleetlog_list_vehicles`), which mitigates but does not replace completion; `[2.completion]` says "advertise ... and implement". Consistency is fine: the server relies on no capability it did not declare (`[1.negotiated-caps]` OK). No transcript shows invalid reads, so this stays Minor; captured failed reads of guessed `vehicle_id`s would raise it.
- **Remediation:** Implement `completion/complete` for `ref/resource` `uriTemplate: "fleetlog://vehicles/{vehicle_id}/trips/{date}"`, argument `vehicle_id`, sourced from the same data as `fleetlog_list_vehicles`. Then set `negotiated_capabilities.completions: true` in `fleetlog://summary` and `server/discover`, and move the fingerprint (F1). If completion is deliberately declined, record the decision and keep the `fleetlog_list_vehicles` pointer.

### F3
- **Severity:** Minor
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip logs are reachable only as a resource; there is no tool that returns the same content.
- **Evidence:** surface.md lists three tools (`fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`), none returning trips. packet-b.md states the point is to read "without a tool call". A client that does not expose resources (the least-capable realistic client per `[2.client-variance]`) cannot reach the capability. The lookup half of the fallback requirement is already satisfied (`vehicle_id` via `fleetlog_list_vehicles`; `date` is a self-describing `YYYY-MM-DD`). Minor because no target-client evidence says resources are hidden; evidence that the target clients hide resources would raise it to Major.
- **Remediation:** If the target clients include any that expose resources poorly, add a read-only tool such as `fleetlog_get_vehicle_trips` (`vehicle_id`, `date`; `readOnlyHint: true`, `openWorldHint: false`; `outputSchema` matching the resource body). Note that adding a tool is itself a new primitive (full walk again, fingerprint bump). Otherwise record in the summary that this capability needs a resource-capable client.

### F4
- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`
- **Summary:** The capability summary does not mention the new capability, so it is discoverable only to a client that lists templates.
- **Evidence:** `fleetlog://summary` is "byte-for-byte unchanged" except `version`; `does` still reads "Lists one fleet's vehicles and assigns drivers to them." and `does_not` does not say whether trip history is in scope. An agent that starts from the summary (the first-read surface) concludes trip logs are not offered.
- **Remediation:** Extend `does` (e.g. "... and serves each vehicle's trips for one UTC day as the resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`"), keep it to the three-sentence budget, and bump the fingerprint (F1).

### F5
- **Severity:** Minor
- **Section:** `[6.resource-errors]`, `[6.name-carrier]`, `[6.document-codes]`, `[4.description-constraints]`
- **Summary:** The new read path's body shape, empty-day behavior, and failure behavior are not stated anywhere an agent sees.
- **Evidence:** The description gives ordering, source of `vehicle_id`, and date format only. Not stated: (a) body fields (only visible by reading one example read: `vehicle_id`, `date`, `trips[].trip_id/started_at/ended_at/distance_m`); (b) what an in-progress trip's `ended_at` is for a current day; (c) whether a day with no trips returns `"trips": []` or an error; (d) what happens for a retired `vehicle_id` (surface.md says units are retired daily) or a malformed date, i.e. which of the listed `error_codes` (`vehicle_not_found`, `invalid_field`, ...) applies and that it arrives as JSON-RPC `error.data` with `machine_code`, not `isError`; (e) which `details.field` is named (`[6.details-field]` says `uri` for `resources/read`). The summary excerpt shows no carrier statement for resource failures. Reads' failure payloads were not provided, so none could be exercised.
- **Remediation:** In the template `description` add one sentence each: empty day returns `"trips": []`; unknown or retired `vehicle_id` fails `vehicle_not_found` with `repair` `{tool: "fleetlog_list_vehicles", arguments: {}}`; bad date fails `invalid_field` with `details.field: "uri"`. State in `fleetlog://summary` that resource failures ride JSON-RPC `error.data` with `machine_code`. Document `ended_at` semantics for open trips.

### F6
- **Severity:** Nit
- **Section:** `[8.detail-row-count]`, `[8.truncation]`
- **Summary:** The `trips` array has no stated bound or truncation signal.
- **Evidence:** One vehicle-day is naturally bounded, and the one example returns a single trip, so nothing here demonstrates a size problem. No cap, `truncated`, or hint is documented.
- **Remediation:** Only if a vehicle-day can plausibly be large, document a cap with a `truncated`/`truncation_hint` in the body, or confirm it cannot.

No Critical findings. Residual risk is concentrated in F1 (stale fingerprint).

## Coverage table

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | OK, partial | `[1.negotiated-caps]` consistent (completions/subscriptions/tasks all `false`, none relied on); `[1.spec-revision]` target 2026-07-28 stated; transport stdio stated. `[1.metadata-contract]` finding F1. Auth/scopes (`[1.auth-model]`) not re-reviewed; unchanged, and no evidence the read needs a new scope (open question). |
| §2 Discovery | findings F2, F4 (and F1 via `[2.fingerprint-in-discovery]`) | Template is in `resources/templates/list` with `title`, `description`, `mimeType`. `server/discover` content not shown, so `[2.discover-first]` agreement with the new template is `not-checked`. No tool-list change, so `[2.compact-baseline]` is unaffected. |
| §3 Tools | OK, partial | No tool changed; reviewed only via F3 and the unchanged 2.3.0 definitions. Not re-walked tool by tool. |
| §4 Resources | findings F2, F3, F5, F6 | `[4.uri-stable]`/`[4.uri-nouns]` OK (hierarchical domain nouns). `[4.templates]` OK. `[4.triage-metadata]` OK (title/description/mimeType; no `size`/`lastModified`, none required for a template). `[4.subscriptions]` OK with disclosure: `subscriptions: false`, staleness bounded by `ttlMs: 60000` on the read. `[8.cacheable-results]` fields present on both the template list and the read. |
| §5 Prompts | OK | None defined (surface.md); nothing added. |
| §6 Failure Recovery | finding F5 | New resource-read failure path not provided, so no code was exercised: `vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`, `vehicle_offline`, `timeout` all unexercised for `resources/read`. |
| §7 Long-Running Operations | not-checked | Synchronous read of one vehicle-day; no long-running operation introduced. |
| §8 Token Efficiency | finding F6 (Nit) | Timestamps RFC3339 UTC and `distance_m` integer metres (`[8.locale-independent]` OK on the one example). `ttlMs`/`cacheScope` honest for the data (60 s private on a mutable day, 1 h private on the template list). |
| §9 Versioning | finding F1 | Fingerprint did not move; list-changed push unavailable (`subscriptions: false`), staleness bounded only by `ttlMs`. `[9.deterministic-order]`, `[9.deprecated-discoverable]` unaffected (nothing removed or deprecated). Additive change in direction (new template), so not breaking, but see F1. No stability or lifecycle `_meta` on the template; tiers are not used on this server, so `[9.stability-tiers]` and `[9.tier-metadata]` do not apply. |

## Probes

- **Cold start (simulated from the packets).** Agent reads `fleetlog://summary`: learns vehicles and assignments, no trip logs (F4). A resource-capable client that lists templates finds `vehicle_trips_by_day`, calls `fleetlog_list_vehicles` for ids, reads `fleetlog://vehicles/veh_204/trips/2026-12-03`, and succeeds. A client that hides resources has no path (F3). A client pinned on the unchanged fingerprint never re-lists (F1).
- **First repair (simulated; not exercised).** No captured resource-read error exists. A guessed or retired `vehicle_id`, or a malformed date, would fail, but the error code, carrier, `details.field`, and `repair` for this path are not shown, so I can say only that the description names the lookup (`fleetlog_list_vehicles`) and nothing more (F5). Codes unexercised: all listed under §6 above, because no resource-read error payloads were available and I ran nothing.
- **Capability gating.** Completions, subscriptions, tasks declared `false`; none are used by the read path. Weaker-client fallback for completion is the description's pointer to `fleetlog_list_vehicles`.
- **Resource freshness.** Read carries `ttlMs: 60000`, `cacheScope: private`; template list `ttlMs: 3600000`. No `lastModified`, no subscribe. A held URI for the current day is bounded-stale by 60 s; a past day could be cached longer, which is a tuning choice, not a defect.
- **Cross-version.** Diffed 2.3.0 vs 2.4.0 surface: one added template, `version` bumped, fingerprint unmoved (F1). `[9.list-changed]` not deliverable (`subscriptions: false`).
- **Skipped:** tool selection (no tool added or changed), discovery cost (`tools/list` unchanged; template adds roughly one small record, not measured because no wire bytes were given), long-running operation (none), security boundary (no open-world or external-send tool; `openWorldHint: false` on all tools). Advertised-vs-actual: one success read inspected (fields consistent with the example), no forced error available.

## Open questions and assumptions

- The packet's excerpts omit `resultType` on the templates list and the read result; I treated this as excerpting per the packet's statement, not a defect. Not verified on the wire.
- Whether `server/discover` advertises the 2.4.0 version, the new fingerprint, and the template is unknown (not shown).
- Whether a retired vehicle's historical trips remain readable is unspecified (F5).
- Which target clients expose resources is unknown; it decides whether F3 is Minor or Major.
- Remediation theme: all findings are either "the surface changed but its declarations did not" (F1, F4) or "the new read path is under-specified" (F2, F3, F5). A single follow-up release that adds the description sentences, updates `does`, and recomputes the fingerprint closes F1, F4, F5 together.

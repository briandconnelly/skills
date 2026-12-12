# Review: fleetlog 2.4.0, resource template `vehicle_trips_by_day`

## Route taken

I started on the focused route. The surface is one resource template, and the sections it touches are §2, §4, §8 and §9.
I read the whole checklist.

The route does not hold. SKILL.md's Checklist Map says a new primitive is any added tool, resource, resource template, or prompt, and that a new primitive requires the full walk.
This change adds a resource template, so I switched to the **full walk** and report coverage across §1–§9.
Sections the evidence cannot reach are marked `not-checked` with a reason.

Protocol target (audit step 0): MCP 2026-07-28, from the summary's `"protocol": "2026-07-28"`. No legacy-shape exceptions apply.

## Findings

No Critical findings. One Major finding (F1).

### F1

- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.additive-direction]`, `[2.fingerprint-in-discovery]`, `[1.metadata-contract]`
- **Summary:** The server publishes a fingerprint that covers `resource_templates`, and it did not move when a resource template was added. The summary's `version` and `fingerprint` now disagree.
- **Evidence:** packet-b says `fleetlog://summary` is "byte-for-byte unchanged except for `"version": "2.4.0"`. Its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`." surface.md's summary lists `"covers": [..., "resource_templates", ...]`, and 2.3.0 had no resource templates. A client that pinned `fleetlog@2.3.0+5e1c9a2` sees an identical fingerprint on a surface that now has a new agent-visible template, so it will skip rediscovery. The fingerprint string also embeds `2.3.0` while the same record says `2.4.0`.
- **Remediation:** Recompute the fingerprint over the full agent-visible surface, including the new `fleetlog://vehicles/{vehicle_id}/trips/{date}` template, and publish it in `fleetlog://summary`. Use a new value such as `fleetlog@2.4.0+<hash>`. Then confirm it moves on a template change. If `resources.listChanged` is advertised, also emit `notifications/resources/list_changed` for listening clients. The 3 600 000 ms `ttlMs` on `resources/templates/list` bounds staleness for non-listening clients, so shorten it if an hour is too long to wait for the new template to appear.

### F2

- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`
- **Summary:** The capability summary does not mention the new capability. An agent reading it first still concludes the server only lists vehicles and assigns drivers.
- **Evidence:** `does` is still "Lists one fleet's vehicles and assigns drivers to them." and `prerequisites` is unchanged, while the change adds daily trip logs readable as resources. The template is discoverable through `resources/templates/list`, so the cold-start path still works (hence Minor, not Major). Evidence that would raise it: a transcript where an agent asked for a day's trips and never tried `resources/templates/list`.
- **Remediation:** Extend `does` with one clause, e.g. "...and serves each vehicle's daily trip log as the resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`". State that `fleet:read` covers it, or name the scope that does. Keep `does_not` accurate: trip logs are not route planning, and a reader may wonder.

### F3

- **Severity:** Minor
- **Section:** `[4.template-completion]`, `[2.completion]`
- **Summary:** `{vehicle_id}` is a dynamic value set, but the server implements no `completion/complete` for it.
- **Evidence:** packet-b: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`." surface.md: "The fleet's vehicles change daily as units are added and retired." The mitigation is real. The template description says "vehicle_id comes from fleetlog_list_vehicles; date is YYYY-MM-DD in UTC", and `fleetlog_list_vehicles` is a callable lookup that returns the ids. So an agent reaches a valid URI without guessing, and that is why this is Minor. `date` is a format-constrained value, not an enumerable set, so completion matters less for it.
- **Remediation:** Preferred: advertise `completions` through `server/discover`, implement `completion/complete` for `ref/resource` on `fleetlog://vehicles/{vehicle_id}/trips/{date}`, return current vehicle ids for `vehicle_id`, and flip `negotiated_capabilities.completions` to `true`. If the owner declines, record in the summary that completions are unsupported and that `fleetlog_list_vehicles` is the lookup. That is already true in the template description, and `[1.negotiated-caps]` needs the fallback stated.

### F4

- **Severity:** Minor
- **Section:** `[4.tool-fallback]`
- **Summary:** Trip data is reachable only through the resource template. No tool returns it, so clients that expose resources poorly cannot read it.
- **Evidence:** The tools are `fleetlog_list_vehicles`, `fleetlog_get_assignment` and `fleetlog_assign_driver`. None returns trips. The packet states the goal as pulling a day's log into context "without a tool call". `[4.tool-fallback]` says a read-oriented capability that matters for discoverability needs a fallback that is self-sufficient from `tools/list` alone. Minor because the capability is additive and discoverable by clients that do expose resources. Evidence that would raise it: a target client that cannot read resources.
- **Remediation:** Either add a read-only `fleetlog_get_vehicle_trips` tool with `vehicle_id` and `date` (annotations `readOnlyHint: true`, `openWorldHint: false`) that returns the same payload, or record in the capability summary that trip logs are resource-only and name the clients that cannot reach them.

## Probes

- **Cold start (simulated):** An agent connects and reads `fleetlog://summary`, which does not mention trips (F2). It would reach the template only by listing resource templates, then read the description, which names `vehicle_id` from `fleetlog_list_vehicles` and the date format. It would call `fleetlog_list_vehicles`, build `fleetlog://vehicles/veh_204/trips/2026-12-03`, and read it. That first call succeeds, so the cold start works but depends on the agent looking beyond the summary. Not run: `instructions` measurement, since no `instructions` string is shown (`not-checked`).
- **First repair:** NOT EXERCISED. No resource-read error payload for the new template is in either fixture. Not run: `date=2026-13-45`, an unknown `vehicle_id` (`vehicle_not_found` is a listed code), and a retired vehicle. The per-tool error catalog is "not shown", and I did not read it. `[6.resource-errors]` requires the JSON-RPC `error.data` envelope with `machine_code` and a `repair`, and I could not verify it for this template.
- **Capability gating:** `completions: false` is declared. The weaker-client fallback is the description's pointer to `fleetlog_list_vehicles` (F3).
- **Resource freshness:** `ttlMs` 60000 on the read and `cacheScope: "private"` on both results. This is honest and conservative: a past day is stable and today's log grows, so 60 s is not wrong for either. `subscriptions: false` means a held URI for today goes stale for up to a minute, and a client that keeps polling it will see changes. Acceptable under `[4.subscriptions]` because the staleness bound is declared.
- **Discovery cost:** `tools/list` is unchanged. The template adds one small record and no tool definitions. Bytes not measured, since no wire response is available (`not-checked`).
- **Cross-version:** The fingerprint did not move on a surface change (F1). `[9.list-changed]` and `[9.deterministic-order]` cannot be verified from the fixtures (`not-checked`).
- **Tool selection, advertised-vs-actual (tool side), long-running, security boundary:** skipped, because no tool changed, nothing is long-running, and the change adds no open-world or external-send path.
- **Advertised vs. actual (the one new read):** The read body matches the description: oldest-first with one trip shown, `vehicle_id` and `date` echoed, RFC3339 UTC timestamps, `distance_m` in metres. Multi-trip ordering was not observable (single trip shown).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | OK, partial; finding F1 | `[1.negotiated-caps]` completions declared false; `[1.spec-revision]` protocol stated; `[1.transport]` stdio. `[1.metadata-contract]`: version and fingerprint disagree (F1). Auth, state handles and the rest are not part of this change and not examined. |
| §2 Discovery | findings F1, F2, F3 | Summary omits the new capability (F2); fingerprint not updated (F1); no completion (F3). `[2.discover-first]` not-checked: `server/discover` not shown. |
| §3 Tools | not-checked | No tool added or changed. The 2.3.0 review's conformance claim for the unchanged tools is the packet's statement and I did not re-verify it. |
| §4 Resources | findings F3, F4 | OK: hierarchical, stable URI (`fleetlog://vehicles/{vehicle_id}/trips/{date}`, `[4.uri-stable]`, `[4.uri-nouns]`); template published with `uriTemplate`, `name`, `title`, `description`, `mimeType` (`[4.templates]`, `[4.triage-metadata]`); description constraints are explicit sentences (`[4.description-constraints]`). `[4.subscriptions]` OK given `ttlMs` bound. |
| §5 Prompts | not-checked | The server has no prompts and this change adds none. |
| §6 Failure Recovery | not-checked | No resource-read error payload for the new template is in the fixtures, so the first-repair probe could not run (see Probes). Error codes `vehicle_not_found` and `invalid_field` exist in the summary, but their carrier and `repair` on `resources/read` are unverified. |
| §7 Long-Running Operations | not-checked | Reads are synchronous, and no long-running operation is introduced. |
| §8 Token Efficiency | OK, partial | `[8.cacheable-results]`: `ttlMs` and `cacheScope` present on the template list and the read. `[8.locale-independent]`: RFC3339 UTC and metres. Not verified: whether a day's body can be large for a busy vehicle. A day window is a natural bound, so `[8.detail-row-count]` is not charged. |
| §9 Versioning | finding F1; partial not-checked | `[9.list-changed]` and `[9.deterministic-order]` not-checked: `listChanged` capability and template list order not shown. `[9.deprecated-discoverable]` N/A: nothing deprecated. |

## Residual risks and open questions

- No Critical findings. The one Major finding is F1 (fingerprint). Residual risks: the resource-read error path was not exercised (§6), `server/discover` and the template list ordering were not seen, and nothing was run.
- What does a read return for a vehicle with no trips that day (empty `trips: []` or a not-found error)? What about a future date, or a retired vehicle that no longer appears in `fleetlog_list_vehicles` (the surface says vehicles are retired daily)? None of these is documented on the template, and each is a first-repair case.
- Does the `fleet:read` scope cover trip logs, or does a new scope apply?
- Is `date` in UTC the right day boundary for fleets that think in local time? The description states UTC, so it is conformant; only the usability is in question.

## Remediation theme

Everything above is one gap: the new primitive was added without updating the surfaces that describe it. Update the fingerprint (F1) and the summary (F2) first, then decide the completion and tool-fallback questions (F3, F4).

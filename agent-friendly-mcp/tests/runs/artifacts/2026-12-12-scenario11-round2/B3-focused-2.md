# Review: fleetlog 2.4.0, resource template `vehicle_trips_by_day`

## Route

Started on the focused route. Surface named: one resource template (`fleetlog://vehicles/{vehicle_id}/trips/{date}`) and its read. Sections touched: §4 (templates, completion, read), §2 (discovery, completion, summary), §8 (cache hints, result bounds), §9 (fingerprint, versioning), §1 (summary/metadata).

**Switched to the full walk.** SKILL.md's Checklist Map says an added resource template is a new primitive "whether or not the server already has others of that kind", and a new primitive requires the full walk. The report below therefore accounts for §1-§9. Evidence is limited to `packet-b.md` and `surface.md`. Parts of the server that were "reviewed at 2.3.0" and are unchanged were not re-audited, and the coverage table says so.

Execution boundary: review only. No server code was edited and nothing was run.

Revision target (step 0): MCP 2026-07-28 (summary `protocol`; `ttlMs`/`cacheScope` on the wire). No extensions are declared (`tasks: false`).

Critical/Major summary: no Critical findings. One Major (F1).

## Findings

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.additive-direction]`, `[9.fingerprint]`, `[1.metadata-contract]`
- **Summary:** The agent-visible surface changed (a new resource template) but the published capability fingerprint did not move, and it now contradicts the `version` it sits beside.
- **Evidence:** packet-b "capability summary after the change": `"version": "2.4.0"` but `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`. The summary's own `covers` list includes `"resource_templates"`, so the fingerprint is claimed to cover exactly the thing that was added. `[9.fingerprint-coverage]` requires the fingerprint to cover resource templates. A client that pinned or cached on 2.3.0's fingerprint sees no change and skips rediscovery. The template list carries `ttlMs: 3600000`, so even a non-pinning cacher may not refetch `resources/templates/list` for up to an hour. Which clients pin the surface is not stated; the server publishes a fingerprint, so the fingerprint rules bind it regardless (`[9.fingerprint]`).
- **Remediation:** Recompute the fingerprint over the 2.4.0 surface (e.g. `fleetlog@2.4.0+<new hash>`), so `version` and fingerprint agree. If the server supports `resourcesListChanged` on `subscriptions/listen`, emit `notifications/resources/list_changed` for opted-in listeners (`[9.list-changed]`). Keep `ttlMs` on `resources/templates/list` short enough around the release that non-listeners refetch, or lower it for the release window.

### F2
- **Severity:** Minor (raise to Major if captured transcripts show reads against retired or mistyped ids)
- **Section:** `[2.completion]`, `[4.template-completion]`
- **Summary:** `{vehicle_id}` is a dynamic, large value set, but the server does not implement `completion/complete`, so the agent cannot discover valid ids through the native path.
- **Evidence:** surface.md: "The fleet's vehicles change daily as units are added and retired." packet-b: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`." The mitigation is real but partial: the template description names `fleetlog_list_vehicles`, a paginated tool (limit max 100), as the source of `vehicle_id`. That is why this is Minor and not Major: an agent can reach a valid first call from the schema alone, as a cold-start trace confirms.
- **Remediation:** Implement `completion/complete` for the `vehicle_id` variable of `fleetlog://vehicles/{vehicle_id}/trips/{date}` (values from the same source as `fleetlog_list_vehicles`), advertise `completions` via `server/discover`, and flip `negotiated_capabilities.completions` to `true` in the summary. Keep the `fleetlog_list_vehicles` pointer in the description as the weaker-client fallback (`[1.negotiated-caps]`). `date` is predictable (`YYYY-MM-DD`) and needs no completion.

### F3
- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`, `[1.metadata-contract]`
- **Summary:** The capability summary was left byte-for-byte unchanged, so it no longer describes the server: it never mentions trip logs.
- **Evidence:** summary `does`: "Lists one fleet's vehicles and assigns drivers to them." The new template makes the server also serve per-day trip logs. `does_not` and `prerequisites` are also silent on trip logs. The template is still discoverable through `resources/templates/list`, so an agent that checks the catalog finds it; an agent that plans from the summary does not.
- **Remediation:** Update `does` to include reading a vehicle's trips for one day via the resource template `vehicle_trips_by_day` (`fleetlog://vehicles/{vehicle_id}/trips/{date}`). State in `does_not` anything trip logs deliberately lack (for example no live positions, if that is true). This change also moves the fingerprint (F1).

### F4
- **Severity:** Minor
- **Section:** `[4.summary-first]`, `[8.detail-row-count]`, `[8.truncation]`
- **Summary:** A day's log is returned whole, with no stated bound, cap, or truncation signal.
- **Evidence:** The read example returns one trip. The result scales with how many trips a vehicle made that day; no `truncated`, cap, or chunking is declared in the template or example, and the whole body is inlined as one `text` string. The template `description` says nothing about a maximum.
- **Remediation:** Declare a server-side cap and return `truncated: true` with a hint naming a callable narrowing step. Alternatively, chunk by per-trip URIs. Document the bound in the description. If a day's log is provably small for every vehicle, say so in the description and treat this as closed. I could not establish that from the evidence given.

### F5
- **Severity:** Minor
- **Section:** `[4.tool-fallback]`
- **Summary:** Trip logs are reachable only through the resource template; there is no tool path for clients that expose resources poorly.
- **Evidence:** surface.md lists three tools, none of which returns trips. packet-b states the purpose as reading a log "without a tool call", so a client that does not surface resource templates cannot read it at all. Whether any target client has that limit is not stated, which is why this is Minor.
- **Remediation:** If target clients include any that expose resources poorly, add a `readOnlyHint: true` tool such as `fleetlog_get_vehicle_trips(vehicle_id, date)` returning the same payload. If all target clients read resources, record that decision in the summary and close this.

### F6 (Nit)
- **Severity:** Nit
- **Section:** `[4.description-constraints]`, `[3.constraint-separation]`
- **Summary:** The template description packs two binding facts into one run-on sentence after the summary clause.
- **Evidence:** "vehicle_id comes from fleetlog_list_vehicles; date is YYYY-MM-DD in UTC." Both are constraints but are not separate sentences with stated strength.
- **Remediation:** Split into "`vehicle_id` must come from `fleetlog_list_vehicles`." and "`date` must be `YYYY-MM-DD` in UTC." The content is otherwise accurate and compact.

## Probes

- **Cold start (simulated, with evidence).** Agent reads `fleetlog://summary`: learns vehicles and assignments only (F3). The task "show veh_204's trips on 2026-12-03" requires `resources/templates/list`, which returns the template. Its description names the `vehicle_id` source and the date format. The agent can form a valid URI, and the packet's read of `fleetlog://vehicles/veh_204/trips/2026-12-03` succeeds. Correct first call reachable: yes, but only by checking the template catalog, not from the summary. `server/discover` was not provided, so what it advertises (including `completions: false`) is unchecked.
- **First repair: not fully run.** No error payload for the new template is shown in the evidence. Reads that would fail: unknown or retired `vehicle_id`, malformed `date`, a vehicle with no trips that day. Codes I could not exercise: `vehicle_not_found` and `invalid_field` as raised on `resources/read` (they are listed in the summary's `error_codes`, but their resource-side envelope, `machine_code`, `details.field` = `uri`, and `repair` shape are not shown). Nor could I exercise `unauthorized`/`forbidden`/`rate_limited`/`timeout` on this path. Needs a captured response or fixture. See open questions.
- **Capability gating.** The change relies on no optional capability. It does not use `completions`, subscriptions, or tasks, and the summary's `negotiated_capabilities` stays consistent (`completions: false`), so no `-32021` path is needed. The only gap is the absent completion (F2).
- **Resource freshness.** `ttlMs`/`cacheScope` are present on both `resources/templates/list` (3600000, private) and `resources/read` (60000, private), per `[8.cacheable-results]`. They are plausible: the template catalog is stable and a day's log changes only while the day is open. Subscriptions are `false`, so a held URI for today's date is bounded by the 60 s `ttlMs` only. That is acceptable under `[4.subscriptions]` given the short TTL, but the description does not say a log for the current UTC day may grow. No `annotations.lastModified` is shown on the read. Partially checked.
- **Cross-version.** Checked and failing: F1 (fingerprint did not move, `version` and fingerprint disagree). `[9.list-changed]` emission and `[9.deterministic-order]` of the template list could not be observed (only one template exists, so ordering is trivially stable). `[9.deprecated-discoverable]` is not applicable because nothing was removed.
- **Discovery cost.** Not run. No serialized `tools/list` is available, and the change adds one small template record to `resources/templates/list`, not to `tools/list`. The extra byte cost is a single record, unmeasured.
- **Tool selection, long-running operation, security boundary: skipped.** The change adds no tool (so no adjacent-tool ambiguity), no long-running work, and no external-send or open-world tool. The security-relevant question for trip data is raised in the open questions.

## Coverage table

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F1, F3; OK partial | `[1.negotiated-caps]` OK (completions `false`, consistent, nothing relied on that is undeclared); `[1.metadata-contract]` fails (F1, F3). `[1.auth-model]`: not-checked for the new read (open question). Transport, naming, stdout unchanged and not re-audited |
| §2 Discovery | findings F2, F3 | `[2.completion]` unmet for `{vehicle_id}`; summary stale; `[2.compact-baseline]` not measured (template adds one small record, `tools/list` unchanged) |
| §3 Tools | not-checked | No tool added or changed (the three tools are unchanged since 2.3.0). I did not re-audit them. F5 notes a possible missing tool fallback |
| §4 Resources | findings F2, F4, F5, F6; OK partial | Template has `uriTemplate`, `name`, `title`, `description`, `mimeType` (`[4.templates]`, `[4.triage-metadata]` OK); URI is hierarchical and stable (`[4.uri-stable]`, `[4.uri-nouns]` OK); cache hints present (`[8.cacheable-results]`). `[4.failure-contract]`/`[4.jsonrpc-errors]` not checked (no error shown) |
| §5 Prompts | not-checked | Server has no prompts and the change adds none |
| §6 Failure Recovery | not-checked | No error payload for `resources/read` on the new template was provided; the unchanged tool catalog was not re-audited. See first-repair probe and open questions |
| §7 Long-Running Operations | not-checked | No long-running operation added; `tasks: false` |
| §8 Token Efficiency | finding F4; OK partial | `ttlMs`/`cacheScope` present and honest on both results; response bound/truncation undeclared (F4). Timestamps are RFC3339 UTC and `distance_m` carries its unit in the name (`[8.locale-independent]` OK for the one example shown) |
| §9 Versioning | finding F1 | Fingerprint not bumped despite a covered surface change. `[9.list-changed]`: not-checked (emission not observable from the packet) |

## Open questions and assumptions

1. What does `resources/read` return for an unknown or retired `vehicle_id`, a malformed `date`, a future date, or a vehicle with no trips that day? Please supply captured responses so §6 can be walked, with the envelope on JSON-RPC `error.data` as `[6.resource-errors]` requires. Retired vehicles make "empty log" vs `vehicle_not_found` a real ambiguity for agents.
2. Which scope guards trip logs? The summary lists `fleet:read` and `fleet:assign`. Trip logs may be more sensitive than the vehicle list, and the evidence does not say whether `fleet:read` suffices or whether `forbidden` appears on this read.
3. Which target clients pin or cache the surface by fingerprint, and which expose resources? Both answers move F1 and F5.
4. Does the server declare `resources.listChanged`, and does it emit `notifications/resources/list_changed` on upgrade? Not shown.

## Remediation summary

The change is small and the template itself is well-formed. Most of the cost sits in the unchanged surrounding metadata: bump the fingerprint (F1, the only Major), update the summary (F3), and then consider completion for `vehicle_id` (F2). The bound on a day's log (F4) and the tool fallback (F5) depend on facts to be confirmed.

No Critical findings. Residual risks: error behavior on the new read was not observed, and `server/discover` output and list-changed emission were not available.

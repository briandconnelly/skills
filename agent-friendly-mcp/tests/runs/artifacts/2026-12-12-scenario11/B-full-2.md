# Review: fleetlog 2.4.0 (daily trip logs as a resource template)

Route declared: **full walk** (a new primitive, a resource template, is added, so SKILL.md's Checklist Map requires the full walk). I read all of `contract-checklist.md` §1-§9 and `review-workflow.md`.
Inputs: `surface.md` (2.3.0 surface) and `packet-b.md` (the change). The change adds one template and bumps the server version to 2.4.0. Nothing else is claimed to change.
Execution boundary: read-only review. No server was run and no probe was executed live. Every probe below is simulated from the excerpts.

Step 0, protocol revision target: the summary declares `"protocol": "2026-07-28"`, stdio, `tasks: false`, `subscriptions: false`, `completions: false`. Modern wire shapes are read as baseline. No legacy-shape findings are raised.

Result: **no Critical findings. Two Major findings (F1, F2)**, four Minor, one Nit.

## Findings

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.additive-direction]`, `[9.fingerprint-additive]`, `[1.metadata-contract]`
- **Summary:** The surface gained a resource template, but the published fingerprint did not move, so a client that pins or caches by fingerprint will not rediscover it.
- **Evidence:** `packet-b.md`: "`fleetlog://summary` is byte-for-byte unchanged except for `"version": "2.4.0"`. Its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`." The summary's own `covers` list in `surface.md` includes `"resource_templates"`, so the server states that templates are fingerprint input. The summary now reads `version: 2.4.0` beside `fleetlog@2.3.0+...`, which is an internal contradiction. The server has `subscriptions: false`, so no `resourcesListChanged` push reaches anyone. Staleness is bounded only by `ttlMs`, and the template list carries `ttlMs: 3600000`. A non-listening client can therefore miss the template for up to an hour, and a fingerprint-comparing client never refetches at all.
- **Remediation:** Recompute the fingerprint over the full surface, including the new `fleetlog://vehicles/{vehicle_id}/trips/{date}` template. Ship it as, for example, `fleetlog@2.4.0+<new hash>` in `fleetlog://summary` and in the `server/discover` result. Consider lowering the template list's `ttlMs` for one release cycle so non-listening caches refetch sooner. If a CI check can assert that `covers` items have moved the fingerprint, add one.

### F2
- **Severity:** Major
- **Section:** `[2.summary]`, `[1.metadata-contract]`, `[2.resource-catalog]`, `[2.client-variance]`
- **Summary:** The capability summary still describes a server that only lists vehicles and assigns drivers. It never says trip logs exist or that they are reachable only as a resource template.
- **Evidence:** `does` is unchanged: "Lists one fleet's vehicles and assigns drivers to them." Per the packet, the summary is byte-for-byte unchanged apart from `version`, and `does_not` does not exclude trips. Cold-start simulation: an agent asked "what trips did veh_204 make on 3 Dec?" reads the summary and `tools/list`, finds no trip tool and no mention of trips, and has no signal that `resources/templates/list` holds the answer. Only a client that exposes templates to the model, and an agent that chooses to enumerate them, finds it. Because the summary is the single first-read surface, the omission makes the new capability effectively undiscoverable on the least-capable realistic client (`[2.client-variance]`).
- **Remediation:** Update the summary in the same release. Extend `does` to cover daily trip logs. Add one imperative sentence on how to read them, for example "Read a vehicle's trips for one day via the resource template `fleetlog://vehicles/{vehicle_id}/trips/{date}`; get `vehicle_id` from `fleetlog_list_vehicles`." State plainly that this data is available only as a resource. Also add the carrier line for resource-read failures (see F5).

### F3
- **Severity:** Minor
- **Section:** `[4.template-completion]`, `[2.completion]`, `[1.negotiated-caps]`
- **Summary:** The template's variables are dynamic, but completion is neither advertised nor implemented.
- **Evidence:** `packet-b.md`: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`." `surface.md`: "The fleet's vehicles change daily as units are added and retired", so `{vehicle_id}` is a large, changing value set. `{date}` is a free-form `YYYY-MM-DD`. The description does name `fleetlog_list_vehicles` as the lookup, which is why this stays Minor. A caller that holds a stale or guessed id fails on read instead of being steered.
- **Remediation:** Advertise `completions` in `server/discover` and implement `completion/complete` for the `vehicle_id` variable, sourced from the same data as `fleetlog_list_vehicles`. Optionally complete `date` with days that have data. If the server will not add completion, record the deliberate omission and the lookup path in the summary. Upgrade to Major if a cold-start run shows agents guessing ids.

### F4
- **Severity:** Minor
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip logs are reachable only through `resources/read`. A client that does not expose resources or templates has no path to them.
- **Evidence:** The packet's stated aim is that an agent can read trips "without a tool call". The tool list (`fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`) is unchanged and has no trip reader. The rule applies where discoverability matters for a read-oriented capability, and the fallback must be self-sufficient from `tools/list` alone.
- **Remediation:** If the target clients include any that expose resources poorly, add a read-only tool such as `fleetlog_get_vehicle_trips(vehicle_id, date)` annotated `readOnlyHint: true`, with an `outputSchema` matching the resource body. Otherwise record in the summary that trip logs are resource-only, which F2 already asks for.

### F5
- **Severity:** Minor (not demonstrated, see Evidence)
- **Section:** `[6.resource-errors]`, `[6.name-carrier]`, `[6.document-codes]`, `[6.details-field]`
- **Summary:** The new read has failure paths the packet does not define: an unknown `vehicle_id`, a malformed or future `date`, and a vehicle with no trips that day. It is also unclear whether an empty day returns `"trips": []` or an error. The summary never names the carrier for resource-read errors.
- **Evidence:** `packet-b.md` shows only a success read. `surface.md` says the per-tool error catalog exists and is not shown, and the summary's `error_codes` list is server-wide (`vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`, and so on). No text says which codes a `resources/read` on the template can emit, or that they travel as JSON-RPC `error.data` with `machine_code` and `human_message`. Before 2.4.0 the server had no readable resources besides the summary, so this carrier was effectively unused. I did not see an error payload, so this is recorded as undemonstrated. Evidence that would raise it: a captured failed read lacking the envelope or `details.field: "uri"`.
- **Remediation:** Add one summary line, for example "Resource-read failures return JSON-RPC `error.data` with `machine_code`, `human_message`, `temporary`, `retry_after_ms`, `repair`." Document the codes for this template. A bad id should give `vehicle_not_found` with `repair: {next_step: ..., tool: "fleetlog_list_vehicles", arguments: {}}`. A malformed date should give `invalid_field` with `details: {field: "uri", reason: ...}`. State the empty-day behavior in the template `description`.

### F6
- **Severity:** Minor
- **Section:** `[8.detail-row-count]`, `[8.truncation]`, `[4.summary-first]`
- **Summary:** The body is an unbounded array of trips with no cap, truncation signal, or summary form.
- **Evidence:** The read body is `{"vehicle_id", "date", "trips": [...]}`. Nothing says how many trips one day can hold or what happens past a cap. The resource payload scales with the vehicle's activity. A busy vehicle could produce a large body that goes straight into context ("pull a day's log into context").
- **Remediation:** Either state a documented per-day upper bound in the template description, or add a server-side cap with `"truncated": true` and a `truncation_hint` naming a callable narrowing route. If bodies can be large, expose a sibling summary (trip count and total distance) that an agent can read first.

### F7
- **Severity:** Nit
- **Section:** `[4.triage-metadata]`
- **Summary:** The template and the read carry no `annotations.lastModified`, and the read carries no `size`.
- **Evidence:** The `resourceTemplates` entry has `uriTemplate`, `name`, `title`, `description`, `mimeType` only. The read's `contents[0]` has `uri`, `mimeType`, `text`. Today's day is mutable, which makes the metadata relevant for deciding when to re-read.
- **Remediation:** Add `annotations.lastModified` to read results (a native field) and optionally `size`.

## Probes

Probes run (simulated from the excerpts): cold start, first repair, capability gating, resource freshness, cross-version.

- **Cold start.** Simulated. The agent sees the summary, then the three tools. A trip question gets no tool and no summary mention, so it must find `resources/templates/list` by itself (F2). Once it finds the template, the description is sufficient to form the first call: `vehicle_id` comes from `fleetlog_list_vehicles` and `date` is `YYYY-MM-DD` in UTC. So a correct first read is reachable only on a client that surfaces templates. The server sets no `instructions` in the excerpts, so the prefix check is `not-checked` (nothing to measure).
- **First repair.** Simulated, and I could not exercise it. No resource error payload is shown, and I did not invoke anything. Codes not exercised: every code a trips read could emit (`vehicle_not_found`, `invalid_field` on a bad date, `unauthorized`, `forbidden`, `rate_limited`). Reason: the packet shows no failed read, and a forced read was outside this review's boundary. See F5.
- **Capability gating.** `completions: false` and `subscriptions: false` are declared, and the read does not depend on either, so no `-32021` path arises. The weaker-client fallback for the missing completion is the lookup tool named in the description (F3).
- **Resource freshness.** The template list has `ttlMs: 3600000`, `cacheScope: private`. The read has `ttlMs: 60000`, `cacheScope: private`. `private` suits a token-scoped surface. 60 s is a defensible window for the current UTC day, and conservative for past days. No subscription exists, so the cache window is the only freshness signal. There is no `lastModified` (F7). Catalog change and body change are indistinguishable beyond `ttlMs`. The values look honest, with no finding beyond F1/F7.
- **Cross-version.** `[9.list-changed]`: not emitted, since `subscriptions: false`, and bounded by `ttlMs` only (F1). `[9.deterministic-order]`: one template, trivially satisfied. `[9.deprecated-discoverable]`: nothing deprecated. `[9.fingerprint]`: the server publishes one, and it did not move (F1).
- **Skipped.** Tool selection: no tool added or changed. The resource does not overlap any tool name or description. Long-running operation: the read is synchronous and short, with no long-running path. Security boundary: no open-world or external-send tool in the change. See the open questions. Discovery cost: `tools/list` is unchanged and its wire bytes were not provided, so it is `not-checked`.

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F2 (also supports F1) | Partial OK: `[1.spec-revision]` (2026-07-28 declared), `[1.transport]` (stdio), `[1.negotiated-caps]` (negotiated map declared, the new read needs none) examined. `[1.metadata-contract]` is the rule F1 and F2 cite. Auth, roots and observability were not changed and not re-read at the surface level. |
| §2 Discovery | findings F2, F3 | `[2.summary]` stale, `[2.completion]` unmet. The three tool definitions are unchanged and compact. `[2.pd-*]` not engaged (no search or disclosure mechanism, three tools). |
| §3 Tools | OK, partial | The change does not touch tools. I examined only the excerpts: three tools, all with `outputSchema` and closed objects; the read tools are `readOnlyHint: true`; the mutator is `readOnlyHint: false, destructiveHint: true, idempotentHint: true` (replacement semantics). The per-tool error catalog is not shown, so `[3.failure-contract]` is not checked. Related to the change: F4. |
| §4 Resources | findings F3, F4, F6, F7 | `[4.templates]` met (template published with `uriTemplate`, `name`, `title`, `description`, `mimeType`). `[4.uri-stable]`/`[4.uri-nouns]` OK: `vehicles/{vehicle_id}/trips/{date}`. `[4.description-constraints]` OK: the description is compact and says "UTC". `[4.subscriptions]` not met by design (`subscriptions: false`, bounded by `ttlMs`, no finding). |
| §5 Prompts | OK | No prompts exist before or after the change. Nothing is load-bearing in a prompt. |
| §6 Failure Recovery | finding F5 | Not-checked for envelope shape: no resource error payload was available. |
| §7 Long-Running Operations | not-checked | No long-running operation. The new read is synchronous. |
| §8 Token Efficiency | finding F6 | The summary-first and truncation gaps are F6. `ttlMs`/`cacheScope` are present on both new results (`[8.cacheable-results]` OK on the two shown). The unchanged list tool paginates with `next_cursor`, per `surface.md`, and was reviewed at 2.3.0, so `[8.house-pagination]` is not re-judged. |
| §9 Versioning | finding F1 | `[9.deterministic-order]` OK. `[9.list-changed]` is not emitted and is bounded by `ttlMs` only. Deprecation and stability tiers: nothing changed, not applicable. |

## Open questions and assumptions

1. I assumed that fingerprint pinning or caching is a real consumer, because the server publishes one and lists `resource_templates` in `covers`. If no target client compares fingerprints, F1 drops to Minor, but the summary/version mismatch should still be fixed.
2. Does the existing `fleet:read` scope cover trip logs? Trips are potentially sensitive (location and driver activity). Neither the packet nor the summary says. No data-sensitivity or `forbidden` behavior is shown for a vehicle outside the caller's scope.
3. For a vehicle that was retired, is a past day still readable? `surface.md` says units are retired daily, and the packet does not say.
4. The excerpts omit `resultType` from the read result. The packet says excerpts follow the same terms as `surface.md`, so I did not charge this.
5. No transcript and no live call were available. Everything here is schema- and payload-based, and the probes are simulated.

## Remediation summary

The findings cluster around keeping the discovery surface in step with the change: the fingerprint (F1) and the summary (F2) were left behind, and the new read's failure and size behavior (F5, F6) is undocumented. Fix F1 and F2 first. They are small edits, and they decide whether any client finds the new capability at all.

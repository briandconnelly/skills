# Review: fleetlog 2.4.0 (daily trip logs as a resource template)

## Route declared

I started on the focused route and escalated to the **full walk**.

- Surface named: one added resource template, `fleetlog://vehicles/{vehicle_id}/trips/{date}`. It touches §4 and §2, with §8 and §9 pulled in by cache hints and the fingerprint.
- Step 2 done: I read `[1.spec-revision]` and the native-vs-convention rule.
- Escalation trigger: SKILL.md's Checklist Map says "a new primitive is any added tool, resource, resource template, or prompt, whether or not the server already has others of that kind". It also says to escalate "when the change turns out to add a primitive". This change adds a resource template, so the focused route does not apply.
- I then read the whole contract checklist, §1 to §9. I also read `native-wire-shapes.md` (resource read), `examples.md` ex§5a, and `review-workflow.md`.
- Revision target (Audit Procedure step 0): the summary declares protocol `2026-07-28`, so the baseline wire shapes apply. I raised no legacy-wire findings.
- This is therefore a full-walk report. Where a section is only partly covered, the coverage table says which rules were examined.

## Evidence limits

- The packet and `surface.md` give excerpts only. `server/discover`, the per-tool error catalog, and any `resources/read` error payloads are not shown.
- The shown `resources/read` and `resources/templates/list` results carry `ttlMs` and `cacheScope` but no `resultType`. I treated that as excerpting, because the packet says its blocks are excerpts on the same terms as `surface.md`. I did not raise a finding. It is unverified.
- I ran nothing against a live server. The Safety rule allows only read-only calls, and none are available here.

## Findings

### F1

- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.fingerprint-additive]`, `[2.fingerprint-in-discovery]`, `[1.metadata-contract]`
- **Summary:** The fingerprint did not move when the surface changed. A client that caches or pins by fingerprint will treat 2.4.0 as identical to 2.3.0 and never see the new template.
- **Evidence:**
  - packet-b says `fleetlog://summary` is "byte-for-byte unchanged except for `"version": "2.4.0"`" and "its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`".
  - The summary's own `covers` list includes `"resource_templates"`, so the template is declared fingerprint input.
  - `surface.md` at 2.3.0 has no resource templates, so the covered surface did change.
  - The summary now says `version: 2.4.0` beside a `2.3.0` fingerprint, which is internally inconsistent.
  - `resources/templates/list` returns `ttlMs: 3600000`. A non-listening cacher that fetched the empty list at 2.3.0 may keep it for up to an hour, and the unchanged fingerprint gives it no signal to refetch sooner.
  - `subscriptions` is `false`, so there is no `resourcesListChanged` signal either.
- **Remediation:**
  - Recompute the fingerprint at 2.4.0 (new value, e.g. `fleetlog@2.4.0+<hash>`) from the full covered surface including the template. Ship it in the summary and in `server/discover` (not shown, so not verified).
  - Add a test that fails when the surface input changes and the fingerprint does not.
  - Per `[9.additive-direction]`, keep the template-list `ttlMs` short enough for non-listening cachers to refetch soon, or lower it for the upgrade window.

### F2

- **Severity:** Major (could drop to Minor, see below)
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip history is reachable only through `resources/read` on a template. No tool returns it, so clients that do not expose resources or templates cannot read it at all.
- **Evidence:**
  - packet-b adds "one resource template and nothing else". The change is described as letting an agent read a day's log "without a tool call".
  - `surface.md` lists three tools (`fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`), none of which returns trips.
  - `[4.tool-fallback]` requires a tool fallback for a read-oriented capability when discoverability matters. `[2.client-variance]` says some clients "expose resources poorly".
  - The fleet-wide pattern of this server is tools-first, so an agent on a tools-only client sees no path to trips.
- **Remediation:**
  - Add a read-only tool, e.g. `fleetlog_get_vehicle_trips(vehicle_id, date)`.
  - Annotate it `readOnlyHint: true, openWorldHint: false`, with an `outputSchema` matching the resource body.
  - Have it return the same payload (with `structuredContent`).
  - Alternatively, record why the target clients are known to expose resource templates.
- **Would lower to Minor:** captured evidence that every target client lists and reads resource templates.

### F3

- **Severity:** Minor
- **Section:** `[2.completion]`, `[4.template-completion]`, `[1.negotiated-caps]`
- **Summary:** `{vehicle_id}` is a dynamic value set, but completion is not implemented. `{date}` has no way to discover which days have data.
- **Evidence:**
  - packet-b: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`".
  - `surface.md`: "The fleet's vehicles change daily as units are added and retired", so `vehicle_id` is dynamic.
  - Mitigation: the template description says "`vehicle_id` comes from fleetlog_list_vehicles", which is a real, callable lookup, so a correct first call is reachable.
  - The `completions: false` declaration is honest, so there is no `[1.negotiated-caps]` violation.
- **Remediation:**
  - Implement `completion/complete` for `ref/resource` on `{vehicle_id}`, backed by the same data as `fleetlog_list_vehicles`. Set `completions: true` in `server/discover` and the summary, and fold the change into the new fingerprint.
  - Or keep it off and state in the description that dates with no trips return an empty `trips` array (see F5), so an agent can probe dates without error.

### F4

- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`, `[2.surface-is-contract]`
- **Summary:** The capability summary still describes the server as only listing vehicles and assigning drivers. It never mentions trip logs, so an agent that plans from the summary does not learn they exist.
- **Evidence:**
  - Summary `does`: "Lists one fleet's vehicles and assigns drivers to them." It is unchanged at 2.4.0.
  - A cold-start trace: an agent asked "what trips did veh_204 make on 2026-12-03?" reads the summary, sees no trips capability, and has no tool for it. It finds the template only if it separately calls `resources/templates/list`.
  - The summary's `does_not` ("No route planning, no maintenance scheduling, no billing") does not rule trips in or out.
- **Remediation:**
  - Extend `does` with one clause, e.g. "…and serves each vehicle's trips for one UTC day via the `vehicle_trips_by_day` resource template".
  - Mention the template in the `fleetlog_list_vehicles` "When to use" line if vehicle ids are mainly fetched to read trips.
  - Update the fingerprint (F1).

### F5

- **Severity:** Minor
- **Section:** `[8.truncation]`, `[4.summary-first]`, `[4.description-constraints]`
- **Summary:** The read has no stated bound and no empty-day or error behaviour. Nothing says what happens when a day has many trips or no trips, or when the date is malformed or in the future.
- **Evidence:**
  - The sample read returns one trip inline in `text`, with no `truncated` field and no cap in the template description.
  - `resources/read` takes only a URI, so there is no paging parameter. An unbounded day inlines every trip, and a client or host that truncates will do so silently.
  - The description gives the formats ("`date` is `YYYY-MM-DD` in UTC") but not what a day with no trips returns.
  - The body shape (`vehicle_id`, `date`, `trips[]` with `trip_id`, `started_at`, `ended_at`, `distance_m`) is documented only by the one example. Timestamps are RFC3339 UTC and the distance unit is in the field name, which is good (`[8.locale-independent]`).
- **Remediation:**
  - State in the template description (as separate constraint sentences, `[3.constraint-separation]`) that a day with no trips returns `"trips": []`.
  - Add a server-side cap with `truncated: true` and a hint to narrow, or split by `{date}` as already done. Say the cap, or say there is none.
  - Document the body fields under the resource or in the summary.
- **Would raise:** a captured read of a busy vehicle-day showing large or cut-off output.

## Coverage table

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F1 (plus partial OK) | `[1.metadata-contract]`: version and fingerprint disagree. `[1.negotiated-caps]` OK: `completions: false` is declared and nothing relies on it. `[1.spec-revision]` OK: protocol `2026-07-28` is declared. `[1.auth-model]` not checked: the summary lists scopes `fleet:read` and `fleet:assign`, but I could not tell whether trip reads need a different scope (open question 1). Other §1 rules are unchanged from 2.3.0 and were not re-read against new evidence. |
| §2 Discovery | findings F2, F3, F4 | `[2.compact-baseline]` not exercised (`tools/list` unchanged and not shown; no byte count). `[2.auth-scoped-stable]` OK: no evidence of drift. `[2.resource-catalog]` partial: the template list is consistent with the read, but the summary omits the capability (F4). |
| §3 Tools | OK, partial | No tool was added or changed. Rules checked: `[3.task-completing]`, `[3.honest-annotations]` and the annotations on the three listed tools are untouched. F2 asks for a new tool, which would need the full §3 treatment. |
| §4 Resources | findings F2, F3, F5 | `[4.uri-stable]` and `[4.uri-nouns]` OK (hierarchical, domain nouns). `[4.templates]` OK (`uriTemplate`, `name`, `title`, `description`, `mimeType` all present). `[4.triage-metadata]` partial OK: no `size` or `annotations.lastModified` on the read. `[4.short-summaries]` OK (two sentences). `[4.subscriptions]` OK: `subscriptions: false` and the read `ttlMs` of 60000 bounds staleness honestly. `[4.jsonrpc-errors]` and `[4.failure-contract]` not-checked (see §6). |
| §5 Prompts | not-checked | No prompts exist or were added. |
| §6 Failure Recovery | not-checked | The new `resources/read` failure path has no captured payload. `[6.name-carrier]`: the summary excerpt does not state that resource failures ride JSON-RPC `error.data`. The 2.3.0 review covered only tool errors and the `fleetlog://summary` resource. Nothing here shows what a bad `vehicle_id` or malformed `date` returns (open question 2). |
| §7 Long-Running Operations | not-checked | The read is a single bounded fetch with no long-running behavior. |
| §8 Token Efficiency | finding F5, partial OK | `[8.cacheable-results]` OK on the shown excerpts: both the template list (`ttlMs` 3600000) and the read (`ttlMs` 60000) carry `ttlMs` and `cacheScope: "private"`, and `private` fits auth-scoped data. `[8.native-pagination]` OK (no house pagination on the native list). `resultType` is not shown, so not verified. |
| §9 Versioning | finding F1, partial OK | `[9.additive-direction]` OK: an added template is additive. `[9.deterministic-order]` and `[9.list-changed]` not exercised. `[9.stability-tiers]` and `[9.tier-metadata]` N/A: no tiers are used in the shown surface. `[9.error-codes]` partial: the code list is unchanged. |

## Probes

- **Cold start (run, simulated from the summary):** the summary never mentions trips, so the capability is found only by listing templates (F4). With that, the template description gives a correct first call via `fleetlog_list_vehicles` (F3 mitigation).
- **Tool selection:** inapplicable. No tool was added or changed.
- **First repair (not exercised):** no captured error payload exists for `resources/read`. I could not exercise any of the documented codes (`vehicle_not_found`, `invalid_field`, `unauthorized`, `forbidden`, `rate_limited`, `timeout`) against the template, because no capture or fixture was supplied. This probe is incomplete, not passed.
- **Advertised vs actual (run on the sample read):** the read `uri` matches the template, `mimeType` is `application/json` in both, and the body parses as JSON with the fields above. No error case was captured.
- **Capability gating (run):** `completions: false` is declared, and nothing relies on completion. F3 covers the missing completion.
- **Resource freshness (run):** the read `ttlMs` of 60000 bounds staleness for the current day, `subscriptions` is `false`, and the read carries no `lastModified`. The template list's one-hour `ttlMs` interacts badly with the unchanged fingerprint (F1).
- **Cross-version (run on the diff):** the surface diff is one added template; the fingerprint did not change (F1).
- **Discovery cost:** not measured. The `tools/list` wire response is not provided.
- **Long-running operation:** inapplicable (no long-running behavior).
- **Security boundary:** partial. `cacheScope: "private"` on the read is appropriate. No scope or permission statement for trip reads was shown (open question 1).

## Open questions and assumptions

1. Do trip reads need a scope beyond `fleet:read`, and does the summary's `prerequisites` need updating? The change does not say.
2. What does `resources/read` return for an unknown `vehicle_id`, a malformed `date`, a future date, and a day with no trips? Does it use the unified error envelope in JSON-RPC `error.data` with `machine_code` (`[6.resource-errors]`, `[6.rename]`)?
3. Does `server/discover` advertise the new template and the same fingerprint as the summary?
4. Which target clients are known to expose resource templates? The answer decides whether F2 stays Major.

## Result

- No Critical findings.
- Two Major findings: F1 (stale fingerprint) and F2 (no tool path to trip data).
- Residual risks: the first-repair probe for the new resource was not exercised, no `server/discover` evidence was available, and no real client transcript was available.
- Suggested order: F1 first (small change, high impact), then F2, then F3 to F5.

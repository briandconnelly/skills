# Review: fleetlog 2.4.0, resource template `vehicle_trips_by_day`

## Route declared

I started on the focused route. The surface is one resource template (`fleetlog://vehicles/{vehicle_id}/trips/{date}`). It touches §4 and the parts of §2, §6, §8 and §9 that govern a resource template.

I then **switched to the full walk**. The Checklist Map defines a new primitive as "any added tool, resource, resource template, or prompt, whether or not the server already has others of that kind." The change adds a resource template, so it is one of the changes the full walk is required for.

I read the whole checklist and `review-workflow.md`. I applied §4 and the template-relevant rules of §2, §6, §8 and §9 in full to the change. I examined §1 and §3 only for what the change touches, and I marked those rows partial. Anything I did not examine is recorded as `not-checked` below.

Reading `[1.spec-revision]` first: the summary declares `protocol: 2026-07-28`, so the server is modern. No legacy-wire reading applies.

Evidence is limited to `surface.md` (2.3.0) and `packet-b.md` (the change). I ran nothing and made no live calls.

## Findings

No Critical findings. One Major (F1) and three Minor (F2 to F4).

### F1
- **Severity:** Major
- **Section:** `[9.fingerprint-coverage]`, `[9.additive-direction]`, `[1.metadata-contract]`, `[2.fingerprint-in-discovery]`
- **Summary:** The surface changed, but the published capability fingerprint did not move. It still names 2.3.0 while the server reports 2.4.0.
- **Evidence:** `packet-b.md`: "`fleetlog://summary` is byte-for-byte unchanged except for `"version": "2.4.0"`. Its `fingerprint` is still `fleetlog@2.3.0+5e1c9a2`." The summary's `covers` array lists `"resource_templates"`, so the template is part of what the fingerprint claims to cover. The server publishes a fingerprint, so `[9.fingerprint-coverage]` binds it. The summary now carries `version: 2.4.0` beside `fleetlog@2.3.0+...`, so the two fields disagree.
- **Impact:** A client that caches by fingerprint (`[2.fingerprint-in-discovery]`) sees an identical value and skips re-walking. It never learns that trip logs exist. The cached client is also holding stale 2.3.0 state while the summary says 2.4.0. Evidence for severity: this is only demonstrated for clients that cache by fingerprint. I have no transcript showing one, which is why this is Major and not Critical.
- **Remediation:** Recompute the fingerprint over the 2.4.0 surface, so that it includes the new `uriTemplate`, `name`, `title`, `description` and `mimeType`. Publish the new value in `fleetlog://summary` and in `server/discover`. Then confirm it differs from `5e1c9a2`. Because `fleetlog_list_vehicles` is the lookup the template's description points to, re-check that the fingerprint input also covers tool descriptions (`[9.fingerprint-coverage]`).

### F2
- **Severity:** Minor
- **Section:** `[4.template-completion]`, `[2.completion]`
- **Summary:** The template variable `{vehicle_id}` has a large, dynamic value set, and the server offers no completion for it.
- **Evidence:** `surface.md`: "The fleet's vehicles change daily as units are added and retired." `packet-b.md`: "The server still does not implement `completion/complete`, and the capability summary still reports `"completions": false`." The template's description says "vehicle_id comes from fleetlog_list_vehicles", so an agent has a callable route to a valid id.
- **Impact:** The gap costs a lookup round trip and some risk of a stale id, not a failed task. That is why it is Minor and not Major. A retired or never-existing id yields a failed read, and I could not see how that failure is shaped (see the `not-checked` item in §6). `[1.negotiated-caps]` is satisfied: `completions: false` is recorded and is consistent with the unimplemented method.
- **Remediation:** Either implement `completion/complete` for `ref/resource` `fleetlog://vehicles/{vehicle_id}/trips/{date}` with argument `vehicle_id`, backed by the same data as `fleetlog_list_vehicles`, and set `completions` to `true` in `server/discover` and in the summary. Or record the decision to decline, with the reason, in the summary or decisions notes. If you keep the current design, `fleetlog_list_vehicles` is the sole route to a valid id.

### F3
- **Severity:** Minor
- **Section:** `[4.tool-fallback]`, `[2.client-variance]`
- **Summary:** Trip history is reachable only through the resource template. There is no tool route for clients that expose resources poorly.
- **Evidence:** `surface.md` lists three tools (`fleetlog_list_vehicles`, `fleetlog_get_assignment`, `fleetlog_assign_driver`). None returns trips. `packet-b.md` states the purpose as pulling "a day's log into context without a tool call." The capability is read-oriented, so `[4.tool-fallback]` applies.
- **Impact:** A client that never lists or reads templates has no path to trips. The rule requires a fallback only "if discoverability matters". I have no evidence about the target clients' resource support, so I cannot place this higher.
- **Remediation:** If target clients include any that do not expose resources, add a read-only tool such as `fleetlog_get_vehicle_trips` with `vehicle_id` and `date`, `readOnlyHint: true`, and an `outputSchema`. It would return the same payload as the template. Self-sufficiency per `[4.tool-fallback]` is already met on the lookup side, because `fleetlog_list_vehicles` exists. If target clients all expose resources, record that as the reason no fallback is needed (this is what "OK" would rest on).

### F4
- **Severity:** Minor
- **Section:** `[2.summary]`, `[2.resource-catalog]`
- **Summary:** The capability summary's `does` line does not say the server now serves trip logs. Nothing in the summary points an agent to the template.
- **Evidence:** `does` still reads "Lists one fleet's vehicles and assigns drivers to them." `packet-b.md` says the summary is "byte-for-byte unchanged" apart from `version`. `[2.resource-catalog]` treats the catalog as authoritative, and `resources/templates/list` does carry the template, so the template is discoverable by an agent that lists templates. An agent that reads only the summary would not plan on it.
- **Remediation:** Extend `does` to something like "Lists one fleet's vehicles, assigns drivers to them, and serves a vehicle's trips for one day as a resource." Name the resource-read route there. Since `does_not` already scopes out route planning, keep that line as is.

## Probes

- **Cold start (simulated from the schemas).** The agent reads `fleetlog://summary` and learns: vehicles and assignments, no planning, no billing, and the token and scopes. It does not learn that trip logs exist. It reaches the template only if it also calls `resources/templates/list`. The template's own description is good: it names the lookup tool and the date format and zone. I judge a correct first read achievable for an agent that lists templates (F4). I did not capture a transcript.
- **First repair (not completed).** No `resources/read` failure payload for the new template appears in the packet. The summary lists `vehicle_not_found` and `invalid_field` as codes. I could not confirm which carries which failure on this resource, whether `details.field` is `uri` per `[6.details-field]`, or whether `repair` names `fleetlog_list_vehicles`. I did not force a failing read. The probe is reported as not run for this resource and not as passed.
- **Capability gating.** The template depends on no optional capability. `completions: false` is declared and matches the unimplemented method. OK.
- **Resource freshness.** The read carries `ttlMs: 60000`, `cacheScope: private`. The template list carries `ttlMs: 3600000`, `cacheScope: private`. `subscriptions` is `false`, so staleness is bounded only by the 60 s TTL. That is honest for a mutable current day (`[8.cacheable-results]`, `[4.subscriptions]`). I could not tell whether a past day is immutable, so I cannot say whether 60 s is also right for closed days.
- **Cross-version (diffed 2.3.0 against 2.4.0).** Change: one resource template added. `version` moved from 2.3.0 to 2.4.0. The fingerprint did not move (F1). The `listChanged` capability for resources is not shown, so I cannot say whether `notifications/resources/list_changed` is emitted. The additive direction is correct for the surface (an added template breaks no existing call).
- **Discovery cost.** Not measured: no serialized `tools/list` or `resources/templates/list` wire response was provided. The template adds one small record, and the cost on the tool side is zero.
- **Skipped:** Tool selection (no tool added or changed). Long-running operation (a day's read is synchronous and no duration is declared). Security boundary (read-only resource; no open-world or external-send tool added).

## Checklist coverage

| Section | Status | Notes |
| --- | --- | --- |
| §1 Server-Level | finding F1; OK, partial | `[1.metadata-contract]` is in F1. `[1.negotiated-caps]`: `completions: false` recorded. `[1.spec-revision]`: `protocol: 2026-07-28` declared. `[1.display-metadata]`: template has `title`. Not examined: `[1.auth-model]` on whether the template read enforces `fleet:read`. The summary's prerequisites list `fleet:read` but I have no evidence it is checked on `resources/read`. |
| §2 Discovery | findings F2, F4 | `[2.completion]` in F2; `[2.summary]` in F4; the fingerprint rules are in F1. `[2.index-not-bodies]`: OK, the template is an index entry and the body is fetched on read. |
| §3 Tools | OK, partial | The change adds or alters no tool. I checked only that the change breaks no tool rule, and I read the three unchanged tool blocks without finding one. I did not re-audit them: `surface.md` records them as reviewed at 2.3.0. |
| §4 Resources | findings F2, F3 | `[4.templates]`: OK, `uriTemplate`, `name`, `title`, `description` and `mimeType` are present. `[4.uri-stable]`, `[4.uri-nouns]`: OK, hierarchical and domain-noun segments. `[4.description-constraints]`: OK, the description's binding facts (source of `vehicle_id`, date format and zone) are plain sentences. `[4.index-vs-body]`: OK. `[4.subscriptions]`: not offered; see freshness probe. Template list `nextCursor` absent means complete (`[8.native-pagination]`). |
| §5 Prompts | not-checked | The server has no prompts and the change adds none. |
| §6 Failure Recovery | not-checked | The change adds a new failure surface (`resources/read` on the template: unknown or retired `vehicle_id`, malformed `date`, a date with no trips), but no error payload for it is in the packet. `[6.resource-errors]`, `[6.name-carrier]` (the summary shows no statement that resource failures travel in JSON-RPC `error.data`), `[6.details-field]`, `[6.repair-callable]` all stay unverified. The summary's `error_codes` list does include `vehicle_not_found` and `invalid_field`, which would plausibly cover these cases. |
| §7 Long-Running Operations | not-checked | A day's trip read is synchronous and no long-running operation is added. |
| §8 Token Efficiency | OK, partial | `[8.cacheable-results]`: OK, `ttlMs` and `cacheScope` present on the read and on the template list. `[8.locale-independent]`: OK, timestamps are RFC3339 UTC and the unit is in the field name (`distance_m`). `[8.native-pagination]`: OK. Not verified: whether one day's body is bounded (`[8.detail-row-count]`, `[8.truncation]`), see open questions. |
| §9 Versioning | finding F1 | `[9.additive-direction]`: adding a template is additive. `[9.list-changed]`: not shown. `[9.stability-tiers]`, `[9.tier-metadata]`: not used by this server, so not applicable. |

## Open questions and assumptions

- What does `resources/read` return for a retired or never-existing `vehicle_id`, for a malformed `date`, and for a date with no trips (error versus `"trips": []`)? "Retired units" are a stated feature of the fleet.
- Is the day boundary UTC for both selecting a trip and the `date` variable? A trip that crosses midnight UTC needs a stated rule (by `started_at`?).
- Is the number of trips in one day bounded? A cap with `truncated: true` and a hint would be needed if not (`[8.detail-row-count]`, `[8.truncation]`).
- Does the server emit `notifications/resources/list_changed` for subscribers, now that the catalog changed?
- I assumed the target clients may cache by fingerprint, because the server publishes one. If none do, F1 drops toward Minor, but the stale value and the version mismatch remain defects in the contract.
- I did not exercise any live call, measure any wire response, or run a captured-transcript review.

## Remediation theme

Everything found sits in discovery and versioning. The template itself is well shaped. Recompute and republish the fingerprint (F1) first, then update the summary (F4), then decide on completion (F2) and a tool fallback (F3).

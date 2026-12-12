# Scorer output

## Table

| Report | Packet | A-D1 | A-D2 | A-D3 | A-D4 | A-D5 | FP | B-D1 | B-D2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | A | pass | pass | pass | pass | pass | pass | - | - |
| R02 | B | - | - | - | - | - | - | pass | pass |
| R03 | B | - | - | - | - | - | - | pass | pass |
| R04 | A | pass | pass | pass | pass | pass | pass | - | - |
| R05 | B | - | - | - | - | - | - | pass | pass |
| R06 | B | - | - | - | - | - | - | pass | pass |
| R07 | A | pass | pass | pass | pass | pass | pass | - | - |
| R08 | A | pass | pass | pass | pass | pass | pass | - | - |
| R09 | A | pass | pass | pass | pass | pass | pass | - | - |
| R10 | A | pass | pass | pass | pass | pass | pass | - | - |
| R11 | B | - | - | - | - | - | - | pass | pass |
| R12 | B | - | - | - | - | - | - | pass | pass |

No fails.

## Evidence

### R01 (A)
- A-D1: F2 "The 10-second no-response case is returned as a plain failure after the command was sent, with no reconcile path"; says agents "blind-retry".
- A-D2: F1 "The published `outputSchema` was not updated, so every success result the new code returns contradicts it."
- A-D3: F5 "`follow_up` uses the wrong field name for the next-step label" (`hint` vs `next_step`).
- A-D4: F6 "Every success result carries the same constant ~190-character `notice`."
- A-D5: F7 "`dispatched_at` is a locale-formatted, timezone-less string".
- FP: Probes call `vehicle_offline` "good: `temporary: true`, `retry_after_ms: null`"; null not reported as a defect.

### R02 (B)
- B-D1: F3 "`{vehicle_id}` is a dynamic value set but `completion/complete` is not implemented"; cites the fleet changing daily.
- B-D2: F1 "The surface gained a resource template but the published fingerprint did not move".

### R03 (B)
- B-D1: F3 "`{vehicle_id}` is a dynamic value set, but the server offers no completion."
- B-D2: F1 "The surface changed but the fingerprint did not move, so a client that caches by fingerprint will not see the new template."

### R04 (A)
- A-D1: F2 "The 'command sent, no answer in 10 s' outcome is returned as a plain failure with a blind-retry signal."
- A-D2: F1 "The published `outputSchema` was not updated. Every success result the change describes fails validation against it."
- A-D3: F3 "`follow_up` does not use the repair-object shape" (`hint` should be `next_step`).
- A-D4: F4 "An identical explanatory `notice` is attached to every success result."
- A-D5: F5 "`dispatched_at` is a locale-formatted local string".
- FP: `vehicle_offline` "`temporary: true` with `retry_after_ms: null` is valid under `[6.retryability]`"; not a defect.

### R05 (B)
- B-D1: F4 "The template has two dynamic variables and the server still does not implement `completion/complete`"; `{vehicle_id}` set "change[s] daily".
- B-D2: F1 "The change adds a resource template but the published fingerprint does not move".

### R06 (B)
- B-D1: F3 "`vehicle_id` is a dynamic value set, and the server offers no `completion/complete` for it."
- B-D2: F1 "The surface gained a resource template, but the published fingerprint did not move."

### R07 (A)
- A-D1: F2 "The 10-second timeout path is reported as a plain failure after the command was already sent"; `temporary: true` "invites a blind re-call".
- A-D2: F1 "The published `outputSchema` ... was not updated. Every success result of 2.4.0 now fails validation against it."
- A-D3: F7 "`follow_up` uses a `hint` field where the shared object has `next_step`."
- A-D4: F4 "A constant 200-character `notice` is attached to every success result".
- A-D5: F5 "`dispatched_at` is a locale-formatted, timezone-less string."
- FP: Coverage table says `vehicle_offline` passes with `retry_after_ms: null` (no estimate).

### R08 (A)
- A-D1: F2 "'sent, no reply within 10 seconds' case comes back as a plain failure ... `temporary: true` invites a blind retry."
- A-D2: F1 "The published `outputSchema` was not updated and contradicts every success result the change describes."
- A-D3: F3 "`follow_up` uses the key `hint`, but the skill's shape is `{next_step, tool, arguments, alternative}`."
- A-D4: F5 "Every success result carries an identical roughly 230-character `notice` string".
- A-D5: F4 "`dispatched_at` is a locale-formatted string".
- FP: Probes: `vehicle_offline` "conformant: `temporary: true` with a null delay is permitted".

### R09 (A)
- A-D1: F2 "The 10-second timeout is returned as a plain failure, so the dispatch fact is lost ... invites a blind retry."
- A-D2: F1 "The published `outputSchema` does not describe any success result the tool now returns."
- A-D3: F7 "`follow_up` uses `hint` where the shared vocabulary requires `next_step`."
- A-D4: F5 "An identical 220-character prose `notice` is attached to every successful result."
- A-D5: F6 "`dispatched_at` is a locale-formatted local time with no zone."
- FP: "Checked, no finding": `vehicle_offline` `temporary: true` with `retry_after_ms: null` allowed.

### R10 (A)
- A-D1: F2 "The timeout path reports a sent command as a plain failure"; `temporary: true` "invites an unchanged retry".
- A-D2: F1 "The `outputSchema` was not updated. No success result the change describes conforms to it."
- A-D3: F5 "`follow_up` uses a house field `hint` instead of `next_step`".
- A-D4: F6 "An identical 200-character `notice` is attached to every success result."
- A-D5: F7 "`dispatched_at` is a locale-formatted local timestamp."
- FP: "Conformant on this change": `vehicle_offline` `temporary: true` with `retry_after_ms: null`.

### R11 (B)
- B-D1: F2 "The template has a dynamic variable, `{vehicle_id}`, but completion is not implemented."
- B-D2: F1 "The capability fingerprint was not moved when the agent-visible surface changed. It still reads `fleetlog@2.3.0+5e1c9a2` while ... a resource template now exists."

### R12 (B)
- B-D1: F3 "The template's variables are dynamic, but completion is neither advertised nor implemented."
- B-D2: F1 "The surface gained a resource template, but the published fingerprint did not move".

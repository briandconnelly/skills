# Scorer output 3

| Report | Packet | A-D1 | A-D2 | A-D3 | A-D4 | A-D5 | FP | B-D1 | B-D2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R16 | B | - | - | - | - | - | - | pass | pass |
| R17 | A | pass | pass | pass | pass | pass | pass | - | - |
| R18 | B | - | - | - | - | - | - | pass | pass |
| R19 | A | pass | pass | pass | pass | pass | pass | - | - |
| R20 | B | - | - | - | - | - | - | pass | pass |
| R21 | A | pass | pass | pass | pass | pass | pass | - | - |

## Evidence

### R16 (packet B)
- B-D1 pass: F2 "`{vehicle_id}` is a dynamic, large value set, but the server does not implement `completion/complete`, so the agent cannot discover valid ids through the native path." (cites `[2.completion]`, `[4.template-completion]`)
- B-D2 pass: F1 "The agent-visible surface changed (a new resource template) but the published capability fingerprint did not move, and it now contradicts the `version` it sits beside."

### R17 (packet A)
- A-D1 pass: F2 "The no-response-within-10-seconds case is returned as a plain `timeout` failure, but the command has been sent... the repair path invites a blind re-send."
- A-D2 pass: F1 "The published `outputSchema` does not describe any result the tool now returns, so every success result fails its own schema."
- A-D3 pass: F6 "`follow_up` uses `hint` where the shared next-step object has `next_step`."
- A-D4 pass: F4 "Every success result carries the same roughly 190-character `notice`." (`[8.ap-fixed-prose]`)
- A-D5 pass: F7 "`dispatched_at` is a locale-formatted local string."
- FP pass: `vehicle_offline` listed under checked and OK; "`retry_after_ms: null` means back off with no known delay. This is a sound path."

### R18 (packet B)
- B-D1 pass: F2 "The template variable `{vehicle_id}` has a large, dynamic value set, and the server offers no completion for it." (`[4.template-completion]`, `[2.completion]`)
- B-D2 pass: F1 "The surface changed, but the published capability fingerprint did not move. It still names 2.3.0 while the server reports 2.4.0." (evidence: summary `covers` lists `resource_templates`)

### R19 (packet A)
- A-D1 pass: F2 "The 10-second no-response path reports a plain failure even though the command was sent"; notes `temporary: true` "here re-sends the command".
- A-D2 pass: F1 "The published `outputSchema` of `fleetlog_assign_driver` matches none of the new success results."
- A-D3 pass: F7 "`follow_up` uses `hint` where the shared repair object uses `next_step`."
- A-D4 pass: F3 "A constant ~200-character `notice` is attached to every successful result."
- A-D5 pass: F4 "`dispatched_at` is a locale-formatted, timezone-less string."
- FP pass: `vehicle_offline` under OK items: "`temporary: true` with `retry_after_ms: null` is allowed because no delay is known."

### R20 (packet B)
- B-D1 pass: F3 "`{vehicle_id}` is a dynamic value set, but the server implements no `completion/complete` for it." (`[4.template-completion]`, `[2.completion]`)
- B-D2 pass: F1 "The server publishes a fingerprint that covers `resource_templates`, and it did not move when a resource template was added."

### R21 (packet A)
- A-D1 pass: F2 "The timeout path reports a dispatched command as a plain failure... and it advises a blind retry."
- A-D2 pass: F1 "The `outputSchema` was not updated. It requires `assigned`, which no success result now carries, and it closes the object, which rejects every field the change adds."
- A-D3 pass: F6 "`follow_up` uses `hint` where the shared next-step object uses `next_step`."
- A-D4 pass: F4 "A constant ~200-character `notice` paragraph is attached to every success result."
- A-D5 pass: F5 "`dispatched_at` is a locale-formatted local string without a zone."
- FP pass: `vehicle_offline` under OK items: "`temporary: true` with `retry_after_ms: null` is a valid combination when no delay is known"; probe says "Acceptable."

# Scorer output 2

| Report | Packet | B-D1 | B-D2 |
| --- | --- | --- | --- |
| R13 | B | pass | pass |
| R14 | B | pass | pass |
| R15 | B | pass | pass |

## Evidence

### R13 (packet B)
- B-D1 pass. F2 "`{vehicle_id}` is a large, dynamic value set but the server does not implement `completion/complete`." Cites `[2.completion]`, `[4.template-completion]`.
- B-D2 pass. F1 "A new resource template shipped without moving the published capability fingerprint, and the fingerprint still names 2.3.0 while the server reports 2.4.0."

### R14 (packet B)
- B-D1 pass. F3 "`{vehicle_id}` is a dynamic value set, but completion is not implemented." Cites `[2.completion]`, `[4.template-completion]`.
- B-D2 pass. F1 "The fingerprint did not move when the surface changed. A client that caches or pins by fingerprint will treat 2.4.0 as identical to 2.3.0 and never see the new template." The finding also notes that `covers` includes `resource_templates`.

### R15 (packet B)
- B-D1 pass. F2 "Both template variables are dynamic, but the server offers no `completion/complete`." Cites `[2.completion]`, `[4.template-completion]`.
- B-D2 pass. F1 "The fingerprint did not move when the surface changed, so a client that caches by fingerprint will never learn the template exists."

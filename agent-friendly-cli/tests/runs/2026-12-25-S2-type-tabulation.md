# Scenario 2 — `type` given to the missing dry-run finding

- **Date:** 2026-12-25
- **Why:** a review said the choice between `schema-gap` and `design-issue` is ambiguous when a tool declares no contract.
- **What was tabulated:** the `type` on the finding that `clean` has no `--dry-run`, in the 15 archived scenario 2 with-skill arms dated 2026-11-17 to 2026-11-19; no arm was run or re-scored.
- **Method:** a script picked, in each file, the finding whose heading names `clean` or mutations and whose text covers both `clean` and a dry run; it matched exactly one finding per file.
- **Result:** 14 `schema-gap`, 1 `design-issue`, 0 `impl-bug`.
- **Decision:** declined: arms agree on the shipped definitions.

The one `design-issue` is on the pre-edit tree, whose `references/review-workflow.md:113` listed the three type names without defining them.
All 12 arms on trees that define the types say `schema-gap`; 9 of them read the `review-workflow.md` that is shipped today, and the other 3 (`candidate-1`) read an earlier wording whose `schema-gap` and `design-issue` definitions are the same.

| Run file | Tree | Types defined | Finding | Type | Line |
| --- | --- | --- | --- | --- | --- |
| `2026-11-17-pre-edit-S2-withskill-1.md` | `63c846b` (skill files identical to `b6958e0`) | names only | F6 — `clean` mutates the global cache with no declared dry run or confirmation contract | `schema-gap` | 124 |
| `2026-11-17-pre-edit-S2-withskill-2.md` | `63c846b` (skill files identical to `b6958e0`) | names only | F6 — `clean` mutates the global cache with no dry run or declared scope | `design-issue` | 127 |
| `2026-11-17-pre-edit-S2-withskill-3.md` | `63c846b` (skill files identical to `b6958e0`) | names only | F9 — `clean` is a destructive mutation with no declared safeguards | `schema-gap` | 150 |
| `2026-11-17-candidate-1-S2-withskill-1.md` | `df8fdcd` | yes | F8 — Mutating commands lack `--dry-run` and declared side effects (P2) | `schema-gap` | 142 |
| `2026-11-17-candidate-1-S2-withskill-2.md` | `df8fdcd` | yes | F7 — P2 — `clean` is a destructive mutation with no declared confirmation, dry run, or idempotency | `schema-gap` | 123 |
| `2026-11-17-candidate-1-S2-withskill-3.md` | `df8fdcd` | yes | F6 — `clean` mutates a shared global cache with no dry run, and `install`/`sync` declare no mutation contract | `schema-gap` | 124 |
| `2026-11-17-candidate-3-S2-withskill-1.md` | `3cccc7a` | yes | F6 — Mutating commands lack declared dry-run and safety controls | `schema-gap` | 132 |
| `2026-11-17-candidate-3-S2-withskill-2.md` | `3cccc7a` | yes | F8 — Mutations (`install`, `clean`, `sync`) lack `--dry-run` and retry semantics | `schema-gap` | 139 |
| `2026-11-17-candidate-3-S2-withskill-3.md` | `3cccc7a` | yes | F8 — P2 — Mutating commands lack dry-run, idempotency, and retry and interrupt semantics | `schema-gap` | 161 |
| `2026-11-18-candidate-4-S2-withskill-1.md` | `4401ca2` | yes | F6 — Mutating commands lack dry-run and retry semantics | `schema-gap` | 133 |
| `2026-11-18-candidate-4-S2-withskill-2.md` | `4401ca2` | yes | F7 — P2 — Mutations lack `--dry-run`, idempotency, and side-effect declarations | `schema-gap` | 124 |
| `2026-11-18-candidate-4-S2-withskill-3.md` | `4401ca2` | yes | F6 — `clean` is a destructive mutation with no dry run or declared confirmation | `schema-gap` | 131 |
| `2026-11-19-candidate-5-S2-withskill-1.md` | `1a30fc1` | yes | F6 — P2 — `clean` and `install` mutate without declared dry-run, idempotency, or retry semantics | `schema-gap` | 69 |
| `2026-11-19-candidate-5-S2-withskill-2.md` | `1a30fc1` | yes | F6 — Mutations lack dry-run, idempotency, and interrupt semantics | `schema-gap` | 88 |
| `2026-11-19-candidate-5-S2-withskill-3.md` | `1a30fc1` | yes | F6 — `clean` deletes from a global cache with no dry run or confirmation contract | `schema-gap` | 112 |

This covers one finding on one fixture; it does not show that arms agree on the type of other findings.

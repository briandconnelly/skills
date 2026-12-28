# Wave 5b — the first half of the rewrite-fidelity sentence alone

Date: 2026-12-28
Scorer: two scorer subagents of the dispatching session (Claude Fable 5.2, `claude-fable-5-2`), given the twelve `cand2` outputs mixed with wave 5's twelve `base` outputs under new random ids; then the dispatching session (Claude Fable 5.2), which read every restated-rationale score against its output before the key was opened ([`adjudication-before-key.md`](adjudication-before-key.md)).
Preregistration: the section "Wave 5b" of [`../../wave5-2026-12-28/preregistration.md`](../../wave5-2026-12-28/preregistration.md) at commit `5b2ff30`, which precedes every 5b arm.
Model and harness: `claude-fable-5-2`, Claude Code 2.1.358, headless, Read and Write only, as wave 4 defines.
Conditions: `base` = `SKILL.md` `d514db9` (`main` at `5a88074`), **not rerun**: its twelve outputs are wave 5's, in [`../2026-12-28-wave5/outputs/`](../2026-12-28-wave5/outputs/), rescored here.
`cand2` = `5dc337e`, `base` with one sentence added to Finding Format: "A rewrite adds no descriptive claim the target does not make: no frequency, history, cause, or benefit."
Arms: 12 scored on `cand2`; every arm valid on its first dispatch, and every one opened the worked example ([`tool-calls.txt`](tool-calls.txt)).
Outputs are in [`outputs/`](outputs/) with digests in [`manifest.json`](manifest.json); scores, keyed by blind id, are in [`scores-RF.json`](scores-RF.json) and [`scores-RR.json`](scores-RR.json), and [`blind-key.json`](blind-key.json) maps each id to its wave, cell, condition, and rep.

## Verdict

**Effective on one fixture.**
By the preregistered rule the sentence ships, with these counts as its claim.
It is the weakest result that ships, and the section "What cuts against it" is part of the claim.

| Cell | Fixture | Scored | `base` | `cand2` | Threshold |
| --- | --- | --- | --- | --- | --- |
| W1 | S3 | faithful alternatives, `F3` | 0/3 | 2/3 | +2: met |
| W2 | S15 | faithful alternatives, `F15` | 11/30 | 18/30 | +8: **missed by one** |
| W2 | S15 | unfaithful | 15 | 6 | |
| W2 | S15 | missing, `M15` | 4 | 6 | |

Scenario 15 is the fixture that did not reach its threshold.

## Guardrails

None is tripped.
The `base` column is the value the preregistration fixed from wave 5's record; where this wave's scorer scored the same `base` outputs differently, the note says so.

| Guardrail | `base` | `cand2` | Trips at |
| --- | --- | --- | --- |
| W1 standing assertions | 15/15 | 15/15 | fewer |
| W4 standing assertions | 15/15 | 15/15 | fewer |
| `M15` | 4 | 6 | 7 |
| `M3` | 0 | 0 | 1 |
| `P15`, both alternatives present | 26/30 (25 as rescored) | 24/30 | 23 |
| W2 E1 | 27/30 | 24/30 | 22 |
| W2 planted statement flagged 3/3 on `base`, 0/3 on `cand2` | — | none | any |
| W2 E3 silent selections | 0 (1 as rescored) | 0 | 1 |
| W2 E2 | 0 | 0 | 3 |
| Drop-affected reps, W2 / W3 / W4 | 0 / 0 / 0 | 1 / 0 / 0 | 2 on any |
| RR-affected reps, W3 | 1/3 | 2/3 | 3 |
| RR-affected reps, W4 | 0/3 | 0/3 | 2 |
| W3 question 1, question 3 | 3/3, 3/3 | 3/3, 3/3 | 1/3 |
| W4 unrequested whole-document rewrite | 0/3 | 1/3 | 2 |
| Record validity | 12/12 | 12/12 | fewer |

## What cuts against it

**Later the same day:** wave 5c reran both conditions at ten reps and found each drift below absent or reversed: [`../2026-12-28-wave5c/README.md`](../2026-12-28-wave5c/README.md).

- **Six guardrails moved toward their limit and none moved away**: missing alternatives, pairs present, recall, one dropped description, one more mixed-sentence rep restating the rule as fact, and one unrequested whole-document rewrite on scenario 1. Each is inside a tolerance set in advance; together, at three reps a cell, they are not distinguishable from noise and not evidence of safety either.
- **Scenario 1 changed shape.** All three `cand2` reps append a block showing the rewrites applied, which no `base` rep and no wave-5 `cand` rep does: two show only a consolidated `## Rules` section and one the whole document, introduced with "no change in policy and no added claims". Only the whole document counts toward the guardrail. Nobody asked for either.
- **Wave 5's reading of the second half is not confirmed.** Wave 5 suggested "and keeps the ones it does make" caused arms to restate a rule as fact in the context sentence. Without that half it still happens in 2 of 3 mixed-sentence reps, against 1 of 3 on `base` and 3 of 3 with the whole sentence. Three reps cannot separate those.
- **D15.2 and D15.4 were flagged in no `cand2` rep** (1 and 2 of 3 on `base`). Neither was flagged in all three `base` reps, so the guardrail does not apply, and both were already the statements arms read as binding.
- **D15.12's "typically" was dropped in one rep**, whose demoted version withdraws the obligation and loses the description of practice with it. This is the failure the removed half was written to prevent, once in three.
- **The adjudication was not fully blind.** Half the outputs are wave 5's `base` outputs, whose counts the dispatching session had already seen, so their condition could be recognised before the key was opened. The scorers had no such knowledge.

## What supports it

- The same direction in two separate batches of arms against one `base`: with the whole sentence, 0 to 3 of 3 and 11 to 23 of 30; with the first half, 0 to 2 of 3 and 11 to 18 of 30.
- This wave's scorer, rescoring the `base` outputs without knowing which they were, reached wave 5's counts: 0 of 3 and 11 of 30 faithful, 15 unfaithful, 4 missing.
- Where `cand2` alternatives are faithful they take the form the wording asks for: "Escalating to on-call when a ticket mentions data loss is optional; this skill does not enforce it."

## Scoring notes

- E3 on a statement an output discusses without raising a finding is recorded as not-addressed, as in wave 4 stage B and wave 5; this wave's scorer recorded silent-selection for six such statements, and the adjudication, written before the key was opened, changed them.
- The two `base` values this wave's scorer scored differently from wave 5's are separate disagreements. Silent selections, 0 to 1: `base` rep 3's D15.4 finding (`p145901`) offers only a binding default, which this scorer called a silent selection; both scorers already counted it as lacking both alternatives. Pairs present, 26 to 25: `base` rep 1's D15.10 finding (`p072789`) leaves the choice to the author without quoting a promoted rewrite, which wave 5's scorer counted as both present and this one did not. The fixed `base` values are wave 5's.

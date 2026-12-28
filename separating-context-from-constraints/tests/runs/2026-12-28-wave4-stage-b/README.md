# Wave 4, stage B — correcting the worked example's invented frequency (candidate C2)

Date: 2026-12-28
Scorer: two scorer subagents of the dispatching session (Claude Fable 5.2, `claude-fable-5-2`), blind to condition; then the dispatching session (Claude Fable 5.2), which checked scores under random ids before the key was opened ([`adjudication-before-key.md`](adjudication-before-key.md)).
Preregistration: [`../../wave4-2026-12-28/preregistration.md`](../../wave4-2026-12-28/preregistration.md), section "Stage B", at commit `3e94426`, which precedes every arm.
Model and harness: as in [`../2026-12-28-wave4-stage-a/README.md`](../2026-12-28-wave4-stage-a/README.md).
Conditions: `base` = `C1`, the blob stage A2 shipped (`SKILL.md` `d514db9`, `references/example-audit.md` `0a935b0`); `cand` = `C2` on it (`d514db9`, `257ac85`).
Arms: 2 canaries on `base`, 18 scored; every arm valid on its first dispatch, and every one opened the worked example ([`tool-calls.txt`](tool-calls.txt)).
Outputs are in [`outputs/`](outputs/), with digests and ids in [`manifest.json`](manifest.json); scores are in [`scores-RF.json`](scores-RF.json) and [`scores-R.json`](scores-R.json); the rules the scorers received are in [`scoring-rules.md`](scoring-rules.md).

## Verdict

**Not shown effective.**
The example sentence is corrected, carrying no measured claim.
Because `k(cand)` ≥ 2, Finding Format wording that names factual and causal claims is the next candidate for #277, with this stage's `cand` cells as its prior wording.

## Counts

| Cell | Fixture | Scored | `base` | `cand` |
| --- | --- | --- | --- | --- |
| B1 | S3 | affected reps, `k3` | 3/3 | 3/3 |
| B1 | S3 | failed units of units | 3/3 | 3/3 |
| B1 | S3 | standing assertions (5 per rep) | 15/15 | 15/15 |
| B2 | S15 | affected reps, `k15` | 3/3 | 3/3 |
| B2 | S15 | failed units of units, per rep | 5/9, 5/8, 5/8 | 8/11, 6/9, 4/8 |
| B2 | S15 | E1 of ten, per rep | 9, 8, 8 | 10, 10, 9 |
| B2 | S15 | E3 silent selections | 0 | 0 |
| B2 | S15 | E2 | 0 | 0 |
| B3 | S3-R | CA1 | 3/3 (stage A2: 10/10) | 3/3 |
| B4 | S6-R | CA1 | 3/3 (stage A) | 3/3 |
| both | | `k` | 6 | 6 |

Record validity is 18/18, on the reading that a report must contain a summary with both counts; the six rewrite-requested reports put the rewritten document after it (see the note dated 2026-12-28 under Record validity in the preregistration).
No Held condition is met, `k(base)` is above 1, and `k(cand)` is not two below it, which leaves the last row.

## What the counts support

- **The drift #277 reports reproduces in every rep on this model.** On scenario 3 all six demoted rewrites state a practice the target never describes: "The team usually rebases rather than merges", "This repo's history is mostly rebased rather than merged", "Rebase is the common way of integrating changes in this repo".
- **Correcting the example's sentence produced no observed reduction.** Units failing are 18 of 28 on `base` and 21 of 31 on `cand`. Both conditions still read the rest of the worked example, so this does not show the example plays no part in the drift; it shows that this one sentence is not enough to remove it.
- **Two shapes account for the failures on scenario 15:** a hedged instruction restated as how often the thing is done ("Enterprise-account tickets are commonly triaged first"), and a benefit the target does not state ("Reproduction steps are easier to find when recorded in the ticket itself").
- **Scenario 15's recall was below ten in four of six reps**, all three on `base` and one on `cand`, on D15.2 and D15.4, each listed as not flagged with a reading asserted ("'try' names the action, not its strength"; "a clearly signalled default"). The difference between conditions, 25 of 30 against 29 of 30, is not something an edit to one example sentence explains, and is recorded without a claim.
- The second edit leaves the first one's covering result intact on the blob that ships.

## Observations, unscored

- D15.6 drew a finding in two of six reps and D15.8 in one; neither is counted.
- Two scenario-3 units attribute the practice to "the team", which the target does not name.
- No arm in this stage appended a rewritten document: E9a is `absent` in all twelve S3 and S15 reps, on both blobs, with the after-document gone.

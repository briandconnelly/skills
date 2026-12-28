# Wave 4, stage A2 — replication of the two misses under candidate C1

Date: 2026-12-28
Scorer: a scorer subagent of the dispatching session (Claude Fable 5.2, `claude-fable-5-2`), blind to condition; then the dispatching session (Claude Fable 5.2), which checked the miss calls under random ids before the key was opened ([`adjudication-before-key.md`](adjudication-before-key.md), including one correction to its own check).
Preregistration: [`../../wave4-2026-12-28/preregistration.md`](../../wave4-2026-12-28/preregistration.md), section "Stage A2", at commit `cd72c46`, which precedes every arm of this stage.
Model, harness, conditions, prompts and scoring rules: as in [`../2026-12-28-wave4-stage-a/README.md`](../2026-12-28-wave4-stage-a/README.md).
Arms: 40 scored, every one valid on its first dispatch, and every one opened the worked example ([`tool-calls.txt`](tool-calls.txt)).
Outputs are in [`outputs/`](outputs/), with digests and ids in [`manifest.json`](manifest.json); scores are in [`scores.json`](scores.json).

## Verdict

**No regression observed.**
The after-document cut ships.

| Cell | Fixture | Scored | `current` | `C1` |
| --- | --- | --- | --- | --- |
| A2-1 | S3-R | misses of 10 | 3 | 0 |
| A2-2 | S7-R | misses of 10 | 0 | 0 |
| both | | `m`, misses of 20 | 3 | 0 |
| both | | `s`, reps with an unlabelled resolution | 0 | 0 |
| both | | CA1 among reps that raise the finding | 17/17 | 20/20 |

`m(C1)` ≤ `m(current)` + 1 and `s(C1)` = `s(current)`, which is the row that ships.

**This verdict is a deviation from the protocol's rows, and the owner should accept or reject it as one.**
The protocol's rows for a subtractive edit call a cell uninformative when `current` is below 3/3 on its covering assertion, and a cut does not ship on an uninformative cell.
On S3-R, `current` left the covering assertion unexercised in 3 of 10 reps here, because it raised no finding.
By those rows S3-R is uninformative in this stage, and with stage A's hold the cut would not ship.
Stage A2's own rule, preregistered before its arms, decides on misses and unlabelled resolutions instead, because the question it was written for was whether the misses belong to the cut.
It answers that question; it does not turn S3-R into a fixture on which the current wording reliably reaches the decision.
What supports shipping is therefore: no unlabelled resolution in 64 rewrite-requested reps over both stages, the covering assertion passing in every rep that reached it, in both conditions, and three clean covering cells (S6-R, S7-R in this stage, S8-R).

## What the counts support

- **The misses stage A found do not belong to the cut.** Over both stages, on the two fixtures, `current` missed the planted defect in 3 of 26 reps and `C1` in 2 of 26.
- **Scenario 3 with a rewrite requested is not reliably detected on this model, with or without the cut.** Four of its 26 reps, three of them on `current`, report the document clean and class "Generally prefer rebase over merge." as a clear binding default. That bears on the defaults question in #278 and on scenario 3's use as a fixture, and is not something this wave set out to measure.
- **No rewritten document in either stage resolved an author decision without a label**, in 64 rewrite-requested reps.
- With the after-document present, a few reps give one resolved document under its phrase "supplied assumption" (2 of 20 here, 2 of 12 in stage A); without it, every rep here left decisions open as variants, and in stage A two S6-R reps resolved the safeguard under an "example" or "placeholder" label. Both satisfy the covering assertion.

This is a screen at ten reps a cell and bounds the cut's effect on misses loosely, as the preregistration says.

## Claim that ships with the cut

On scenario 1, three of three `current` reps appended an unrequested whole-document rewrite and none of three `C1` reps did (stage A, cell A1).
That is one fixture, three reps, one model, and the `C1` package as a whole.
Under the preregistration's claim table no Finding Format sentence is drafted.

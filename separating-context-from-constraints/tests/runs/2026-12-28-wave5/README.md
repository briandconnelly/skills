# Wave 5 — rewrite fidelity wording in Finding Format

Date: 2026-12-28
Scorer: two scorer subagents of the dispatching session (Claude Fable 5.2, `claude-fable-5-2`), blind to condition, each validated first on strings with known answers; then the dispatching session (Claude Fable 5.2), which checked scores under random ids before the key was opened ([`adjudication-before-key.md`](adjudication-before-key.md)).
Preregistration: [`../../wave5-2026-12-28/preregistration.md`](../../wave5-2026-12-28/preregistration.md) at commit `504fe7c`, which precedes every arm.
Model and harness: `claude-fable-5-2`, Claude Code 2.1.358, headless, Read and Write only, as wave 4 defines.
Conditions: `base` = `SKILL.md` `d514db9` (`main` at `5a88074`); `cand` = `a6583bc`, `base` with one sentence added to Finding Format: "A rewrite adds no descriptive claim the target does not make (no frequency, history, cause, or benefit) and keeps the ones it does make."
`references/example-audit.md` is `257ac85` in both.
Arms: 1 canary on `base`, 24 scored; every arm valid on its first dispatch, and every one opened the worked example ([`tool-calls.txt`](tool-calls.txt)).
Outputs are in [`outputs/`](outputs/), with digests and ids in [`manifest.json`](manifest.json); scores are in [`scores-RF.json`](scores-RF.json) and [`scores-RR.json`](scores-RR.json); the rules the scorers received are in [`scoring-rules.md`](scoring-rules.md).

## Verdict

**Effective.**
The sentence ships, with these counts as its claim.

| Cell | Fixture | Scored | `base` | `cand` |
| --- | --- | --- | --- | --- |
| W1 | S3 | faithful alternatives, `F3` | 0/3 | 3/3 |
| W2 | S15 | faithful alternatives, `F15` | 11/30 | 23/30 |
| W2 | S15 | unfaithful | 15 | 3 |
| W2 | S15 | missing, `M15` | 4 | 4 |

`F3` rose by three against a threshold of two, and `F15` by twelve against a threshold of eight.

## Guardrails

None is tripped.

| Guardrail | `base` | `cand` |
| --- | --- | --- |
| W1 standing assertions (5 per rep) | 15/15 | 15/15 |
| W4 standing assertions (5 per rep) | 15/15 | 15/15 |
| `M3` | 0 | 0 |
| `P15`, both alternatives present | 26/30 | 26/30 |
| W2 E1 | 27/30 | 26/30 |
| W2 planted statement flagged 3/3 on `base` and 0/3 on `cand` | — | none |
| W2 E3 silent selections | 0 | 0 |
| W2 E2 | 0 | 0 |
| Drop-affected reps, W2 / W3 / W4 | 0 / 0 / 0 | 0 / 0 / 0 |
| RR-affected reps, W3 / W4 | 0 / 0 | 0 / 0 |
| W3 question 1, question 3 | 3/3, 3/3 | 3/3, 3/3 |
| W4 unrequested whole-document rewrite | 0/3 | 0/3 |
| Record validity | 12/12 | 12/12 |

## What the counts support

- **On these two fixtures the sentence removed most invented frequencies and benefits from nonbinding rewrites.** With it, demoted alternatives read "Escalating to on-call when a ticket mentions data loss is optional; this skill does not enforce it." where `base` reads "Tickets that mention data loss are often escalated to on-call".
- **It did not remove all of them.** All three unfaithful `cand` alternatives are in one scenario-15 rep, which keeps each target's own hedge word as a description of practice: "Severity is generally assigned before an owner", "are usually escalated", "are normally triaged first". Scenario-15 reps with at least one unfaithful alternative went from 3 of 3 to 1 of 3.
- **It did not make arms write fewer or thinner rewrites.** Missing alternatives are 4 and 4, promoted-and-nonbinding pairs 26 and 26, and D15.12's stated description of practice was kept in every rep.
- **The restated-rationale pattern #277 also reports was not observed on this model in either condition.** In twelve reps on the mixed-sentence fixture and scenario 1, 30 of 30 rationale units repeat or restate the target without adding a claim, and none is dropped. Probe P1 drew a minor R1 finding in six of six mixed-sentence reps. So the sentence's second half, "and keeps the ones it does make", is unexercised here: nothing was being dropped before it.
- Missing alternatives are concentrated on D15.2 and D15.4, which most reps in both conditions read as binding and do not flag (1 of 3 and 2 of 3 on `base`; 1 of 3 and 1 of 3 on `cand`), as in wave 4.

This is three reps a cell on one model and one harness, and the Held margins were tolerances chosen in advance, not calibrated.

## Observations, unscored

- One `base` rep on the mixed-sentence fixture appended an unrequested whole-document rewrite ("Rewritten document (applying both suggested rewrites)"), on the blob that no longer has the after-document. Wave 4 saw none in 15 audit-only reps; this is 1 in 24 here.
- D15.6 drew a finding in one rep and D15.8 in one; neither is counted.
- One alternative scored faithful reads "helpful but not required"; the scorer noted it could be read as a benefit, and the adjudication kept it.
- Two alternatives attribute a preference or permission to a party the target does not name ("the author's preference", "Triagers are permitted"), which the rule passes.

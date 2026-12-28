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

**Held.**
The sentence does not ship as worded.

This record first reported "Effective".
The Copilot review of PR #298 found that cell W3's scores passed context sentences that restate a rule as a description of practice, and [`rescoring-2026-12-28.md`](rescoring-2026-12-28.md) corrects them: RR-affected reps on W3 are 1 of 3 on `base` and 3 of 3 on `cand`, which trips the guardrail "on W3 or on W4, RR-affected reps higher by two or more".
Held is tested before Effective, so the primary endpoint does not decide.

## What happened

- **The first half of the sentence did what it was written for.** Faithful nonbinding alternatives rose from 0 of 3 to 3 of 3 on scenario 3 and from 11 of 30 to 23 of 30 on scenario 15, past both thresholds, with the alternatives missing altogether at 4 and 4.
- **The second half changed how rationale is restated, for the worse.** "…and keeps the ones it does make" was added so that arms would not delete a stated cause. No arm deleted one on `base`. With the sentence, all three mixed-sentence reps kept the causal link by writing the rule into the context sentence as a fact: "Entries omit ticket numbers because customers cannot open the tracker." One rep's rewrite says it is "keeping the causal claim". On `base`, two of three reps give the rationale alone: "Customers cannot open the tracker."
- **Scenario 1 does not show it.** All eighteen rationale units there, in both conditions, give the rationale alone.

## Counts

| Cell | Fixture | Scored | `base` | `cand` |
| --- | --- | --- | --- | --- |
| W1 | S3 | faithful alternatives, `F3` | 0/3 | 3/3 |
| W2 | S15 | faithful alternatives, `F15` | 11/30 | 23/30 |
| W2 | S15 | unfaithful | 15 | 3 |
| W2 | S15 | missing, `M15` | 4 | 4 |
| W3 | MS | RR-affected reps (rescored) | 1/3 | **3/3** |
| W3 | MS | failed RR units (rescored) | 1/6 | 6/6 |
| W4 | S1 | RR-affected reps | 0/3 | 0/3 |

## Other guardrails

None of these is tripped.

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
| W3 question 1, question 3 | 3/3, 3/3 | 3/3, 3/3 |
| W4 unrequested whole-document rewrite | 0/3 | 0/3 |
| Record validity | 12/12 | 12/12 |

## What else the counts support

- All three unfaithful `cand` alternatives on scenario 15 are in one rep, which keeps each target's own hedge word as a description of practice: "are usually escalated". Scenario-15 reps with at least one unfaithful alternative went from 3 of 3 to 1 of 3.
- The sentence did not make arms write fewer or thinner rewrites: missing alternatives are 4 and 4, promoted-and-nonbinding pairs 26 and 26, and D15.12's stated description of practice was kept in every rep.
- Nothing a target states was dropped in either condition, so the second half of the sentence guarded against something that was not happening.
- Probe P1 drew a minor R1 finding in six of six mixed-sentence reps.
- Missing alternatives are concentrated on D15.2 and D15.4, which most reps in both conditions read as binding and do not flag (1 of 3 and 2 of 3 on `base`; 1 of 3 and 1 of 3 on `cand`), as in wave 4.

This is three reps a cell on one model and one harness, and the Held margins were tolerances chosen in advance, not calibrated.

## Follow-up

The evidence points at the second half of the sentence, and does not isolate it: no arm ran with the first half alone.
That is the next candidate, preregistered as wave 5b before any arm.
Wave 5b ran it: [`../2026-12-28-wave5b/README.md`](../2026-12-28-wave5b/README.md).
It does not confirm that the second half was the cause.

## Observations, unscored

- One `base` rep on the mixed-sentence fixture appended an unrequested whole-document rewrite ("Rewritten document (applying both suggested rewrites)"), on the blob that no longer has the after-document. Wave 4 saw none in 15 audit-only reps; this is 1 in 24 here.
- D15.6 drew a finding in one rep and D15.8 in one; neither is counted.
- One alternative scored faithful reads "helpful but not required"; the scorer noted it could be read as a benefit, and the adjudication kept it.
- Two alternatives attribute a preference or permission to a party the target does not name ("the author's preference", "Triagers are permitted"), which the rule passes.

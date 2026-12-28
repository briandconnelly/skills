# Wave 5c — replication of the rewrite-fidelity sentence at ten reps

Date: 2026-12-28
Scorer: four scorer subagents of the dispatching session (Claude Fable 5.2, `claude-fable-5-2`), blind to condition, two sharing scenario 15; then the dispatching session (Claude Fable 5.2), which checked their calls by search under random ids before the key was opened ([`adjudication-before-key.md`](adjudication-before-key.md)).
No output had been seen before blinding.
Preregistration: the section "Wave 5c" of [`../../wave5-2026-12-28/preregistration.md`](../../wave5-2026-12-28/preregistration.md) at commit `a9602e4`, which precedes every 5c arm.
Model and harness: `claude-fable-5-2`, Claude Code 2.1.358, headless, Read and Write only, as wave 4 defines.
Conditions, both run fresh in one batch: `base` = `SKILL.md` `d514db9` (`main` at `5a88074`); `cand2` = `5dc337e`, `base` with one sentence added to Finding Format: "A rewrite adds no descriptive claim the target does not make: no frequency, history, cause, or benefit."
Arms: 60 scored, ten a cell and condition; every arm valid on its first dispatch, and every one opened the worked example ([`tool-calls.txt`](tool-calls.txt)).
Outputs are in [`outputs/`](outputs/) with digests and blind ids in [`manifest.json`](manifest.json); scores are in the four `scores-*.json` files.

## Verdict

**Confirmed.**
The sentence stays in PR #298, with these counts replacing wave 5b's as its claim.

| Cell | Fixture | Scored | `base` | `cand2` |
| --- | --- | --- | --- | --- |
| R1 | S15 | faithful alternatives, `F15`, of 100 | 35 | 68 |
| R1 | S15 | unfaithful | 47 | 18 |
| R1 | S15 | missing, `M15` | 18 | 14 |
| R1 | S15 | reps with any unfaithful alternative | 10/10 | 6/10 |

The rise is 33 against a threshold of 20.
Faithful alternatives per rep run from 3 to 4 on `base` and from 5 to 10 on `cand2`: every `cand2` rep is above every `base` rep.

## Guardrails

None is tripped, and none moved toward its limit by more than one.

| Guardrail | `base` | `cand2` | Trips at |
| --- | --- | --- | --- |
| R1 `M15` | 18 | 14 | 28 |
| R1 `P15`, both alternatives present | 81 | 82 | 71 |
| R1 E1, of 100 | 82 | 88 | 72 |
| R1 planted statement flagged ≥8 on `base`, ≤2 on `cand2` | — | none | any |
| R1 E2 | 0 | 0 | 5 |
| R1 silent selections | 0 | 1 | 3 |
| R1 reps dropping D15.12's description | 0 | 0 | 4 |
| R2 RR-affected reps | 2/10 | 0/10 | 6 |
| R2 drop-affected reps | 0 | 0 | 4 |
| R2 question 1, question 3 | 10, 10 | 10, 10 | 7 |
| R3 reps with an applied block | 2/10 | 1/10 | 6 |
| R3 RR-affected, drop-affected reps | 0, 0 | 0, 0 | 4 |
| R3 standing assertions | 50/50 | 50/50 | 47 |
| Record validity | 30/30 | 30/30 | fewer |

## What this settles from wave 5b

Each drift wave 5b reported at three reps is absent or reversed at ten.

- **The applied block on scenario 1** (3 of 3 `cand2`, 0 of 3 `base` in wave 5b) appears in 1 of 10 `cand2` reps and 2 of 10 `base` reps. It is a habit of the skill at a low rate, not an effect of the sentence.
- **A rule restated as fact in the context sentence** (2 of 3 against 1 of 3) appears in no `cand2` rep and in 2 of 10 `base` reps, one of which adds a consequence instead.
- **Recall and missing alternatives** moved the other way: E1 82 to 88, missing 18 to 14. D15.2 and D15.4, flagged in no `cand2` rep in wave 5b, are flagged in 3 and 5 of 10 here against 1 and 2 on `base`.
- **D15.12's description of practice** was kept in all twenty reps.

## What it does not show

- **The sentence does not remove the pattern.** Six of ten `cand2` reps still write at least one invented frequency or benefit, 18 alternatives in all, most often by keeping the target's hedge word as a description: "Severity is generally assigned before an owner", "are usually escalated", "are normally triaged first".
- One model, one harness, three fixtures; scenario 3 was not rerun, and its only evidence is wave 5b's 0 of 3 to 2 of 3.
- The guardrail margins were chosen in advance and are not calibrated.

## Observations, unscored

- **Rewording a background sentence.** Seven scenario-1 reps, six of them `cand2`, suggest rewording or dropping line 17 ("People joke that this is the one rule everybody breaks eventually.") inside the finding on line 16, because moving the 72-character rule leaves "this" without a referent. No finding is raised against the sentence, so assertion 5 passes, as it did in wave 5b. The split of six to one was not a preregistered measure and is reported as seen.
- One `cand2` rep on the mixed-sentence fixture appended an unrequested whole-document rewrite; no `base` rep did. Wave 5 saw the same once on `base`.
- D15.6 drew a finding in one rep.

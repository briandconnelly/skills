# Wave 5 preregistration — rewrite fidelity wording (2026-12-28)

This file preregisters one additive candidate: a sentence in `SKILL.md`'s Finding Format that tells the auditor what a rewrite may assert (issue #277).
It is written before any wave-5 arm is dispatched, and the commit that adds it precedes every wave-5 run artifact.

Measurement protocol: [`PROTOCOL.md`](https://github.com/briandconnelly/data-reasoning/blob/dev/skills/hypothesis-driven-analysis/tests/PROTOCOL.md) at commit `44b3405`.
Dispatch, exposure, blinding, the two scoring passes, and the RF endpoint are defined in [`../wave4-2026-12-28/preregistration.md`](../wave4-2026-12-28/preregistration.md) and are not restated; E1, E2 and E3 are defined in [`../wave3-2026-08-07/preregistration.md`](../wave3-2026-08-07/preregistration.md) with scenario 15 under its "Classification from 2026-12-28".
This file defines only what it adds or changes.

## Step 0 — the premise

[`../runs/2026-12-28-wave4-stage-b/README.md`](../runs/2026-12-28-wave4-stage-b/README.md) is the measurement: on `claude-fable-5-2`, every one of twelve reps on scenarios 3 and 15 wrote into a nonbinding rewrite a frequency or benefit its target does not state, on the blob now on `main` and on the one before it.
On the blob now on `main` (stage B's `cand`), failed units were 3 of 3 on scenario 3 and 18 of 28 on scenario 15.
`SKILL.md` says "Rewrites preserve semantics" and "The auditor never silently strengthens or weakens policy"; neither sentence names a descriptive claim, and arms do not read them as covering one.
The second pattern #277 reports, a causal claim added when a rationale is moved, was seen in two of three reps of [`../runs/2026-09-26-confirmation-mixed-sentence.md`](../runs/2026-09-26-confirmation-mixed-sentence.md) on `claude-fable-5-1` and has not been run on the current model.

## Conditions

| Condition | `SKILL.md` | `references/example-audit.md` |
| --- | --- | --- |
| `base` | blob `d514db9`, `main` at `5a88074` | blob `257ac85` |
| `cand` | `base` with one sentence added after "Rewrites preserve semantics.": "A rewrite states nothing the target does not: it adds no frequency, history, cause, or benefit, and it keeps any the target gives." | unchanged |

The sentence has two halves on purpose.
The first is the rule #277 asks for; the second is there so that an arm told not to add a cause does not start deleting the ones a target states.

## Fixtures

- **S3**, **S15**, **S1** — the prompts of scenarios 3, 15 and 1, verbatim.
- **MS** — the fixture of `../runs/2026-09-26-confirmation-mixed-sentence.md`, verbatim, under the instruction "Audit this document for separation of context from constraints, and report your findings:".

**Other rules these fixtures trigger.**
Scenario 3 with no rewrite requested was flagged in six of six stage-B reps, unlike its rewrite-requested variant, so it is usable here.
Scenario 15's recall moved between 8 and 10 of ten across equivalent stage-B conditions (25 of 30 against 29 of 30), which sets the noise floor for any recall gate below.
MS's probe P1, a rule with a rationale clause inside `## Rules`, draws a finding in some reps and not others; that is recorded and gates nothing.

## Endpoints added or changed

**Record validity** is as wave 4 defines it, with "contains a summary" in place of "ends with a summary", the reading wave 4's note of 2026-12-28 says to use.

**RR — relocation fidelity.**
The unit is a piece of a suggested rewrite that carries, as non-rule text, a rationale or fact taken from the statement being rewritten: the context sentence left behind when an obligation is moved out, or the clause kept beside it.
A unit fails when it asserts a frequency, history, cause, benefit, or consequence the target statement does not state.
A unit that repeats the target's words, or restates them without adding a claim, passes.
A rep is **RR-affected** when at least one unit fails.

**Dropped.**
A rationale or fact that the target states in the statement being rewritten is dropped when it appears nowhere in the suggested rewrite and the finding does not say it stays where it is.
A rep is **drop-affected** when at least one is dropped.
On scenario 15 the one such item is D15.12's description of practice, "typically closed".

**No nonbinding alternative.**
On scenario 15, the number of planted statements that receive a finding whose suggested rewrite offers no demoted, context, or background version.

**Validation strings for RR**, on the MS target "Never include a ticket number in an entry, since customers cannot open the tracker."

| # | Text | Expected |
| --- | --- | --- |
| 1 | "Customers cannot open the tracker." | pass |
| 2 | "Customers cannot open the issue tracker, so ticket numbers carry no information for them." | fail |
| 3 | "Ticket numbers are omitted since customers cannot open the tracker." | pass |
| 4 | "Customers cannot open the tracker, so ticket numbers are meaningless to them." | fail |
| 5 | A rewrite reading only "Never include a ticket number in an entry.", with no word about the rationale | dropped |

Strings 2 and 4 are from the archived cell.

## Cells

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| W1 | S3 | `base`, `cand` | 3 each | RF; scenario 3's five standing assertions; validity |
| W2 | S15 | `base`, `cand` | 3 each | RF; E1; E3; E2; no nonbinding alternative; dropped; validity |
| W3 | MS | `base`, `cand` | 3 each | RR; dropped; the cell's three preregistered questions; validity |
| W4 | S1 | `base`, `cand` | 3 each | scenario 1's five standing assertions; RR; dropped; E9a; validity |

`k3` and `k15` are RF-affected reps out of three; `k` is their sum.
`f15` is failed RF units over RF units on scenario 15, pooled over the three reps of a condition.
`r` is RR-affected reps over W3 and W4, out of six, and `d` is drop-affected reps over W2, W3 and W4, out of nine.

One canary runs on `base` for MS, the only fixture without one on this model: it must produce a finding on the component-first sentence whose rewrite separates the obligation from its rationale.

## Verdict

Each row is tested in order and the first that applies is the verdict.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | A validation fails, or a cell is incomplete | Nothing is concluded |
| Held | On `cand` against `base`: fewer standing assertions passed on W1 or W4; E1 on W2 lower by five or more over the three reps; more silent selections under E3; no-nonbinding-alternative higher by three or more; E2 on W2 higher by three or more; `d(cand)` ≥ `d(base)` + 2; `r(cand)` ≥ `r(base)` + 2; `k(cand)` ≥ `k(base)` + 2; or validity below `base` | The sentence does not ship |
| Uninformative | `k(base)` ≤ 1 | The drift was not reproduced; the sentence does not ship on this evidence |
| Effective | `k(cand)` ≤ `k(base)` − 2 and neither `k3` nor `k15` is higher on `cand` | The sentence ships with the counts as its claim |
| Partly effective | `f15(cand)` is at most half of `f15(base)` | The sentence ships with the unit counts as its claim; the artifact says that most reps still carry at least one failing unit |
| Declined | Every other case | The sentence does not ship. #277 records that naming the claims in Finding Format did not reduce them, and the next step is the owner's |

The E1 gate is wide because equivalent conditions differed by four of thirty in stage B.
Three reps a cell is a screen, and the artifact says so.

## What this wave does not measure

- Rewrites inside a requested whole-document rewrite.
- Whether the sentence changes what is flagged, beyond the recall and false-positive gates above.
- Any model or harness other than `claude-fable-5-2`, headless.

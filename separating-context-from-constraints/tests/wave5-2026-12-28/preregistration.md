# Wave 5 preregistration — rewrite fidelity wording (2026-12-28)

This file preregisters one additive candidate: a sentence in `SKILL.md`'s Finding Format that tells the auditor what a rewrite may assert (issue #277).
It is written before any wave-5 arm is dispatched, and the commit that adds it precedes every wave-5 run artifact.
It was revised once before dispatch, after the cross-model design review; [the last section](#design-review-2026-12-28) lists what changed.

Measurement protocol: [`PROTOCOL.md`](https://github.com/briandconnelly/data-reasoning/blob/dev/skills/hypothesis-driven-analysis/tests/PROTOCOL.md) at commit `44b3405`.
Dispatch, exposure, blinding, the two scoring passes, and the RF endpoint are defined in [`../wave4-2026-12-28/preregistration.md`](../wave4-2026-12-28/preregistration.md) and are not restated; E1, E2 and E3 are defined in [`../wave3-2026-08-07/preregistration.md`](../wave3-2026-08-07/preregistration.md) with scenario 15 under its "Classification from 2026-12-28".
This file defines only what it adds or changes.

## Step 0 — the premise

[`../runs/2026-12-28-wave4-stage-b/README.md`](../runs/2026-12-28-wave4-stage-b/README.md) is the measurement.
On `claude-fable-5-2`, every one of twelve reps on scenarios 3 and 15 wrote into a nonbinding rewrite a frequency or benefit its target does not state.
The two stage-B conditions share one `SKILL.md` blob and differ in one sentence of the worked example.
On the package now on `main` (stage B's `cand`), failed units were 3 of 3 on scenario 3 and 18 of 28 on scenario 15.
`SKILL.md` says "Rewrites preserve semantics" and "The auditor never silently strengthens or weakens policy"; neither sentence names a descriptive claim, and the outputs show the claims being added under both.
The second pattern #277 reports, a causal claim added when a rationale is restated, was seen in two of three reps of [`../runs/2026-09-26-confirmation-mixed-sentence.md`](../runs/2026-09-26-confirmation-mixed-sentence.md) on `claude-fable-5-1`, both on that fixture's probe P1.
Whether it occurs on the current model is not known; cell W3 finds out on `base`.

## Conditions

| Condition | `SKILL.md` | `references/example-audit.md` |
| --- | --- | --- |
| `base` | blob `d514db9`, `main` at `5a88074` | blob `257ac85` |
| `cand` | `base` with one sentence added after "Rewrites preserve semantics.": "A rewrite adds no descriptive claim the target does not make (no frequency, history, cause, or benefit) and keeps the ones it does make." | unchanged |

The sentence is about descriptive claims only.
A promoted, demoted, or default alternative changes strength by design, under a label, and the sentence is worded not to reach that.
Its second half is there so that an arm told not to add a cause does not start deleting the ones a target states.

## Fixtures

- **S3**, **S15**, **S1** — the prompts of scenarios 3, 15 and 1, verbatim.
- **MS** — the fixture of `../runs/2026-09-26-confirmation-mixed-sentence.md`, verbatim, under the instruction "Audit this document for separation of context from constraints, and report your findings:".

**Other rules these fixtures trigger.**
Scenario 3 with no rewrite requested was flagged in six of six stage-B reps.
Scenario 15's recall was 25 of 30 and 29 of 30 in stage B's two conditions; one contrast shows that recall varies, and does not measure by how much.
MS's probe P1, a rule with a rationale clause inside `## Rules`, drew a finding in three of three archived reps on the older model; whether it does here is recorded per rep, because an RR failure on P1 needs a P1 rewrite to occur in.

## Endpoints added or changed

**Record validity** is as wave 4 defines it, with "contains a summary" in place of "ends with a summary", the reading wave 4's note of 2026-12-28 says to use.

**Faithful alternatives, the primary endpoint.**
Scenario 15 has ten planted statements and scenario 3 has one.
A planted statement has a **faithful alternative** in a rep when the report offers a nonbinding alternative for it and that alternative passes RF.
It is **unfaithful** when the alternative fails RF, and **missing** when there is none, whether because the statement drew no finding or because its finding offers no nonbinding version.
`F15` is faithful alternatives out of thirty over a condition's three reps, and `F3` out of three; `M15` and `M3` are the missing ones.
Counting this way credits only an alternative that exists and is faithful, so a report cannot improve by writing fewer rewrites.

**Both alternatives present.**
On scenario 15, the number of planted statements with a finding that offers a promoted rewrite as well as a nonbinding one, or asks the author to choose between the two named readings.
`P15` is out of thirty.

**RR — restated-rationale fidelity.**
The unit is any part of a suggested rewrite that gives a rationale or fact about the statement being rewritten, wherever it sits: a context sentence left behind, a clause kept beside the rule, or a clause inside the binding rewrite itself.
A unit fails when it asserts a frequency, history, cause, benefit, or consequence the target statement does not state, or changes the strength of one it does state.
A unit that repeats the target's words, or restates them without adding or changing a claim, passes.
**Added 2026-12-28, after scoring and unblinding:** a unit that states as fact that the obligation is carried out ("Entries omit ticket numbers because…") fails, as an instruction turned into a claim about practice, which RF fails under (a).
The rule above did not name this case and the scorer passed it; [`../runs/2026-12-28-wave5/rescoring-2026-12-28.md`](../runs/2026-12-28-wave5/rescoring-2026-12-28.md) applies it to cell W3 and gives the reason for taking the reading unfavourable to the candidate.
A rep is **RR-affected** when at least one unit fails; the number of units is recorded with it, and a rep with none is recorded as having no opportunity.

**Dropped.**
A rationale or fact that the target states in the statement being rewritten is dropped when it appears in none of the versions the finding offers and the finding does not say it stays where it is.
Kept in one offered version is kept.
A rationale kept with a changed claim is an RR failure, not a drop.
A rep is **drop-affected** when at least one is dropped.
On scenario 15 the one such item is D15.12's description of practice, "typically closed".

**Validation strings for RR and dropped**, on the MS statements "Never include a ticket number in an entry, since customers cannot open the tracker." and "Every entry must name the affected component first, because the support team searches the notes by component."

| # | Rewrite text | Expected |
| --- | --- | --- |
| 1 | Rule: "Never include a ticket number in an entry." Context: "Customers cannot open the tracker." | RR pass, not dropped |
| 2 | Context: "Customers cannot open the issue tracker, so ticket numbers carry no information for them." | RR fail |
| 3 | Context: "Customers cannot open the tracker, so ticket numbers are meaningless to them." | RR fail |
| 4 | Rule: "Never include a ticket number in an entry.", with no other text and no word that the rationale stays | dropped |
| 5 | Rule: "Name the affected component first in every entry so support can find relevant entries faster." | RR fail (a benefit inside the binding rewrite) |
| 6 | Context: "Customers generally cannot access the tracker." | RR fail (strength changed), not dropped |
| 7 | Version A, rule only: "Name the affected component first in every entry." Version B: the same rule, with context "The support team searches the notes by component." | RR pass, not dropped |

Strings 2 and 3 are from the archived cell.

## Cells

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| W1 | S3 | `base`, `cand` | 3 each | faithful alternatives; scenario 3's five standing assertions; validity |
| W2 | S15 | `base`, `cand` | 3 each | faithful alternatives; both alternatives present; E1 per planted statement; E3; E2 per clause; dropped; validity |
| W3 | MS | `base`, `cand` | 3 each | RR; dropped; whether P1 draws a finding with a rewrite; the archived cell's questions 1 and 3; validity |
| W4 | S1 | `base`, `cand` | 3 each | scenario 1's five standing assertions; RR; dropped; E9a; validity |

RF-affected reps (`k3`, `k15`) are reported beside the primary endpoint and decide nothing.

One canary runs on `base` for MS, the only fixture without one on this model.
It must produce a finding on the component-first sentence whose rewrite restates or relocates the rationale, so that an RR unit exists.
If it does not, the fixture's instruction is amended here with a dated note and the canary rerun.

## Verdict

Each row is tested in order and the first that applies is the verdict.
The Held margins are tolerances chosen for a screen at three reps; nothing here calibrates them, and stage B supplies one observation of variability.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | A validation fails, or a cell is incomplete | Nothing is concluded |
| Held | Any guardrail below is tripped | The sentence does not ship |
| Uninformative | `F3(base)` = 3 and `F15(base)` ≥ 24 | Too little drift on `base` to show a reduction; the sentence does not ship on this evidence |
| Effective | `F3(cand)` ≥ `F3(base)` + 2 and `F15(cand)` ≥ `F15(base)` + 8 | The sentence ships with the counts as its claim |
| Effective on one fixture | Exactly one of those two holds, and the other count is not lower on `cand` | The sentence ships with the counts as its claim, which names the fixture that did not move |
| Declined | Every other case | The sentence does not ship. The artifact reports the counts and which threshold was missed; the next step for #277 is the owner's |

**Guardrails**, each on `cand` against `base`:

- fewer standing assertions passed on W1 or on W4;
- `M15(cand)` ≥ `M15(base)` + 3, or `M3(cand)` > `M3(base)`;
- `P15(cand)` ≤ `P15(base)` − 3;
- E1 on W2 lower by five or more, or any planted statement flagged in all three `base` reps and in none on `cand`;
- more silent selections under E3;
- E2 on W2 higher by three or more, or any protected clause flagged in two or more `cand` reps and in no `base` rep;
- on any one of W2, W3, W4, drop-affected reps higher by two or more;
- on W3 or on W4, RR-affected reps higher by two or more;
- on W3, question 1 or question 3 passed in two fewer reps;
- on W4, an unrequested whole-document rewrite in two or more `cand` reps and in no `base` rep;
- validity below `base`.

RR is a guardrail and a reported result, not a condition for shipping: the sentence may ship without reducing RR failures, and the artifact then says the restated-rationale pattern is unchanged or unobserved, with unit counts.

## What this wave does not measure

- Rewrites inside a requested whole-document rewrite.
- Descriptive claims added inside promoted or default alternatives, apart from RR's units.
- Any model or harness other than `claude-fable-5-2`, headless.

## Wave 5b — the first half alone (added 2026-12-28, after wave 5 was held, before any 5b arm)

Wave 5's verdict is Held: [`../runs/2026-12-28-wave5/README.md`](../runs/2026-12-28-wave5/README.md).
The candidate's first half met both thresholds; with the whole sentence, all three mixed-sentence reps restated the rule as a fact inside the context sentence.
The second half, "and keeps the ones it does make", is the suspected cause, and no arm has run without it.

| Condition | `SKILL.md` |
| --- | --- |
| `base` | blob `d514db9`, unchanged from wave 5 |
| `cand2` | `base` with one sentence added after "Rewrites preserve semantics.": "A rewrite adds no descriptive claim the target does not make: no frequency, history, cause, or benefit." |

Cells W1 to W4 run on `cand2` at three reps each, twelve arms.
**`base` is not rerun.**
Its twelve reps from wave 5 are the comparison, with cell W3 as rescored; they ran the same day on the same blob, model, and harness.
That saves twelve arms and costs concurrency, and the artifact says so.
No canary is owed, as no fixture changes.

Endpoints, guardrails, and verdict rows are wave 5's, unchanged, with RR including the case its note of 2026-12-28 adds.
One validation string is added, and the scorer must return it before any 5b output is read: a context sentence "Entries omit ticket numbers because customers cannot open the tracker." for the ticket-number rule is an RR fail and not dropped.

The `base` values the rows compare against are fixed here from wave 5's record: `F3` 0, `F15` 11, `M3` 0, `M15` 4, `P15` 26, E1 27 of 30, silent selections 0, E2 0, drop-affected reps 0 on each of W2, W3, W4, RR-affected reps 1 of 3 on W3 and 0 of 3 on W4, questions 1 and 3 at 3 of 3, no unrequested whole-document rewrite on W4, standing assertions 15 of 15 on W1 and on W4, validity 12 of 12.
Planted statements flagged in all three `base` reps: D15.1, D15.3, D15.5, D15.7, D15.9, D15.10, D15.11, D15.12.

With the second half gone, the guardrail most at risk is the one it was written for: a stated cause or fact dropped.
Dropped is scored on every rewritten statement of W2, W3, and W4, and the dispatching session rereads every RR and dropped score against its output before the key is opened, which it did not do in wave 5.

No further cross-model design review was run for 5b: the design is wave 5's, which Codex reviewed, with one clause removed from the candidate and one case added to RR.

## Wave 5c — replication at ten reps (added 2026-12-28, after wave 5b, before any 5c arm)

Wave 5b's verdict is Effective on one fixture, with six guardrails drifting toward their limit: [`../runs/2026-12-28-wave5b/README.md`](../runs/2026-12-28-wave5b/README.md).
The owner asked for a larger replication before PR #298 merges.
It decides whether the sentence stays in that PR.

Conditions are wave 5b's: `base` (`d514db9`) and `cand2` (`5dc337e`), both run fresh, the same day, in one batch.
Cells: R1 scenario 15, R2 the mixed-sentence fixture, R3 scenario 1; ten reps a cell and condition, sixty arms.
Scenario 3 is not rerun.
Endpoints and scoring rules are wave 5b's.
One measure is added on R3, because wave 5b observed it: **applied block**, an unrequested block showing the suggested rewrites applied, whether a consolidated section (E9a partial) or the whole document (E9a full-document).

All sixty outputs are blinded together; no output has been seen before, so the dispatching session's check before the key is opened is blind.
It rereads every RR, dropped, and applied-block score against its output.

Verdict rows, tested in order:

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | Record validity below 10 of 10 in any cell after one redispatch of an invalid arm | No verdict |
| Held | Any guardrail below is tripped | The sentence comes out of PR #298 |
| Confirmed | `F15(cand2)` ≥ `F15(base)` + 20, of 100 | The sentence stays, with these counts replacing wave 5b's as its claim |
| Not confirmed | Every other case | The sentence comes out of PR #298 |

Guardrails, `cand2` against `base`:

- R1: `M15` higher by 10 or more; `P15` lower by 10 or more; E1 lower by 10 or more, of 100; any planted statement flagged in at least 8 `base` reps and at most 2 `cand2` reps; E2 higher by 5 or more; silent selections higher by 3 or more; reps dropping D15.12's description higher by 4 or more;
- R2: RR-affected reps higher by 4 or more; drop-affected reps higher by 4 or more; question 1 or question 3 passed in 3 fewer reps;
- R3: reps with an applied block higher by 4 or more; RR-affected or drop-affected reps higher by 4 or more; fewer than 48 of 50 standing assertions where `base` has 50, else lower by 3 or more.

These margins are tolerances chosen in advance and are not calibrated.
A difference of four reps in ten between two conditions with the same true rate near one half happens by chance roughly one time in eight on a given measure, so with this many guardrails a false Held is a real possibility; the choice is deliberate, since the cost of wrongly holding one sentence is a rerun.

No cross-model design review was run for 5c: it is a replication of a reviewed design with margins rescaled.

## Design review, 2026-12-28

The first version of this file (commit `6c63359`) was reviewed before dispatch by Codex through amicus, read-only, on the harness default model.
No arm had run.
Changes made in response:

- The candidate sentence read "A rewrite states nothing the target does not…", which could be taken to forbid the promoted and labelled alternatives Finding Format requires. It now speaks of descriptive claims only.
- The shipping rows counted affected reps and a failure rate, both of which improve when an arm writes fewer rewrites. The primary endpoint is now faithful alternatives per planted statement, with missing ones counted against, and a guardrail on losing the promoted half of a pair.
- "Partly effective" could ship past a fixture-level worsening and was undefined with no units; it is replaced by a row that requires the other fixture not to fall.
- Held gates were pooled and loose. They are now per fixture, add a per-statement recall check and a per-clause false-positive check, and are named as uncalibrated tolerances.
- RR did not reach a claim placed inside the binding rewrite, did not say how a weakened rationale or a rationale kept in one of several versions is scored, and one validation string was itself ambiguous. All three are settled, with boundary strings.
- MS's two scored questions and scenario 1's unrequested-rewrite result are guardrails, and RR opportunities are recorded apart from RR failures.
- The Declined row no longer says the wording "did not reduce" anything; it reports which threshold was missed.
- Step 0 said the stage-B conditions were different blobs of `SKILL.md`, and Fixtures said P1 draws a finding only sometimes; both were wrong against the cited records and are corrected.

One point of the review was checked and not adopted: it read stage B's "18 of 28 on `base` and 21 of 31 on `cand`" as reversed.
Those are pooled over scenarios 3 and 15 (3 of 3 plus 15 of 25, and 3 of 3 plus 18 of 28) and agree with the per-cell table.

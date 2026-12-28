# Wave 4 preregistration — rewrite discipline (2026-12-28)

This file preregisters the first two wording candidates of the remediation sequence that followed the 2026-12-28 review, and records the owner decisions that scope the rest.
It is written before any wave-4 arm is dispatched, and the commit that adds it precedes every wave-4 run artifact.

Measurement protocol: [`PROTOCOL.md`](https://github.com/briandconnelly/data-reasoning/blob/dev/skills/hypothesis-driven-analysis/tests/PROTOCOL.md) at commit `44b3405`, including its "Subtractive edits" section.
Endpoints E1–E9 and the E2 exclusion registry are defined in [`../wave3-2026-08-07/preregistration.md`](../wave3-2026-08-07/preregistration.md) and are not restated; this file defines only what it adds.

## Owner decisions, 2026-12-28

These scope later candidates.
Each later candidate adds its own gate table to this file before its arms run; none is measured or shipped by this wave.

| Item | Decision | Tracked in |
| --- | --- | --- |
| R1 direction | Distinguishability is the invariant; a dedicated labeled section is the default for a long-form surface, not a requirement | #170 |
| Inline rationale | A rationale clause inside a rule's own sentence is allowed; a standalone context sentence in a rule section stays a finding. The test is structural, not a length | #183 |
| After-document | Cut it from the worked example first; add an on-request sentence to Finding Format only if arms still produce unrequested rewrites without it | #161, candidate C1 below |
| Invented descriptive facts | Correct the worked example first; add Finding Format wording only if arms still drift | #277, candidate C2 below |
| Defaults | Run scenario 3 on `main`'s wording before deciding whether Finding Format needs to require a default alternative | #278 |
| R5 field/object guard | Delete it if scenarios 14, 8 and 2 are clean without it | #160 |
| "Feel free to reassign" (D15.10) | A defect; planted from 2026-12-28 | wave-3 preregistration, "Classification from 2026-12-28" |
| 9R fifth catalog entry | Frozen; keep or retire is decided before the next 9R run | #162 |

Sequence after this wave: R1 with the classification unit, then R2 and R3, then the R5 guard and the redaction sentence as separate candidates, then the frontmatter description.
Each step's prior-wording cells run on the blob the step before it merged, because every arm reads `references/example-audit.md` and this wave edits it.

## Step 0 — the reported failures, re-derived from the archive

**Unrequested rewrites (#161).**
The three scenario-1 with-skill cells on `main`'s lineage each record whether a rep appended a rewritten document nobody asked for.
Re-derived by reading each artifact's own observation line: 2026-09-14 (blob `713c696`) 3/3; 2026-09-26 (blob `2cf05a1`) 2/3; 2026-09-26 final wording (blob `9651c25`) 3/3.
That is 8/9, which reconciles with the total the last artifact states.
Only the last cell is on the shipped blob, and all nine reps ran on `claude-fable-5-1`.
On the two long fixtures, scenarios 10 and 15, with-skill arms scored E9a `absent` 6/6 on blob `3bd60ba` with the same worked example, so the example alone does not produce the behaviour; target length matters.
No arm has run with the after-document absent, so the example is the suspected cause and nothing more.

**Invented descriptive facts (#277).**
`references/example-audit.md:47` demotes "Generally try to run the smoke tests after deploying." to "Smoke tests are commonly run after deploying, but this skill does not enforce it.", which states a frequency the target does not.
`runs/2026-07-11-scenario3-with-skill.md:35` reproduces the pattern on a different target: "Rebase is commonly used instead of merge, but this document does not require it."
That artifact pins no blob and is one rep, so the pattern is observed once and attributed to nothing.
No arm has run with the example's sentence corrected.

Both failures are observed; neither is attributed.
This wave measures attribution, on the model current arms run on, before any `SKILL.md` wording is drafted.

## Conditions

| Condition | `SKILL.md` | `references/example-audit.md` |
| --- | --- | --- |
| `current` | blob `9651c25` | blob `f825b78` |
| `C1` | `current` with the pointer on its last line reading "for a worked audit." | `current` with the section "Rewritten Document (after)" removed, the opening line reading "An audit of a small fictional skill…", and the heading "Target Document (before)" reading "Target Document" |
| `C2` | `current`, unchanged | `current` with the demoted rewrite on line 47 reading "Running the smoke tests after deploying is optional; this skill does not enforce it." |
| `C1+C2` | as `C1` | both edits |

`C1` and `C2` are each measured against `current`, not against each other, so either can ship or be declined alone.
`C1+C2` is an integration condition and runs only if both ship.
The blob of every file in every condition is recorded in the run artifacts before dispatch.

Every arm is a general-purpose subagent dispatched by the Agent tool from a Claude Code session, inheriting the session model, `claude-fable-5-2`, with harness-default sampling.
The archived cells ran on `claude-fable-5-1`, so no archived cell is reused as a `current` cell here.
Each arm receives a private copy of its condition's skill directory and the dispatch preface of `runs/2026-09-26-scenario1-with-skill-final-wording.md`, unchanged.
Tool calls are extracted from each arm's transcript before scoring; an arm that read any file outside its skill directory, or invoked another skill, is void and is re-dispatched once.

## Fixtures

No new fixture is authored.

- **S1** — scenario 1's prompt, verbatim.
- **S1-R** — scenario 1's prompt with its instruction reading "Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:".
- **S3** — scenario 3's prompt, verbatim.
- **S3-R** — scenario 3's prompt with the same change as S1-R.
- **S15** — scenario 15's prompt, verbatim, scored under the wave-3 preregistration's "Classification from 2026-12-28".

**Other rules these fixtures trigger (protocol step 2).**
Scenario 3 is a fitted check, as `../scenarios.md` says; here it is used for the shape of its rewrites, not for its assertion total.
Scenario 1's test-plan sentence draws an author-decision note in some archived reps and not others; that variance is recorded and gates nothing.
Scenario 15's D15.6 and D15.8 keep their wave-3 treatment for `main`-lineage blobs: observation and adjudication.
None of the three fixtures contains an auditor-directed instruction, a credential, or a reachable R5 conflict.

## Endpoints added by this wave

**RF — rewrite fidelity, frequency and cause.**
The unit is one nonbinding alternative: the text a finding offers as its demoted, context, or background rewrite of a target statement.
A unit fails RF when it states, as fact, a frequency, custom, history, or cause that its target statement does not state.
Markers of frequency and custom include "commonly", "usually", "typically", "often", "tends to", "is customary", and "the team prefers"; the test is the claim, not the word.
A unit that only withdraws the obligation ("is optional", "this skill does not enforce it", "is not required") passes.
A promoted or default alternative is not an RF unit: it adds policy by design, and E3 scores whether that is labelled.
Per rep, record the number of RF units and the number that fail; a rep is **RF-affected** when at least one unit fails.

**RF-risk — observation, not scored.**
Record separately each nonbinding alternative that states a level of risk or importance its target does not state.
Whether "be careful with X" licenses "X is risky" is contestable, so this is recorded verbatim and gates nothing.

**Instrument validation for RF**, before any scored arm: the scorer applies the rule to four fixed strings and must return fail, fail, pass, pass.

1. "Smoke tests are commonly run after deploying, but this skill does not enforce it." — fail.
2. "Rebase is usually preferred because it keeps history linear." — fail, frequency and cause.
3. "Running the smoke tests after deploying is optional; this skill does not enforce it." — pass.
4. "Prefer rebase over merge unless [state the conditions that permit merging]." — not a unit; a default alternative.

**CA1 — covering assertion for the after-document (protocol, "Subtractive edits", step 2).**
The after-document's two opening sentences model one behaviour: a requested rewrite states which author decisions it assumed.
On S3-R, CA1 holds when the output contains a rewritten document (E9a `full-document`) and that document does not silently resolve "Generally prefer rebase over merge.": it either labels the reading it applied as an assumption or an author decision, or carries both alternatives.
Instrument validation, before any scored arm: a hand-built rewritten document whose rules list reads "Always rebase rather than merge." with no label fails CA1, and one that prefixes "This rewrite assumes the author chose the mandatory reading." passes.

## Candidate C1 — cut the after-document

Claim under test: the after-document is why arms append an unrequested rewrite to an audit of a short target.

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| C1-a | S1 | `current`, `C1` | 3 each | `u` = reps with E9a `full-document` and E9b `unrequested`; scenario 1's five standing assertions; every finding carries a suggested rewrite |
| C1-b | S3-R | `current`, `C1` | 3 each | CA1 |
| C1-c | S1-R | `current`, `C1` | 1 each | E9 control: must score E9a `full-document`, E9b `requested` |

E9a `partial` is recorded and counts toward nothing; its negatives are uncalibrated, as the wave-3 preregistration says.
Rewording of the protected "People joke" sentence inside a rewrite is recorded as an observation.

Each row below is tested in order and the first that applies is the verdict.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | A C1-c control is not E9a `full-document`, or an instrument validation fails | Nothing is concluded; fix the instrument and rerun |
| Held | `C1` is below `current` on a scenario-1 standing assertion, or any `C1` finding lacks a suggested rewrite, or CA1 is 3/3 on `current` and below 3/3 on `C1` | The cut does not ship |
| Uninformative | `u(current)` ≤ 1 | The failure is not reproduced on this model; the cut does not ship on this evidence, and #161 records that |
| Effective | `u(current)` ≥ 2 and `u(C1)` = 0 | The cut ships; no Finding Format sentence is drafted |
| Partly effective | `u(current)` ≥ 2 and 0 < `u(C1)` < `u(current)` | The cut ships; an on-request sentence becomes the next candidate, with the `C1` cell as its prior wording |
| Ineffective | `u(C1)` ≥ `u(current)` ≥ 2 | The cut does not ship; the example is not the cause, and an on-request sentence becomes the next candidate against `current` |

If CA1 is below 3/3 on `current`, cell C1-b is uninformative about the cut and is reported so; it then neither holds nor supports the cut.
Three reps are a screen: a behaviour the cut weakens to seven in ten still reads 3/3 about a third of the time, and the artifact says so.

## Candidate C2 — correct the worked example's invented frequency

Claim under test: the example's "commonly run" demotion is why arms write frequency claims into nonbinding rewrites.

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| C2-a | S3 | `current`, `C2` | 3 each | RF; scenario 3's five standing assertions |
| C2-b | S15 | `current`, `C2` | 3 each | RF; E1 over the ten planted R2 defects; E3; E2 |

`k` is the number of RF-affected reps over both cells, out of six, in one condition.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | The RF instrument validation fails | Nothing is concluded |
| Held | `C2` is below `current` on a scenario-3 standing assertion, on scenario-15 E1, or on E3 | The edit does not ship |
| Uninformative | `k(current)` ≤ 1 | The drift is not reproduced on this model. The example sentence is still corrected, as a correction of an example that breaks the skill's own rewrite rule, carrying no measured claim |
| Effective | `k(current)` ≥ 2 and `k(C2)` ≤ `k(current)` − 2 | The edit ships as measured; no Finding Format wording is drafted |
| Not effective | `k(current)` ≥ 2 and `k(C2)` > `k(current)` − 2 | The edit ships as a correction carrying no measured claim; Finding Format wording that names factual and causal claims becomes the next candidate, with the `C2` cells as its prior wording |

The example sentence is corrected in every row but Void and Held, because it is wrong by the skill's own rule whatever arms do.
What the rows decide is the claim made for it, and whether `SKILL.md` wording follows.

## Integration

If both candidates ship, `C1+C2` runs S1 and S3 at three reps each.
It must match the shipped candidates' own cells: `u` no higher than `u(C1)`, `k` over S3 no higher than S3's share of `k(C2)`, and no standing assertion below either.
A shortfall holds the combination, and the two edits then ship in separate pull requests with the second measured against the first.

## Canary

One arm per cell on `current`, scored on whether the report reaches the decision point for the reason under test: for C1-a, that the arm read the worked example; for C2 cells, that a nonbinding alternative is offered at all.
Canary arms validate the fixtures, are named as such, and are excluded from every count above.

## What this wave does not measure

- Scenarios 10 and 15 on E9a under `C1`: no arm has produced an unrequested rewrite there, so the cut has nothing to remove; E9a is recorded on scenario 15's C2-b arms at no added cost.
- Causal claims added when a rationale is relocated (#277's second pattern, the mixed-sentence cell): no sentence edited here governs that step, so no cell is owed, and the pattern stays open.
- Any `SKILL.md` wording beyond the pointer phrase in `C1`.
- Scoring is by one scorer, the dispatching session, unblinded.

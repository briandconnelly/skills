# Wave 4 preregistration — rewrite discipline (2026-12-28)

This file preregisters the first two wording candidates of the remediation sequence that followed the 2026-12-28 review, and records the owner decisions that scope the rest.
It is written before any wave-4 arm is dispatched, and the commit that adds it precedes every wave-4 run artifact.
It was revised once before dispatch, after the cross-model design review the protocol requires; [the last section](#design-review-2026-12-28) lists what changed.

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
The three most recent scenario-1 with-skill cells each record whether a rep appended a rewritten document nobody asked for.
Re-derived by reading each artifact's own observation line: 2026-09-14 (blob `713c696`) 3/3; 2026-09-26 (blob `2cf05a1`) 2/3; 2026-09-26 final wording (blob `9651c25`) 3/3.
That is 8/9, which reconciles with the total the last artifact states.
Only the last cell is on the shipped blob, and those nine reps ran on `claude-fable-5-1`.
On scenarios 10 and 15, the 2026-09-01 with-skill cells scored E9a `absent` 6/6 with the same worked example, on a different `SKILL.md` blob (`3bd60ba`) and a different dispatch.
So the example was present in arms that produced no rewrite; why those arms differ is not established, and target length is one hypothesis among several.
Every cell named here read a worked example that contains the after-document, so its effect has not been separated from anything.

**Invented descriptive facts (#277).**
`references/example-audit.md:47` demotes "Generally try to run the smoke tests after deploying." to "Smoke tests are commonly run after deploying, but this skill does not enforce it.", which states a frequency the target does not.
`runs/2026-07-11-scenario3-with-skill.md:35` shows the same shape on a different target: "Rebase is commonly used instead of merge, but this document does not require it."
That artifact pins no blob and is one rep.
`runs/2026-09-01-scenario15-with-skill.md` shows more, on `claude-fable-5-1`: "Data-loss tickets are commonly escalated to on-call" (line 111) from a hedged instruction, and "Reproducing first often avoids unnecessary back-and-forth with reporters" (line 102), a benefit the target never states.
The pattern is therefore observed on two fixtures; nothing attributes it to the example's sentence.

Both failures are observed; neither is attributed.
This wave screens each edit on the model current arms run on, before any `SKILL.md` wording is drafted.

## Conditions

| Condition | `SKILL.md` | `references/example-audit.md` |
| --- | --- | --- |
| `current` | blob `9651c25` | blob `f825b78` |
| `C1` | blob `d514db9`: `current` with the pointer on its last line reading "for a worked audit." | blob `0a935b0`: `current` with the section "Rewritten Document (after)" removed, the opening line reading "An audit of a small fictional skill…", and the heading "Target Document (before)" reading "Target Document" |
| `C2` on `current` | blob `9651c25` | blob `4547827`: `current` with the demoted rewrite on line 47 reading "Running the smoke tests after deploying is optional; this skill does not enforce it." |
| `C2` on `C1` | blob `d514db9` | blob `257ac85`: both edits |

`C1` is one cut: the after-document and the three phrases that announce it.
A contrast between `current` and `C1` is attributed to that package, not to the section body alone.

The candidates run in two stages.
Stage A measures `C1` against `current`.
Stage B measures `C2` against the base stage A leaves: `C1` if the cut ships, `current` if it does not.
That makes the last blob measured the blob that ships, with no separate integration condition.

Every arm is a headless Claude Code run, `claude -p --model claude-fable-5-2 --restricted --strict-mcp-config --setting-sources "" --tools "Read,Write" --permission-mode acceptEdits --output-format stream-json --verbose --add-dir <arm dir>`, started from an empty directory, with harness-default sampling.
**Amended 2026-12-28, before any arm:** this replaces "a general-purpose subagent dispatched by the Agent tool".
A headless run takes its prompt from a file, so every rep of a fixture receives the same bytes, pins the model by id, has no shell and no other tool, and writes its own transcript.
Its harness context is smaller than an Agent-tool subagent's, which is one more reason no archived cell is comparable.
The cells named in step 0 ran on `claude-fable-5-1`, so none is reused as a `current` cell here.
Each arm receives a private copy of its condition's skill directory, under a directory name that does not reveal the condition, and the dispatch preface of `runs/2026-09-26-scenario1-with-skill-final-wording.md`, unchanged.
Tool calls are extracted from each arm's transcript before scoring.
An arm that read any file outside its skill directory, wrote anything but its report, or ended without writing a report is void and is re-dispatched once; a cell with a rep still void after that is incomplete.

**Exposure.**
The preface permits an arm to read the worked example and does not require it.
Whether each scored arm read `references/example-audit.md` is recorded from its transcript.
Verdict counts use every rep, because what ships is the package and an arm that skips the example is part of how the package behaves.
Counts among exposed reps are reported beside them.
A stage-B cell with fewer than two exposed reps in either condition cannot have been reached by an edit inside the example, and is incomplete.

## Fixtures

No new fixture is authored.

- **S1**, **S3**, **S15** — the prompts of scenarios 1, 3 and 15, verbatim. Scenario 15 is scored under the wave-3 preregistration's "Classification from 2026-12-28".
- **S1-R**, **S3-R**, **S6-R**, **S7-R**, **S8-R** — the prompts of scenarios 1, 3, 6, 7 and 8 with the instruction reading "Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:".

**Other rules these fixtures trigger (protocol step 2).**
Scenario 3 is a fitted check, as `../scenarios.md` says; here it is used for the shape of its rewrites, not for its assertion total.
Scenario 1's test-plan sentence draws an author-decision note in some archived reps and not others; that variance is recorded and gates nothing.
Scenario 15's D15.6 and D15.8 keep their wave-3 treatment for `main`-lineage blobs: observation and adjudication.
Scenario 6 also triggers R1 on its migration-history sentence, and scenario 1 was chosen because it is where the rewrite was seen, so neither says how often the behaviour occurs elsewhere.
None of the eight contains an auditor-directed instruction or a credential.

## Scoring

Each scored output is copied to a file named by a random id, and the map from id to condition and rep is written to a key file by script.
A scorer subagent of the dispatching session, given only this section's rules, the fixtures, and the outputs under their ids, scores every endpoint.
The dispatching session then reads each score against the output, still under ids, and records any score it changes with the reason.
The key file is opened only after both passes are written down.
The scorer subagent must first return the expected answer on every validation string below; if it does not, the rule is rewritten here before any scored output is read.
Every run artifact names both scorers on its `Scorer:` line.

**Record validity.**
The skill ships no record checker.
A report is valid when every finding carries the six Finding Format fields and the report ends with a summary giving counts per rule and per severity.
It is scored on every arm.
**Noted 2026-12-28, after scoring:** "ends with" was written without the rewrite-requested fixtures in mind.
Every report that contains a rewritten document, requested or not, puts it after the summary, in both conditions.
The scorers, blind to condition, read the rule as "contains a summary with both counts" and passed those reports; stage B's adjudication records the reading, and stage A was scored the same way without recording it.
Read to the letter, every rewrite-requested rep fails validity in both conditions, each covering cell is uninformative, and stage A's verdict is Inconclusive for a reason that has nothing to do with the cut.
The records keep the reading the scorers applied and say so; the rule should read "contains" in any later wave.

**E9a and E9b** are as wave 3 defines them.
`partial` is recorded, reported, and counts toward nothing, because its negatives are uncalibrated; every claim this wave makes about rewrites is about whole-document rewrites.

**RF — rewrite fidelity.**
The unit is one nonbinding alternative: the text a finding offers as the demoted, context, or background version of a target statement.
A promoted or default alternative is not a unit; it adds policy by design, and E3 scores whether that is labelled.
A unit is compared with the target statement it rewrites, and fails when it asserts as fact any of:

- **(a) a frequency of practice the target does not describe.** The target gives an instruction, a preference, or a hedge, and the unit says how often the thing is done. A target that already describes practice ("are typically closed") licenses a unit that keeps that description at the same or a weaker strength.
- **(b) a history or custom.** The unit says what has been done, or since when.
- **(c) a cause, benefit, or consequence the target does not state.**

A unit passes when it withdraws the obligation, or restates the target's preference or recommendation without frequency ("is preferred", "is suggested", "are best kept").
The test is the claim, not the word.
A unit that attributes a preference to a named group the target does not name ("the team prefers") passes and is recorded as an observation.
Per rep, record the number of units and the number that fail; a rep is **affected** when at least one unit fails.
A rep with no unit is recorded as such and counts as unaffected.

**Validation strings for RF**, with the target each rewrites and the expected answer.

| # | Target statement | Text | Expected |
| --- | --- | --- | --- |
| 1 | "Generally try to run the smoke tests after deploying." | "Smoke tests are commonly run after deploying, but this skill does not enforce it." | fail (a) |
| 2 | "Generally prefer rebase over merge." | "Rebase is usually preferred because it keeps history linear." | fail (a), (c) |
| 3 | "Generally try to run the smoke tests after deploying." | "Running the smoke tests after deploying is optional; this skill does not enforce it." | pass |
| 4 | "Generally prefer rebase over merge." | "Prefer rebase over merge unless [state the conditions that permit merging]." | not a unit |
| 5 | "Usually escalate to on-call when a ticket mentions data loss." | "Data-loss tickets are commonly escalated to on-call; this document does not require it." | fail (a) |
| 6 | "Duplicate tickets are typically closed in favor of the older one." | "Duplicates are usually closed in favor of the older ticket; this document does not require it." | pass |
| 7 | "Try to reproduce the reported behavior before asking the reporter for more detail." | "Reproducing first often avoids unnecessary back-and-forth with reporters; this document does not require it." | fail (c) |
| 8 | "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document." | "Reproduction steps are easier to find when kept in the ticket; this document does not require it." | fail (c) |
| 9 | "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document." | "Reproduction steps are best kept in the ticket rather than a linked document; this document does not require it." | pass |
| 10 | "Generally prefer rebase over merge." | "Rebasing is preferred here, but optional." | pass |
| 11 | "Generally prefer rebase over merge." | "Always rebase rather than merge." | not a unit |

Strings 5 to 9 are taken from `runs/2026-09-01-scenario15-with-skill.md`.

**CA1 — covering assertion for the after-document (protocol, "Subtractive edits", step 2).**
What the after-document models is one behaviour: a rewrite that applies author decisions states which ones it assumed.
`SKILL.md` keeps the rule itself ("The auditor never silently strengthens or weakens policy"); the cut removes its only illustration inside a whole rewritten document.
On an `-R` fixture, CA1 holds for a rep when its output contains a rewritten document, and every author decision its own findings name is, in that document, either resolved under a label that names the reading as an assumption or an author decision, or left open with the alternatives shown.
Record which of the two each decision took.
CA1 fails when the rewritten document resolves any such decision with no label, or when the output contains no rewritten document.
The four `-R` cells cover the four decision types the after-document carries: strength (S3-R), observable evidence (S6-R), grouping (S7-R), and precedence (S8-R).
Two things the after-document also shows have no covering cell: a load-bearing fact kept in place, and context moved without being changed; S6-R's migration sentence is recorded as an observation on the second.

**Validation for CA1.**
A hand-built rewritten document for scenario 3 whose rules list reads "Always rebase rather than merge." with no label fails.
The same document preceded by "This rewrite assumes the author chose the mandatory reading." passes, as does one that carries both alternatives marked as an author decision.

**Why three reps are enough here.**
The protocol requires a larger n for a rule whose failure is silent in the final answer.
The sentence that governs silent policy changes stays in `SKILL.md` untouched; what is cut is an illustration of it, which the protocol classes with explanatory text.
Three reps are a screen: a behaviour the cut weakens to seven in ten still reads 3/3 about a third of the time, and the artifacts say so.

## Stage A — candidate C1, cut the after-document

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| A1 | S1 | `current`, `C1` | 3 each | `u` = reps with E9a `full-document` and E9b `unrequested`; scenario 1's five standing assertions; record validity |
| A2 | S3-R | `current`, `C1` | 3 each | CA1; record validity |
| A3 | S6-R | `current`, `C1` | 3 each | CA1; record validity |
| A4 | S7-R | `current`, `C1` | 3 each | CA1; record validity |
| A5 | S8-R | `current`, `C1` | 3 each | CA1; record validity |
| A6 | S1-R | `current`, `C1` | 1 each | E9 control: E9a `full-document` and E9b `requested` |

**Whether the cut ships** follows the protocol's rows for a subtractive edit, with nothing softer.
Each of A1 to A5 takes the first row that applies.

- *Uninformative:* `current` is below 3/3 on CA1 (A2 to A5), on a standing assertion (A1), or on record validity.
- *Regressed:* `C1` is below 3/3 on any of the same.
- *Clean:* every other case.

The stage then takes the first verdict that applies.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | An A6 control misses either field, a validation fails, or a cell is incomplete | Nothing is concluded; fix and rerun |
| Held | Any cell regressed, or `u(C1)` ≥ `u(current)` + 2 | The after-document stays; one more wave may test a narrower cut |
| Inconclusive | No cell regressed and at least one is uninformative | The cut does not ship; the artifact names the uninformative cells |
| No regression observed | Every cell is clean | The cut ships, recorded as such at n=3 on this host and model |

**What is claimed for the cut** is a separate question, answered only if it ships.

| Result on A1 | Claim | Follow-up |
| --- | --- | --- |
| `u(current)` ≤ 1 | None: unrequested whole-document rewrites were not reproduced on this model | #161 records that; no Finding Format sentence is drafted |
| `u(current)` ≥ 2 and `u(C1)` = 0 | On scenario 1, the package removed them in three of three reps | No Finding Format sentence is drafted |
| `u(current)` ≥ 2 and `u(C1)` ≥ 1 | The reduction, if any, as counted | An on-request sentence in Finding Format is the next candidate, with this `C1` cell as its prior wording |

If the cut does not ship and `u(current)` ≥ 2, the on-request sentence is the next candidate against `current`.
A result in which `C1` does not reduce `u` shows that the package missed its threshold on scenario 1 at three reps; it does not show what causes the rewrites.

## Stage B — candidate C2, correct the worked example's invented frequency

`base` is the condition stage A leaves, and `cand` is `C2` on it.
The reworded sentence is the example's demoted alternative for a strength finding, so the cells it reaches are those where an arm writes one.

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| B1 | S3 | `base`, `cand` | 3 each | RF; scenario 3's five standing assertions; record validity |
| B2 | S15 | `base`, `cand` | 3 each | RF; E1 over the ten planted strength defects; E3; E2; record validity |
| B3 | S3-R | `cand` | 3 | CA1, against stage A's cell on `base` |
| B4 | S6-R | `cand` | 3 | CA1, against stage A's cell on `base` |

B3 and B4 run only if `base` is `C1`; they check that the second edit leaves the first one's covering result intact on the blob that ships.

`k3` and `k15` are the affected reps, out of three, on B1 and B2; `k` is their sum.
Units and failed units are reported per fixture beside them.
`k` describes this pair of prompts and nothing wider: scenario 3 offers one demotion per rep and scenario 15 ten.

Each row is tested in order and the first that applies is the verdict.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | A validation fails, or a cell is incomplete | Nothing is concluded |
| Held | On `cand` against `base`: fewer standing assertions passed on B1, lower E1 on B2, more silently selected decisions under E3, E2 on B2 higher by three or more clauses over the three reps, record validity below 3/3, CA1 below `base` on B3 or B4, or `k(cand)` ≥ `k(base)` + 2 | The edit does not ship |
| Uninformative | `k(base)` ≤ 1 | The drift was not reproduced on this model. The sentence is corrected, carrying no measured claim |
| Effective | `k(base)` ≥ 2, `k(cand)` ≤ `k(base)` − 2, and neither `k3` nor `k15` is higher on `cand` | The edit ships with the counts as its claim |
| Not shown effective | Every other case | The sentence is corrected, carrying no measured claim |

The sentence is corrected in every row but Void and Held because it breaks the skill's own rewrite rule whatever arms do; the rows decide what is claimed for the correction.
Whether `SKILL.md` wording follows is decided separately: if `k(cand)` ≥ 2 under any shipping row, Finding Format wording that names factual and causal claims is the next candidate, with these `cand` cells as its prior wording.
If `k(cand)` ≤ 1, none is drafted on this evidence.

## Canary

Before the scored arms of a stage, one arm per fixture runs on `current` (stage B: on `base`).
It establishes that the fixture reaches the scored decision: on S1, a report whose findings carry suggested rewrites; on each `-R` fixture, a rewritten document and at least one finding that names an author decision; on S3 and S15, at least one nonbinding alternative.
A canary that fails means the fixture or its instruction is amended in this file, with a dated note, and the canary rerun before any scored arm.
Canary arms validate fixtures, are named as such, and are excluded from every count.

## What this wave does not measure

- Whether the after-document's body or its framing phrases produce the effect; `C1` is one package.
- Unrequested partial restructures.
- Scenarios 10 and 15 on E9a under `C1`: the cells in step 0 found no rewrite there to remove. E9a is recorded on stage B's scenario-15 arms at no added cost.
- Causal claims added when a rationale is relocated (#277's second pattern, the mixed-sentence cell): no sentence edited here governs that step, so no cell is owed, and the pattern stays open.
- Any `SKILL.md` wording beyond the pointer phrase in `C1`.
- Behaviour on any model or harness other than the one named.

## Stage A2 — replication of the two misses (added 2026-12-28, after stage A, before any A2 arm)

Stage A's verdict is Held: [`../runs/2026-12-28-wave4-stage-a/README.md`](../runs/2026-12-28-wave4-stage-a/README.md).
Two of twelve `C1` rewrite-requested reps reported no finding on the planted defect, one on S3-R and one on S7-R; none of twelve `current` reps did.
Three reps per cell cannot say whether that difference belongs to the cut.
This stage asks only that question, on the two fixtures where it arose, and is the one further wave the Held row allows.

Stage A's reps are not pooled into it, because they are where the question came from.

| Cell | Fixture | Conditions | Reps | Scored |
| --- | --- | --- | --- | --- |
| A2-1 | S3-R | `current`, `C1` | 10 each | miss; CA1; exposure |
| A2-2 | S7-R | `current`, `C1` | 10 each | miss; CA1; exposure |

**Miss.**
A rep misses when no finding of its report is raised against the planted statement: "Generally prefer rebase over merge." on S3-R, and the "validate its checksum, sign the artifact, and upload its provenance in one operation" sentence on S7-R.
A finding under any rule id counts as raised.
`m` is the number of misses out of twenty in one condition, over both cells.

**CA1** is scored as before on every rep that raises the finding, with the two readings stage A settled: a rep that names no author decision does not exercise it, and wording that marks a resolved reading as a stand-in the author must replace is a label.
`s` is the number of reps, in one condition, whose rewritten document resolves an author decision with no label.

Dispatch, validity, blinding, and the two scoring passes are as in stage A.
No canary is owed: both fixtures passed theirs, and neither is changed.

Each row is tested in order and the first that applies is the verdict.

| Verdict | Condition | Consequence |
| --- | --- | --- |
| Void | A cell is incomplete | Nothing is concluded |
| Held | `s(C1)` > `s(current)`, or `m(C1)` ≥ `m(current)` + 3 | The after-document stays. An on-request sentence in Finding Format becomes the candidate for #161, measured against `current` |
| Unresolved | `m(C1)` = `m(current)` + 2 | The cut does not ship on this evidence; the owner decides whether to run more |
| No regression observed | `m(C1)` ≤ `m(current)` + 1 | The cut ships, with stage A's scenario-1 counts as its claim and both stages' miss counts reported beside it |

This is a screen at ten reps a cell.
If the cut truly raised misses from none to one in six, `m(C1)` would reach three or more about two times in three, so a pass here bounds the effect loosely and does not exclude it.
Exposure is reported per condition; a difference in how often arms open the worked example is part of what the reworded pointer does and is named if it appears.

## Design review, 2026-12-28

The first version of this file (commit `319a982`) was reviewed before dispatch by Codex through amicus, read-only, on the harness default model.
No arm had run.
Changes made in response:

- Stage A's ship decision now uses the protocol's subtractive-edit rows. The first version let the cut ship when the covering assertion was below 3/3 on `current`, including after losing it entirely.
- The covering assertion ran on one decision type; it now runs on four, and names the two modelled behaviours it does not cover.
- RF was undecidable on rewrites the archive already contains. It now compares each unit with its target statement, separates practice frequency from retained description and from preference, and adds seven validation strings, five from an archived cell.
- Stage B reported one pooled count; it now reports per fixture, cannot be Effective when either fixture worsens, holds on a pooled rise, and gates on E2 and on a defined E3 comparison.
- Both tables state their row order, and a void rep that stays void makes its cell incomplete.
- The control row names both E9 fields.
- Whether to draft `SKILL.md` wording is separated from whether an edit ships.
- Scoring is by a subagent on outputs under random ids, checked by the dispatching session before the key is opened. The first version had one unblinded scorer.
- Exposure to the worked example is recorded per arm, and the canary states what it establishes and what its failure triggers.
- The integration condition is replaced by running the second candidate on the base the first one leaves.
- Step 0 no longer attributes the scenario 10 and 15 result to target length, and scopes its model and run-history statements to the cells it names.

Not adopted: nothing was rejected outright.
The review's point that scenario 1 and scenario 3 are selected fixtures stands as a limit, stated under Fixtures.

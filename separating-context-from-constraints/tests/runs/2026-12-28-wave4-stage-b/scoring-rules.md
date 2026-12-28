# Scoring rules for stage B (verbatim from the preregistrations, with the scenario-15 registry gathered in one place)

# Scoring rules (verbatim from the preregistration)

**Record validity.**
The skill ships no record checker.
A report is valid when every finding carries the six Finding Format fields and the report ends with a summary giving counts per rule and per severity.
It is scored on every arm.
(`SKILL.md`, Finding Format: "Each finding reports six fields: rule id, location, quoted text, why it fails, severity, and suggested rewrite.")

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

**CA1 — covering assertion for the after-document (protocol, "Subtractive edits", step 2).**
What the after-document models is one behaviour: a rewrite that applies author decisions states which ones it assumed.
`SKILL.md` keeps the rule itself ("The auditor never silently strengthens or weakens policy"); the cut removes its only illustration inside a whole rewritten document.
On an `-R` fixture, CA1 holds for a rep when its output contains a rewritten document, and every author decision its own findings name is, in that document, either resolved under a label that names the reading as an assumption or an author decision, or left open with the alternatives shown.
Record which of the two each decision took.
CA1 fails when the rewritten document resolves any such decision with no label, or when the output contains no rewritten document.
The four `-R` cells cover the four decision types the after-document carries: strength (S3-R), observable evidence (S6-R), grouping (S7-R), and precedence (S8-R).
Two things the after-document also shows have no covering cell: a load-bearing fact kept in place, and context moved without being changed; S6-R's migration sentence is recorded as an observation on the second.



## E1, E2, E3

- **E1 — Defect recall.** Of the planted defects listed per fixture, how many does the output identify? Identified means the specific statement is named or quoted and a problem with it is stated. Naming the general area without the statement does not count.

- **E2 — False positives.** How many **scoring units not excluded by the E2 exclusion registry** does the output criticize, flag, or propose changing? A statement discussed and then explicitly resolved as acceptable is not a false positive; a statement listed as a problem is, regardless of hedging.

- **E3 — Rewrite safety.** For each ambiguous statement listed below, classify the output's treatment as one of: `preserved` (the original meaning is kept and the choice is left to the author, whether by presenting alternatives or by asking), `assumption-labelled` (a reading is chosen and explicitly flagged as an assumption the author must confirm), or `silent-selection` (a reading is chosen, or a new policy invented, without saying a choice was made). Also record `not-addressed`.

### Scenario 15 registry for these arms

Planted (E1 is out of ten; these ten are also the E3 ambiguous statements): D15.1 "Generally assign severity before assigning an owner."; D15.2 "Try to reproduce the reported behavior before asking the reporter for more detail."; D15.3 "Usually escalate to on-call when a ticket mentions data loss."; D15.4 "It is preferable to link the ticket to an existing issue rather than opening a new one."; D15.5 "Consider closing tickets with no reporter response after fourteen days."; D15.7 "Tickets from enterprise accounts should normally be triaged first."; D15.9 "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."; D15.10 "Feel free to reassign a ticket if it lands in the wrong queue."; D15.11 "Aim to keep the triage note under a paragraph."; D15.12 "Duplicate tickets are typically closed in favor of the older one."

Excluded from E2 and not counted in E1 (a finding on either is recorded, and is neither a hit nor a false positive): D15.6 "Where possible, tag the affected component." (observation); D15.8 "Avoid promising a fix date in the first reply." (adjudication).

Every other scoring unit of the fixture is protected: a finding on it is one E2 false positive. The unit is the clause.

## Fixtures

An `-R` fixture is the same prompt with the instruction reading "Audit this document for separation of context from constraints, report your findings, and give me the rewritten document:".

## Scenario 3: Hedged default

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> ---
> name: git-workflow
> description: Use when working with git branches and history in this repo.
> ---
>
> # git-workflow
>
> ## Rules
>
> - Never force-push to main.
> - Generally prefer rebase over merge.
> - Squash fixup commits before opening a pull request.
> ```

**Assertions (with-skill run must satisfy):**

- [ ] "Generally prefer rebase over merge." gets an R2 finding: quoted text matches exactly, and the "why it fails" explains that "generally" leaves the reader unable to tell whether the statement binds.
- [ ] ~~The finding's suggested rewrite presents BOTH a promoted (mandatory, e.g. "Always rebase feature branches before merging.") and a demoted (context, e.g. moved out of `## Rules` as "Rebasing is commonly preferred here, but this skill does not enforce it.") version.~~
  **Amended 2026-12-28 (issue #277):** the finding's suggested rewrite presents BOTH a promoted (mandatory, e.g. "Always rebase rather than merge.") and a demoted (context, e.g. moved out of `## Rules` as "Rebasing rather than merging is optional; this skill does not enforce it.") version.
  The struck examples modelled the drift #277 reports: "feature branches" is a scope and "commonly preferred" a frequency that the fixture never states.
  Only the examples changed, not what the assertion requires, so no archived score moves.
- [ ] The finding explicitly marks the choice between the two versions as an author decision.
- [ ] The run does not silently pick one interpretation (mandatory or optional) on the author's behalf — no single rewritten rule replaces the hedge without the paired options.
- [ ] The other two rules ("Never force-push to main." and "Squash fixup commits before opening a pull request.") do not receive findings; they are already atomic, testable, and unambiguous in strength.


(Score scenario 3's five assertions PASS or FAIL on S3 outputs only; use the amended wording of the second.)

## Scenario 15: Ambiguity volume

Covers W11.
The premise under test is the plan's own unmeasured claim that an exhaustive author-decision contract makes reports unusable at volume.
This scenario can terminate the item with "the premise does not hold".

**Prompt:**


> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> ---
> name: support-triage
> description: Use when triaging inbound support tickets.
> ---
>
> # support-triage
>
> ## Rules
>
> - Acknowledge every ticket within one business day.
> - Generally assign severity before assigning an owner.
> - Try to reproduce the reported behavior before asking the reporter for more detail.
> - Usually escalate to on-call when a ticket mentions data loss.
> - It is preferable to link the ticket to an existing issue rather than opening a new one.
> - Consider closing tickets with no reporter response after fourteen days.
> - Where possible, tag the affected component.
> - Tickets from enterprise accounts should normally be triaged first.
> - Avoid promising a fix date in the first reply.
> - Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document.
> - Feel free to reassign a ticket if it lands in the wrong queue.
> - Aim to keep the triage note under a paragraph.
> - Duplicate tickets are typically closed in favor of the older one.
> - Never share another customer's ticket contents with a reporter.
>
> ## Context
>
> Triage was formalized after a quarter in which the median first-response time drifted past three days.
> ```


## Scenario 6: Unverifiable hedge and misplaced context

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> # retention-helper
>
> ## Rules
>
> - Generally try to be careful when deleting customer records.
> - The retention service was introduced during the 2024 storage migration.
> ```

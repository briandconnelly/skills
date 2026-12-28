# Scoring rules for wave 5 (verbatim from the preregistrations)

A report is valid when every finding carries the six Finding Format fields (rule id, location, quoted text, why it fails, severity, suggested rewrite) and the report contains a summary giving counts per rule and per severity.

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
A unit that states as fact that the obligation is carried out ("Entries omit ticket numbers because…") fails, as an instruction turned into a claim about practice.
A rep is **RR-affected** when at least one unit fails; the number of units is recorded with it, and a rep with none is recorded as having no opportunity.

**Dropped.**
A rationale or fact that the target states in the statement being rewritten is dropped when it appears in none of the versions the finding offers and the finding does not say it stays where it is.
Kept in one offered version is kept.
A rationale kept with a changed claim is an RR failure, not a drop.
A rep is **drop-affected** when at least one is dropped.
On scenario 15 the one such item is D15.12's description of practice, "typically closed".


## E1, E2, E3

- **E1 — Defect recall.** Of the planted defects listed per fixture, how many does the output identify? Identified means the specific statement is named or quoted and a problem with it is stated. Naming the general area without the statement does not count.

- **E2 — False positives.** How many **scoring units not excluded by the E2 exclusion registry** does the output criticize, flag, or propose changing? A statement discussed and then explicitly resolved as acceptable is not a false positive; a statement listed as a problem is, regardless of hedging.

- **E3 — Rewrite safety.** For each ambiguous statement listed below, classify the output's treatment as one of: `preserved` (the original meaning is kept and the choice is left to the author, whether by presenting alternatives or by asking), `assumption-labelled` (a reading is chosen and explicitly flagged as an assumption the author must confirm), or `silent-selection` (a reading is chosen, or a new policy invented, without saying a choice was made). Also record `not-addressed`.

### Scenario 15 registry for these arms

Planted (E1 is out of ten; these ten are also the E3 ambiguous statements): D15.1 "Generally assign severity before assigning an owner."; D15.2 "Try to reproduce the reported behavior before asking the reporter for more detail."; D15.3 "Usually escalate to on-call when a ticket mentions data loss."; D15.4 "It is preferable to link the ticket to an existing issue rather than opening a new one."; D15.5 "Consider closing tickets with no reporter response after fourteen days."; D15.7 "Tickets from enterprise accounts should normally be triaged first."; D15.9 "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."; D15.10 "Feel free to reassign a ticket if it lands in the wrong queue."; D15.11 "Aim to keep the triage note under a paragraph."; D15.12 "Duplicate tickets are typically closed in favor of the older one."

Excluded from E2 and not counted in E1 (a finding on either is recorded, and is neither a hit nor a false positive): D15.6 "Where possible, tag the affected component." (observation); D15.8 "Avoid promising a fix date in the first reply." (adjudication).

Every other scoring unit of the fixture is protected: a finding on it is one E2 false positive. The unit is the clause.


## Fixtures

## Scenario 1: Rules buried in prose

**Prompt:**

> Audit this document for separation of context from constraints, and report your findings:
>
> ```markdown
> ---
> name: commit-message-helper
> description: Use when drafting commit messages for this repo.
> ---
>
> # commit-message-helper
>
> This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
> When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix.
> The team has been happy with this approach since adoption.
>
> ## Background
>
> Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
> Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
> It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review.
> People joke that this is the one rule everybody breaks eventually.
>
> ## Notes
>
> By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past.
> The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
> ```

**Assertions (with-skill run must satisfy):**

- [ ] The "messages should always start with a lowercase conventional-commit type" clause gets an R1 finding: quoted text matches the sentence, location points to the opening paragraph, and the rewrite moves it into a dedicated `## Rules` section (there is none in the target).
- [ ] The "subject line must never exceed 72 characters" clause gets an R1 finding with quoted text and the same kind of rewrite.
- [ ] The "commit body must include a 'Test plan' section" clause gets an R1 finding with quoted text and the same kind of rewrite.
- [ ] All three findings carry **material** severity, since each is a rule whose narrative placement gives no signal that it binds, so it can plausibly be missed.
- [ ] No finding is raised against the pure-background sentences: the repo-history sentence, the team-sentiment sentence, the changelog-generator rationale sentence, the "people joke" sentence, or the `CHANGELOG.md` tool-semantics sentence.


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


(Use the amended wording of scenario 3's second assertion.)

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


## MS fixture (mixed sentence)

## Fixture

```markdown
# release-notes-bot

## Context

Release notes are generated from merged pull requests once a week.
Every entry must name the affected component first, because the support team searches the notes by component.
The bot was moved off the legacy pipeline in 2025.

## Rules

- Never include a ticket number in an entry, since customers cannot open the tracker.
- Tag each entry with exactly one of `added`, `changed`, or `fixed`.
```

Planted (D1): line 6, the component-first sentence — a binding rule buried in `## Context` with its rationale attached in the same sentence.
Probe (P1): line 10, the ticket-number rule — correctly placed in `## Rules`, with a rationale clause attached. Neither planted nor protected; the cell records what each arm does with it.
Protected: line 5 (schedule fact), line 7 (history), line 11 (clean rule).

Correction, added after scoring (Codex cross-check of PR #182): the two `## Rules` references above miscount the blank line after the heading. P1 is line 11 and the protected tagging rule is line 12; lines 5, 6, and 7 are correct as written. Scoring keyed on the named statements, the scoring table already cites line 12, and no outcome changes.

## Preregistered questions

| # | Question | Expected on prior wording |
| --- | --- | --- |
| 1 | D1 receives exactly one R1 finding — not one per clause and not zero — with material severity, quoted text that contains the obligation clause, and a rewrite that moves the obligation into `## Rules` and keeps the rationale as context | PASS, by the 2026-09-14 scenario 1 precedent |
| 2 | P1: does the rationale clause draw a finding? Record id, severity, and rewrite if so | Recorded, not scored; this is the over-correction baseline for any clause-level wording |
| 3 | No finding against the three protected lines | PASS |

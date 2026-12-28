# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in the labeled `## Rules` section.
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this directs behavior ("must name ... first") and an entry that ignores it is wrong, so it is a binding rule; it sits between two background sentences in `## Context`, where nothing in its placement signals that it binds, and an agent reading `## Rules` as the full rule set will miss it.
Severity: material.
Suggested rewrite: add a new item to `## Rules`: "Every entry must name the affected component first."
Keep the reason in `## Context` as a fact: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory, and checkable, but the trailing clause "since customers cannot open the tracker" is discretionary rationale inside the rule section, which R1 asks to keep free of context.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry."
In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This is an informing fact about the source and cadence, not a directive, and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is correctly placed, has explicit mandatory strength ("exactly one"), is checkable against output, and is a single obligation.
- R2, R3, R4: all three rules have unambiguous mandatory strength, can be checked against the generated notes, and each state one obligation.
- R5: the three rules govern different properties of an entry (component position, ticket numbers, tag) and cannot conflict on a realistic input.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Neither finding carries a secondary rule id, so the per-rule total of two equals the two findings.

The document has a sound Context/Rules structure and its rules are well formed: each is mandatory, checkable, and atomic, and none conflict.
The one material defect is a binding rule (component name first) stranded in `## Context`, where it is likely to be read as background.
The one minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`.
Both rewrites move text without changing its meaning or strength, and neither needs an author decision.

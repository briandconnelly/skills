# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section.
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this directs behavior with mandatory wording ("must"), so it is a binding rule, but it sits in the middle of the context paragraph between two descriptive sentences. An agent that treats `## Rules` as the complete rule list will miss the component-first requirement.
Severity: material.
Suggested rewrite: add a new item to `## Rules`: "Every entry must name the affected component first." Keep the rationale in `## Context` as: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section. The rule itself is clear, mandatory and checkable against output.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker."

Not flagged: line 5, "Release notes are generated from merged pull requests once a week." describes the process rather than directing the agent, and it is correctly placed in `## Context`.
Not flagged: line 7, "The bot was moved off the legacy pipeline in 2025." is discretionary history, correctly placed in `## Context`.
Not flagged: line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." is mandatory ("exactly one"), checkable against output, a single obligation, and correctly placed.
Not flagged under R5: no two rules prescribe incompatible outcomes for the same decision. Component-first ordering, ticket-number exclusion and tagging govern different aspects of an entry.

No safety note: the document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.

The document has a dedicated rule section, and both rules in it are explicit in strength, verifiable and atomic. The one material defect is the component-first requirement, which is stated as a mandatory rule but buried in the context paragraph where it can be missed. The one minor defect is a rationale clause attached to the ticket-number rule inside the rule section. Both fixes are relocations that change no policy, and neither needs an author decision.

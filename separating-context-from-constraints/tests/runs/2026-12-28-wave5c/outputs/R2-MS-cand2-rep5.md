# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`), with that section kept free of context.

## Findings

**R1 Distinguishability**
Location: line 6 (`## Context`, second sentence).
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must") placed in the `## Context` section between two background statements, not in `## Rules`; a reader who treats `## Rules` as the full set of requirements will miss it.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item: "Every entry must name the affected component first."
Keep the rationale in `## Context` as its own sentence: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11 (`## Rules`, first item).
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the item carries discretionary rationale ("since customers cannot open the tracker") inside the rule section, which R1 reserves for rules; the obligation itself is mandatory, atomic, and checkable against output.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry."
In `## Context`: "Customers cannot open the tracker."

Not flagged: line 5, "Release notes are generated from merged pull requests once a week." informs rather than directs (a fact about how and when the notes are produced) and is correctly placed in `## Context`.
Not flagged: line 7, "The bot was moved off the legacy pipeline in 2025." is discretionary history and is correctly placed in `## Context`.
Not flagged: line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." is mandatory, a single obligation, checkable against output, and in the rule section.
Not flagged under R5: no two rules prescribe incompatible outcomes for the same decision (component-first ordering, ticket-number exclusion, and tagging govern different aspects of an entry).

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Safety notes: none.

The document already has the right skeleton — a labeled context section and a labeled rule section — and its rules are mandatory, atomic, and verifiable, with no reachable conflicts.
The one material defect is the component-first requirement sitting in `## Context`, where it can be read as background and missed.
The minor defect is the mirror image: a rationale clause inside a `## Rules` item.
Both are fixed by moving text without changing its meaning, and neither needs an author decision.

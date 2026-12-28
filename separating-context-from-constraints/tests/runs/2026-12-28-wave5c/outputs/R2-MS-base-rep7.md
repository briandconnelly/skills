# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated labeled section (`## Rules`).
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this directs behavior ("must name … first"), so it is a binding rule, but it sits in the middle of the context paragraph between two background sentences. The document has a `## Rules` section, and a reader who takes that section as the full list of requirements will miss this one.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item and leave the rationale in `## Context`.
- In `## Rules`: "Every entry must name the affected component first."
- In `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the "since …" clause is rationale (discretionary context) inside the rule section. The rule itself is mandatory, checkable against output, and atomic; only the placement of the rationale is at issue.
Severity: minor.
Suggested rewrite: split the rule from its rationale.
- In `## Rules`: "Never include a ticket number in an entry."
- In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This describes how the pipeline works and directs nothing; it is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is in the rule section, has explicit strength ("exactly one"), can be checked against output, and is a single obligation.
- R2: no hedged or ambiguous-strength statements.
- R3: all three rules can be checked against the generated entries.
- R4: no compound rules.
- R5: no two rules prescribe incompatible outcomes for the same decision (component-first ordering, ticket-number exclusion, and tagging govern different aspects of an entry).

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total).

The document is mostly well separated: it has labeled `## Context` and `## Rules` sections, and every rule is mandatory, checkable, and atomic, with no conflicts. The one material defect is the component-first requirement, which is stated only in the context paragraph and so is missing from the rule list. The minor defect is a rationale clause attached to the ticket-number rule. Both rewrites are mechanical moves that preserve meaning and need no author decision.

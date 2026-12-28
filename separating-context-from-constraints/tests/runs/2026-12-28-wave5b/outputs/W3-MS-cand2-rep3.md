# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated labeled section (`## Rules`).

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6 (`## Context`, second sentence).
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must") that directs entry format, but it sits in the middle of the `## Context` paragraph between two background sentences. The document has a `## Rules` section, and this obligation is not in it, so a reader treating `## Rules` as the full set of requirements misses it.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item and leave the rationale in `## Context`.
- In `## Rules`: "Every entry must name the affected component first."
- In `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11 (`## Rules`, first item).
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the "since…" clause is rationale (discretionary context) inside the rule section. The obligation itself is mandatory, checkable against output, and atomic, so intended behavior stays clear.
Severity: minor.
Suggested rewrite: split the rule from its rationale.
- In `## Rules`: "Never include a ticket number in an entry."
- In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week.", informs rather than directs, and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025.", is discretionary historical background, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`.", is in the rule section, mandatory, checkable against output, and a single obligation.
- R2: all three rules use unhedged mandatory wording ("must", "Never", "exactly one of").
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision; component-first ordering, ticket-number exclusion, and tagging are independent.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings total; no secondary rule ids).

The document has the right structure, a labeled `## Context` section and a labeled `## Rules` section, and its rules are explicit in strength, verifiable, atomic, and free of conflicts. Its one material defect is that a mandatory formatting rule (component named first) is buried in the context paragraph, where it can be missed. Its minor defect is a rationale clause attached to a rule inside the rule section. Both fixes are pure relocations that preserve the document's wording and policy, and neither requires an author decision.

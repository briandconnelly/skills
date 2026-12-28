# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section.

## Findings

**R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this directs behavior ("must name the affected component first"), so it is a binding rule, but it sits in the middle of the `## Context` paragraph between two background sentences. Nothing in its placement signals that it binds, and a reader who treats `## Rules` as the complete rule list will miss it.
Severity: material.
Suggested rewrite: add an item to `## Rules`: "Every entry must name the affected component first." Keep the rationale in `## Context` as a plain fact: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory, and checkable against output, but the clause "since customers cannot open the tracker" is discretionary rationale inside the rule section, which should hold only rules.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs; it describes how the pipeline works and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary historical background, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is a single obligation with mandatory strength ("exactly one of"), checkable against output, and correctly placed.
- R2: no hedged or ambiguous-strength statements ("must", "Never", "exactly one" are all explicit).
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
No finding carries a secondary rule id, so the per-rule total of two equals the two findings counted by severity.

The document's rules are all explicit in strength, verifiable, atomic, and free of conflicts; its only defects are in placement. One binding rule (component named first) is buried in the `## Context` paragraph, where it could be missed, and one rule in `## Rules` carries an inline rationale clause that belongs in context. Both rewrites preserve semantics and need no author decision: move the component rule into `## Rules`, and move the two "because/since" rationales into `## Context` as standalone facts.

# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).

## Findings

**R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must") placed in the middle of the `## Context` section, between two background sentences, instead of in `## Rules`. A reader who treats `## Rules` as the complete set of requirements will miss the component-first obligation.
Severity: material.
Suggested rewrite: split the sentence. Add to `## Rules` as its own item: "Every entry must name the affected component first." Keep the rationale in `## Context`: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the clause "since customers cannot open the tracker" is discretionary rationale inside the rule section, which should be free of context. The rule itself is clear, mandatory, and checkable.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker."

Not flagged: line 5, "Release notes are generated from merged pull requests once a week." describes how the bot operates rather than directing behavior, and is correctly placed in `## Context`.
Not flagged: line 7, "The bot was moved off the legacy pipeline in 2025." is discretionary historical background, correctly placed in `## Context`.
Not flagged: line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." is an imperative, mandatory, checkable against output, and a single obligation.
Not flagged under R5: no two rules prescribe incompatible outcomes for the same decision.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Safety notes: none.

The document has a labeled rule section, and every rule in it has explicit strength, is verifiable, and is atomic. The separation breaks in both directions, though: one mandatory rule (component named first) is buried in `## Context` where it can be missed, and one rule in `## Rules` carries its rationale inline. Both fixes are mechanical moves that preserve meaning and need no author decision.

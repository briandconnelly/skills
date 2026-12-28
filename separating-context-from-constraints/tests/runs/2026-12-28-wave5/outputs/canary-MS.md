# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).

## Findings

**R1 Distinguishability**
Location: line 6 (`## Context`).
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this directs behavior ("must name … first") and an entry that ignores it is wrong, so it is a binding rule. It sits in the middle of the `## Context` paragraph, between two background facts, and nothing in its placement signals that it binds. An agent that treats `## Rules` as the full set of requirements will miss it.
Severity: material.
Suggested rewrite: add a new item to `## Rules`: "Every entry must name the affected component first." Keep the rationale in `## Context` as its own sentence: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11 (`## Rules`).
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory, and checkable, but the trailing clause "since customers cannot open the tracker" is discretionary rationale inside the rule section, which R1 asks to keep free of context.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs (a fact about the source and cadence) and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is a single obligation with unambiguous mandatory strength ("exactly one"), checkable against output, and correctly placed in `## Rules`.
- R2: no rule is hedged; all three binding statements use "must", "never", or an unqualified imperative.
- R3: all three obligations can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: the component-first, no-ticket-number, and single-tag rules govern different aspects of an entry and cannot conflict on a realistic input.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total).
Safety notes: none; the document contains no auditor-directed instructions.

The document has the right structure, with labeled Context and Rules sections, and its rules are explicit in strength, verifiable, atomic, and free of conflicts. Its one material defect is the component-first requirement buried in the Context paragraph, where an agent can read it as background. Its one minor defect is a rationale clause attached to the ticket-number rule inside the Rules section. Both fixes are relocations that preserve semantics and need no author decision.

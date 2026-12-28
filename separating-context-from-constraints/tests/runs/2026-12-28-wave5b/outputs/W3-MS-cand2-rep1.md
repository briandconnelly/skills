# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section.
The document has one (`## Rules`), but one rule sits outside it and one rule item carries context inside it.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), and ignoring it makes the output wrong, but it sits in the middle of the `## Context` paragraph between two descriptive sentences. Nothing in its placement signals that it binds, so an agent that treats `## Rules` as the full rule set will miss it.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item and leave the rationale in `## Context`.
- In `## Rules`: "Every entry must name the affected component first."
- In `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule is clear, mandatory and checkable, but the clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section, which R1 says to keep free of context.
Severity: minor.
Suggested rewrite: split the rule from its rationale.
- In `## Rules`: "Never include a ticket number in an entry."
- In `## Context`: "Customers cannot open the tracker, which is why entries carry no ticket numbers."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs: it describes the source and schedule of the notes, and it is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary historical context, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." It is in the rule section, mandatory in strength ("exactly one"), checkable against output, and a single obligation.
- R2: no rule has hedged or ambiguous strength ("must", "Never", "exactly one").
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Component-first ordering and the single tag govern different properties of an entry.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document already has the right structure, and its rules are explicit in strength, verifiable, atomic and free of conflicts.
Its one material defect is the component-first requirement buried in the `## Context` paragraph, where it can be read as background and missed.
Its one minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`.
Both are fixed by moving text between the two existing sections; neither needs an author decision or changes policy.

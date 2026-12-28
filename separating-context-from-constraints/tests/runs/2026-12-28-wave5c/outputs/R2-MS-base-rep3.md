# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), but it sits between two background facts in the context section. Nothing in its placement signals that it binds, so a reader who takes `## Rules` as the full rule set would miss it.
Severity: material.
Suggested rewrite: add a new item to `## Rules`: "Every entry must name the affected component first." Leave the rationale in `## Context` as a plain fact: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory and checkable, but the trailing clause "since customers cannot open the tracker" is rationale, and R1 asks that rule sections stay free of discretionary context.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker, so ticket numbers are of no use to them."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This describes how the bot operates and informs rather than directs, so it is correctly in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history and is correctly in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is a single mandatory obligation, checkable against output and correctly placed.
- R2: every rule states its strength explicitly ("must", "Never", "exactly one"); there are no hedges.
- R3: all three rules can be checked against the generated notes.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Component-first ordering, the ticket-number ban and the single tag govern different aspects of an entry.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (two findings in total).

The document already has the right structure, with labeled `## Context` and `## Rules` sections, and its rules are explicit in strength, verifiable, atomic and free of conflicts. Its one material defect is that the component-first requirement is buried in `## Context`, where it can be read as background and missed. Its one minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`. Both fixes are relocations that preserve meaning and need no author decision.

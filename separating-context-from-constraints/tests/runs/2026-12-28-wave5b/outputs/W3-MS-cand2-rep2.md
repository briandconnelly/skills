# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a mandatory binding rule ("must"), but it sits in the middle of the `## Context` paragraph between two background sentences, not in `## Rules`. Nothing in its placement signals that it binds, so a reader who takes `## Rules` as the full rule list misses it.
Severity: material.
Suggested rewrite: split the statement.
- Add to `## Rules`: "Every entry must name the affected component first."
- Keep in `## Context`: "The support team searches the notes by component, which is why entries name the component first."

**Finding 2 — R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the obligation is clear, mandatory and checkable, but the trailing clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section.
Severity: minor.
Suggested rewrite: split the statement.
- Keep in `## Rules`: "Never include a ticket number in an entry."
- Move to `## Context`: "Customers cannot open the tracker, which is why entries exclude ticket numbers."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." — informs and does not direct; correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." — discretionary history; correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." — imperative and mandatory (R2), checkable against output (R3), a single obligation (R4), correctly placed (R1).
- R5: no two rules prescribe incompatible outcomes for the same decision (component-first ordering, ticket-number exclusion and tagging govern different aspects of an entry), so no precedence statement is needed.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total).
Safety notes: none; the document contains no instructions directed at the auditor.

The document already has the right structure, with a labeled `## Context` section and a labeled `## Rules` section, and its rules are mandatory, checkable and atomic. The one material defect is that the component-first requirement is buried in the context paragraph, where it is likely to be read as background. The one minor defect is a rationale clause attached to the ticket-number rule inside the rule section. Both are fixed by splitting the statement into a rule and a context sentence, with no change to policy and no author decision needed.

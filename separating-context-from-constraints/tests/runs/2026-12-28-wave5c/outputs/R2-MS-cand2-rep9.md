# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must") sitting between two background sentences in the `## Context` section. Nothing in its placement signals that it binds, so a reader who treats `## Rules` as the complete rule list will miss it.
Severity: material.
Suggested rewrite: add a new item to `## Rules`: "Every entry must name the affected component first." Leave the reason in `## Context` as: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule is clear and checkable, but the clause "since customers cannot open the tracker" is discretionary rationale carried inside the rule section, which R1 asks to keep free of context.
Severity: minor.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs, and it is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is an imperative with mandatory strength, checkable against output, and a single obligation.
- R5: no two rules prescribe incompatible outcomes for the same decision. Component-first ordering, the ticket-number ban and the single tag do not conflict.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
No finding carries a secondary rule id, so the per-rule total equals the two findings.

The document already has the right structure, with labeled `## Context` and `## Rules` sections, and every rule in it has explicit strength, is verifiable, and is atomic. The one material defect is that the component-first requirement is buried in `## Context`, where it can be read as background and missed. The minor defect is the mirror image: a rationale clause sits inside a rule item. Both rewrites are pure relocations that add or drop no policy, so neither needs an author decision.

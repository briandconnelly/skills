# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must") sitting between two background sentences in `## Context`, outside the dedicated `## Rules` section. Nothing in its placement signals that it binds, so a reader who treats `## Rules` as the full rule list misses it.
Severity: material.
Suggested rewrite: add it to `## Rules` as its own item, "Every entry must name the affected component first." Keep the rationale in `## Context` as "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule is clear, mandatory and checkable, but the clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section, which R1 asks to keep free of context.
Severity: minor.
Suggested rewrite: in `## Rules`, "Never include a ticket number in an entry." In `## Context`, "Customers cannot open the tracker, which is why entries omit ticket numbers."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week.": an informative fact about the bot's source and cadence, not a directive, and correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025.": discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`.": correctly placed, mandatory in strength ("exactly one"), checkable against output, and a single obligation.
- R5: the component-first rule and the tagging rule do not prescribe incompatible outcomes. One governs what the entry text names first; the other assigns a tag. The document does not say the tag is part of the entry text, so no conflict is reachable.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.

The document already has the right structure and its rules are explicit, verifiable and atomic. Its one material defect is the component-first requirement stranded in `## Context`, where it is likely to be read as background. The minor defect is the reverse: a rationale clause inside `## Rules`. Both are fixed by moving text without changing its meaning, and neither needs an author decision.

# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section, with that section kept free of context.

## Findings

**R1 Distinguishability**
Location: line 6 (`## Context`, second sentence).
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), but it sits in the middle of the `## Context` paragraph between two background facts instead of in `## Rules`. An agent or reviewer who treats `## Rules` as the full list of obligations will miss it, and it cannot be checked alongside the other rules.
Severity: material.
Suggested rewrite: split the statement.
Add to `## Rules`: "Every entry must name the affected component first."
Leave the rationale in `## Context`: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11 (`## Rules`, first item).
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section. The obligation itself is clear, mandatory, and checkable against output.
Severity: minor.
Suggested rewrite: split the statement.
Keep in `## Rules`: "Never include a ticket number in an entry."
Move to `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history and is correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." It is in the rule section, its strength is unambiguous (imperative, "exactly one"), it is checkable against output, and it states a single obligation.
- R2, R3, R4: no findings. No rule is hedged, none is uncheckable, and none bundles independent obligations.
- R5: no finding. The component-first rule and the tagging rule do not prescribe incompatible outcomes; the document does not say the tag is positioned ahead of the component in the entry text, so a conflict would be speculative.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Neither finding carries a secondary rule id, so the per-rule total equals the two findings.

The document has the right structure — a labeled context section and a labeled rules section — and every rule in it is mandatory, checkable, and atomic. Its one material defect is that the component-first requirement is buried in the `## Context` paragraph, where it can be missed as a rule. Its one minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`. Both rewrites are straight relocations that split rule from rationale; neither changes policy or needs an author decision.

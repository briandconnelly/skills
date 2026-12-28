# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated labeled section (`## Rules`).

## Findings

**R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a mandatory binding rule ("must"), but it sits between two background sentences in `## Context` rather than in `## Rules`. An agent that treats `## Rules` as the full list of requirements will miss it, and the document's rule list cannot be checked as complete.
Severity: material.
Suggested rewrite: add to `## Rules` as its own item: "Every entry must name the affected component first." Keep the rationale in `## Context`: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, explicit and checkable, but its item carries discretionary rationale ("since customers cannot open the tracker") inside the rule section, which R1 requires to be free of context.
Severity: minor.
Suggested rewrite: keep in `## Rules`: "Never include a ticket number in an entry." Move to `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs (source and cadence of the notes) and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." Discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." Imperative, mandatory, checkable against output, and a single obligation; correctly placed.
- R2: no hedged strength. All three rules are mandatory ("must", "Never", imperative with "exactly one").
- R3: all three rules can be checked against the generated entries.
- R4: "name the affected component first" is one obligation (component as the leading element), not two.
- R5: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document has the right structure, a labeled context section and a labeled rules section, but the split leaks in both directions. One mandatory rule (component named first) is buried in `## Context`, where it is likely to be read as background and missed; that is the defect that matters. One rule in `## Rules` carries its rationale inline, which is a tidiness issue only. Both rewrites are mechanical moves that preserve wording and strength, and neither needs an author decision. The remaining statements are correctly classified and placed, and the rules are explicit in strength, verifiable, atomic and free of conflicts.

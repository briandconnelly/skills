# Audit: release-notes-bot — separation of context from constraints

The target is a standalone document of more than one paragraph, so it is long-form: its binding rules belong in a dedicated labeled section (`## Rules`), and that section should hold only rules.
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, `## Context`, second sentence.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this directs behavior with mandatory wording ("must"), so it is a binding rule, but it sits in the middle of the `## Context` paragraph between two background sentences. The document has a dedicated `## Rules` section, so a reader who treats that section as the complete rule list will miss this obligation.
Severity: material.
Suggested rewrite: add a new item to `## Rules`: "Every entry must name the affected component first." Keep the rationale in `## Context` as: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, `## Rules`, first item.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory and checkable, but the trailing clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section. R1 keeps rule sections free of context.
Severity: minor — the intended behavior remains clear and checkable.
Suggested rewrite: in `## Rules`: "Never include a ticket number in an entry." In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." — informs rather than directs; correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." — discretionary historical background; correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." — a binding rule in the rule section, with imperative strength, checkable against output, and a single obligation.
- R2: every rule states its strength explicitly ("must", "Never", imperative "exactly one"); no hedges.
- R3: all three rules can be checked against the generated notes.
- R4: no rule bundles independently checkable obligations ("name the affected component first" is one obligation).
- R5: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document already has the right structure — a labeled context section and a labeled rules section — and its rules are explicit in strength, verifiable, atomic and free of conflicts. Its only defects are misplacement in both directions: one mandatory rule (component-first naming) is buried in the context paragraph, where it can be missed, and one rule item carries its rationale inside the rule section. Both fixes are plain moves that preserve the wording and strength of each obligation, and neither needs an author decision.

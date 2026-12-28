# Audit: release-notes-bot — separation of context from constraints

The target is a standalone document of more than one paragraph, so it is long-form: its binding rules belong in the dedicated `## Rules` section, and that section should hold only rules.
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), since an entry that does not lead with the component is wrong, but it sits in the middle of the context section between two background sentences. The document has a labeled `## Rules` section and this rule is not in it, so a reader who treats `## Rules` as the full set of requirements misses the obligation.
Severity: material.
Suggested rewrite: move the directive into `## Rules` as its own item and leave the rationale in `## Context`.
- In `## Rules`: "Every entry must name the affected component first."
- In `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory and checkable, but the trailing clause "since customers cannot open the tracker" is rationale inside the rule section, which R1 asks to keep free of context.
Severity: minor. The intended behavior stays clear and checkable; only the structural separation is affected.
Suggested rewrite: keep the directive in `## Rules` and move the rationale to `## Context`.
- In `## Rules`: "Never include a ticket number in an entry."
- In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week.": it describes the source and cadence without directing behavior, and it is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025.": discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`.": correctly placed, unambiguously mandatory, checkable against output, and a single obligation.
- R2, R3, R4: no statement has hedged strength, an uncheckable obligation, or bundled obligations.
- R5: no two rules prescribe incompatible outcomes. The tagging rule does not say where the tag goes, so it does not conflict with the component-first rule.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Neither finding carries a secondary rule id, so the per-rule total of two equals the two findings.

The document has the right structure, with labeled `## Context` and `## Rules` sections, but the boundary leaks in both directions. One mandatory rule (component first) is buried in the context section, where it can be missed, and one rule item carries a rationale clause that belongs in context. The other rule and the two remaining context sentences are correctly placed, and every rule in the document is explicit in strength, verifiable and atomic. Both rewrites are relocations that preserve wording and need no author decision.

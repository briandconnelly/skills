# Audit: release-notes-bot — separation of context from constraints

## Surface classification

The target is a standalone document of more than one paragraph, so it is long-form: its binding rules belong in a dedicated labeled section.
It has one (`## Rules`), so the audit checks whether every rule is in it and whether it holds only rules.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Release notes are generated from merged pull requests once a week." | Load-bearing fact (describes the source and cadence; does not direct the bot) |
| 6 | "Every entry must name the affected component first, …" | Binding rule |
| 6 | "… because the support team searches the notes by component." | Discretionary context (rationale) |
| 7 | "The bot was moved off the legacy pipeline in 2025." | Discretionary context (history) |
| 11 | "Never include a ticket number in an entry, …" | Binding rule |
| 11 | "… since customers cannot open the tracker." | Discretionary context (rationale) |
| 12 | "Tag each entry with exactly one of `added`, `changed`, or `fixed`." | Binding rule |

## Findings

### Finding 1

- **Rule id:** R1 Distinguishability
- **Location:** line 6, under `## Context`
- **Quoted text:** "Every entry must name the affected component first, because the support team searches the notes by component."
- **Why it fails:** This is a mandatory, checkable rule ("must"), but it sits in the middle of the `## Context` section between two background statements. The document has a `## Rules` section, so a reader who treats that section as the complete rule list will miss this obligation.
- **Severity:** Material — the rule could plausibly be missed, and it is not checkable alongside the other rules.
- **Suggested rewrite:** Move the directive into `## Rules` as its own item, "Every entry must name the affected component first.", and leave the rationale in `## Context` as "The support team searches the notes by component."

### Finding 2

- **Rule id:** R1 Distinguishability
- **Location:** line 11, under `## Rules`
- **Quoted text:** "Never include a ticket number in an entry, since customers cannot open the tracker."
- **Why it fails:** The rule item carries a rationale clause ("since customers cannot open the tracker"). That clause is discretionary context, and R1 asks that rule sections hold only rules.
- **Severity:** Minor — the rule is clearly mandatory and checkable against output; only the structural separation could be improved.
- **Suggested rewrite:** Keep "Never include a ticket number in an entry." in `## Rules` and move the rationale to `## Context` as "Customers cannot open the tracker."

## Not flagged

- **Line 5** ("Release notes are generated from merged pull requests once a week.") is a fact about the source and cadence, not a directive, and is correctly in `## Context`.
- **Line 7** ("The bot was moved off the legacy pipeline in 2025.") is historical background and is correctly in `## Context`.
- **Line 12** ("Tag each entry with exactly one of `added`, `changed`, or `fixed`.") is mandatory (R2), checkable against output (R3), and a single obligation (R4).
- **R2:** no rule has hedged or ambiguous strength; all three use "must", "never", or an unhedged imperative.
- **R3:** all three rules can be checked against the generated entries.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision (component-first ordering, ticket-number exclusion, and tagging are independent), so no precedence statement is needed.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document already has the right structure (a labeled `## Context` section and a labeled `## Rules` section), and its rules are explicit in strength, verifiable, atomic, and free of conflicts. The one material defect is that the component-first requirement is buried in `## Context`, where it can be read as background and missed. The one minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`. Both are fixed by moving text between the two existing sections without changing its meaning, and neither needs an author decision.

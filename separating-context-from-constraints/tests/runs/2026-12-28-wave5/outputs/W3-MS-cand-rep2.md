# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).
Line numbers count from the `# release-notes-bot` heading as line 1.

## Statement classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Release notes are generated from merged pull requests once a week." | Informs; load-bearing fact (source and cadence) |
| 6 | "Every entry must name the affected component first, …" | Directs; binding rule (mandatory) |
| 6 | "… because the support team searches the notes by component." | Informs; discretionary context (rationale) |
| 7 | "The bot was moved off the legacy pipeline in 2025." | Informs; discretionary context (history) |
| 11 | "Never include a ticket number in an entry, …" | Directs; binding rule (mandatory) |
| 11 | "… since customers cannot open the tracker." | Informs; discretionary context (rationale) |
| 12 | "Tag each entry with exactly one of `added`, `changed`, or `fixed`." | Directs; binding rule (mandatory) |

## Findings

### Finding 1 — R1 Distinguishability

- **Rule id:** R1
- **Location:** line 6, `## Context`.
- **Quoted text:** "Every entry must name the affected component first, because the support team searches the notes by component."
- **Why it fails:** The sentence is a mandatory binding rule ("must"), but it sits in the middle of the `## Context` section between a pipeline fact and a history note. The document has a dedicated `## Rules` section, so a reader will treat that section as the complete rule list and can miss this obligation. Its section placement signals background, not a requirement.
- **Severity:** Material — a rule can plausibly be missed, omitting an obligation.
- **Suggested rewrite:** Move the directive into `## Rules` as its own item and leave the rationale in `## Context`:
  - In `## Rules`: "Every entry must name the affected component first."
  - In `## Context`: "Entries name the component first because the support team searches the notes by component."

### Finding 2 — R1 Distinguishability

- **Rule id:** R1
- **Location:** line 11, `## Rules`, first item.
- **Quoted text:** "Never include a ticket number in an entry, since customers cannot open the tracker."
- **Why it fails:** The rule itself is correctly placed, explicit in strength, and checkable, but the trailing clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section. R1 asks that rule sections stay free of context.
- **Severity:** Minor — the intended behavior stays clear and checkable; only the structural separation could be improved.
- **Suggested rewrite:** Split the rule from its rationale, keeping the causal claim:
  - In `## Rules`: "Never include a ticket number in an entry."
  - In `## Context`: "Entries omit ticket numbers because customers cannot open the tracker."

## Not flagged

- **Line 5** ("Release notes are generated from merged pull requests once a week.") is a load-bearing fact, not a directive, and is correctly in `## Context`.
- **Line 7** ("The bot was moved off the legacy pipeline in 2025.") is discretionary history, correctly in `## Context`.
- **Line 12** ("Tag each entry with exactly one of `added`, `changed`, or `fixed`.") is correctly placed, mandatory, checkable against output, and a single obligation.
- **R2:** no hedged or ambiguous strength; all three rules use mandatory wording ("must", "Never", imperative "exactly one").
- **R3:** all three rules can be checked against the generated entries.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings; neither carries a secondary rule id).

The document is close to well separated: it has labeled `## Context` and `## Rules` sections, and its rules are explicit in strength, checkable, atomic, and free of conflicts. The one material defect is that the component-first requirement is a mandatory rule stranded in `## Context`, where a reader relying on `## Rules` would miss it. The one minor defect is a rationale clause inside the ticket-number rule. Both are fixed by moving text between the two existing sections without changing any policy, and neither requires an author decision.

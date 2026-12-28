# Audit: release-notes-bot — separation of context from constraints

Surface classification: a standalone document of more than one paragraph, so long-form; its binding rules belong in a dedicated labeled section (`## Rules`).

## Statement classification

| Line | Statement | Role |
| --- | --- | --- |
| 5 | "Release notes are generated from merged pull requests once a week." | Load-bearing fact (source and cadence) |
| 6 | "Every entry must name the affected component first, …" | Binding rule (mandatory) |
| 6 | "… because the support team searches the notes by component." | Discretionary context (rationale) |
| 7 | "The bot was moved off the legacy pipeline in 2025." | Discretionary context (history) |
| 11 | "Never include a ticket number in an entry, …" | Binding rule (mandatory) |
| 11 | "… since customers cannot open the tracker." | Discretionary context (rationale) |
| 12 | "Tag each entry with exactly one of `added`, `changed`, or `fixed`." | Binding rule (mandatory) |

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a mandatory binding rule ("must"), but it sits in the middle of the `## Context` section between two background sentences, not in `## Rules`. Its placement does not signal that it binds, and a reader who treats `## Rules` as the full list of obligations will miss it.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item and leave the rationale in `## Context`.
- In `## Rules`: "Every entry must name the affected component first."
- In `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule is correctly placed, mandatory and checkable, but the trailing clause "since customers cannot open the tracker" is rationale, and R1 asks that rule sections stay free of discretionary context.
Severity: minor — the intended behavior stays clear and checkable.
Suggested rewrite: split the statement.
- In `## Rules`: "Never include a ticket number in an entry."
- In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, the generation source and cadence sentence, is a load-bearing fact and is correctly placed in `## Context`.
- Line 7, the legacy-pipeline sentence, is historical background and is correctly placed in `## Context`.
- Line 12, the tagging rule, is mandatory ("exactly one of"), checkable against output, a single obligation, and correctly placed in `## Rules`.
- R2: no rule has ambiguous strength; all three use "must", "never" or an unhedged imperative.
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Component-first ordering, the ticket-number ban and the single tag do not conflict.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document has the right structure, a labeled `## Context` section and a labeled `## Rules` section, and its rules are explicit in strength, verifiable, atomic and free of conflicts. Its one material defect is a mandatory rule (name the affected component first) buried in `## Context`, where it is likely to be read as background and missed. Its one minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`. Both are fixed by moving text without changing any policy, and neither needs an author decision.

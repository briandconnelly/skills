# Audit: release-notes-bot

Audited for separation of binding rules from context, using rules R1–R5 of the separating-context-from-constraints skill.

The target is a standalone document of more than one paragraph, so it is long-form: its binding rules belong in a dedicated labeled section, and that section should hold only rules.

## Statement classification

| Line | Statement | Role |
| --- | --- | --- |
| 5 | "Release notes are generated from merged pull requests once a week." | Load-bearing fact (source and cadence) |
| 6 | "Every entry must name the affected component first, …" | Binding rule |
| 6 | "… because the support team searches the notes by component." | Discretionary context (rationale) |
| 7 | "The bot was moved off the legacy pipeline in 2025." | Discretionary context (history) |
| 11 | "Never include a ticket number in an entry, …" | Binding rule |
| 11 | "… since customers cannot open the tracker." | Discretionary context (rationale) |
| 12 | "Tag each entry with exactly one of `added`, `changed`, or `fixed`." | Binding rule |

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a mandatory binding rule ("must"), but it sits in the middle of the `## Context` section between a pipeline fact and a history sentence, while the document has a dedicated `## Rules` section that does not contain it. An agent or reviewer who treats `## Rules` as the complete rule list will miss the obligation, and it cannot be checked alongside the other rules.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item and leave the rationale in `## Context`.
- In `## Rules`: "Every entry must name the affected component first."
- In `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule is clear, mandatory, and checkable, but the trailing clause "since customers cannot open the tracker" is rationale, which is discretionary context inside the rule section. R1 asks that rule sections stay free of discretionary context.
Severity: minor. The intended behavior remains clear and checkable; only the structural separation could be improved.
Suggested rewrite: split the statement without changing its strength.
- In `## Rules`: "Never include a ticket number in an entry."
- In `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, the weekly-generation sentence, is a load-bearing fact about the bot's source and cadence; it does not direct behavior and is correctly placed in `## Context`.
- Line 7, the legacy-pipeline sentence, is historical background and is correctly placed in `## Context`.
- Line 12, the tagging rule, is in the rule section, has explicit mandatory strength ("exactly one of"), is checkable against output, and states a single obligation.
- R2: no rule is hedged; "must", "Never", and the imperative "Tag … exactly one" all signal mandatory strength.
- R3: all three rules can be checked against the generated notes.
- R4: no rule bundles independently checkable obligations; "name the affected component first" is one obligation about what leads the entry.
- R5: no two rules prescribe incompatible outcomes. The component-first rule governs what the entry names first, and the tagging rule does not say where the tag goes, so they do not conflict on any realistic entry.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total).
Neither finding carries a secondary rule id, so the per-rule total equals the number of findings.

The document already has the right structure, with separate `## Context` and `## Rules` sections, and its three rules are all mandatory, checkable, and atomic. The one material defect is that the component-first rule is in `## Context` instead of `## Rules`, where a reader relying on the rule section would miss it. The minor defect is a rationale clause attached to the ticket-number rule inside `## Rules`. Both rewrites are pure relocations that preserve meaning and strength, so no author decision is needed.

# Audit: release-notes-bot — separation of context from constraints

## Surface classification

The target is a standalone document of more than one paragraph, so it is long-form: its binding rules belong in a dedicated labeled section.
It has one (`## Rules`, line 9), alongside a `## Context` section (line 3).

## Statement classification

| Line | Statement | Role |
|---|---|---|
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
Why it fails: this is a mandatory rule ("must") about every entry, but it sits in the middle of the `## Context` section between two purely informative sentences. The document has a `## Rules` section, so a reader will treat that list as the complete set of obligations and miss this one.
Severity: material — the obligation can plausibly be missed, and it is absent from the list a checker would verify against.
Suggested rewrite: split the sentence, keeping strength and wording.
- Add to `## Rules`: "Every entry must name the affected component first."
- Leave in `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule item carries a rationale clause ("since customers cannot open the tracker"), which is discretionary context. R1 asks that rule sections contain no discretionary context.
Severity: minor — the obligation is still clear, mandatory, and checkable against output; only the separation could be improved.
Suggested rewrite: split the sentence, keeping strength and wording.
- Keep in `## Rules`: "Never include a ticket number in an entry."
- Move to `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5 (generation source and cadence) is a load-bearing fact that informs rather than directs; it is correctly outside `## Rules`.
- Line 7 (legacy-pipeline history) is discretionary context and is correctly placed in `## Context`.
- Line 12 (tag rule) is clean: correctly placed, mandatory ("exactly one of"), checkable against output, and a single obligation.
- R2: all three rules have unambiguous mandatory strength ("must", "Never", "exactly one of"); there are no hedges.
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. "Name the affected component first" and "tag each entry" are both satisfiable, because the document does not fix where the tag goes.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Neither finding carries a secondary rule id, so the per-rule total equals the two findings.

The document is largely well separated: it has labeled context and rules sections, and every rule is mandatory, checkable, and atomic, with no reachable conflicts. The one material defect is the component-first requirement stranded in `## Context`, where it reads as background and is missing from the rule list. The minor defect is the mirror image: a rationale clause inside a rule item. Both are fixed by splitting the sentence and moving each half to its section; neither needs an author decision, and neither rewrite changes policy.

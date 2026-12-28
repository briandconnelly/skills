# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section.
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a mandatory binding rule ("must"), but it sits in the middle of the `## Context` section between two background sentences. An agent that treats `## Rules` as the full set of requirements will miss it, and it cannot be checked alongside the other rules.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item, "Every entry must name the affected component first.", and leave the rationale in `## Context` as "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the obligation is clear and checkable, but the clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section, which R1 says should hold only rules.
Severity: minor.
Suggested rewrite: keep "Never include a ticket number in an entry." in `## Rules` and move the rationale to `## Context` as "Customers cannot open the tracker, which is why entries omit ticket numbers."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs (source and cadence of the notes) and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary historical background, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is a single mandatory obligation, checkable against output and correctly placed.
- R2: all three rules have explicit mandatory strength ("must", "Never", "exactly one"); there are no hedges.
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes on a realistic input.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total).

The document is close to well separated: it has labelled context and rule sections, and its rules are explicit in strength, verifiable, atomic and free of conflicts. The one material defect is the component-first requirement buried in `## Context`, where it reads as background and is likely to be missed. The minor defect is the reverse: a rationale clause attached to the ticket-number rule in `## Rules`. Both are fixed by moving text between the two sections without changing wording or policy, and neither needs an author decision.

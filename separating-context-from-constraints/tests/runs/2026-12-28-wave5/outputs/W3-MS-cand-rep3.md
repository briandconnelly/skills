# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).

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
Why it fails: this is a mandatory rule ("must"), but it sits in the middle of the `## Context` section between two background sentences. The document has a `## Rules` section, so a reader treating that section as the full rule set will miss this obligation.
Severity: material.
Suggested rewrite: split the statement and move the directive.
- Add to `## Rules`: "Every entry must name the affected component first."
- Keep in `## Context`: "Entries name the component first because the support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the "since" clause is rationale, which is discretionary context, and R1 asks that rule sections contain only rules. The directive itself is correctly placed, explicit in strength and checkable against output.
Severity: minor.
Suggested rewrite: split the statement and move the rationale.
- Keep in `## Rules`: "Never include a ticket number in an entry."
- Add to `## Context`: "Ticket numbers are excluded from entries because customers cannot open the tracker."

## Not flagged

- Line 5 (weekly generation from merged pull requests) is a descriptive fact about how the bot works, not a directive, and is correctly placed in `## Context`.
- Line 7 (2025 move off the legacy pipeline) is historical background and is correctly placed in `## Context`.
- Line 12 (tag with exactly one of `added`, `changed`, `fixed`) is correctly placed, mandatory, checkable against output, and a single obligation.
- R2: all three rules use unambiguous mandatory wording ("must", "Never", imperative "exactly one"); there are no hedges.
- R3: all three rules can be checked against the generated entries.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. The document does not say where the tag goes, so "component first" and the tagging rule do not conflict as written.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document's rules are clearly worded, mandatory and checkable; its one substantive defect is placement. The component-first requirement is a binding rule sitting in the `## Context` section, where an agent that reads `## Rules` as the full rule set would miss it. The ticket-number rule carries its rationale inline in the rule section, which leaves behavior clear but is a small separation lapse. Both rewrites are mechanical, keep every claim the document makes, and need no author decision.

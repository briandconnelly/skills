# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).
Line numbers count from the `# release-notes-bot` heading as line 1.

## Statement classification

| Line | Statement | Role |
| --- | --- | --- |
| 5 | "Release notes are generated from merged pull requests once a week." | Load-bearing fact (source and cadence) |
| 6 | "Every entry must name the affected component first, because the support team searches the notes by component." | Binding rule plus rationale clause |
| 7 | "The bot was moved off the legacy pipeline in 2025." | Discretionary context |
| 11 | "Never include a ticket number in an entry, since customers cannot open the tracker." | Binding rule plus rationale clause |
| 12 | "Tag each entry with exactly one of `added`, `changed`, or `fixed`." | Binding rule |

## Findings

### Finding 1

- **Rule id:** R1 Distinguishability
- **Location:** line 6, under `## Context`
- **Quoted text:** "Every entry must name the affected component first, because the support team searches the notes by component."
- **Why it fails:** This is a mandatory rule ("must") about the shape of every entry, but it sits in the middle of the Context section between two informative sentences. The document has a `## Rules` section, and this rule is not in it, so a reader who treats `## Rules` as the full list of requirements will miss it.
- **Severity:** Material — an obligation can plausibly be omitted.
- **Suggested rewrite:** Move the directive into `## Rules` as its own item and leave the rationale in `## Context`:
  - In `## Rules`: "Every entry must name the affected component first."
  - In `## Context`: "The support team searches the notes by component."

### Finding 2

- **Rule id:** R1 Distinguishability
- **Location:** line 11, under `## Rules`
- **Quoted text:** "Never include a ticket number in an entry, since customers cannot open the tracker."
- **Why it fails:** The rule is in the right section, mandatory and checkable, but the clause "since customers cannot open the tracker" is rationale (discretionary context) carried inside the rule section. R1 asks rule sections to hold rules only.
- **Severity:** Minor — the intended behavior stays clear and checkable; only the structural separation is affected.
- **Suggested rewrite:** Split the statement without changing its strength:
  - In `## Rules`: "Never include a ticket number in an entry."
  - In `## Context`: "Customers cannot open the tracker."

## Not flagged

- **Line 5** is a descriptive fact about where the notes come from and how often; it informs rather than directs and is correctly placed in `## Context`.
- **Line 7** is historical background that degrades gracefully if lost and is correctly placed in `## Context`.
- **Line 12** is correctly placed, mandatory ("exactly one of"), checkable against output, and a single obligation.
- **R2:** all three rules state mandatory strength ("must", "Never", "exactly one of"); there are no hedges.
- **R3:** all three rules can be checked against the generated entries.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** component-first ordering, the ticket-number ban, and the single-tag requirement govern different aspects of an entry and cannot conflict on a realistic input.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings total; no secondary rule ids, so the per-rule total equals the finding count).

The document is mostly well separated: it has a labeled rules section, and every rule in the document is explicit in strength, verifiable, atomic, and free of conflicts. The one substantive defect is that the component-first requirement is buried in the Context section, where it reads as background and can be missed. The smaller defect is the reverse: a rationale clause attached to the ticket-number rule inside the Rules section. Both rewrites are mechanical moves that preserve wording and strength, and neither needs an author decision.

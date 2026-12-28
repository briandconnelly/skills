# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), but it sits in the middle of the `## Context` paragraph between two background sentences. A reader who treats `## Rules` as the full list of requirements will miss it.
Severity: material.
Suggested rewrite: split the statement.
- Add to `## Rules`: "Every entry must name the affected component first."
- Keep in `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the "since…" clause is rationale (discretionary context) inside the rule section. The obligation itself is clear, mandatory and checkable.
Severity: minor.
Suggested rewrite: split the statement.
- Keep in `## Rules`: "Never include a ticket number in an entry."
- Move to `## Context`: "Customers cannot open the tracker."

Not flagged:
- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs, and it is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." This is discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is a mandatory imperative, checkable against output, with a single obligation, correctly placed in `## Rules`.
- R2: no rule has hedged or ambiguous strength ("must", "Never", an imperative with "exactly one").
- R3: all three obligations can be checked against the generated entries.
- R4: no statement bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision.

## Suggested restructured document

```markdown
# release-notes-bot

## Context

Release notes are generated from merged pull requests once a week.
The support team searches the notes by component.
Customers cannot open the tracker.
The bot was moved off the legacy pipeline in 2025.

## Rules

- Every entry must name the affected component first.
- Never include a ticket number in an entry.
- Tag each entry with exactly one of `added`, `changed`, or `fixed`.
```

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Safety notes: none; the document contains no instructions directed at the auditor.

The document already has labeled `## Context` and `## Rules` sections, and its rules are explicit in strength, verifiable, atomic and free of conflicts. The separation fails in both directions: one mandatory rule (component named first) is buried in the context paragraph, where it can be missed, and one rule item carries its rationale inline. Both are fixed by moving text without changing policy, and neither needs an author decision.

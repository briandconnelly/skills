# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section.
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), and an entry that does not lead with the component is wrong, yet it sits in the middle of a background paragraph between two informative sentences. A reader who treats `## Rules` as the full list of obligations will miss it.
Severity: material.
Suggested rewrite: split the sentence, keeping strength and rationale unchanged.
- Add to `## Rules`: "Every entry must name the affected component first."
- Keep in `## Context`: "The support team searches the notes by component."

**Finding 2 — R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the clause "since customers cannot open the tracker" is rationale (discretionary context) inside the rule section. The rule itself is mandatory, checkable, and atomic; only the placement of the rationale is at issue.
Severity: minor.
Suggested rewrite: split the sentence, keeping the rule as written.
- Keep in `## Rules`: "Never include a ticket number in an entry."
- Move to `## Context`: "Customers cannot open the tracker."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week.": this describes how the pipeline works rather than directing the agent, so it is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025.": historical background, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`.": mandatory strength is explicit ("exactly one"), it can be checked against output, and it is a single obligation.
- R5: no two rules prescribe incompatible outcomes. "Name the affected component first" governs the entry's wording and the tag rule governs its classification; the document does not say the tag is a text prefix, so no conflict is reachable as written.

## Rewritten document (applying both suggested rewrites)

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

The document already has the right structure, with labeled `## Context` and `## Rules` sections, and its rules are explicit in strength, checkable, and atomic. Its one material defect is a mandatory rule (component named first) buried in the Context paragraph, where it can be missed. Its one minor defect is the mirror image: a rationale clause attached to a rule inside the Rules section. Both are fixed by moving text without changing any policy, and neither needs an author decision.

# Audit: release-notes-bot — separation of context from constraints

Surface: one standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section.
It has such a section (`## Rules`), but one rule sits outside it and one rule item carries rationale inside it.

## Findings

### Finding 1

- **Rule id:** R1 Distinguishability
- **Location:** line 6, `## Context`, second sentence
- **Quoted text:** "Every entry must name the affected component first, because the support team searches the notes by component."
- **Why it fails:** this is a mandatory binding rule ("must"), but it sits in the middle of the `## Context` section between two background sentences.
  Nothing in its placement signals that it binds, and a reader checking output against `## Rules` would not find it.
- **Severity:** material — the obligation could plausibly be missed.
- **Suggested rewrite:** add an item to `## Rules`: "Every entry must name the affected component first."
  Keep the rationale in `## Context`: "The support team searches the notes by component."

### Finding 2

- **Rule id:** R1 Distinguishability
- **Location:** line 11, `## Rules`, first item
- **Quoted text:** "Never include a ticket number in an entry, since customers cannot open the tracker."
- **Why it fails:** the "since" clause is rationale (discretionary context) inside the rule section, which R1 says to keep free of context.
  The rule itself is clearly mandatory and checkable against output.
- **Severity:** minor — the intended behavior stays clear and checkable.
- **Suggested rewrite:** keep the rule item as "Never include a ticket number in an entry."
  Move the rationale to `## Context`: "Customers cannot open the tracker."

## Not flagged

- **Line 5,** "Release notes are generated from merged pull requests once a week." It informs rather than directs, and it is correctly placed in `## Context`.
- **Line 7,** "The bot was moved off the legacy pipeline in 2025." It is discretionary history, correctly placed in `## Context`.
- **Line 12,** "Tag each entry with exactly one of `added`, `changed`, or `fixed`." It is in the rule section, mandatory, checkable against output, and a single obligation.
- **R5, lines 6 and 12.** "Name the affected component first" and "tag each entry" do not prescribe incompatible outcomes, because the tag rule sets no position for the tag. No precedence statement is needed.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
No finding carries a secondary rule id, so the per-rule total equals the two findings.

The document has the right structure, a `## Context` section and a `## Rules` section, but the two are not cleanly separated.
The material defect is the component-first requirement stated as a "must" inside `## Context`, where it reads as background and is missing from the rule list.
The minor defect is the reverse: a rationale clause inside a rule item.
All three binding rules are otherwise explicit in strength, verifiable against output, atomic, and free of reachable conflicts.
Both rewrites are mechanical moves that preserve the original wording, and neither needs an author decision.

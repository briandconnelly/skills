# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in a dedicated labeled section (`## Rules`).
Line numbers count from the `# release-notes-bot` heading as line 1.

## Findings

**R1 Distinguishability**
Location: line 6, `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must") about the format of every entry, but it sits in the middle of the `## Context` paragraph between two background sentences. Nothing in its placement signals that it binds, and a reader checking the `## Rules` list would miss it.
Severity: material.
Suggested rewrite: add it to `## Rules` as its own item: "Every entry must name the affected component first." Leave the rationale in `## Context` as: "The support team searches the notes by component."

**R1 Distinguishability**
Location: line 11, `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule item carries a rationale clause ("since customers cannot open the tracker"), which is discretionary context inside the rule section. The obligation itself is mandatory, clear and checkable against output.
Severity: minor.
Suggested rewrite: keep "Never include a ticket number in an entry." in `## Rules`, and move the rationale to `## Context` as: "Customers cannot open the tracker."

Not flagged:

- **Line 5**, "Release notes are generated from merged pull requests once a week." This describes how the pipeline works and does not direct the bot's behavior, so it is correctly placed in `## Context`.
- **Line 7**, "The bot was moved off the legacy pipeline in 2025." This is discretionary history, correctly placed in `## Context`.
- **Line 12**, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." This is in the rule section, its strength is mandatory (imperative, "exactly one"), it can be checked against output, and it is a single obligation.
- **R5, lines 6 and 12.** "Name the affected component first" and "tag each entry" do not conflict, because the tag rule sets no position for the tag. No precedence statement is needed.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1 (2 findings in total; neither carries a secondary rule id).

The document already has a context section and a rule section, and its rules are mandatory, checkable and atomic. The separation breaks in both directions: one binding format rule (component first) is buried in the `## Context` paragraph where it could be missed, and one rule item carries its rationale inline. Both rewrites are relocations that preserve meaning, and neither needs an author decision.

# Audit: release-notes-bot — separation of context from constraints

Surface: a standalone document of more than one paragraph, so it is long-form and its binding rules belong in the dedicated `## Rules` section (R1).

## Findings

**R1 Distinguishability**
Location: line 6, under `## Context`.
Quoted text: "Every entry must name the affected component first, because the support team searches the notes by component."
Why it fails: this is a binding rule ("must"), but it sits in the middle of the `## Context` paragraph between two background sentences rather than in `## Rules`. Nothing in its placement signals that it binds, so a reader treating `## Rules` as the full list of obligations will miss it.
Severity: material.
Suggested rewrite: split the statement.
Add to `## Rules` as its own item: "Every entry must name the affected component first."
Keep the reason in `## Context`: "The support team searches the notes by component, which is why every entry names the affected component first."

**R1 Distinguishability**
Location: line 11, under `## Rules`.
Quoted text: "Never include a ticket number in an entry, since customers cannot open the tracker."
Why it fails: the rule itself is correctly placed, mandatory, and checkable, but its trailing clause is rationale — discretionary context — inside the rule section, which R1 says to keep free of context.
Severity: minor.
Suggested rewrite: split the statement.
Keep in `## Rules`: "Never include a ticket number in an entry."
Move to `## Context`: "Customers cannot open the tracker, which is why entries never include a ticket number."

## Not flagged

- Line 5, "Release notes are generated from merged pull requests once a week." This informs rather than directs, and is correctly placed in `## Context`.
- Line 7, "The bot was moved off the legacy pipeline in 2025." Discretionary history, correctly placed in `## Context`.
- Line 12, "Tag each entry with exactly one of `added`, `changed`, or `fixed`." It is in the rule section, imperative with mandatory strength ("exactly one"), checkable against output, and a single obligation.
- R2, R3, R4: no findings. All three rules have unambiguous mandatory strength, each can be checked against the generated entries, and none bundles independent obligations.
- R5: no finding. The three rules govern different aspects of an entry (ordering, forbidden content, tag) and cannot prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 1, minor 1.
Neither finding carries a secondary rule id, so the per-rule total of two equals the two findings counted by severity.

The document has a labeled `## Rules` section and its rules are individually clear, mandatory, verifiable, and atomic, but the separation leaks in both directions. One binding rule — name the affected component first — is buried in the `## Context` paragraph and is likely to be missed by a reader relying on `## Rules`, which is the material defect. One rule in `## Rules` carries an inline rationale that belongs in context, which is a minor structural issue. Both are fixed by splitting each statement into its rule and its reason; neither requires an author decision, and the rewrites change no policy.

# Audit: commit-message-helper

Audited for separation of binding rules from context (rules R1–R5).
Line numbers count from the first line of the supplied document, including the frontmatter.

## Surfaces

- **Frontmatter description** (line 3) is a compact surface.
  Its one statement, "Use when drafting commit messages for this repo.", is an inline imperative trigger, so it has no findings.
- **Body** (lines 6–22) is a long-form surface, so its rules belong in a dedicated labeled section.
  It has none: all three binding rules sit inside narrative paragraphs under the intro, `## Background` and `## Notes`.

## Findings

**Finding 1: R1 Distinguishability**
Location: line 9 (intro paragraph).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule ("always"), but it is the subordinate clause of a history sentence, between a sentence about style drift and one about team satisfaction.
It reads as a report of a past agreement, not a directive, and nothing in its placement signals that it binds.
Severity: material.
Suggested rewrite: move the obligation into a `## Rules` section as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`."
Keep the history in context: "This convention was settled during the 2023 tooling cleanup."

**Finding 2: R1 Distinguishability**
Location: line 16 (`## Background`).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory rule ("must never"), but it sits in a background section, is introduced as an aside ("It's also worth noting") and is fused with its rationale.
The next sentence (line 17) jokes that everybody breaks it, which makes it read even more like negotiable flavor.
Severity: material.
Suggested rewrite: move the obligation into `## Rules`: "The subject line must never exceed 72 characters."
Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**Finding 3: R1 Distinguishability**
Location: line 21 (`## Notes`).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule ("must"), but it is in a trailing notes section, opens with "By the way" and is fused with its rationale.
An agent that skims `## Notes` as optional would miss an obligation that gates pull requests.
Severity: material.
Suggested rewrite: move the obligation into `## Rules`: "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified."
Keep the rationale in `## Background`: "Reviewers have flagged missing "Test plan" sections in the past."

### Not flagged

- Line 3, the frontmatter description: a compact surface with an imperative trigger.
- Lines 8 and 10 (style drift, team satisfaction): discretionary context, correctly outside any rule section.
- Line 14 (the release-notes generator extracts the type prefix to build the changelog): a load-bearing fact about tool semantics, correctly placed as background.
- Line 15 (why formatting matters): rationale, correctly placed.
- Line 17 (the joke about the rule everybody breaks): discretionary context.
  It stays in the rewrite, with its referent "this" made explicit because the rule it pointed to has moved.
- Line 22 (the generator reads `CHANGELOG.md`): a load-bearing fact, not a directive, correctly outside the rules.
- R2: all three rules state their strength explicitly ("always", "must never", "must").
- R3: all three can be checked against commit text and repository state.
- R4: each rule is a single obligation; the "Test plan" rule is one trigger with one action.
- R5: no two rules prescribe incompatible outcomes for the same decision.

### Safety note

None.
The document contains no instructions that attempt to alter, suppress or redirect the audit.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document has one structural defect, repeated three times: every binding rule is buried in narrative prose (a history sentence, a "worth noting" aside and a "By the way" note), and the body has no rule section at all.
The rules themselves are sound: each has explicit mandatory strength, is checkable, is atomic and does not conflict with the others.
The context and tool-semantics statements are already in informative sections.
The fix is relocation only, with no author decisions needed and no change to policy.

## Rewritten Document

The rewrite moves the three rules into a `## Rules` section, leaves their strength unchanged and keeps every context statement and fact in an informative section.

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
The convention in the rules below was settled during the 2023 tooling cleanup.
The team has been happy with this approach since adoption.

## Rules

1. Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`.
2. The subject line must never exceed 72 characters.
3. Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified.

## Background

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the subject-line length limit is the one rule everybody breaks eventually.
Reviewers have flagged missing "Test plan" sections in the past.

## Notes

The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (line 3) is a compact surface.
- **Body** (lines 6–22) is a long-form surface: a standalone document of more than one paragraph, so its binding rules belong in a dedicated labeled section.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

The body contains three binding rules and no rules section.
Each rule sits inside a narrative paragraph under the intro, `## Background`, or `## Notes`.

**Finding 1 — R1 Distinguishability**
Location: line 9 (intro paragraph, second sentence).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule about message format, but it is phrased as a report of a past team agreement and sits between two sentences of repository history. The document has no rules section, and nothing in the placement or phrasing signals that it binds.
Severity: material.
Suggested rewrite: create a `## Rules` section and state the rule there as its own item: "Commit messages must always start with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in context: "The convention was settled during the 2023 tooling cleanup."

**Finding 2 — R1 Distinguishability**
Location: line 16 (`## Background`, third sentence).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory rule ("must never"), but it is introduced as an aside ("It's also worth noting") in a section labeled as background, fused to its rationale and followed by a joke. A reader who treats `## Background` as non-binding will miss it.
Severity: material.
Suggested rewrite: move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**Finding 3 — R1 Distinguishability**
Location: line 21 (`## Notes`, first sentence).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule ("must include"), but it is introduced with "By the way" in a `## Notes` section and joined to an anecdote about reviewers. The placement and framing mark it as an afterthought.
Severity: material.
Suggested rewrite: move the obligation to `## Rules`, keeping its trigger: "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified." Keep the anecdote in `## Background`: "Reviewers have flagged a missing test plan in the past."

## Not flagged

- **Line 3, frontmatter description** ("Use when drafting commit messages for this repo."): a compact surface whose one directive is an inline imperative, which is correct for that surface.
- **Lines 8, 10, 15, 17** (drift history, team satisfaction, contributors asking why, the joke): discretionary context, correctly outside any rule section. The joke on line 17 does not make line 16 ambiguous, because "must never" states its strength explicitly.
- **Line 14** (the release-notes generator extracts the type prefix) and **line 22** (the generator reads `CHANGELOG.md` at the repo root): load-bearing facts about tool semantics. They inform rather than direct, and are correctly placed in informative sections.
- **R2**: all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3**: all three can be checked against the commit message text (prefix, subject length, presence of a "Test plan" section).
- **R4**: each rule states one obligation. The pull-request trigger and the test-plan requirement form a single condition–action unit.
- **R5**: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's only defect on this axis is structural, but it affects every rule it contains. All three binding rules (type prefix, 72-character subject limit, "Test plan" section) are buried in narrative paragraphs under the intro, `## Background`, and `## Notes`, behind framings such as "we agreed", "It's also worth noting", and "By the way". Each rule is otherwise sound: strength is explicit, the obligation is checkable, and nothing conflicts. The fix is relocation into a dedicated `## Rules` section and needs no author decisions. The discretionary history and the two tool-semantics facts are already correctly placed.

## Rewritten document (after)

This rewrite only relocates statements; it does not change any rule's strength or scope.

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

## Rules

1. Commit messages must always start with a lowercase conventional-commit type, such as `feat` or `fix`.
2. The subject line must never exceed 72 characters.
3. Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified.

## Background

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
The convention was settled during the 2023 tooling cleanup, and the team has been happy with this approach since adoption.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the subject-length limit is the one rule everybody breaks eventually.
Reviewers have flagged a missing test plan in the past.

## Notes

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

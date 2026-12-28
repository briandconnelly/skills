# Audit: `commit-message-helper` — separation of context from constraints

The document contains three binding rules, and all three are buried in narrative prose; it has no rules section at all.
That gives three material R1 findings and nothing else.
The rewrite at the end needs no author decisions.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3), compact surface.** "Use when drafting commit messages for this repo." is a single imperative trigger, marked inline as a compact surface requires. No finding.
- **Body (lines 6–22), long-form surface.** It is a standalone document of more than one paragraph, so its rules belong in a dedicated labeled section. It has `## Background` and `## Notes` but no such section.

## Statement classification

| Line | Statement (abridged) | Role |
|---|---|---|
| 8 | "This repository has accumulated commit history from several tools…" | Discretionary context |
| 9 | "…we agreed messages should always start with a lowercase conventional-commit type such as feat or fix." | **Binding rule**, plus history clause (context) |
| 10 | "The team has been happy with this approach since adoption." | Discretionary context |
| 14 | "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog." | Load-bearing fact |
| 15 | "Contributors sometimes ask why we care so much about formatting…" | Discretionary context (rationale) |
| 16 | "…the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines…" | **Binding rule**, plus rationale clause (context) |
| 17 | "People joke that this is the one rule everybody breaks eventually." | Discretionary context |
| 21 | "…before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past." | **Binding rule**, plus rationale clause (context) |
| 22 | "The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements." | Load-bearing fact |

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule on commit-message format, but it is the subordinate clause of a history sentence, sandwiched between two sentences of pure narrative. It is phrased as a report of a past agreement ("we agreed…") rather than as a directive, so nothing in its placement or form signals that it binds.
- **Severity:** Material. The rule could plausibly be read as history and missed, and the release-notes generator depends on the type prefix (line 14).
- **Suggested rewrite:** Move the obligation into a `## Rules` section as its own item: "Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in context: "The convention was settled during the 2023 tooling cleanup."
- **Strength reading:** "should always", together with "settled the convention", is read as mandatory, so there is no R2 finding. "Such as" is kept so the rewrite does not narrow the allowed types to `feat` and `fix`.

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") placed in a section labeled as background and introduced with "It's also worth noting", which frames it as an aside. It is fused with its rationale in one sentence and followed by a joke that everybody breaks it, which makes it read as negotiable.
- **Severity:** Material. A reader who treats `## Background` as non-binding misses a hard length limit.
- **Suggested rewrite:** Move the obligation into `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") in a trailing `## Notes` section, introduced with "By the way" and fused with its rationale. The placement and framing mark it as an afterthought rather than a requirement.
- **Severity:** Material. The obligation is likely to be skipped, and the document itself says its absence has already been flagged by reviewers.
- **Suggested rewrite:** Move the obligation into `## Rules`, keeping its trigger: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in context: "Reviewers have flagged the absence of a "Test plan" section in the past."

### Not flagged

- **Line 3, frontmatter description.** A compact surface whose single instruction is already an inline imperative.
- **Lines 8, 10, 15, 17.** Discretionary context, correctly outside any rule section. Line 17's joke states no exception to the 72-character rule; it stays in context and the rule stays unconditional.
- **Lines 14 and 22.** Load-bearing facts about the release-notes generator. They inform correctness but direct nothing, so they belong outside `## Rules`.
- **R2.** All three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3.** Each rule can be checked against the commit message: the leading type token, the subject-line length, and the presence of a "Test plan" section.
- **R4.** Each rule states one obligation; the Test-plan rule is a single condition–action unit.
- **R5.** No two rules prescribe incompatible outcomes for the same decision.

### Safety note

None. The document contains no instructions directed at an auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0 (3 findings in total; none carries a secondary rule id).

**Overall assessment:** The document's only defect on this axis is placement, but it affects every rule it contains. Its three rules — the conventional-commit type prefix, the 72-character subject limit, and the "Test plan" section — are each embedded in narrative prose in the intro, `## Background` and `## Notes` respectively, introduced by aside markers ("we agreed", "It's also worth noting", "By the way") and fused with history or rationale. Once extracted, the rules are explicit in strength, checkable, atomic and free of conflicts, so the fix is purely structural: add a `## Rules` section, move the three obligations into it, and leave the rationale and the two generator facts where they are.

## Rewritten document

Every original statement is kept. The three sentences that fused a rule with history or rationale are each split into a rule and a context sentence; nothing else is reworded.

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
The convention was settled during the 2023 tooling cleanup.
The team has been happy with this approach since adoption.

## Rules

1. Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`.
2. The subject line must never exceed 72 characters.
3. Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified.

## Background

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the 72-character limit is the one rule everybody breaks eventually.
Reviewers have flagged the absence of a "Test plan" section in the past.

## Notes

The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

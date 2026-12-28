# Audit: `commit-message-helper` — separation of context from constraints

Three binding rules are buried in narrative prose, and the document has no rules section; all three findings are R1, material.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface. Its one statement, "Use when drafting commit messages for this repo.", is an inline imperative. Clean — no findings.
- **Body (lines 6–22)** is a long-form surface, so its binding rules belong in a dedicated labeled section. It has none: its sections are an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong and breaks the changelog extraction described on line 14. It is written as reported history ("we agreed…"), sits between two sentences of repo history, and is in no rules section. Nothing in its placement signals that it binds.
- **Severity:** Material.
- **Suggested rewrite:** Put the obligation in a `## Rules` section: "Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`." Keep the history as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") with a checkable limit. It is introduced as an aside ("It's also worth noting"), fused with its rationale, and placed in a section labeled as background. The joke that follows on line 17 ("the one rule everybody breaks eventually") makes it easier still to read as negotiable.
- **Severity:** Material.
- **Suggested rewrite:** Put the obligation in `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") with a trigger. It is introduced as an afterthought ("By the way"), placed in `## Notes`, and fused with a historical rationale. A reader skimming for requirements has no structural cue that it binds.
- **Severity:** Material.
- **Suggested rewrite:** Put the obligation in `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Lines 8 and 10** (history of style drift; "The team has been happy…") are discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix) is a load-bearing fact about tool semantics, correctly placed in `## Background`.
- **Line 15** (why formatting matters) is rationale, correctly placed.
- **Line 17** ("People joke…") is discretionary context. It is not a hedge on the rule's own wording, so it is not an R2 finding; its effect is covered in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md`) is a load-bearing fact, not a directive, and is acceptable in `## Notes`.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** all three are checkable against the commit message text.
- **R4:** each rule states one obligation; the pull-request trigger and the "Test plan" requirement form one condition–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
|---|---|
| R1 | 3 |
| R2 | 0 |
| R3 | 0 |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|---|---|
| Material | 3 |
| Minor | 0 |

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document's only separation defect is structural. It contains three binding rules (type prefix, 72-character subject limit, "Test plan" section), each mandatory, verifiable and atomic, but each is embedded in narrative under the intro, `## Background` or `## Notes` and introduced as history or an aside. An agent could plausibly absorb the background and miss all three requirements. Moving the three obligations into a `## Rules` section and leaving their rationales behind as context resolves every finding without an author decision, because strength and intent are unambiguous in each case. The frontmatter description and the two tool-semantics facts are correctly formed and placed.

## Illustrative rewrite

This rewrite preserves the meaning of every statement; only placement and phrasing change.

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

## Rules

1. Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`.
2. The subject line must never exceed 72 characters.
3. Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified.

## Background

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
The type-prefix convention was settled during the 2023 tooling cleanup, and the team has been happy with this approach since adoption.
Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the subject-length limit is the one rule everybody breaks eventually.
Reviewers have flagged missing test plans in the past.

## Notes

The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

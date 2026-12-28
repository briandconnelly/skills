# Audit: `commit-message-helper` — separation of context from constraints

## Scope and surfaces

Line numbers count from the first line of the target, with the opening `---` as line 1.

The target has two instruction-bearing surfaces:

- **Frontmatter description (line 3)** — compact surface.
- **Body (lines 6–22)** — long-form standalone document, so its binding rules belong in a dedicated labeled section.

The body has no rules section. All three of its binding rules sit inside narrative paragraphs under the title, `## Background`, and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under the title.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule ("always start with…"), but it is phrased as a past-tense report of a team agreement in the middle of a history paragraph. Nothing in its placement or grammar signals that it directs the agent, so it reads as history.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation into a dedicated `## Rules` section as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history in context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters"), but it is introduced as an aside ("It's also worth noting") in a section labeled as background. It is also fused with its rationale and followed by a joke about everyone breaking it. The placement presents a requirement as negotiable flavor.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation into `## Rules`: "Never exceed 72 characters in the subject line." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include"), but it is introduced with "By the way" in a trailing `## Notes` section and fused with its rationale. It is the last place a reader would look for a requirement, and nothing structurally marks it as binding.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation into `## Rules`, keeping its trigger: "Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified." Keep the rationale in context: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 3**, "Use when drafting commit messages for this repo." — a compact surface marked inline with an imperative sentence, which satisfies R1.
- **Lines 8 and 10**, the history of style drift and "The team has been happy with this approach since adoption." — discretionary context, correctly outside any rule section.
- **Line 14**, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog." — a load-bearing fact about tool semantics that informs rather than directs; correctly placed.
- **Line 15**, "Contributors sometimes ask why we care so much about formatting…" — discretionary rationale; correctly placed.
- **Line 17**, "People joke that this is the one rule everybody breaks eventually." — discretionary context. It does not make the rule's strength ambiguous, because "must never" is explicit, so there is no R2 finding. Once the 72-character rule moves, "this" loses its referent; the rewrite below names the limit explicitly.
- **Line 22**, "The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements." — a load-bearing environment fact; correctly outside rules.
- **R2:** all three rules use explicit mandatory wording ("always", "must never", "must").
- **R3:** each rule is checkable against the commit message (type prefix and case, subject length, presence of a "Test plan" section).
- **R4:** each rule states one obligation; the pull-request rule is a single trigger–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document's three binding rules are each well formed — explicit in strength, checkable, atomic, and free of conflicts — but none is structurally distinguishable from the narrative around it. The type-prefix rule is a past-tense report in a history paragraph, the 72-character limit is an aside in `## Background`, and the test-plan requirement is a "By the way" in `## Notes`. An agent reading for requirements has no section to find them in and could plausibly treat all three as flavor. The fix is purely structural: add a `## Rules` section holding the three obligations as separate items, and leave rationale, history, and tool facts where they are. No author decisions are needed, because every rewrite preserves the stated strength and meaning.

## Illustrative rewritten document

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

## Rules

1. Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`.
2. Never exceed 72 characters in the subject line.
3. Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified.

## Background

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
The type-prefix convention was settled during the 2023 tooling cleanup, and the team has been happy with it since adoption.
Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the 72-character limit is the one rule everybody breaks eventually.
Reviewers have flagged missing test plans in the past.

## Notes

The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

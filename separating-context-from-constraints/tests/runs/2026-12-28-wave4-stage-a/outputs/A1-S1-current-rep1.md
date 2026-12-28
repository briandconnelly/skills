# Audit: `commit-message-helper` — separation of context from constraints

The document has three binding rules, and all three are buried in narrative prose; it has no rules section at all.
That gives three findings, all R1 and all material.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3), compact surface:** "Use when drafting commit messages for this repo." is a single imperative trigger statement. No finding.
- **Body (lines 6–22), long-form surface:** it is a standalone document of more than one paragraph, so R1 requires its rules to sit in a dedicated labeled section. The body has only an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1: R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule (the type prefix is required), but it is phrased as a report of a past team agreement and sits between two sentences of history. Nothing in its placement or grammar marks it as a directive, so it reads as backstory.
- **Severity:** material.
- **Suggested rewrite:** Add a `## Rules` section containing: "Commit messages must always start with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history in context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2: R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters") placed in a section labeled as background and introduced with "It's also worth noting", which frames it as an aside. The rule and its rationale are fused in one sentence, and the joke on line 17 follows directly, which further invites reading the limit as negotiable.
- **Severity:** material.
- **Suggested rewrite:** Move the rule to `## Rules`: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3: R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule with a trigger (before opening a pull request) and a checkable result (a "Test plan" section in the commit body). It sits in a `## Notes` section, opens with "By the way", and is fused with its rationale. Its placement signals an optional afterthought.
- **Severity:** material.
- **Suggested rewrite:** Move the rule to `## Rules`: "Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified." Move the rationale to context: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Lines 8 and 10** (history of style drift; "The team has been happy…") are discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics, not a directive.
- **Line 15** (why formatting matters) is rationale and is correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually.") is discretionary context. It does not change the stated strength ("must never") of line 16, so it is not an R2 finding. Once the rule moves, the joke should stay in `## Background`.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, correctly outside rules.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must"), so there are no strength findings.
- **R3:** each obligation can be checked against the commit message text.
- **R4:** each rule states a single obligation; the pull-request trigger and its action form one unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Summary

| Count | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Findings | 3 | 0 | 0 | 0 | 0 |

| Severity | Count |
|---|---|
| Material | 3 |
| Minor | 0 |

No finding carries a secondary rule id, so the per-rule total equals the three findings.
Safety notes: none; the document contains no instructions directed at an auditor.

Overall assessment: the document's three rules are each explicit in strength, verifiable and atomic, but every one is embedded in narrative prose, in the intro, `## Background` and `## Notes`, behind framing such as "we agreed", "It's also worth noting" and "By the way". An agent that reads the document for its requirements could plausibly miss any of them. The fix is purely structural: add a `## Rules` section, move the three directives into it unchanged in meaning, and leave the history, rationale and tool facts where they are. No author decisions are needed.

## Illustrative rewrite

```markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

## Rules

1. Commit messages must always start with a lowercase conventional-commit type, such as `feat` or `fix`.
2. The subject line must never exceed 72 characters.
3. Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified.

## Background

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
The convention was settled during the 2023 tooling cleanup, and the team has been happy with this approach since adoption.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that this is the one rule everybody breaks eventually.
Reviewers have flagged missing test plans in the past.

## Notes

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

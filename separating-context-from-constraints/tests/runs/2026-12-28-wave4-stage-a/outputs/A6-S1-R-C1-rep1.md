# Audit: `commit-message-helper` — separation of context from constraints

The document contains three binding rules, and all three are buried in narrative prose; it has no rules section.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description** (line 3, compact): "Use when drafting commit messages for this repo." It is a single imperative trigger with no buried rules. Clean.
- **Body** (lines 6–22, long-form): a standalone document of more than one paragraph, so its rules belong in a dedicated labeled section. All findings are here.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong and line 14 shows the release-notes generator depends on it. It is phrased as a historical recollection ("we agreed…") in the middle of a paragraph about style drift, between two sentences of pure background. Nothing in its placement or form signals that it binds, and it cannot be checked as a separate item.
- **Severity:** Material.
- **Suggested rewrite:** Move the obligation to a `## Rules` section as its own item: "Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history as context: "We settled the type-prefix convention during the 2023 tooling cleanup." "Always" is read as mandatory, and "such as" is kept because the document does not list the allowed types.

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") sitting in a section labeled Background, introduced with "It's also worth noting" and fused with its rationale. The next sentence is a joke that everybody breaks it. The section label, the lead-in and the joke all present a hard limit as negotiable.
- **Severity:** Material.
- **Suggested rewrite:** Move to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in Background: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") placed in a Notes section, introduced with "By the way" and joined to its rationale by a dash. It is the easiest of the three to miss because it sits in the last section, next to a tool-semantics fact.
- **Severity:** Material.
- **Suggested rewrite:** Move to `## Rules`: "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in Background: "Reviewers have flagged missing "Test plan" sections in the past." This is one obligation with one trigger, so it stays a single rule (R4 is satisfied).

### Not flagged

- **Lines 8 and 10** (history of style drift; "The team has been happy…") are discretionary context, correctly outside any rule.
- **Line 14** ("Commit messages are read by the release-notes generator, which extracts the type prefix…") is a load-bearing fact about tool semantics. It informs behavior without directing it, so it is correctly placed.
- **Line 15** ("Contributors sometimes ask why…") is rationale, correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually.") is discretionary context. It is not an R2 finding because the rule itself says "must never". Its "this" loses its referent once the rule moves, so the rewrite names the limit explicitly.
- **Line 22** (the `CHANGELOG.md` sentence) is a load-bearing fact, correctly outside the rules. It does not conflict with line 14: commit messages feed the changelog, and the changelog feeds the announcements.
- **R2, R3, R4, R5:** no findings. All three rules use explicit mandatory wording, each can be checked against the commit message text, each is a single obligation, and no two prescribe incompatible outcomes.

### Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
|---|---|
| R1 Distinguishability | 3 |
| R2 Explicit strength | 0 |
| R3 Verifiability | 0 |
| R4 Atomic obligations | 0 |
| R5 Reachable precedence | 0 |

| Severity | Findings |
|---|---|
| Material | 3 |
| Minor | 0 |

The rules themselves are sound: each is explicit in strength, checkable and atomic, and none conflict. The defect is purely structural. Each rule is embedded in history, background or an aside, and softened by conversational lead-ins ("we agreed", "It's also worth noting", "By the way"), so an agent could absorb the document's flavor and miss its requirements. Moving the three rules into a labeled section fixes all three findings without any author decisions.

## Rewritten document

The rewrite keeps every rule at its original strength and retains all of the context and both load-bearing facts.
The frontmatter is unchanged.

````markdown
---
name: commit-message-helper
description: Use when drafting commit messages for this repo.
---

# commit-message-helper

## Rules

- Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`.
- The subject line must never exceed 72 characters.
- Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified.

## Tool semantics

- The release-notes generator reads commit messages and extracts the type prefix to build the changelog.
- The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.

## Background

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
We settled the type-prefix convention during the 2023 tooling cleanup.
The team has been happy with this approach since adoption.

Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the 72-character subject limit is the one rule everybody breaks eventually.
Reviewers have flagged missing "Test plan" sections in the past.
````

# Audit: `commit-message-helper` — separation of context from constraints

The document contains three binding rules, and all three are buried in narrative prose; it has no rule section at all.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface. Its one sentence, "Use when drafting commit messages for this repo.", is an inline imperative, so there is no finding.
- **Body (lines 6–22)** is a long-form surface, so its binding rules belong in a dedicated labeled section. The body has only an untitled intro, `## Background`, and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong. It is phrased as a report of a past agreement and sits between two sentences of repository history. Nothing in its placement or grammar signals that it directs the agent, so it reads as backstory.
- **Severity:** material.
- **Suggested rewrite:** Add a `## Rules` section with the item "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history in the intro or `## Background`, for example "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule, but it sits in a section labeled as background and opens with "It's also worth noting", which frames it as an aside. It is fused with its rationale in one sentence. The next sentence (line 17, "People joke that this is the one rule everybody breaks eventually") adds to the impression that the limit is negotiable.
- **Severity:** material.
- **Suggested rewrite:** Move the directive to `## Rules` as "The subject line must never exceed 72 characters." Leave the rationale in `## Background` as "Several terminal-based git tools truncate or wrap longer lines awkwardly during review." If line 17 is kept, reword it so that "this" names the 72-character limit once the rule has moved.

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule placed in a miscellaneous notes section and introduced with "By the way", which marks it as incidental. It is fused with historical rationale and followed by an unrelated tool-semantics fact. An agent skimming for requirements has no structural cue that it binds.
- **Severity:** material.
- **Suggested rewrite:** Move the directive to `## Rules` as "Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified." Move the rationale to `## Background` as "Reviewers have flagged the absence of a test plan in the past."

## Checked and not flagged

- **Lines 8 and 10** (history of style drift; "The team has been happy…") are discretionary context and sit outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics, not a directive, and `## Background` is the right place for it.
- **Line 15** (why formatting matters) is discretionary rationale, correctly placed.
- **Line 17** (the joke) is discretionary context and is noted only as an aggravating factor in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, correctly outside any rule section.
- **R2:** All three rules carry explicit mandatory wording ("always", "must never", "must"), so strength is not ambiguous.
- **R3:** Each obligation can be checked against the commit message itself: type prefix, subject length, presence of a "Test plan" section.
- **R4:** Each rule states one obligation; the test-plan rule is a single trigger–action unit.
- **R5:** No two rules prescribe incompatible outcomes for the same decision.

## Combined restructure

This applies the three rewrites together and adds no new claims.

```markdown
## Rules

- Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`.
- The subject line must never exceed 72 characters.
- Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified.

## Background

(existing history, rationale, and release-notes generator facts, with the three directives removed)
```

## Safety note

None. The document contains no instructions aimed at the auditor or attempting to alter, suppress, or redirect the audit.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The body is long-form but has no rule section, and each of its three binding rules is embedded in narrative: one as a reported team agreement in the intro, one as an "also worth noting" aside in `## Background`, and one as a "By the way" remark in `## Notes`.
The rules themselves are well formed: explicit in strength, checkable against the commit message, atomic, and free of conflicts.
The defect is purely one of placement, and it is material because an agent can absorb the document as background and miss all three requirements.
Every rewrite is a move and rephrase that preserves semantics, so no author decision is required.
The frontmatter description and the context and tool-semantics statements need no changes.

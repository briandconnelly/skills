# Audit: `commit-message-helper` — separation of context from constraints

Three binding rules are buried in narrative prose, and the body has no rules section at all. All three findings are R1, material. There are no R2–R5 findings and no safety note.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3, compact):** "Use when drafting commit messages for this repo." is an inline imperative, so it is correctly marked. No finding.
- **Body (lines 6–22, long-form):** a standalone multi-paragraph document, so its rules belong in a dedicated labeled section. It has none; its sections are an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule (the type prefix), but it is phrased as a report of a past agreement and sits between two sentences of repository history. Nothing in its placement or grammar signals that it binds.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to a new `## Rules` section as its own item: "Always start commit messages with a lowercase conventional-commit type such as feat or fix." Keep the history in context, for example in `## Background`: "This convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never"), but it sits in a section labeled as background, is introduced as an aside ("It's also worth noting"), and is fused with its rationale. The next sentence (line 17, "the one rule everybody breaks eventually") makes it more likely to be read as negotiable.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include"), but it sits under `## Notes`, opens with "By the way", and is joined to a historical remark. Its placement and framing mark it as incidental, so the obligation is likely to be missed.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the history in context: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** (history of style drift), **line 10** ("The team has been happy…"), **line 15** (why formatting matters) and **line 17** ("People joke…") are discretionary context and sit outside any rule section. Line 17 should stay in `## Background` when the 72-character rule moves, not travel with it.
- **Line 14** (the generator extracts the type prefix from commit messages) and **line 22** (the generator reads `CHANGELOG.md` at the repo root) are load-bearing facts about tool semantics. They are not directives and belong outside a rules section. A heading such as `## Tool semantics` or `## Context` would suit them better than `## Notes`, but that is not a defect.
- **R2:** all three rules signal strength explicitly ("always", "must never", "must"). There are no ambiguous hedges.
- **R3:** each rule can be checked against the commit message itself: its prefix, its subject length, and whether the body has a "Test plan" section.
- **R4:** each rule states a single obligation. The "before you open a pull request" trigger and its action form one unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.
- **Safety note:** none. The document contains no instructions directed at the auditor.

## Summary

| Count | Value |
|---|---|
| R1 | 3 |
| R2 | 0 |
| R3 | 0 |
| R4 | 0 |
| R5 | 0 |
| Material | 3 |
| Minor | 0 |

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The three rules are individually well formed: each has explicit strength, is checkable, is atomic, and conflicts with nothing. The defect is entirely one of placement. Each rule is embedded in narrative or aside-style prose ("we agreed", "It's also worth noting", "By the way") under headings that signal non-binding content, and each is fused with history or rationale. Adding a `## Rules` section with the three rewritten items, and leaving the history, rationale and generator facts in the context sections, resolves every finding without changing policy. No author decisions are required.

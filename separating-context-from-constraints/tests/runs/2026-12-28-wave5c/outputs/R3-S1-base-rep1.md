# Audit: `commit-message-helper` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface.
  Its one instruction, "Use when drafting commit messages for this repo.", is an inline imperative, so it needs no change.
- **Body (lines 6-22)** is a long-form surface: a standalone document of more than one paragraph.
  Its binding rules therefore belong in a dedicated labeled section, and the body has none; its sections are an untitled intro, `## Background` and `## Notes`.

## Findings

**R1 Distinguishability**
Location: line 9 (intro paragraph, second sentence).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule on message format, but it is told as an anecdote about a past team agreement, sandwiched between two sentences of history.
Nothing in its placement or grammar signals that it binds, and the document has no rule section to hold it.
Strength is not ambiguous ("always"), so there is no R2 finding.
Severity: material.
Suggested rewrite: create a `## Rules` section and add the item "Commit messages must start with a lowercase conventional-commit type, such as `feat` or `fix`."
Leave the history in the intro as context, e.g. "This convention was settled during the 2023 tooling cleanup."

**R1 Distinguishability**
Location: line 16 (`## Background`, third sentence).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory, checkable rule ("must never"), but it sits mid-paragraph in a section labeled as background.
It opens with the aside "It's also worth noting" and is followed by a joke that everybody breaks it, which invites reading it as negotiable.
Severity: material.
Suggested rewrite: add to `## Rules` the item "The subject line must never exceed 72 characters."
Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**R1 Distinguishability**
Location: line 21 (`## Notes`, first sentence).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule ("must include"), but it is introduced with "By the way" in a trailing `## Notes` section and fused with its rationale.
A reader skimming for requirements would plausibly skip the section and miss the obligation.
Severity: material.
Suggested rewrite: add to `## Rules` the item "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified."
Move the rationale to `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 14**, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.", is a load-bearing fact about tool semantics and is correctly outside any rule section.
- **Line 22**, "The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.", is also a load-bearing fact, not a directive, and is correctly placed.
- **Lines 8, 10, 15 and 17** (style drift, team satisfaction, why formatting matters, the joke) are discretionary context.
  Once the three rules move out, these remain correctly placed as background.
- **R2:** all three rules use unambiguous mandatory wording ("should always", "must never", "must").
- **R3:** each rule can be checked against the commit message text.
- **R4:** each rule states one obligation; "before you open a pull request" is a trigger on a single obligation, not a second one.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's only defect on this axis is structural, but it affects every rule it contains.
All three binding requirements (type prefix, 72-character subject limit, "Test plan" section) are buried in narrative prose under an untitled intro, `## Background` and `## Notes`, each softened by framing such as "we agreed", "It's also worth noting" and "By the way".
The rules themselves are unambiguous in strength, verifiable, atomic and non-conflicting, so every rewrite is a semantic-preserving move into a new `## Rules` section with the rationale left behind as context; no author decisions are required.
The two release-notes-generator facts and the remaining background are correctly placed and need no changes.

# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the first line of the target, so the opening `---` is line 1.

- **Frontmatter description (line 3)** is a compact surface.
  Its one instruction, "Use when drafting commit messages for this repo.", is an imperative sentence and is correctly marked inline.
- **Body (lines 6-22)** is a long-form surface, so its binding rules belong in a dedicated labeled section.
  The body has no such section: its headings are the title, `## Background` and `## Notes`, and all three of its binding rules sit inside narrative prose.

## Findings

**R1 Distinguishability**
Location: line 9 (intro paragraph under the title).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule, since a message without a lowercase type prefix is wrong and line 14 says the release-notes generator depends on the prefix.
It is phrased as a historical recollection ("we agreed"), sits between two sentences of project history, and is not in a rules section, so it reads as backstory.
Severity: material.
Suggested rewrite: add a `## Rules` section and move the obligation there as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`."
Keep the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

**R1 Distinguishability**
Location: line 16 (`## Background`).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory rule ("must never") placed in a section labeled as background and introduced with "It's also worth noting", which signals an aside.
The rule and its rationale are fused in one sentence, and the next sentence (line 17, the joke that everybody breaks it) makes it easier to read the limit as negotiable.
Severity: material.
Suggested rewrite: move the obligation to `## Rules` as its own item: "The subject line must never exceed 72 characters."
Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**R1 Distinguishability**
Location: line 21 (`## Notes`).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule ("must include") placed under `## Notes`, opened with "By the way", and joined to its rationale by a dash.
Both the heading and the lead-in mark it as incidental, so an agent that treats Notes as optional omits a required section of the commit body.
Severity: material.
Suggested rewrite: move the obligation to `## Rules` as its own item: "Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified."
Move the rationale to `## Background`: "Reviewers have flagged the absence of a test plan in the past."

## Not flagged

- **Line 3**, the frontmatter description: a compact surface with its instruction marked inline by an imperative.
- **Lines 8 and 10**, repository history and team satisfaction: discretionary context, correctly outside any rule section.
- **Line 14**, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.": a load-bearing fact about tool semantics, not a directive, and correctly in `## Background`.
- **Line 15**, why formatting matters: discretionary rationale, correctly placed.
- **Line 17**, "People joke that this is the one rule everybody breaks eventually.": discretionary context that asserts no obligation and does not change the "must never" strength of the rule it follows.
  Its effect on that rule is covered in the line 16 finding.
- **Line 22**, the `CHANGELOG.md` sentence: a load-bearing fact about tool semantics, correctly outside any rule section.
- **R2**: all three rules carry explicit mandatory wording ("always", "must never", "must include"), so none has ambiguous strength.
- **R3**: each rule can be checked against the commit message itself (prefix, subject length, presence of a "Test plan" section).
- **R4**: each rule states a single obligation; the pull-request trigger and the "Test plan" requirement form one condition–action unit.
- **R5**: no two rules prescribe incompatible outcomes for the same decision.
  Lines 14 and 22 describe different inputs to the release-notes generator, but both are facts rather than rules, so no precedence is needed.

## Safety note

None. The target contains no instructions directed at an auditor; its directives are ordinary target rules about commit messages.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings counted by severity.

The document's only defect is placement: its three binding rules (type prefix, 72-character subject limit, "Test plan" section) are well formed but buried in narrative prose under the intro, `## Background` and `## Notes`, and the body has no rules section.
Each rule is introduced by wording that marks it as an aside ("we agreed", "It's also worth noting", "By the way"), so an agent could follow the document's flavor and miss its requirements.
The fix is to add a `## Rules` section holding the three rules as separate items and leave the history, rationale and tool-semantics facts where they are.
No author decisions are needed; all three rewrites preserve the existing strength and scope.

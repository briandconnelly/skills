# Audit: `commit-message-helper` — separation of context from constraints

Line numbers count from the first line of the target document (the opening `---` of the frontmatter is line 1).

## Surfaces

- **Frontmatter description (line 3)** — compact surface.
  "Use when drafting commit messages for this repo." is a single imperative trigger sentence; no finding.
- **Body (lines 6–22)** — long-form surface (standalone, more than one paragraph).
  Its binding rules belong in a dedicated labeled section.
  The body has no such section: its headings are the title, `## Background`, and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9 (intro paragraph under the title).
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule (commit messages always start with a lowercase conventional-commit type), but it is phrased as a report of a past agreement and sits between two sentences of repository history.
  Nothing in its placement or grammar marks it as a directive, so it reads as backstory.
- **Severity:** material.
- **Suggested rewrite:** add a `## Rules` section and state the rule there as its own item: "Commit messages must always start with a lowercase conventional-commit type such as feat or fix."
  Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16 (`## Background`).
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory rule ("must never") placed in a section labeled as background, introduced with "It's also worth noting", and fused with its rationale in one sentence.
  The surrounding sentences are commentary (lines 15 and 17), so the rule is not individually checkable where it stands and is easily read as flavor.
- **Severity:** material.
- **Suggested rewrite:** move the obligation to `## Rules` as its own item: "The subject line must never exceed 72 characters."
  Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21 (`## Notes`).
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule ("must include") placed in a notes section, introduced with "By the way", and fused with a historical aside.
  The section label and the opener both signal an afterthought rather than a requirement.
- **Severity:** material.
- **Suggested rewrite:** move the obligation to `## Rules` as its own item: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified."
  Keep the aside as context in `## Background` or `## Notes`: "Reviewers have flagged its absence in the past."

## Not flagged

- **Line 3**, the frontmatter description: a compact surface whose one instruction is already an imperative sentence.
- **Lines 8 and 10**, repository history and team sentiment: discretionary context, correctly outside any rule section.
- **Line 14**, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.": a load-bearing fact about tool semantics, correctly placed in `## Background`.
- **Line 15**, the rationale for caring about formatting: discretionary context, correctly placed.
- **Line 17**, "People joke that this is the one rule everybody breaks eventually.": discretionary context.
  It does not make the strength of the 72-character rule ambiguous, because "must never" is explicit; no R2 finding.
- **Line 22**, the `CHANGELOG.md` sentence: a load-bearing fact about tool semantics, correctly outside any rule section.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** all three obligations can be checked against the commit message text.
- **R4:** each rule states a single obligation; the pull-request trigger and its action form one condition–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings counted by severity.

The document contains three binding rules and none of them is structurally distinguishable from context: the body is long-form but has no rule section, and each rule is embedded in narrative prose under the intro, `## Background`, or `## Notes`, softened by a conversational opener or a report of past agreement.
The rules themselves are sound once extracted — each has explicit mandatory strength, is checkable against the commit message, is atomic, and conflicts with no other rule — so all three rewrites preserve semantics and need no author decision.
The fix is to add a `## Rules` section holding the three rules as separate items and leave the history, rationale, and tool-semantics statements where they are.

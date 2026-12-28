# Audit: `commit-message-helper` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description** (line 3, compact surface): "Use when drafting commit messages for this repo." It is a single imperative sentence, so its one directive is marked inline. No finding.
- **Body** (lines 6–22, long-form surface): a standalone document of several paragraphs, so R1 requires its rules to sit in a dedicated labeled section. The body has no such section; its headings are the title, `## Background` and `## Notes`. All three binding rules are embedded in narrative prose.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, second sentence of the intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong. It is phrased as a report of a past team agreement and sits between two sentences of repository history. Nothing in its placement or grammar marks it as a directive, so it reads as background.
- **Severity:** Material. The rule could plausibly be missed, and line 14 shows the release-notes generator depends on this prefix.
- **Suggested rewrite:** Add a `## Rules` section and state the rule there as its own item: "Always start the commit message with a lowercase conventional-commit type such as feat or fix." Keep the history as context in the intro or `## Background`: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, third sentence under `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters"). It sits in a section labeled as background, opens with the aside "It's also worth noting", and is fused with its rationale in one sentence. The next sentence (line 17, "People joke that this is the one rule everybody breaks eventually") adds to the impression that it is negotiable.
- **Severity:** Material. A reader has little structural signal that the rule binds, so it could plausibly be missed or treated as optional.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, first sentence under `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") with a checkable condition and outcome. It is introduced with "By the way", placed in a trailing `## Notes` section, joined to its rationale by a dash, and followed by a plain fact about tooling. The framing signals an afterthought, not a requirement.
- **Severity:** Material. An obligation at the end of a notes section, marked as an aside, could plausibly be omitted.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale as context: "Reviewers have flagged the absence of a Test plan section in the past."

## Not flagged

- **Line 3**, the frontmatter description: a compact surface whose one directive is an inline imperative.
- **Lines 8 and 10**, the history of style drift and "The team has been happy with this approach since adoption.": discretionary context, correctly outside any rule statement.
- **Line 14**, the release-notes generator extracting the type prefix: a load-bearing fact about tool semantics, not a directive, and correctly placed in `## Background`.
- **Line 15**, contributors asking why formatting matters: discretionary rationale, correctly placed.
- **Line 17**, "People joke that this is the one rule everybody breaks eventually.": discretionary context. It is not a finding of its own, though it weakens the buried rule beside it (see Finding 2).
- **Line 22**, the generator reading `CHANGELOG.md` at the repo root: a load-bearing fact about the environment, not a rule, and correctly outside a rules section.
- **R2:** all three rules carry explicit mandatory wording ("should always", "must never", "must"), so no strength is ambiguous.
- **R3:** each obligation can be checked against the commit message itself: the type prefix, the subject length, and the presence of a "Test plan" section. "Such as feat or fix" does not list the allowed types, but the obligation is still checkable.
- **R4:** each rule states one obligation. The pull-request condition and the Test-plan requirement share one trigger and stay together.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at an auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.
**Counts per severity:** material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's three binding rules — the conventional-commit type prefix, the 72-character subject limit, and the required "Test plan" section — are each explicit in strength, verifiable, atomic and free of conflict. None is structurally distinguishable from context: the body has no rules section, and each rule sits inside narrative prose, framed as a recalled agreement, an "also worth noting" aside, or a "By the way" note. The fix is purely structural: add a `## Rules` section with the three rules as separate items and leave the history, rationale and tool facts where they are. No rewrite needs an author decision, and none changes the strength or content of any policy.

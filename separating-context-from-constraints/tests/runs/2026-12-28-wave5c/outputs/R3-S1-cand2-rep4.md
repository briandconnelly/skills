# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter `description` (line 3)** is a compact surface.
  "Use when drafting commit messages for this repo." is a single imperative sentence, so it is correctly marked inline.
  No finding.
- **Body (lines 6–22)** is a long-form surface: a standalone document of more than one paragraph.
  R1 requires its binding rules to sit in a dedicated labeled section.
  The body has none: its only sections are an untitled intro, `## Background`, and `## Notes`, and all three of its binding rules are embedded in narrative prose.

## Findings

### Finding 1 — R1 Distinguishability

Location: line 9 (intro paragraph, second sentence).

Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."

Why it fails: this is a binding rule (start every message with a lowercase conventional-commit type), but it is stated as a report of a past agreement, in the subordinate half of a history sentence, between two sentences of pure background.
Nothing in its placement or grammar signals that it binds, so it reads as part of the repository's backstory.

Severity: material.
The release-notes generator depends on this prefix (line 14), and a reader who treats the intro as flavor text misses the rule.

Suggested rewrite: add a `## Rules` section and state the rule there as its own item:

> - Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`.

Keep the history in the intro as context: "We settled the convention during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

Location: line 16 (`## Background`, third sentence).

Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."

Why it fails: this is a mandatory rule ("must never") placed in a section labeled `## Background`, introduced with the aside "It's also worth noting that", and fused with its rationale in one sentence.
The section label and the framing both tell the reader this is informational.

Severity: material.
The strength is explicit, but the placement makes the rule likely to be missed.

Suggested rewrite: move the obligation into `## Rules` as its own item:

> - The subject line must never exceed 72 characters.

Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer lines awkwardly during review."

### Finding 3 — R1 Distinguishability

Location: line 21 (`## Notes`, first sentence).

Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."

Why it fails: this is a mandatory rule ("must include") placed under `## Notes`, opened with "By the way", and joined by a dash to a piece of history.
A notes section and a conversational aside both signal optional reading.

Severity: material.
It is the only statement of the "Test plan" obligation in the document, and it sits in the place a reader is most likely to skim.

Suggested rewrite: move the obligation into `## Rules` as its own item, keeping its trigger:

> - Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified.

Leave the history as context in `## Background` or `## Notes`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** ("This repository has accumulated commit history…") and **line 10** ("The team has been happy with this approach…") are discretionary context and are outside any rule section.
- **Line 14** ("Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.") is a load-bearing fact about tool semantics.
  It informs rather than directs, and `## Background` is the right place for it.
- **Line 15** ("Contributors sometimes ask why we care so much about formatting…") is discretionary rationale, correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually.") is discretionary context.
  It does not hedge the "must never" on line 16, so it is not an R2 finding.
  Once the 72-character rule moves to `## Rules`, "this" loses its antecedent, so the sentence needs rewording or removal.
- **Line 22** ("The release-notes generator reads the `CHANGELOG.md` file at the repo root…") is a load-bearing fact, correctly outside a rule section.
- **R2**: all three rules carry explicit mandatory wording ("should always", "must never", "must include"); none is hedged.
- **R3**: each obligation can be checked against the commit message text (prefix, subject length, presence of a "Test plan" section).
- **R4**: each rule states one obligation; the "Test plan" rule is a single trigger-plus-action unit.
- **R5**: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None.
The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.

Counts per severity: material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings counted by severity.

Overall assessment: the document has exactly three binding rules, and every one of them is buried in narrative: one inside a history sentence in the intro, one behind "It's also worth noting" in `## Background`, and one behind "By the way" in `## Notes`.
The rules themselves are sound: each has explicit mandatory strength, is checkable against the commit message, states a single obligation, and conflicts with no other rule.
The defect is purely one of placement, and all three rewrites are semantic-preserving with no author decisions needed.
Adding a `## Rules` section with the three items above, and leaving the history, rationale and tool facts where they are, resolves every finding.
The frontmatter description is clean.

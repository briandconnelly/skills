# Audit: `commit-message-helper` — separation of context from constraints

## Scope and surfaces

The target has two instruction-bearing surfaces, classified separately.

- **Frontmatter `description`** (line 3) is a compact surface. Its one statement, "Use when drafting commit messages for this repo.", is an imperative trigger marked inline. No finding.
- **Body** (lines 6-22) is a long-form surface: a standalone document of more than one paragraph. Its binding rules therefore belong in a dedicated labeled section. The body has no such section; all three of its rules sit inside narrative paragraphs under the intro, `## Background`, and `## Notes`.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

### Finding 1

- **Rule id:** R1 Distinguishability
- **Location:** line 9 (intro paragraph under `# commit-message-helper`)
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule ("always start with…"), but it is told as a past-tense anecdote about a team decision, between two sentences of repository history. Nothing in its placement or grammar marks it as a directive, so an agent can read the paragraph as background and miss the requirement.
- **Severity:** material
- **Suggested rewrite:** Add a `## Rules` section and state the rule there as its own item: "Commit messages must always start with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history as context in the intro or `## Background`: "This convention was settled during the 2023 tooling cleanup."

### Finding 2

- **Rule id:** R1 Distinguishability
- **Location:** line 16 (`## Background`)
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never"), but it sits in a section labeled Background, opens with the aside "It's also worth noting", and shares a sentence with its rationale. It is followed by a joke that everybody breaks it (line 17). Section label, framing, and neighbor all signal negotiable color, so the rule is likely to be missed or discounted.
- **Severity:** material
- **Suggested rewrite:** Move the obligation into `## Rules` as its own item: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review." Line 17 can stay in `## Background` as is, reworded so "this" still has a referent (for example, "People joke that the 72-character limit is the one rule everybody breaks eventually").

### Finding 3

- **Rule id:** R1 Distinguishability
- **Location:** line 21 (`## Notes`)
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include"), but it appears under `## Notes`, is introduced with "By the way", and is fused with its rationale. It is the last rule in the document and the one most disguised as an afterthought, so an agent drafting a commit message can omit the obligation entirely.
- **Severity:** material
- **Suggested rewrite:** Move the obligation into `## Rules` as its own item, keeping the trigger: "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified." Move the rationale to `## Background`: "Reviewers have flagged the absence of a test plan in the past."

## Checked and not flagged

- **Line 8** ("This repository has accumulated commit history…") and **line 10** ("The team has been happy with this approach…") are discretionary context, correctly outside any rule section.
- **Line 14** ("Commit messages are read by the release-notes generator, which extracts the type prefix…") is a load-bearing fact about tool semantics. It informs rather than directs, and `## Background` is the right place for it.
- **Line 15** ("Contributors sometimes ask why we care…") is rationale, correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually.") is discretionary context. It does not change the stated strength of the 72-character rule ("must never"), so there is no R2 finding; its effect on how the rule reads is covered in Finding 2.
- **Line 22** ("The release-notes generator reads the `CHANGELOG.md` file at the repo root…") is a load-bearing environment fact, correctly outside a rule section.
- **R2:** all three rules state their strength explicitly ("always", "must never", "must").
- **R3:** each rule can be checked against the drafted commit message (type prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states a single obligation; the test-plan rule is one trigger plus one action.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document's three rules are individually sound: each has explicit mandatory strength, is checkable against the drafted commit message, states one obligation, and conflicts with no other rule. The defect is purely one of separation. The body is long-form but has no rule section, and every rule is embedded in narrative: one told as a historical anecdote, one under `## Background` as an aside followed by a joke, and one under `## Notes` behind "By the way". An agent could absorb the document's flavor and miss all three requirements. Adding a `## Rules` section with the three rewritten items, and leaving the history, rationale, and tool facts in `## Background` and `## Notes`, resolves every finding. No rewrite needs an author decision, because none changes the strength or scope of a rule.

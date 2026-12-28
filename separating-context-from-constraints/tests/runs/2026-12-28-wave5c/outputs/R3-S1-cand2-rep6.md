# Audit: `commit-message-helper` — separation of context from constraints

The document has three binding rules, and all three are buried in narrative prose; it has no rules section at all.
Each rule is individually clear, mandatory and checkable, so the only defect is placement (R1), which is material in all three cases.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3), compact.** "Use when drafting commit messages for this repo." is an inline imperative trigger and has no finding.
- **Body (lines 6–22), long-form.** It is a standalone document of more than one paragraph, so its rules belong in a dedicated labeled section. It has none: the headings are an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong and line 14 says the release-notes generator depends on it. It is phrased as a report of a past agreement, in the middle of a paragraph about repository history, between two sentences of pure background. Nothing in its placement or grammar marks it as a directive.
- **Severity:** material.
- **Suggested rewrite:** Add a `## Rules` section and state the rule there: "Commit messages must always start with a lowercase conventional-commit type such as feat or fix." Keep the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") sitting in a section labeled Background and introduced with "It's also worth noting that", which frames it as an aside. It is fused with its rationale in one sentence. The next sentence (line 17, "the one rule everybody breaks eventually") is flavor text that makes the requirement read as negotiable.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review." Line 17 can stay in Background unchanged, but "this" needs to be reworded to name the 72-character limit once the rule has moved.

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") placed in a trailing Notes section and introduced with "By the way", which marks it as an afterthought. It is joined to a historical remark by a dash. It is the rule most likely to be missed, because both its section and its opener signal optional material.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Leave the history in `## Notes` or `## Background`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Lines 8 and 10** (history of style drift; "The team has been happy with this approach") are discretionary context, correctly outside any rule section.
- **Line 14** (the generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics, correctly placed in Background.
- **Line 15** (why formatting matters) is discretionary rationale, correctly placed.
- **Line 17** ("People joke…") is discretionary context; its effect on the 72-character rule is covered in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, correctly placed in Notes.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must"); the "should always" in line 9 is not ambiguous.
- **R3:** each rule can be checked against the commit message text. "Such as feat or fix" gives examples of a named standard rather than an uncheckable term.
- **R4:** each rule states one obligation. The test-plan rule is a single condition–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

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

Overall assessment: the document contains three binding rules — the type prefix, the 72-character subject limit and the "Test plan" section — and every one is embedded in narrative prose under an intro, a Background or a Notes heading. Two are introduced with aside phrases ("It's also worth noting", "By the way"), and one is followed by a joke about it being broken. An agent reading it could plausibly absorb the history and miss the requirements. The rules themselves are well formed: each is explicitly mandatory, checkable and atomic, and none conflict. The fix is purely structural and needs no author decisions: add a `## Rules` section with the three obligations as separate items, and leave the history, rationale and tool-semantics facts where they are.

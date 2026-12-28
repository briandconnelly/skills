# Audit: `commit-message-helper` — separation of context from constraints

The document has three binding rules, and all three are buried in narrative prose; it has no rules section at all.
Each rule is itself clear, mandatory and checkable, so every finding is a placement defect (R1) with a definitive rewrite and no author decision needed.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3), compact:** "Use when drafting commit messages for this repo." is an inline imperative trigger. No finding.
- **Body (lines 6–22), long-form:** a standalone document of more than one paragraph, so its rules belong in a dedicated labeled section. It has none; the sections are an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong. It is phrased as a report of a past agreement and sits between two sentences of repository history, so nothing marks it as a directive.
- **Severity:** material. The rule could plausibly be missed, and line 14 shows the release-notes generator depends on it.
- **Suggested rewrite:** Move the obligation into a new `## Rules` section as its own item: "Commit messages must always start with a lowercase conventional-commit type such as feat or fix." Leave the history in the intro: "We settled this convention during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") placed in a section labeled as background, introduced with "It's also worth noting", and fused with its rationale. The next sentence (line 17, "the one rule everybody breaks eventually") adds to the impression that it is negotiable.
- **Severity:** material. The rule could plausibly be read as background and skipped.
- **Suggested rewrite:** Add to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") introduced with "By the way" in a section labeled as notes, joined to its rationale by a dash, and followed by a tool-semantics fact. Its placement presents it as an aside.
- **Severity:** material. An obligation could plausibly be omitted.
- **Suggested rewrite:** Add to `## Rules`: "Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in `## Background`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** (drifted message style), **line 10** (team satisfaction), **line 15** (why formatting matters) and **line 17** (the joke) are discretionary context, correctly outside any rule section. Line 17 is noted in Finding 2 only for its effect on the adjacent rule.
- **Line 14** (the generator extracts the type prefix to build the changelog) and **line 22** (the generator reads `CHANGELOG.md` at the repo root) are load-bearing facts about tool semantics. They are not directives and are correctly placed in informative sections.
- **R2:** all three rules use explicit mandatory wording ("should always", "must never", "must include"); none is hedged.
- **R3:** each rule can be checked against the commit message text.
- **R4:** each rule states one obligation. The pull-request trigger and the Test plan requirement in line 21 form a single condition–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
|---|---|
| R1 | 3 |
| R2 | 0 |
| R3 | 0 |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|---|---|
| Material | 3 |
| Minor | 0 |

No finding carries a secondary rule id, so the per-rule total equals the three findings.

The body's only defect is distinguishability, and it applies to every rule the document has. The prefix rule is phrased as history in the intro, the 72-character limit as a "worth noting" remark in Background, and the Test plan requirement as a "By the way" in Notes. An agent reading for requirements has no section to find them in. The fix is mechanical: add a `## Rules` section holding the three rewritten items, and leave the rationale and the two generator facts where they are.

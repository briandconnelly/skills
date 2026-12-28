# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

- **Frontmatter `description`** (compact surface): "Use when drafting commit messages for this repo." It is a single imperative trigger sentence, marked inline as R1 requires for a compact surface. No finding.
- **Body** (long-form surface: a standalone document of more than one paragraph): R1 requires its binding rules to sit in a dedicated labeled section. The body has no such section. Its three binding rules are each embedded in narrative prose under the intro, `## Background`, and `## Notes`.

Line numbers below count from the first line of the document, with the opening `---` as line 1.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, the intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong. It is phrased as a report of a past team agreement and sits between two sentences of history ("style has drifted", "the team has been happy"). Nothing in its placement or grammar signals that it binds, so it reads as backstory.
- **Severity:** Material. The rule could plausibly be missed, and the release-notes generator depends on the prefix (line 14).
- **Suggested rewrite:** Move the obligation into a new `## Rules` section as its own item: "Commit messages must always start with a lowercase conventional-commit type such as feat or fix." Leave the history in the intro as context: "We settled this convention during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters"). It is introduced as an aside ("It's also worth noting"), fused with its rationale in one sentence, and placed in a section labeled as background. The next sentence ("People joke that this is the one rule everybody breaks eventually") adds to the impression that it is negotiable color, not a requirement.
- **Severity:** Material. The rule's placement and framing could plausibly cause it to be missed or treated as optional.
- **Suggested rewrite:** Add to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background` as its own sentence: "Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule with a clear trigger (before opening a pull request) and a checkable artifact (a "Test plan" section in the commit body). It is introduced with "By the way", joined to its rationale by a dash, and placed in a trailing `## Notes` section next to a tool-semantics fact. The placement marks it as an afterthought.
- **Severity:** Material. The obligation could plausibly be omitted.
- **Suggested rewrite:** Add to `## Rules`: "Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale as context in `## Background` or `## Notes`: "Reviewers have flagged the absence of this section in the past."

## Not flagged

- **Line 9, strength (R2):** "should always" inside "we agreed" is unambiguous about strength because of "always". The defect is the narrative framing, covered by Finding 1.
- **Line 9, "such as feat or fix" (R3):** The obligation (a lowercase conventional-commit type prefix) can be checked against the message text. Listing the allowed types is not required for this audit.
- **Line 21, atomicity (R4):** "Include a Test plan section describing how the change was verified" is one obligation with one trigger.
- **R5:** The three rules govern different parts of a message (type prefix, subject length, body section) and do not prescribe incompatible outcomes on any realistic input.
- **Line 14** ("Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.") and **line 22** ("The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements."): These are load-bearing tool-semantics facts, not directives, and they sit correctly in informative sections.
- **Lines 8, 10, 15 and 17** (style drift history, team satisfaction, why contributors ask about formatting, the joke): These are discretionary context, correctly outside any rule section. Line 17 only matters as an aggravating neighbor of line 16 (Finding 2).

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0. No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document has three binding rules — the type prefix, the 72-character subject limit, and the "Test plan" section before a pull request — and none of them is structurally distinguishable from context. Each is embedded in narrative prose (a history recap, an "it's also worth noting" aside, a "by the way" note), and the long-form body has no dedicated rules section. The rules themselves are sound: each has explicit mandatory strength, is checkable against the commit message, is atomic, and does not conflict with the others. The remedy is purely structural and needs no author decision. Add a labeled `## Rules` section holding the three rules as separate items, and leave the rationale, history and the two release-notes-generator facts in `## Background` and `## Notes`. The frontmatter description is clean.

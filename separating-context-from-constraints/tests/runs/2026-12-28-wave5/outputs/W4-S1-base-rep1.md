# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface.
  Its one sentence, "Use when drafting commit messages for this repo.", is an inline imperative trigger, so it has no findings.
- **Body (lines 6–22)** is a long-form surface: a standalone document of more than one paragraph.
  Under R1 its binding rules belong in a dedicated labeled section.
  The body has no such section; its only headings are `## Background` and `## Notes`, and all three of its binding rules sit inside narrative prose.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 9, untitled intro paragraph.
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule (the release-notes generator depends on the type prefix, per line 14), but it is phrased as a past-tense report of a team agreement.
It sits between a sentence about history drift and a sentence about team satisfaction, so nothing in its placement or grammar marks it as a directive to the agent.
Severity: material.
Suggested rewrite: add a `## Rules` section and move the obligation there as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`."
Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."
The rewrite reads "should always" as mandatory on the strength of "always"; that reading is my assumption, not something the document states outright.

**Finding 2 — R1 Distinguishability**
Location: line 16, `## Background`.
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory, checkable rule ("must never"), but it is in a section labeled as background and introduced with "It's also worth noting", which presents it as an aside.
The rule and its rationale are fused in one sentence.
Severity: material.
Suggested rewrite: move the obligation to `## Rules` as its own item: "Never let the subject line exceed 72 characters."
Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**Finding 3 — R1 Distinguishability**
Location: line 21, `## Notes`.
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory, checkable rule ("must include"), but it is in a trailing `## Notes` section and opens with "By the way", which signals optional reading.
The rule is fused with its rationale by a dash.
Severity: material.
Suggested rewrite: move the obligation to `## Rules` as its own item: "Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified."
Keep the rationale in `## Background`: "Reviewers have flagged missing test plans in the past."

### Checked and not flagged

- **Line 3**, the frontmatter description: correctly marked for a compact surface.
- **Lines 8 and 10**, history drift and "The team has been happy with this approach": discretionary context, correctly outside any rule section.
- **Line 14**, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.": a load-bearing fact about tool semantics, correctly placed in `## Background`.
- **Line 15**, "Contributors sometimes ask why we care so much about formatting…": discretionary rationale, correctly placed.
- **Line 17**, "People joke that this is the one rule everybody breaks eventually.": discretionary context, correctly placed in `## Background`.
  Once the 72-character rule moves to `## Rules`, this sentence should stay behind so it does not read as softening the rule.
- **Line 22**, "The release-notes generator reads the `CHANGELOG.md` file at the repo root…": a load-bearing fact, correctly outside any rule section.
- **R2:** all three rules carry explicit mandatory wording ("should always", "must never", "must"), so none has ambiguous strength.
- **R3:** each rule can be checked against the commit message text (prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states one obligation; the "before you open a pull request" clause in line 21 is a shared trigger, not a second obligation.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The body has no rules section at all, and each of its three binding rules — the conventional-commit type prefix, the 72-character subject limit, and the required "Test plan" section — is buried in narrative prose behind aside framing ("we agreed", "It's also worth noting", "By the way").
The rules themselves are sound: each is mandatory, checkable against the commit message, atomic, and free of conflicts with the others.
The fix is purely structural: add a `## Rules` section with the three imperative items above and leave the rationale and tool-semantics facts where they are.
Only Finding 1 needs author confirmation, because its rewrite assumes the reported agreement is meant as a mandatory rule.

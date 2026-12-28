# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter description (line 3)** — compact surface.
  "Use when drafting commit messages for this repo." is an imperative trigger statement, which is adequate inline marking for a compact surface.
  No finding.
- **Body (lines 6-22)** — long-form surface: a standalone document of more than one paragraph.
  Under R1 its binding rules belong in a dedicated labeled section.
  The body has no such section; its three headings are the title, `## Background`, and `## Notes`, and all three binding rules sit inside narrative paragraphs.

## Findings

**R1 Distinguishability**
Location: line 9 (intro paragraph under the title).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule (a message without the type prefix is wrong), but it is phrased as a recollection of a past team agreement and sits between two sentences of repository history. Nothing in its placement or grammar marks it as a directive to the agent, so it reads as background.
Severity: material.
Suggested rewrite: add a `## Rules` section and state the rule there as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`."
Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

**R1 Distinguishability**
Location: line 16 (`## Background`).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory, checkable rule, but it is introduced as an aside ("It's also worth noting") in a section labeled Background, fused with its own rationale, and followed by a joke about everyone breaking it. A reader treating Background as negotiable context will miss it.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item: "Never exceed 72 characters in the subject line."
Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**R1 Distinguishability**
Location: line 21 (`## Notes`).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule, but it opens with "By the way" in a trailing Notes section and is joined to its rationale by a dash. Its position and framing signal an afterthought, so the obligation is the most likely of the three to be omitted.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item: "Before opening a pull request, include a "Test plan" section in the commit body that describes how the change was verified."
Keep the rationale in `## Background`: "Reviewers have flagged missing test plans in the past."

### Not flagged

- Line 8, "This repository has accumulated commit history from several tools…" — discretionary context, correctly outside any rule section.
- Line 10, "The team has been happy with this approach since adoption." — discretionary context.
- Line 14, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog." — load-bearing fact about tool semantics; it informs rather than directs, and Background is the right place for it.
- Line 15, "Contributors sometimes ask why we care so much about formatting…" — rationale; discretionary context.
- Line 17, "People joke that this is the one rule everybody breaks eventually." — discretionary flavor. It does not create an R2 finding because the rule it refers to says "must never", which is unambiguous. Once the 72-character rule moves to `## Rules`, this sentence stays behind in Background.
- Line 22, "The release-notes generator reads the `CHANGELOG.md` file at the repo root…" — load-bearing fact about tool semantics, correctly outside any rule section.
- R2: all three rules carry explicit mandatory wording ("should always", "must never", "must"); none is hedged.
- R3: all three are checkable against the commit message text (prefix, subject-line length, presence of a "Test plan" section).
- R4: each rule states a single obligation; the test-plan rule's condition and action share one trigger.
- R5: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's rules are individually sound — each has explicit mandatory strength, is checkable against the commit message, and states one obligation — but none of them is structurally distinguishable from context.
The body is long-form with no rule section, and all three rules are buried in narrative: one as a recalled team agreement, one as a "worth noting" aside in Background, and one as a "by the way" in Notes.
The fix is purely structural and needs no author decisions: add a `## Rules` section containing the three rewritten items, and leave the history, rationale, and tool-semantics facts where they are.
The frontmatter description is adequately marked for a compact surface.

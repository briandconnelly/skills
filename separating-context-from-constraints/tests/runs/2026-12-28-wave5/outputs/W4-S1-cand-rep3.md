# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter description (line 3), compact surface.**
  "Use when drafting commit messages for this repo." is a single imperative trigger sentence and is correctly marked inline.
  No findings.
- **Body (lines 6-22), long-form surface.**
  It is a standalone document of more than one paragraph, so its binding rules belong in a dedicated labeled section.
  It has none: the sections are an untitled intro, `## Background`, and `## Notes`, and all three binding rules sit inside narrative prose.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule (the type prefix is mandatory), but it is phrased as a report of a past team agreement and sits between two sentences of repository history.
  Nothing in its placement or grammar signals that it directs the agent, so it reads as backstory.
  Strength is not ambiguous ("always"), so there is no R2 defect.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into a new `## Rules` section as its own item: "Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`."
  Keep the history in the intro as context: "We settled this convention during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory, checkable rule, but it is introduced as an aside ("It's also worth noting") in the middle of a background section and fused with its rationale.
  The next sentence ("People joke that this is the one rule everybody breaks eventually.") makes it look negotiable, although the rule's own wording ("must never") is explicit.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into `## Rules` as its own item: "Never exceed 72 characters in the subject line."
  Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."
  The joke sentence stays in `## Background` unchanged.

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule with a clear trigger and a checkable outcome, but it is placed in a trailing `## Notes` section, opened with "By the way", and joined to a historical remark.
  An agent reading for requirements has no structural cue that it binds.
  The trigger and the obligation form a single condition–action unit, so there is no R4 defect.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into `## Rules` as its own item: "Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified."
  Keep the history as context in `## Background` or `## Notes`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** (history of drifting message style) is discretionary context and is correctly outside any rule section.
- **Line 10** ("The team has been happy with this approach since adoption.") is discretionary context.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics; it informs rather than directs and is correctly in `## Background`.
- **Line 15** (why formatting matters) is discretionary rationale.
- **Line 17** (the joke) is discretionary context; its effect on the neighbouring rule is covered in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, not a directive, and is correctly outside a rule section.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** each rule can be checked against the commit message text (prefix, subject length, presence of a "Test plan" section).
- **R4:** no statement bundles independently checkable obligations.
- **R5:** the three rules govern different parts of the message (prefix, subject length, body section) and cannot conflict.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.

Counts per severity: material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total of three equals the three findings counted by severity.

The document's rules are individually sound: each is explicit in strength, checkable against the commit message, atomic, and free of conflict with the others.
Its single defect is structural and applies to every rule it contains: the body has no rules section, and all three obligations are embedded in narrative — one as a recollection of a team agreement, one as a "worth noting" aside in `## Background`, and one as a "By the way" in `## Notes`.
Adding a `## Rules` section with the three rewritten items, and leaving the history, rationale, and the two tool-semantics facts where they are, resolves all findings without changing policy.
No finding requires an author decision.

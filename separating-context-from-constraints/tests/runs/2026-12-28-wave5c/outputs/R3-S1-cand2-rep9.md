# Audit: `commit-message-helper` — separation of context from constraints

The document contains three binding rules, and all three are buried in narrative prose; it has no rules section at all.
There are three findings, all R1 and all material.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface.
  Its one statement, "Use when drafting commit messages for this repo.", is an inline imperative and is clean.
- **Body (lines 6–22)** is a long-form surface, so its rules belong in a dedicated labeled section.
  It has only an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule, since a message without the type prefix is wrong.
  It is phrased as a report of a past agreement and sits between two sentences of repository history, so nothing in its form or placement signals that it binds.
  Its strength is explicit ("always") and it can be checked against the message text, so R2 and R3 are not cited.
- **Severity:** material.
- **Suggested rewrite:** add a `## Rules` section and move the obligation there as its own item: "Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`."
  Keep the history in the intro: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory rule ("must never") placed in a section labeled as background, introduced as an aside ("It's also worth noting") and fused with its rationale.
  The next sentence, a joke that everybody breaks it, makes it read even more like commentary.
- **Severity:** material.
- **Suggested rewrite:** move the obligation to `## Rules`: "The subject line must never exceed 72 characters."
  Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."
  If line 17 is kept, reword it so it names the 72-character rule, because "this" loses its referent once the rule moves.

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule ("must include") in a trailing `## Notes` section, opened with "By the way" and joined to a historical remark.
  The section label and the lead-in both mark it as an optional afterthought.
  The trigger and the single action form one unit, so R4 is not cited, and it can be checked against the commit body.
- **Severity:** material.
- **Suggested rewrite:** move the obligation to `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified."
  Keep the history as context in `## Background` or `## Notes`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Lines 8 and 10** (history drift, team satisfaction) are discretionary context and are correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics; it informs behavior and is correctly in `## Background`.
- **Line 15** (why formatting matters) is discretionary rationale.
- **Line 17** (the joke about breaking the rule) is discretionary context; the rule's "must never" is unambiguous, so there is no R2 finding.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact and is correctly outside any rule section.
- **R5:** the three rules govern different things (message prefix, subject length, body content) and cannot conflict on a realistic input.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.

Counts per severity: material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's three rules are individually sound: each has explicit mandatory strength, a checkable obligation and a single trigger, and none conflicts with another.
The defect is entirely structural.
Each rule is embedded in narrative prose, under an untitled intro, a `## Background` heading and a `## Notes` heading, and softened by a lead-in such as "we agreed", "It's also worth noting" or "By the way".
An agent could plausibly absorb the history and miss all three requirements.
Adding a `## Rules` section with the three rewritten items, and leaving the rationale, history and the two tool-semantics facts where they are, resolves every finding without any author decision.

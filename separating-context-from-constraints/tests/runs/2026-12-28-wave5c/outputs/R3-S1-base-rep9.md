# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter `description`** (line 3) is a compact surface. Its one statement, "Use when drafting commit messages for this repo.", is an imperative trigger marked inline. No findings.
- **Body** (lines 6-22) is a long-form surface: a standalone document of more than one paragraph. Its binding rules therefore belong in a dedicated labeled section. The body has none: its only headings are the title, `## Background` and `## Notes`.

## Findings

All three binding rules in the body are buried in narrative prose.

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under the title.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule (the release-notes generator depends on the type prefix), but it is phrased as a report of a past team agreement, sandwiched between two sentences of history. Nothing in its placement or grammar marks it as a directive to the agent.
- **Severity:** material.
- **Suggested rewrite:** Add a `## Rules` section and state the rule there as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in the intro as context, e.g. "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never"), but it sits in a section labeled background, is introduced as an aside ("It's also worth noting"), and is fused with its rationale. The next sentence, a joke that everybody breaks this rule, adds to the impression that it is negotiable.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include"), but it sits in a `## Notes` section, opens with "By the way", and is joined to anecdotal rationale. A reader looking for requirements has no reason to look here.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale as context: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 8** (history of drifting message style), **line 10** ("The team has been happy…"), **line 15** (why formatting matters) and **line 17** (the joke) are discretionary context, correctly outside any rule section. Line 17 directs nothing, so it is not a finding of its own; its effect on the 72-character rule is noted in Finding 2.
- **Line 14** (the generator extracts the type prefix to build the changelog) and **line 22** (the generator reads `CHANGELOG.md` at the repo root) are load-bearing facts about tool semantics. They inform rather than direct, and belong in an informative section as placed.
- **R2:** each rule signals mandatory strength ("always", "must never", "must"). No ambiguous hedges.
- **R3:** each obligation can be checked against the commit message itself (prefix, subject length, presence of a "Test plan" section). "Such as feat or fix" leaves the type list open, but the obligation is still checkable.
- **R4:** each rule states one obligation. The "Test plan" rule is one condition and one action sharing a trigger.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
|------|----------|
| R1 | 3 |
| R2 | 0 |
| R3 | 0 |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|----------|----------|
| Material | 3 |
| Minor | 0 |

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document's rules are well formed individually — each has explicit mandatory strength, is checkable against the commit message, is atomic, and conflicts with no other. The defect is purely one of placement. The long-form body has no rules section, and all three rules are embedded in narrative: one as a recollection of a team decision, one as an "also worth noting" aside in `## Background`, and one as a "By the way" in `## Notes`. An agent could plausibly absorb the history and miss the requirements. Adding a `## Rules` section with the three rules as separate items, and leaving rationale and tool facts where they are, resolves every finding without changing policy; no author decisions are needed.

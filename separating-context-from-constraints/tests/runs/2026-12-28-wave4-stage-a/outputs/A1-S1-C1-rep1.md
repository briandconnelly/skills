# Audit: `commit-message-helper` — separation of context from constraints

The document has three binding rules, and all three are buried in narrative prose; the body has no rules section at all.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3), compact.** "Use when drafting commit messages for this repo." is an inline imperative trigger and passes R1.
- **Body (lines 6–22), long-form.** It is a standalone document of more than one paragraph, so R1 requires its rules to sit in a dedicated labeled section. It has only an untitled intro, `## Background`, and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong and breaks the release-notes generator. It is phrased as a report of a past agreement, in the subordinate clause of a history sentence, between two sentences of pure background. Nothing in its placement or grammar signals that it binds.
- **Severity:** material.
- **Suggested rewrite:** Add a `## Rules` section and state the rule there: "Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history as context in the intro: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") placed in a section labeled as background and introduced as an aside ("It's also worth noting"), with its rationale fused into the same sentence. The joke on line 17 that everybody breaks it makes it more likely to be read as negotiable flavor.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") in a trailing notes section, introduced with "By the way" and fused with anecdotal rationale. A reader looking for requirements has no reason to expect one here.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation to `## Rules`, keeping its trigger: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Leave the rationale as context: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Lines 8 and 10** (history of style drift; team satisfaction) are discretionary context, correctly outside any rule section.
- **Line 14** (the generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics and belongs in `## Background`.
- **Line 15** (why formatting matters) is discretionary rationale, correctly placed.
- **Line 17** ("the one rule everybody breaks eventually") is discretionary context and not a directive. It does not make the 72-character limit ambiguous under R2, because "must never" is explicit. Once the rule moves out of the paragraph, the joke no longer sits beside it.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing environment fact, correctly placed in `## Notes`.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** all three are checkable against the commit message: the prefix, the subject length, and the presence of a "Test plan" section.
- **R4:** each rule states one obligation; the pull-request trigger and its action form one unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Count | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Per rule | 3 | 0 | 0 | 0 | 0 |

Per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

Every binding rule in this document is stated with clear strength and is checkable, but none is structurally distinguishable from context. One is told as a past agreement, one is an aside in `## Background`, and one is a "by the way" in `## Notes`. An agent could plausibly absorb the history and miss all three requirements. The fix is purely structural: add a `## Rules` section with the three obligations as separate items and leave the rationale and tool facts where they are. No author decisions are required, because all three rewrites preserve the stated strength and meaning.

# Audit: `commit-message-helper` — separation of context from constraints

Line numbers count from the first `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** — compact surface.
- **Body (lines 6-22)** — long-form surface (standalone, more than one paragraph). R1 requires its binding rules to sit in a dedicated labeled section. The body has three sections (intro, `## Background`, `## Notes`) and none of them is a rule section.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 9 (intro paragraph under `# commit-message-helper`).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule (the type prefix is mandatory, and line 14 shows the release-notes generator depends on it), but it is stated as a subordinate clause of a history sentence, between two sentences of narrative. It is phrased as a report of a past agreement, not as a directive, and it sits in no rule section. Nothing in its placement signals that it binds.
Severity: material.
Suggested rewrite: create a `## Rules` section and add: "Commit messages must always start with a lowercase conventional-commit type such as `feat` or `fix`." Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

**Finding 2 — R1 Distinguishability**
Location: line 16 (`## Background`).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory rule ("must never"), but it is introduced as an aside ("It's also worth noting") in the third sentence of a background paragraph and fused with its rationale. A reader treating `## Background` as discretionary context would miss it.
Severity: material.
Suggested rewrite: add to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**Finding 3 — R1 Distinguishability**
Location: line 21 (`## Notes`).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule ("must include"), but it is introduced as an afterthought ("By the way") in a `## Notes` section and fused with historical rationale. It is the only one of the three rules that the surrounding text gives no other cue for, so it is the most likely to be missed.
Severity: material.
Suggested rewrite: add to `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale as context in `## Background` or `## Notes`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 3, frontmatter description** ("Use when drafting commit messages for this repo."): compact surface, marked inline with an imperative sentence, as R1 requires.
- **Lines 8, 10, 15, 17** (style drift, team satisfaction, contributors asking why, the joke about the rule everybody breaks): discretionary context, correctly outside any rule section. Line 17's "this is the one rule" refers to the 72-character rule; once that rule moves, reword or drop the sentence so its antecedent stays clear. It does not create an R2 finding, because "must never" is explicit.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) and **line 22** (the generator reads `CHANGELOG.md` at the repo root): load-bearing facts about tool semantics. They are not directives and belong outside the rule section.
- **R2**: all three rules carry explicit mandatory wording ("should always", "must never", "must include"). The rewrite of Finding 1 normalizes "we agreed … should always" to "must always"; this reads the agreement as mandatory, which "always" supports.
- **R3**: each obligation can be checked against the commit message text (prefix, subject length, presence of a "Test plan" section).
- **R4**: each statement carries one obligation. The Test-plan rule is one trigger and one action.
- **R5**: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at an auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document contains three binding rules and none is structurally distinguishable from context: one is embedded in a history sentence in the intro, one is an aside in `## Background`, and one is an afterthought in `## Notes`. The rules themselves are sound: each is mandatory in wording, checkable against the commit message, atomic, and free of conflict with the others. The fix is purely structural: add a `## Rules` section holding the three rules as separate items, and leave the history, rationale and tool-semantics sentences where they are. No author decisions are required.

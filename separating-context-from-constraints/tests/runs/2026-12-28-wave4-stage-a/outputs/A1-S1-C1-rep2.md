# Audit: `commit-message-helper` — separation of context from constraints

## Scope and surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

The target carries two instruction-bearing surfaces, classified separately:

- **Frontmatter description** (line 3) — compact surface.
- **Body** (lines 6–22) — long-form surface (a standalone document of more than one paragraph), so its binding rules belong in a dedicated labeled section.

The body has three sections (an untitled intro, `## Background`, `## Notes`) and no rule section.
It contains three binding rules, each embedded in narrative prose.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 9 (intro paragraph, second sentence).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule (a message without the type prefix is wrong, and the release-notes generator depends on it), but it is phrased as a report of a past team agreement and sits between two sentences of repository history. Nothing in its placement or grammar marks it as a directive, and the document has no rule section for it to sit in.
Severity: material.
Suggested rewrite: add a `## Rules` section and state the rule there as its own item: "Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`."
Keep the history in the intro as context, e.g. "The convention was settled during the 2023 tooling cleanup."

**Finding 2 — R1 Distinguishability**
Location: line 16 (`## Background`, third sentence).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory, checkable rule ("must never exceed 72 characters"), but it sits in a section labeled as background, is introduced with the aside "It's also worth noting", and is fused with its rationale. The next sentence (line 17, "People joke that this is the one rule everybody breaks eventually") further invites reading it as negotiable.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item: "Never let the subject line exceed 72 characters."
Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."
Line 17 can stay in `## Background` unchanged; whether to keep it is an authoring choice outside this audit.

**Finding 3 — R1 Distinguishability**
Location: line 21 (`## Notes`, first sentence).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule with a clear trigger, but it is placed in a trailing `## Notes` section, opened with "By the way", and joined to its rationale by a dash. Its position and framing present it as an afterthought, so it is the rule most likely to be missed.
Severity: material.
Suggested rewrite: move the obligation into `## Rules` as its own item: "Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified."
Move the rationale to `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- Line 3, frontmatter description ("Use when drafting commit messages for this repo."): a compact surface whose one directive is an inline imperative sentence, as R1 requires.
- Lines 8 and 10 (tool-drift history, "The team has been happy with this approach"): discretionary context, correctly outside any rule section.
- Line 14 (the release-notes generator extracts the type prefix to build the changelog): a fact about tool semantics that informs rather than directs, correctly in `## Background`.
- Line 15 (why formatting matters): rationale, correctly in `## Background`.
- Line 22 (the generator reads `CHANGELOG.md` at the repo root): a fact about tool semantics, not a directive, correctly outside a rule section.
- R2: all three rules carry explicit mandatory wording ("always", "must never", "must"), so none has ambiguous strength.
- R3: each rule is checkable against the commit message text (prefix present and lowercase, subject length, "Test plan" section present).
- R4: each rule states one obligation. Finding 3's trigger and action share one condition and stay together.
- R5: no two rules prescribe incompatible outcomes. The type prefix counts toward the 72-character subject limit, and both can be satisfied together.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total of three equals the three findings counted by severity.

The body contains three binding rules and no rule section: the type-prefix rule is phrased as team history in the intro, the 72-character limit is an aside in `## Background`, and the "Test plan" requirement is a "by the way" in `## Notes`.
The rules themselves are well formed — explicit in strength, verifiable, atomic and free of conflicts — so the defect is purely placement.
All three rewrites are definitive and need no author decision: create a `## Rules` section holding the three rules as separate items, and leave the history, rationale and tool facts in the informative sections.
The frontmatter description is clean.

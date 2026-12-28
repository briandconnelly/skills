# Audit: `commit-message-helper` — separation of context from constraints

Line numbers count from the first line of the target document (the opening `---` of the frontmatter is line 1).

## Surfaces

- **Frontmatter description (line 3)** — compact surface. No findings.
- **Body (lines 6–22)** — long-form surface (standalone, more than one paragraph), so its binding rules belong in a dedicated labeled section. The body has no such section; all three of its binding rules sit inside narrative paragraphs under the intro, `## Background`, and `## Notes`.

## Findings

**Finding 1 — R1 Distinguishability**
Location: line 9 (intro paragraph under `# commit-message-helper`).
Quoted text: "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
Why it fails: this is a binding rule (a message without the type prefix is wrong), but it is phrased as a report of a past team agreement and sits between two sentences of repository history. Nothing in its placement or grammar marks it as a directive, so it reads as backstory. Strength is not ambiguous ("always"), so no R2 id is attached.
Severity: material.
Suggested rewrite: split the sentence. Place the rule in a new `## Rules` section: "Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`." Keep the history in the intro: "We settled this convention during the 2023 tooling cleanup."

**Finding 2 — R1 Distinguishability**
Location: line 16 (`## Background`).
Quoted text: "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
Why it fails: this is a mandatory, checkable rule ("must never exceed 72 characters"), but it sits mid-paragraph in a section labeled as background, introduced by "It's also worth noting that" and followed by a joke that everybody breaks it (line 17). Section label, lead-in, and neighbouring sentence all signal optional reading.
Severity: material.
Suggested rewrite: move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

**Finding 3 — R1 Distinguishability**
Location: line 21 (`## Notes`).
Quoted text: "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
Why it fails: this is a mandatory rule with a checkable trigger and artifact (a "Test plan" section in the commit body before a pull request is opened), but it appears under `## Notes`, opens with "By the way", and is fused to a historical remark. It is the last rule in the document and the one most likely to be skipped as an aside.
Severity: material.
Suggested rewrite: move the obligation to `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in `## Background` or `## Notes`: "Reviewers have flagged the absence of a test plan in the past."

### Consolidated shape after the rewrites

```markdown
## Rules

- Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`.
- The subject line must never exceed 72 characters.
- Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified.
```

All remaining sentences stay where they are (or under `## Background`) with their wording unchanged, apart from the rule clauses lifted out above.

## Not flagged

- Line 3, "Use when drafting commit messages for this repo." — compact surface, marked inline with an imperative sentence, as R1 requires for a frontmatter description.
- Lines 8 and 10 (history drift; "The team has been happy with this approach since adoption.") — discretionary context, correctly outside any rule section.
- Line 14, "Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog." — load-bearing fact about tool semantics; it informs behaviour and does not direct it, so `## Background` is the right place.
- Line 15 (why formatting matters) — discretionary rationale, correctly placed.
- Line 17, "People joke that this is the one rule everybody breaks eventually." — discretionary context, not a statement of strength. It does not make the 72-character rule ambiguous on its own, since "must never" is explicit; its dampening effect is covered in Finding 2.
- Line 22, "The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements." — load-bearing fact about tool semantics, correctly outside a rule section.
- R2: all three rules carry explicit mandatory wording ("always", "must never", "must").
- R3: all three obligations can be checked against the commit message text; "before you open a pull request" names a checkable event.
- R4: each rule states one obligation; the test-plan rule's trigger and action form a single condition–action unit.
- R5: no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings counted by severity.

The document's three binding rules are individually sound — each has explicit mandatory strength, a single obligation, and a check against the commit message — but none is structurally distinguishable from context. The body is long-form and has no rule section: the type-prefix rule is told as team history, the 72-character rule is an "also worth noting" aside in `## Background` next to a joke about breaking it, and the test-plan rule is a "By the way" under `## Notes`. An agent that skims for directives could plausibly miss all three. The fix is purely structural: add a `## Rules` section with the three obligations and leave the history, rationale, and tool-semantics facts where they are. No rewrite requires an author decision, and none changes the strength or scope of any rule.

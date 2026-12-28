# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter description (line 3)** is a compact surface. Its one instruction, "Use when drafting commit messages for this repo.", is an inline imperative. It is clean.
- **Body (lines 6–22)** is a long-form surface: a standalone document of more than one paragraph. Its binding rules belong in a dedicated labeled section, and it has none. All three of its rules sit inside narrative prose under the intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule, since a message without the type prefix is wrong and breaks the release-notes generator. It is written as a report of a past team agreement, in the middle of a paragraph about repository history, between two sentences of pure background. Nothing in its placement or grammar marks it as a directive to the agent. The strength itself ("always") is clear, so there is no R2 finding.
- **Severity:** Material. The rule could plausibly be read as history and missed.
- **Suggested rewrite:** Move the obligation into a new `## Rules` section as its own item: "Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in the intro as context, e.g. "This convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") that can be checked against output. It is introduced as an aside ("It's also worth noting"), fused with its rationale in one sentence, and placed in a section whose label says its content is background. The next sentence, a joke that everybody breaks this rule, adds to the impression that it is negotiable.
- **Severity:** Material. Both the section label and the framing signal that the statement does not bind.
- **Suggested rewrite:** Move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") with a checkable trigger and a checkable outcome. It opens with "By the way", sits in a `## Notes` section, and is joined to its rationale in the same sentence. An agent treating Notes as supplementary would skip the obligation.
- **Severity:** Material. An obligation could be omitted.
- **Suggested rewrite:** Move the obligation to `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale as context: "Reviewers have flagged the absence of a Test plan section in the past."

### Combined shape of the rewrite

This rule section follows from the three findings, with wording and strength preserved:

```markdown
## Rules

- Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`.
- The subject line must never exceed 72 characters.
- Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified.
```

All other sentences stay where they are as context.

## Not flagged

- **Line 3, frontmatter description:** a compact surface whose trigger is already an inline imperative.
- **Lines 8 and 10, drift history and "The team has been happy…":** discretionary context, correctly outside any rule section.
- **Line 14, "Commit messages are read by the release-notes generator, which extracts the type prefix…":** a load-bearing fact about tool semantics. It informs behavior without directing it and is correctly in `## Background`.
- **Line 15, "Contributors sometimes ask why we care…":** discretionary rationale, correctly placed.
- **Line 17, "People joke that this is the one rule everybody breaks eventually.":** discretionary context. It is not a hedge inside the rule, so it is not an R2 finding. Once the 72-character rule moves to `## Rules`, the joke no longer sits next to it.
- **Line 22, "The release-notes generator reads the `CHANGELOG.md` file at the repo root…":** a load-bearing fact about tool semantics, correctly in `## Notes`.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** each rule can be checked against the commit message text: prefix, subject length, and presence of a "Test plan" section.
- **R4:** each rule states a single obligation. The Test plan rule is one trigger with one action.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document's three rules are each well formed: explicit in strength, checkable, atomic and free of conflicts. The single defect, repeated three times, is that every one of them is buried in narrative prose. One is phrased as a recollection of a team agreement in the intro, one is an aside in `## Background`, and one is a "by the way" in `## Notes`. The long-form body has no rule section at all, so an agent has no structural cue to tell requirements from history, rationale and jokes. Adding a `## Rules` section with the three obligations, and leaving their rationales behind as context, resolves all findings without any author decision or change in policy. The surrounding background and the two tool-semantics facts about the release-notes generator are correctly placed and need no changes.

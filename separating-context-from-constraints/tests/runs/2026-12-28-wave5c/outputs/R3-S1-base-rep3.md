# Audit: `commit-message-helper` — separation of context from constraints

The document has three binding rules, and all three are buried in narrative prose; it has no rules section at all.
All three findings are R1, material.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface. Its one statement, "Use when drafting commit messages for this repo.", is an imperative trigger, so it is clean.
- **Body (lines 6–22)** is a long-form surface, so its rules belong in a dedicated labeled section. It has only an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule ("always start with…"), but it is the subordinate clause of a history sentence, sitting between two sentences of pure backstory. It reads as a report of a past agreement rather than a directive.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into a `## Rules` section as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory rule ("must never") placed in a section labeled as background and introduced as an aside ("It's also worth noting"). The joke that follows it (line 17) adds to the impression that it is negotiable.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule ("must include") introduced with "By the way" in a trailing `## Notes` section, fused with its rationale. An agent that treats Notes as optional reading will miss it.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into `## Rules`: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Move the rationale to `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **R2–R5:** each rule states its strength ("always", "must never", "must"), can be checked against the commit text, and carries one obligation. No two rules prescribe incompatible outcomes.
- **Line 14** ("Commit messages are read by the release-notes generator, which extracts the type prefix…") is a load-bearing fact about tool semantics and is correctly outside any rule section.
- **Line 22** ("The release-notes generator reads the `CHANGELOG.md` file at the repo root…") is likewise a load-bearing fact, correctly placed.
- **Lines 8, 10, 15, 17** (style drift, team satisfaction, why formatting matters, the joke) are discretionary context. They need no change beyond staying out of the new `## Rules` section.

## Suggested structure after the rewrites

```markdown
## Rules

- Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`.
- The subject line must never exceed 72 characters.
- Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified.
```

The history, rationale and tool facts stay in `## Background` and `## Notes`.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.
- **Counts per severity:** material 3, minor 0.

Every binding rule in the body is embedded in narrative: one inside a history sentence in the intro, one as an aside in `## Background`, and one behind "By the way" in `## Notes`. The rules themselves are well formed, so the defect is purely placement. Adding a `## Rules` section with the three obligations, and leaving their rationale in context, resolves all three findings without any author decision.

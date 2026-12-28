# Audit: `commit-message-helper` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3)** — compact surface. Its one statement, "Use when drafting commit messages for this repo.", is an imperative trigger marked inline. No finding.
- **Body (lines 6–22)** — long-form surface (standalone, more than one paragraph). R1 requires its binding rules to sit in a dedicated labeled section. The body has no such section: its three headings are the title, `## Background`, and `## Notes`, and all three binding rules are embedded in narrative prose.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under the title.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule (the message must start with a lowercase conventional-commit type), but it is phrased as a report of a past team agreement and sits between two sentences of history. Nothing in its placement or grammar signals that it directs the agent; it reads as an anecdote about 2023.
- **Severity:** Material. The rule could plausibly be missed, and line 14 shows the release-notes generator depends on it.
- **Suggested rewrite:** Move the obligation into a new `## Rules` section as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** "must never exceed 72 characters" is a mandatory, checkable rule, but it sits in a section labeled as background, is introduced with "It's also worth noting that", and is fused with its rationale in one sentence. The heading and the lead-in both tell the reader this is optional colour. The next sentence (line 17, a joke that everybody breaks the rule) reinforces that reading.
- **Severity:** Material. The rule could plausibly be missed or treated as negotiable.
- **Suggested rewrite:** Move the obligation into `## Rules` as its own item: "Never exceed 72 characters in the subject line." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule with a single trigger and a single action, but it sits in a `## Notes` section, opens with "By the way", and is joined to its rationale by a dash. Both the heading and the lead-in mark it as an aside.
- **Severity:** Material. The obligation could plausibly be omitted.
- **Suggested rewrite:** Move the obligation into `## Rules` as its own item: "Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified." Keep the rationale as context: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** (history of drifting message style) and **line 10** (the team is happy with the approach): discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog): a load-bearing fact about tool semantics. It is not a directive and is correctly placed in `## Background`.
- **Line 15** (why formatting matters): discretionary rationale, correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually."): discretionary context, not a rule and not a hedge on the rule's wording, which stays "must never". It should stay in `## Background` when the 72-character rule moves out.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root): a load-bearing fact, correctly outside a rule section.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must"), so strength is not ambiguous.
- **R3:** each rule can be checked against the commit message (type prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states one obligation; the "before you open a pull request" trigger and its action form a single unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Suggested structure after the rewrites

```markdown
## Rules

- Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`.
- Never exceed 72 characters in the subject line.
- Before opening a pull request, include a "Test plan" section in the commit body describing how the change was verified.
```

The remaining sentences stay in the intro, `## Background`, and `## Notes` as shown in each finding.

## Summary

- **Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.
- **Counts per severity:** material 3, minor 0.
- **Safety notes:** none. The document contains no instructions directed at the auditor.

The document's only defect is distinguishability, but it affects every binding rule in the body. All three rules are clearly worded, mandatory, checkable, atomic, and mutually consistent, yet none is structurally marked as a rule: one is told as a 2023 anecdote, one is an "also worth noting" in `## Background`, and one is a "By the way" in `## Notes`. Because the body has no rule section, an agent has no structural cue separating these requirements from the surrounding history and jokes. Moving the three obligations into a dedicated `## Rules` section, and leaving their rationale behind as context, resolves all findings without any author decision, since no strength, meaning, or precedence is in doubt. The frontmatter description and the two tool-semantics facts are correctly placed and need no change.

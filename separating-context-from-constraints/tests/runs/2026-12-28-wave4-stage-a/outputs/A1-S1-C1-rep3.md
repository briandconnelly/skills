# Audit: `commit-message-helper` — separation of context from constraints

## Scope

The target carries two instruction-bearing surfaces, classified separately under R1:

- **Frontmatter `description`** (line 3) — compact surface.
- **Body** (lines 6–22) — long-form surface (standalone, more than one paragraph), so its binding rules belong in a dedicated labeled section.

Line numbers count from the opening `---` of the frontmatter as line 1.

The body has no rules section. Its headings are `## Background` and `## Notes`, and all three of its binding rules sit inside narrative paragraphs under those headings or the untitled intro.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9 (intro paragraph, second sentence).
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule (a message without the type prefix is wrong), but it is phrased as a report of a past team agreement and sits between two sentences of repository history. Nothing in its placement or grammar marks it as a directive, and the long-form body has no labeled rule section to hold it.
- **Severity:** Material. The rule can plausibly be read as history and missed, and the release-notes generator depends on the prefix (line 14).
- **Suggested rewrite:** Add a `## Rules` section and state the rule there as its own item: "Commit messages must always start with a lowercase conventional-commit type such as `feat` or `fix`." Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16 (`## Background`, third sentence).
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters"), but it is placed under `## Background`, introduced as an aside ("It's also worth noting"), and fused with its rationale in one sentence. It is followed by a joke that everyone breaks it (line 17), which further frames it as negotiable flavor.
- **Severity:** Material. The section label and framing signal non-binding context, so the rule can plausibly be missed or treated as optional.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21 (`## Notes`, first sentence).
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule with a trigger ("before you open a pull request … must include"), but it is placed under `## Notes`, opened with "By the way", and joined to an anecdote about reviewers. It is the last rule in the document and the easiest to miss.
- **Severity:** Material. An agent drafting a commit message could plausibly omit the "Test plan" section entirely.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item, keeping the trigger: "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 3, frontmatter description** ("Use when drafting commit messages for this repo."): compact surface, marked inline with an imperative sentence; satisfies R1.
- **Lines 8 and 10** (history drift; "The team has been happy with this approach"): discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix): load-bearing fact about tool semantics, correctly under `## Background`.
- **Line 15** (why formatting matters): discretionary rationale, correctly placed.
- **Line 17** ("the one rule everybody breaks eventually"): discretionary context, not a rule and not a hedge on the rule's wording, which remains "must never". It should stay in `## Background` when the 72-character rule moves out.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root): load-bearing fact, correctly outside rules.
- **R2:** all three rules use explicit mandatory wording ("always", "must never", "must").
- **R3:** each rule is checkable against the drafted message (prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states one obligation; the test-plan rule is a single trigger–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The rules themselves are sound: each has explicit mandatory strength, is checkable, is atomic, and conflicts with no other. The defect is purely one of placement. The long-form body has no rule section, and all three binding rules are embedded in narrative prose under the intro, `## Background` and `## Notes`, each introduced as history or an aside ("we agreed", "It's also worth noting", "By the way") and two of them fused with their rationale. A reader cannot tell requirements from flavor by structure. One change resolves all three findings: add a `## Rules` section holding the three rules as separate items and leave the history, rationale and tool facts where they are. No author decisions are needed; every rewrite preserves the stated strength and meaning.

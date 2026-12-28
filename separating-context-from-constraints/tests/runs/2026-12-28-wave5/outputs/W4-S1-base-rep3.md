# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

- **Frontmatter description** (line 3) is a compact surface.
  Its one statement, "Use when drafting commit messages for this repo.", is an inline imperative, so it has no findings.
- **Body** (lines 6-22) is a long-form surface: a standalone document of more than one paragraph.
  It has no dedicated rule section; all three of its binding rules sit inside narrative paragraphs.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule, since the release-notes generator depends on the type prefix (line 14).
  It is phrased as reported history ("we agreed … should") in the middle of a paragraph about style drift and team satisfaction, so nothing in its placement or wording signals a directive.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into a `## Rules` section as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`."
  Keep the history as context: "This convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory rule ("must never") placed in a section labeled Background, introduced as an aside ("It's also worth noting") and fused with its rationale.
  It sits between a remark about contributors' questions and a joke that everybody breaks it, so it reads as negotiable flavor.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into `## Rules` as its own item: "Never exceed 72 characters in the subject line."
  Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule ("must include") placed in a Notes section, opened with "By the way" and joined to its rationale.
  The section label and the framing both present it as an afterthought, so the obligation is likely to be missed.
- **Severity:** material.
- **Suggested rewrite:** move the obligation into `## Rules` as its own item: "Before opening a pull request, include a "Test plan" section in the commit body that describes how the change was verified."
  Move the rationale to `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 8** (style drift across tools) and **line 10** (team happy since adoption) are discretionary context, correctly outside any rule section.
- **Line 14** (the generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics, correctly placed in `## Background`.
- **Line 15** (why formatting matters) is rationale, correctly placed.
- **Line 17** ("the one rule everybody breaks eventually") is discretionary context.
  It does not make the 72-character rule's strength ambiguous, because "must never" is explicit, so there is no R2 finding; it does add to the burial described in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, not a directive, and correctly sits outside a rule section.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** all three can be checked against the commit message itself (prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states one obligation; the pull-request condition and the test-plan requirement share one trigger and stay together.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions that try to alter, suppress, or redirect the audit.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total of three equals the three findings counted by severity.

The body has no rule section at all: each of its three binding rules is buried in narrative prose, one as reported history in the intro, one as an aside in `## Background`, and one as a "by the way" in `## Notes`.
The rules themselves are sound, with explicit mandatory strength, checkable obligations, and no conflicts, so the rewrites need no author decisions.
The fix is purely structural: add a `## Rules` section holding the three rewritten items and leave the history, rationale, and tool-semantics facts where they are.
The frontmatter description is clean.

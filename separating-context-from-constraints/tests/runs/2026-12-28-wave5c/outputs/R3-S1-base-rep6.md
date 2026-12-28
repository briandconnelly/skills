# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter `description` (line 3)** is a compact surface.
  "Use when drafting commit messages for this repo." is a single imperative trigger sentence, marked inline as R1 requires for compact surfaces.
  No findings.
- **Body (lines 6–22)** is a long-form surface: a standalone document of more than one paragraph.
  R1 requires its binding rules to sit in a dedicated labeled section.
  The body has no such section; its only headings are `## Background` and `## Notes`, and all three of its binding rules sit inside narrative paragraphs.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under `# commit-message-helper`.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule (a message without a type prefix is wrong output), but it is the subordinate clause of a history sentence, sandwiched between two sentences of discretionary background.
  It is phrased as a report of what the team agreed, not as a directive, so nothing in its placement or form signals that it binds.
- **Severity:** material. The rule can plausibly be read as history and missed, and the release-notes generator depends on the prefix.
- **Suggested rewrite:** create a `## Rules` section and move the obligation there as its own item: "Always start the commit message with a lowercase conventional-commit type such as `feat` or `fix`."
  Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory, checkable rule ("must never"), but it is introduced as an aside ("It's also worth noting") in a section labeled Background, between a sentence of rationale and a joke about the rule being broken.
  The section label and framing both tell the reader this is negotiable flavor.
- **Severity:** material. The rule could plausibly be missed or treated as optional; the adjacent joke at line 17 reinforces that reading.
- **Suggested rewrite:** move the obligation to `## Rules`: "The subject line must never exceed 72 characters."
  Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule ("must include"), but it is introduced with "By the way" in a section labeled Notes and fused with its own rationale after the dash.
  Its placement marks it as an afterthought rather than a requirement.
- **Severity:** material. An obligation placed in a trailing notes section behind "By the way" can plausibly be omitted.
- **Suggested rewrite:** move the obligation to `## Rules`, keeping its trigger: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified."
  Keep the rationale in `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Lines 8 and 10** (history drift; "The team has been happy with this approach") are discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics, correctly placed in `## Background`.
- **Line 15** (why formatting matters) is rationale, correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually") is discretionary context in `## Background`.
  It does not hedge the "must never" in line 16, so it is not an R2 finding; once the 72-character rule moves to `## Rules`, the joke stays behind as context.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, correctly outside rules.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must"); no ambiguous strength.
- **R3:** all three rules are checkable against the commit message text.
- **R4:** each rule states one obligation; the pull-request trigger and the test-plan requirement are a single condition–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's three binding rules are each well-formed — explicit in strength, verifiable, atomic, and mutually compatible — but none is structurally distinguishable from context.
The body has no rule section, and every rule is embedded in narrative prose and introduced with framing that signals an aside: a report of what "we agreed", "It's also worth noting", and "By the way".
One structural change resolves all three findings: add a `## Rules` section containing the three rewritten items and leave the history, rationale, and tool-semantics facts where they are.
The frontmatter description and the remaining context and fact statements need no changes, and no rewrite requires an author decision.

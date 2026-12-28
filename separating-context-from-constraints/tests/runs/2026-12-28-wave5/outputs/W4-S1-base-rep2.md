# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter description** (line 3) is a compact surface. Its one statement, "Use when drafting commit messages for this repo.", is an imperative trigger marked inline. No finding.
- **Body** (lines 6-22) is a long-form surface, so its binding rules belong in a dedicated labeled section. The body has no such section: its three headings are the title, `## Background` and `## Notes`, and all three binding rules sit inside narrative paragraphs.

## Findings

### Finding 1

- **Rule id:** R1 Distinguishability
- **Location:** line 9, intro paragraph under the title
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule ("always start with"), but it is written as a subordinate clause in a history sentence, between a sentence about style drift and one about team satisfaction. It reads as a report of a past agreement, not a directive, and there is no rule section to mark it as binding.
- **Severity:** material
- **Suggested rewrite:** Add a `## Rules` section and state the rule there: "Every commit message must start with a lowercase conventional-commit type, such as `feat` or `fix`." Leave the history in the intro as context: "The convention was settled during the 2023 tooling cleanup." The source gives `feat` and `fix` only as examples, so the rewrite does not enumerate an allowed set.

### Finding 2

- **Rule id:** R1 Distinguishability
- **Location:** line 16, `## Background`
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") placed in a section labeled Background, introduced with "It's also worth noting", and fused with its rationale in one sentence. The next sentence (line 17, "the one rule everybody breaks eventually") is flavor text that makes the requirement read as negotiable. Section label, lead-in and neighbor all signal context, so the rule is likely to be missed.
- **Severity:** material
- **Suggested rewrite:** Move the obligation to `## Rules`: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3

- **Rule id:** R1 Distinguishability
- **Location:** line 21, `## Notes`
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") placed in a Notes section, opened with "By the way", and joined to an anecdote about reviewers. It sits next to a tool-semantics fact (line 22), so nothing sets it apart as the one binding statement in the section.
- **Severity:** material
- **Suggested rewrite:** Move the obligation to `## Rules`: "Before a pull request is opened, the commit body must include a "Test plan" section describing how the change was verified." Keep the anecdote as context: "Reviewers have flagged missing test plans in the past." The trigger wording ("before you open a pull request", "the commit body") is kept as written; the rewrite does not widen it to every commit or narrow it to particular ones.

## Not flagged

- **Line 8** (history of style drift) and **line 10** ("The team has been happy with this approach") are discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a fact about tool semantics, not a directive, and is correctly in `## Background`.
- **Line 15** ("consistent messages make automated changelog generation possible") is rationale. "Consistent" is used descriptively here, so it is not an unverifiable rule under R3.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually") is discretionary context in the right place. Its effect on the 72-character rule is covered in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a fact about tool semantics, correctly outside a rule section. It does not conflict with line 14 under R5: both are facts rather than rules, and they describe different inputs and outputs.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must"), so strength is not ambiguous.
- **R3:** all three rules can be checked against the commit message text.
- **R4:** each rule states one obligation.
- **R5:** the three rules cover different parts of the message (type prefix, subject length, body section) and cannot conflict on a realistic input.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0. No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document has three binding rules, and each is clear in strength, checkable and atomic. The single defect, repeated three times, is placement: this long-form body has no rule section, and each rule is embedded in narrative prose under a heading or lead-in that signals optional context (a history paragraph, `## Background` with "It's also worth noting", `## Notes` with "By the way"). An agent reading for requirements could plausibly miss all three. The fix is structural and needs no author decisions: add a `## Rules` section holding the three rewritten rules, and leave the history, rationale, anecdotes and the two release-notes-generator facts where they are.

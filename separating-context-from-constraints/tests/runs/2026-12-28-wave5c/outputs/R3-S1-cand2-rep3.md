# Audit: commit-message-helper

Audited for separation of context from constraints (rules R1–R5).
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3)** — compact surface. Its one instruction, "Use when drafting commit messages for this repo.", is an imperative sentence. No finding.
- **Body (lines 6–22)** — long-form surface (standalone, more than one paragraph), so its binding rules belong in a dedicated labeled section. The body has no such section: its headings are a title, `## Background`, and `## Notes`, and all three of its binding rules sit inside narrative prose.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under the title.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** this is a binding rule (a message without the type prefix is wrong), but it is phrased as a report of a past agreement in the middle of a history paragraph, between a sentence about style drift and one about team satisfaction. Nothing in its placement or form marks it as a directive, and the document has no rules section to carry it.
- **Severity:** material.
- **Suggested rewrite:** create a `## Rules` section and state the rule there as its own item: "Always start the commit message with a lowercase conventional-commit type, such as feat or fix." Leave the history in the intro as context, e.g. "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** this is a mandatory, checkable rule ("must never exceed 72 characters"), but it is introduced as an aside ("It's also worth noting") in a section labeled as background, fused with its rationale and followed by a joke about everyone breaking it. The section label and framing tell the reader this is context.
- **Severity:** material.
- **Suggested rewrite:** move the rule into `## Rules` as its own item: "The subject line must never exceed 72 characters." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** this is a mandatory rule with a checkable trigger and outcome, but it opens with "By the way" in a trailing `## Notes` section and is joined to its rationale by a dash. It is the last-placed and most casually framed rule in the document, so it is the easiest to miss.
- **Severity:** material.
- **Suggested rewrite:** move the rule into `## Rules` as its own item: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale as context in `## Notes` or `## Background`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** (history of style drift) and **line 10** ("The team has been happy with this approach since adoption.") — discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) — a load-bearing fact about tool semantics; it informs rather than directs, and it sits in `## Background`.
- **Line 15** (why formatting matters) — discretionary rationale, correctly placed.
- **Line 17** ("People joke that this is the one rule everybody breaks eventually.") — discretionary context. It does not make the 72-character rule's strength ambiguous, because the rule itself says "must never"; it should stay in `## Background` when the rule moves.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) — a load-bearing fact, not a directive, correctly outside a rule section.
- **R2:** all three rules carry explicit mandatory wording ("should always", "must never", "must"); none is hedged.
- **R3:** each rule can be checked against the commit message itself (prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states a single obligation.
- **R5:** the three rules govern different parts of the message (prefix, subject length, body section), and no realistic input makes them prescribe incompatible outcomes.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 0, R3 0, R4 0, R5 0.
Counts per severity: material 3, minor 0.
No finding carries a secondary rule id, so the per-rule total equals the three findings.

The document's body is a long-form surface with no rules section, and all three of its binding rules — the conventional-commit type prefix, the 72-character subject limit, and the required "Test plan" section — are buried in narrative paragraphs under conversational framing ("we agreed", "It's also worth noting", "By the way"). The rules themselves are sound: each has explicit mandatory strength, is checkable against the commit message, states one obligation, and conflicts with no other. The fix is purely structural and needs no author decisions: add a `## Rules` section holding the three rules as separate items, and leave the history, rationale, and the two release-notes-generator facts where they are as context.

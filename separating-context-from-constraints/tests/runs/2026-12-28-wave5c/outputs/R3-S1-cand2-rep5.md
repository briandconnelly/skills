# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter `description`** (line 3): compact surface.
- **Body** (lines 6–22): long-form surface, since it is a standalone document of more than one paragraph. Its binding rules therefore belong in a dedicated labeled section. The body has none: its only sections are an untitled intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule ("always start with…"), but it is phrased as a report of a past agreement and sits in the middle of a history paragraph, between a sentence about style drift and one about team satisfaction. Nothing in its placement or grammar marks it as a directive, and there is no rule section to hold it.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation into a new `## Rules` section as its own item:
  - "Always start the commit message with a lowercase conventional-commit type such as feat or fix."

  Keep the history in the intro as context: "We settled this convention during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory rule ("must never") placed in a section labeled as background, introduced with "It's also worth noting", and fused with its rationale in one sentence. A reader who treats `## Background` as informative will miss it. The sentence that follows ("the one rule everybody breaks eventually") adds to the impression that it is negotiable.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation into `## Rules` as its own item:
  - "The subject line must never exceed 72 characters."

  Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

  The joke on line 17 refers to "this … rule". If it is kept, leave it in `## Background` with an explicit referent (e.g. "People joke that the 72-character limit is the one rule everybody breaks eventually."), not beside the rule.

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") introduced with "By the way", placed in a section labeled `## Notes`, and joined to its rationale by a dash. Both the section label and the opener signal an aside, so the obligation can be read as optional.
- **Severity:** material.
- **Suggested rewrite:** Move the obligation into `## Rules` as its own item:
  - "Before you open a pull request, the commit body must include a "Test plan" section describing how the change was verified."

  Keep the rationale as context in `## Background` or `## Notes`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 3**, frontmatter description ("Use when drafting commit messages for this repo."): a compact surface marked inline with an imperative sentence, which satisfies R1 for that surface.
- **Lines 8 and 10** (style drift across tools; "The team has been happy with this approach"): discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog): a load-bearing fact about tool semantics. It informs behavior but does not direct it, and is correctly placed in `## Background`.
- **Line 15** (why formatting matters): discretionary rationale, correctly placed.
- **Line 17** ("the one rule everybody breaks eventually"): discretionary context, not a rule. It does not make the 72-character rule's strength ambiguous under R2, because "must never" is explicit. See Finding 2 for where it should sit after the rewrite.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root): a load-bearing fact, correctly outside any rule section.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must").
- **R3:** each obligation can be checked against the commit message itself (type prefix, subject length, presence of a "Test plan" section).
- **R4:** each rule states a single obligation. The "before you open a pull request" clause is a shared trigger, not a second obligation.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings counted by severity.

**Overall assessment:** The document contains three binding rules — the conventional-commit type prefix, the 72-character subject limit, and the required "Test plan" section — and all three are buried in narrative prose under an untitled intro, `## Background` and `## Notes`, each introduced as history or an aside. The body has no rule section at all, so an agent reading by section labels could treat the whole document as background and miss every requirement. The rules themselves are sound: each has explicit strength, is checkable, is atomic, and conflicts with no other. The fix is purely structural: add a `## Rules` section holding the three obligations as separate items and leave the rationale, history and tool-semantics facts where they are. No author decisions are needed, and the rewrites above preserve the existing semantics.

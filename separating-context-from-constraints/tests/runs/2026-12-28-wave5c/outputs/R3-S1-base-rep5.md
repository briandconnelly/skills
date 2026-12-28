# Audit: `commit-message-helper` — separation of context from constraints

The document contains three binding rules, and all three are buried in narrative prose; it has no rules section at all.
Each rule is otherwise sound: mandatory strength is explicit, each is checkable, and none conflict.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3), compact:** "Use when drafting commit messages for this repo." It is an inline imperative, correctly marked. No finding.
- **Body (lines 6–22), long-form:** a standalone document of more than one paragraph, so R1 requires its rules to sit in a dedicated labeled section. It has only an untitled intro, `## Background`, and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule ("always start with…") stated as a subordinate clause of a history sentence, between two sentences of pure background. It is framed as a report of a past agreement rather than a directive, so nothing in its form or placement signals that it binds.
- **Severity:** material. The rule could be missed, and the release-notes generator depends on the prefix (line 14).
- **Suggested rewrite:** Add a `## Rules` section and state the rule as its own item: "Always start the commit message with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history in the intro as context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters") placed in a section labeled as background, introduced with the aside "It's also worth noting", and fused with its rationale. The following sentence, "People joke that this is the one rule everybody breaks eventually" (line 17), further signals that it is negotiable.
- **Severity:** material. The placement and framing invite a reader to treat a hard limit as flavor text.
- **Suggested rewrite:** Move it to `## Rules` as: "Never let the subject line exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule ("must include") opened with "By the way" in a trailing `## Notes` section, joined to its rationale by a dash and followed by an unrelated tool fact. It is structurally indistinguishable from the note beside it.
- **Severity:** material. An obligation that gates pull requests sits where a reader is most likely to skim or skip.
- **Suggested rewrite:** Move it to `## Rules` as: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Move the rationale to `## Background`: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 3, frontmatter description:** a compact surface with an imperative trigger, correctly marked.
- **Lines 8 and 10, repo history and "The team has been happy…":** discretionary context, correctly outside any rule section.
- **Line 14, the generator extracts the type prefix:** a load-bearing fact about tool semantics. It is not a directive and is correctly placed in `## Background`.
- **Line 15, why formatting matters:** discretionary rationale, correctly placed.
- **Line 17, "People joke…":** discretionary context, correctly placed. Its weakening effect on the 72-character rule is covered in Finding 2 and goes away once that rule moves.
- **Line 22, the generator reads `CHANGELOG.md`:** a load-bearing fact, not a directive, correctly outside a rule section.
- **R2:** all three rules use explicit mandatory wording ("always", "must never", "must"); none is hedged.
- **R3:** all three are checkable against the commit message text — prefix, subject length, and presence of a "Test plan" section.
- **R4:** each rule carries one obligation. The pull-request condition and the test-plan requirement share one trigger and stay together.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings counted by severity.

**Overall assessment:** The document's only defect is placement, but it applies to every rule it has. The body is long-form with no rules section, and its three obligations — the conventional-commit type prefix, the 72-character subject limit, and the "Test plan" section — are each embedded in narrative under the intro, `## Background`, and `## Notes`, behind conversational lead-ins ("we agreed", "It's also worth noting", "By the way"). The fix is mechanical and needs no author decisions: add a `## Rules` section with the three rules as separate items and leave the history, rationale, and the two generator facts where they are.

# Audit: `commit-message-helper` — separation of context from constraints

## Surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter `description` (line 3)** — compact surface. Its one instruction, "Use when drafting commit messages for this repo.", is an inline imperative. No finding.
- **Body (lines 6–22)** — long-form surface (a standalone document of several paragraphs), so its binding rules belong in a dedicated labeled section. The body has no such section: its headings are a title, `## Background` and `## Notes`, and all three of its binding rules sit inside narrative prose.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph under the title.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule (a message without the type prefix is wrong, and line 14 shows the release-notes generator depends on it). It is phrased as a report of a past team agreement and sits between two sentences of repository history, so nothing in its placement or form signals that it binds. Strength is not ambiguous ("always"), so R2 is not cited.
- **Severity:** Material — the rule can plausibly be read as history and missed.
- **Suggested rewrite:** Add a `## Rules` section and state it there as its own item: "Commit messages must always start with a lowercase conventional-commit type, such as `feat` or `fix`." Keep the history in context: "The convention was settled during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters"), but it is introduced as an aside ("It's also worth noting") in the middle of a `Background` paragraph and fused with its own rationale. The next sentence (line 17, "the one rule everybody breaks eventually") then frames it as a joke, which further invites reading it as negotiable flavor.
- **Severity:** Material — a hard limit placed as background commentary can plausibly be missed or treated as optional.
- **Suggested rewrite:** Move the obligation to `## Rules` as its own item: "The subject line must never exceed 72 characters." Leave the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule with a clear trigger (before opening a pull request) and a checkable result (the commit body contains a "Test plan" section). It is introduced with "By the way" under a `Notes` heading and joined by a dash to its rationale, so it reads as an afterthought.
- **Severity:** Material — an obligation presented as a trailing note can plausibly be omitted.
- **Suggested rewrite:** Move to `## Rules` as its own item: "Before opening a pull request, the commit body must include a "Test plan" section describing how the change was verified." Keep the rationale in context: "Reviewers have flagged missing test plans in the past."

## Not flagged

- **Line 8** (drifted commit history) and **line 10** ("The team has been happy with this approach") — discretionary context, correctly outside any rule section.
- **Line 14** (the generator extracts the type prefix to build the changelog) — load-bearing fact about tool semantics; it informs and does not direct, and `## Background` is the right place for it.
- **Line 15** (why formatting matters) — discretionary rationale, correctly placed.
- **Line 17** ("the one rule everybody breaks eventually") — discretionary context, not a rule. It gets no finding of its own, and the 72-character rule's strength is explicit, so there is no R2 finding. Its effect on that rule is covered in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) — load-bearing environment fact, correctly outside a rule section.
- **R2, R3, R4, R5** — no findings. All three rules use explicit mandatory wording ("always", "must never", "must"). Each can be checked against the commit message text. Each states one obligation. No two rules prescribe incompatible outcomes for the same decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** material 3, minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Overall assessment:** The document's three rules are individually sound: each has explicit mandatory strength, is verifiable against the commit message, is atomic, and conflicts with no other rule. The defect is entirely structural. The body has no rules section, and every binding rule is embedded in narrative: one as a recollection of a team decision, one as an "also worth noting" aside in `Background` that is then undercut by a joke, and one as a "By the way" in `Notes`. An agent reading it could plausibly absorb the history and miss the requirements. The fix is mechanical and needs no author decision: add a `## Rules` section with the three rewritten rules, and leave the history, rationale and the two release-notes-generator facts in `## Background` and `## Notes`. The frontmatter description is fine as written.

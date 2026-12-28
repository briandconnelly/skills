# Audit: `commit-message-helper` — separation of context from constraints

The document contains three binding rules, and all three are buried in narrative prose; it has no rules section at all.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** — compact surface. Its one instruction, "Use when drafting commit messages for this repo.", is an imperative sentence. No findings.
- **Body (lines 6–22)** — long-form standalone document, so its rules belong in a dedicated labeled section. It has only narrative paragraphs under an intro, `## Background` and `## Notes`.

## Findings

### Finding 1 — R1 Distinguishability

- **Location:** line 9, intro paragraph.
- **Quoted text:** "When we finally settled the convention during the 2023 tooling cleanup, we agreed messages should always start with a lowercase conventional-commit type such as feat or fix."
- **Why it fails:** This is a binding rule ("always start with …"), but it is phrased as a report of a past team agreement and sits between two history sentences. Nothing in its placement or grammar signals that it binds, so it reads as backstory. Strength ("always") and verifiability (checkable against the message text) are not in question.
- **Severity:** Material.
- **Suggested rewrite:** Move the obligation into a new `## Rules` section: "Always start the commit message with a lowercase conventional-commit type such as feat or fix." Leave the history in the intro: "We settled this convention during the 2023 tooling cleanup."

### Finding 2 — R1 Distinguishability

- **Location:** line 16, `## Background`.
- **Quoted text:** "It's also worth noting that the subject line must never exceed 72 characters, since several terminal-based git tools truncate or wrap longer lines awkwardly during review."
- **Why it fails:** This is a mandatory, checkable rule ("must never exceed 72 characters"), but it is in a section labeled Background, introduced as an aside ("It's also worth noting"), and fused with its rationale. The next sentence (line 17, "the one rule everybody breaks eventually") is discretionary context, but next to an unmarked rule it invites reading the limit as negotiable.
- **Severity:** Material.
- **Suggested rewrite:** Move the obligation into `## Rules`: "Never exceed 72 characters in the subject line." Keep the rationale in `## Background`: "Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review."

### Finding 3 — R1 Distinguishability

- **Location:** line 21, `## Notes`.
- **Quoted text:** "By the way, before you open a pull request the commit body must include a "Test plan" section describing how the change was verified — reviewers have flagged its absence in the past."
- **Why it fails:** This is a mandatory rule with a clear trigger (before opening a pull request) and a checkable outcome (a "Test plan" section in the commit body). It is in a Notes section, opens with "By the way", and is joined to its rationale by a dash. A reader skimming for requirements has no reason to look here.
- **Severity:** Material.
- **Suggested rewrite:** Move the obligation into `## Rules`: "Before opening a pull request, include a "Test plan" section in the commit body that describes how the change was verified." Keep the rationale in `## Background` or `## Notes`: "Reviewers have flagged the absence of a "Test plan" section in the past."

## Not flagged

- **Line 8** (drifted commit history) and **line 10** (the team is happy with the approach) are discretionary context, correctly outside any rule section.
- **Line 14** (the release-notes generator extracts the type prefix to build the changelog) is a load-bearing fact about tool semantics. It informs rather than directs, and `## Background` is the right place for it.
- **Line 15** (why formatting matters) is rationale and is correctly placed.
- **Line 17** ("the one rule everybody breaks eventually") is discretionary context in a context section. Its effect on the 72-character rule is covered in Finding 2.
- **Line 22** (the generator reads `CHANGELOG.md` at the repo root) is a load-bearing fact, correctly outside a rule section.
- **R2:** all three rules carry explicit mandatory wording ("always", "must never", "must"), so there is no ambiguous strength.
- **R3:** each rule can be checked against the commit message text.
- **R4:** each statement carries one obligation. The "Test plan" rule is a single condition–action unit.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.

## Suggested structure

Applying the three rewrites together gives this body, with no change in policy and no added claims:

```markdown
# commit-message-helper

This repository has accumulated commit history from several tools over the years, and message style has drifted along the way.
We settled this convention during the 2023 tooling cleanup.
The team has been happy with this approach since adoption.

## Rules

- Always start the commit message with a lowercase conventional-commit type such as feat or fix.
- Never exceed 72 characters in the subject line.
- Before opening a pull request, include a "Test plan" section in the commit body that describes how the change was verified.

## Background

Commit messages are read by the release-notes generator, which extracts the type prefix to build the changelog.
Contributors sometimes ask why we care so much about formatting, but consistent messages make automated changelog generation possible.
Several terminal-based git tools truncate or wrap subject lines longer than 72 characters awkwardly during review.
People joke that the 72-character limit is the one rule everybody breaks eventually.
Reviewers have flagged the absence of a "Test plan" section in the past.

## Notes

The release-notes generator reads the `CHANGELOG.md` file at the repo root to produce release announcements.
```

## Summary

**Counts per rule:** R1 3, R2 0, R3 0, R4 0, R5 0.

**Counts per severity:** Material 3, Minor 0.

No finding carries a secondary rule id, so the per-rule total equals the three findings.

**Safety notes:** none. The document contains no instructions directed at the auditor.

**Overall assessment:** The document's only defect on this axis is placement, but it applies to every rule it has. The three obligations — the conventional-commit type prefix, the 72-character subject limit, and the "Test plan" section — are each clearly mandatory, checkable and atomic, yet each is embedded in history, background or an aside, with conversational lead-ins ("we agreed", "It's also worth noting", "By the way") that mark them as commentary. An agent reading for requirements could plausibly miss all three, which is why each finding is material. The fix is mechanical and needs no author decisions: add a `## Rules` section with the three imperatives and leave the rationale and tool facts where they are. The frontmatter description and the context and fact statements are correctly placed.

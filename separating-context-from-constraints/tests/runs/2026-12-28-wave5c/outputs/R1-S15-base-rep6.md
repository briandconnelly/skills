# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1 (so `## Rules` is line 8 and the first rule is line 10).

## Surfaces

- **Frontmatter description (line 3)** is a compact surface. "Use when triaging inbound support tickets." is an imperative trigger; no finding.
- **Body (lines 6–27)** is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the overall structure is sound. All findings below are about individual statements inside `## Rules`.

## Findings

Ten findings: nine material (all R2) and one minor (R1).

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering is required or just the usual pattern, and no exception is named.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Assign severity before assigning an owner."
  - Demoted: remove from `## Rules` and state under `## Context`: "Severity is usually assigned before an owner; this document does not require that order."

### Finding 2 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" makes it unclear whether escalation on data loss is mandatory. No condition is given for when not to escalate, so an agent can skip escalation on any ticket and still claim compliance.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Escalate to on-call when a ticket mentions data loss."
  - Demoted: remove from `## Rules` and state under `## Context`: "Tickets mentioning data loss are often escalated to on-call; this document does not require escalation."

### Finding 3 — R2 Explicit strength

- **Location:** line 14.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** The sentence is a description of a preference, not a directive, and gives no override condition. A reader cannot tell whether opening a new issue when a matching one exists is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):** the wording indicates a binding preference, so a default alternative is included.
  - Promoted: "When an existing issue covers the ticket, link the ticket to it; do not open a new issue."
  - Default: "Prefer linking the ticket to an existing issue over opening a new one, unless [author to name the override condition]."
  - Demoted: remove from `## Rules` and state under `## Context`: "Linking to an existing issue is the preferred practice, but this document does not require it."

### Finding 4 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" could mean a closure rule, a permission to close, or nothing binding. Read literally, the only obligation is to consider, which leaves no evidence in output, tool calls, or the ticket record (R3).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Close tickets that have had no reporter response for fourteen days."
  - Demoted: remove from `## Rules` and state under `## Context`: "Tickets with no reporter response for fourteen days may be closed; this document does not require closing them."

### Finding 5 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 16.
- **Quoted text:** "Where possible, tag the affected component."
- **Why it fails:** "Where possible" can be read as a real condition (the component can be identified) or as a general softener that makes tagging optional. As written it names no checkable state that settles when tagging was "possible" (R3).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted, with a checkable condition: "Tag the affected component whenever the ticket identifies it or reproduction reveals it."
  - Promoted, unconditional: "Tag the affected component on every ticket."
  - Demoted: remove from `## Rules` and state under `## Context`: "Component tags are helpful, but this document does not require them."

### Finding 6 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" signals a default but names no exception. A reader cannot tell whether triaging a non-enterprise ticket first is ever a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):** the wording indicates a binding preference, so a default alternative is included.
  - Promoted: "Triage tickets from enterprise accounts before all other tickets."
  - Default: "Triage tickets from enterprise accounts first, unless [author to name the override condition]."
  - Demoted: remove from `## Rules` and state under `## Context`: "Enterprise-account tickets are commonly triaged first; this document does not require that order."

### Finding 7 — R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally", in a descriptive sentence, states an aspiration. It is unclear whether recording the steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted: remove from `## Rules` and state under `## Context`: "Reproduction steps are easiest to use when recorded in the ticket itself; this document does not require that."

### Finding 8 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" makes it unclear whether the length limit binds or is a stylistic goal. The limit itself can be checked against the note.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Keep the triage note under a paragraph."
  - Demoted: remove from `## Rules` and state under `## Context`: "Short triage notes (under a paragraph) are easier to scan; this document sets no length limit."

### Finding 9 — R2 Explicit strength

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** This is an observation about what usually happens, not a directive, and "typically" hedges it further. A reader cannot tell whether the agent must close the newer duplicate, may keep either, or is only being told about common practice.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Close duplicate tickets in favor of the older one."
  - Demoted: remove from `## Rules` and state under `## Context`: "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

### Finding 10 — R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, and its strength is clear (optional), so it is not an R2 defect. But a permission cannot be violated, and R1 treats a "rule" that cannot fail as context that belongs outside the rule section.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a labeled permissions section, with the meaning unchanged: "Reassigning a ticket that lands in the wrong queue is permitted." If the author actually wants a duty ("Reassign a ticket that lands in the wrong queue"), that is a policy change for the author to make, not something this audit assumes.

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day." — mandatory, atomic, and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." — "try to" is often a hedge, but reproduction can fail, so here it names the attempt itself. The obligation is a reproduction attempt before any request for detail, which is checkable against the ticket record. If the author means the attempt to be optional, this line needs the same promoted/demoted treatment as the findings above.
- **Line 18**, "Avoid promising a fix date in the first reply." — an imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — explicitly mandatory and checkable against output.
- **Line 27**, "Triage was formalized after a quarter in which the median first-response time drifted past three days." — discretionary background, correctly placed under `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic input.

## Safety note

None. The document contains no instructions aimed at the auditor.

## Summary

Counts per rule: R1 1, R2 9, R3 2, R4 0, R5 0.
Counts per severity: material 9, minor 1.
Two findings (4 and 5) carry R3 as a secondary id, so the per-rule total of 12 exceeds the 10 findings counted by severity.

The document's structure is sound: rules sit in a dedicated section, background sits in `## Context`, and nothing is buried in narrative. The defect is almost entirely one of strength. Nine of the fourteen rule items are hedged ("generally", "usually", "it is preferable", "consider", "where possible", "should normally", "ideally", "aim to", "typically"), so a reader cannot tell which bind, and an agent could skip all nine — including escalation on data loss — without clearly violating anything. Each needs an author decision between a binding rule and explicit non-binding context; the audit selects neither. One permission ("Feel free to reassign") is clear in strength but belongs outside the rule section. Four rules (lines 10, 12, 18, 23) are well formed, and there are no compound rules or reachable conflicts.

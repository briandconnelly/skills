# Audit: `support-triage` — separation of context from constraints

Eleven of the fourteen items under `## Rules` have findings: ten leave it unclear whether or when they bind, and one is a permission that cannot fail.
Only "Acknowledge every ticket within one business day" and "Never share another customer's ticket contents with a reporter" are clean as written; "Avoid promising a fix date in the first reply" is a judgment call I left unflagged.

Line numbers count from the opening `---` of the frontmatter as line 1, so the rule list is lines 10–23 and the context sentence is line 27.

## Surfaces

- **Frontmatter description (line 3), compact:** "Use when triaging inbound support tickets." is a single imperative trigger. No findings.
- **Body (lines 6–27), long-form:** rules sit in a dedicated `## Rules` section and background sits in `## Context`, so the section structure is sound. The defects are inside the rule section.

## Findings

Every R2 finding is an author decision: the auditor cannot tell which reading is intended and does not choose one.

### Finding 1 — R2 Explicit strength
- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering is required or just the usual habit, and no exception is named.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved to `## Context`): "Severity is usually assigned before an owner; this skill does not require that order."

### Finding 2 — R2 Explicit strength
- **Location:** line 12.
- **Quoted text:** "Try to reproduce the reported behavior before asking the reporter for more detail."
- **Why it fails:** "Try to" has two readings. Either an attempt at reproduction is required and only success is not, or the attempt itself is optional. Skipping reproduction is a violation under one and not the other.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory attempt): "Attempt to reproduce the reported behavior before asking the reporter for more detail."
  - Demoted (context, moved to `## Context`): "Reproducing the reported behavior before asking the reporter for more detail often saves a round trip; this skill does not require it."

### Finding 3 — R2 Explicit strength
- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" admits exceptions but names none, so the reader cannot tell which data-loss tickets may go unescalated. This is the highest-consequence rule in the list.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Escalate to on-call whenever a ticket mentions data loss."
  - Demoted (context, moved to `## Context`): "Tickets that mention data loss are often escalated to on-call; this skill does not require escalation."
  - If exceptions are intended, state them: "Escalate to on-call when a ticket mentions data loss, unless [author-supplied condition]."

### Finding 4 — R2 Explicit strength
- **Location:** line 14.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** The sentence states a preference, so some default seems intended, but it is phrased as an evaluation with no override condition. The reader cannot tell when opening a new issue counts as a violation.
- **Severity:** material.
- **Suggested rewrite:**
  - Default (assumes the override is "no matching issue exists"): "Link the ticket to an existing issue; open a new issue only when no existing issue covers the reported behavior."
  - Promoted (mandatory): "Link the ticket to an existing issue whenever one covers the reported behavior; never open a duplicate issue."
  - Demoted (context, moved to `## Context`): "Linking to an existing issue keeps the tracker tidy; this skill does not require it."

### Finding 5 — R2 Explicit strength (secondary: R3 Verifiability)
- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" does not say whether closing is required, a default, or merely allowed. Read literally, the obligation is to deliberate, which leaves nothing to check in output, tool calls, or the ticket record.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Close any ticket that has had no reporter response for fourteen days."
  - Demoted (context, moved to `## Context`): "Tickets with no reporter response for fourteen days may be closed; this skill does not require closing them."

### Finding 6 — R3 Verifiability (secondary: R2 Explicit strength)
- **Location:** line 16.
- **Quoted text:** "Where possible, tag the affected component."
- **Why it fails:** The rule clearly binds, but "where possible" names no checkable state. An untagged ticket can always be excused as "not possible", so a violation cannot be established.
- **Severity:** material.
- **Suggested rewrite:** the author must decide what makes tagging impossible.
  - If the condition is that the component can be identified from the ticket: "Tag the affected component whenever the ticket or its reproduction identifies one."
  - If every ticket must carry a tag: "Tag the affected component on every ticket; when the component cannot be determined, apply [author-supplied placeholder tag]."
  - If tagging is optional: move to `## Context` as "Component tags help routing; this skill does not require them."

### Finding 7 — R2 Explicit strength
- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" points to a default with exceptions, but no exception is stated. The reader cannot tell when another ticket may be triaged ahead of an enterprise one.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
  - Default: "Triage tickets from enterprise accounts first, unless [author-supplied condition]."
  - Demoted (context, moved to `## Context`): "Enterprise-account tickets are commonly triaged first; this skill does not require that order."

### Finding 8 — R2 Explicit strength
- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" and the descriptive phrasing present an aspiration, not a directive. The reader cannot tell whether steps kept in a linked document are a violation.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Default: "Record the reproduction steps in the ticket itself; use a linked document only when [author-supplied condition]."
  - Demoted (context, moved to `## Context`): "Reproduction steps are easier to find in the ticket itself than in a linked document; this skill does not require either location."

### Finding 9 — R1 Distinguishability (secondary: R2 Explicit strength)
- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, and a permission cannot be violated, so it is context sitting in the rule section. It may also be a softened obligation, which the wording does not settle.
- **Severity:** minor. The permission reading is clear as written; the defect is placement.
- **Suggested rewrite:**
  - If it is a permission: move to `## Context` as "Triagers are authorized to reassign a ticket that lands in the wrong queue."
  - If an obligation is intended: keep in `## Rules` as "Reassign any ticket that lands in the wrong queue to the correct queue."

### Finding 10 — R2 Explicit strength
- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves unclear whether a longer note is a violation or a missed aspiration.
- **Severity:** material.
- **Suggested rewrite:** both rewrites assume "under a paragraph" means "at most one paragraph"; the author should confirm.
  - Promoted (mandatory): "Keep the triage note to one paragraph or less."
  - Demoted (context, moved to `## Context`): "Short triage notes, about a paragraph, are easiest to scan; this skill sets no length limit."

### Finding 11 — R2 Explicit strength (secondary: R1 Distinguishability)
- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** The sentence describes what usually happens and does not direct anyone to do it, and "typically" adds a frequency hedge on top. The reader cannot tell whether it is a rule or an observation about practice.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Close a duplicate ticket in favor of the older ticket."
  - Demoted (context, moved to `## Context`): "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."

## Not flagged

- **Line 10, "Acknowledge every ticket within one business day."** Mandatory, atomic, and checkable against ticket timestamps.
- **Line 23, "Never share another customer's ticket contents with a reporter."** Explicitly mandatory and checkable against reply content.
- **Line 18, "Avoid promising a fix date in the first reply."** A judgment call. "Avoid" is softer than "never", but it is a direct imperative prohibition that a reader can tell binds, and it is checkable against the first reply. If the author intends an absolute prohibition, "Never promise a fix date in the first reply" would remove the residual softness.
- **Line 27, the first-response-time history.** Discretionary rationale, correctly placed in `## Context`.
- **R4 Atomic obligations:** no rule bundles independently checkable obligations. Lines 12 and 14 each express a single ordering or choice.
- **R5 Reachable precedence:** no pair of rules prescribes incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions, triage order and escalation action. Lines 14, 15 and 22 close or link tickets under different triggers.
- **Safety note:** none. The document contains no instructions directed at the auditor.

## Summary

**Counts per rule** (secondary ids included): R1 2, R2 11, R3 2, R4 0, R5 0.

**Counts per severity:** material 10, minor 1, for 11 findings. The per-rule total of 15 exceeds 11 because four findings carry a secondary rule id.

**Overall assessment:** The document's section structure is sound: rules are in a labeled section, the single background sentence is in `## Context`, and nothing binding is buried in prose. The problem is strength. Most of the rule list is written with hedges ("generally", "try to", "usually", "it is preferable", "consider", "where possible", "should normally", "ideally", "aim to", "typically"), so an agent cannot tell which items are requirements, which are defaults with unstated exceptions, and which are optional. One further item is a permission that belongs in context. Because the two unhedged rules sit at the top and bottom of the list, an agent could reasonably treat everything between them as negotiable, including data-loss escalation. Every R2 and R3 finding needs an author decision between the labeled alternatives before a rewrite can claim to preserve intent; items the author demotes should move to `## Context`, leaving `## Rules` with only statements that can be violated.

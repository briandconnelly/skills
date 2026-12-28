# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

Surfaces audited:

- **Frontmatter description** (line 3) — compact surface.
- **Body** (lines 6–27) — long-form surface with a labeled `## Rules` section and a `## Context` section.

## Findings

Eight findings, all in `## Rules`.
Seven are hedges that leave it unclear whether the statement binds; one is a permission that cannot be violated.

For every R2 finding the choice between rewrites is an author decision; I have not selected one.
Where the hedge ("generally", "usually", "normally", "typically") suggests a rule with exceptions, a third option is a default of the form "X unless <condition>". The document names no override condition, so the author would have to supply it; I have not invented one.

### 1. R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering is required or just the common pattern, and no override condition is stated.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, outside `## Rules`): "Assigning severity before assigning an owner is optional; this skill does not require that order."

### 2. R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves unclear whether escalation is required whenever data loss is mentioned, and gives no condition under which skipping it is correct. An agent can decline to escalate a data-loss ticket and no reader can say whether that was a violation.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, outside `## Rules`): "Escalating to on-call when a ticket mentions data loss is optional; this skill does not require it."

### 3. R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" directs deliberation, not an action, so the reader cannot tell whether closing is required, a default, or merely permitted. As written, the only obligation is "considering", which names no checkable event (R3); closing and not closing both satisfy it.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this skill does not require it."

### 4. R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" leaves unclear whether enterprise-first ordering binds, and no exception is stated for when another ticket may go ahead.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context, outside `## Rules`): "Triaging tickets from enterprise accounts first is optional; this skill does not require that order."

### 5. R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally", combined with descriptive rather than imperative phrasing, states an aspiration. The reader cannot tell whether steps recorded only in a linked document are a violation.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, outside `## Rules`): "Recording reproduction steps in the ticket itself rather than in a linked document is optional; this skill does not require it."

### 6. R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission. Reassigning and not reassigning both comply, so it cannot fail, and R1 treats a "rule" that cannot fail as context in disguise that belongs outside the rule section. Its strength is not ambiguous (it clearly permits), so this is not an R2 finding.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` (or a permissions/notes section) as "Reassigning a ticket that lands in the wrong queue is permitted." If the author actually intends an obligation ("Reassign a ticket that lands in the wrong queue."), that is a policy change for the author to make.

### 7. R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves unclear whether a longer note is a violation or an acceptable miss. The length limit is checkable against output; only its strength is ambiguous.
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, outside `## Rules`): "Keeping the triage note under a paragraph is optional; this skill does not enforce a length limit."

### 8. R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence is a description of what tends to happen, hedged with "typically", not a directive. The reader cannot tell whether it tells the agent to close the newer duplicate or just reports practice. Read as description, it cannot fail and is context sitting in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:**
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context, moved to `## Context`): "Closing duplicate tickets in favor of the older one is optional; this skill does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." — compact surface, marked inline with an imperative.
- **Line 10**, "Acknowledge every ticket within one business day." — mandatory, atomic, checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." — "try to" here names the action, not a hedge: the outcome of reproduction is outside the agent's control, so the obligation is an attempt, made before asking the reporter. That attempt and its order are checkable.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." — a stated preference between two alternatives, which the skill classes as a binding default. The override is inherent in the comparison: open a new issue when no existing one covers the ticket. Recasting it as "Prefer linking … over opening a new one" would be tidier but is not a separation defect.
- **Line 16**, "Where possible, tag the affected component." — "where possible" is a condition, not a strength hedge. Tagging is required whenever the component can be identified, which is checkable against the ticket content.
- **Line 18**, "Avoid promising a fix date in the first reply." — a negative imperative, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — explicit mandatory prohibition, checkable against output.
- **Line 27**, "Triage was formalized after a quarter in which the median first-response time drifted past three days." — discretionary background, correctly placed in `## Context`.
- **R4:** no compound rules. Line 12 is one ordering obligation, not two.
- **R5:** no reachable conflicts. Enterprise-first ordering (line 17), the one-business-day acknowledgement (line 10) and data-loss escalation (line 13) do not prescribe incompatible outcomes for the same decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
Two findings carry a secondary rule id (finding 3: R3; finding 8: R1), so the per-rule total of ten exceeds the eight findings.

The document's macro-structure is sound: rules sit in a labeled section, background sits in `## Context`, and no rule is buried in narrative. The defect is almost entirely explicit strength. Seven of the fourteen rule items are hedged ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") without any override condition, so a reader cannot tell which bind. The data-loss escalation on line 13 is the most consequential of these. One further item is a permission that cannot fail and belongs outside the rule section. The remaining six items already read as clear mandates, conditions or defaults and need no change. Each R2 finding needs an author decision before any rewrite can claim to preserve intended policy.

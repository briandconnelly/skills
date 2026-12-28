# Audit: `support-triage` — separation of context from constraints

Ten findings: nine material, one minor. Nine of the fourteen items in `## Rules` are hedged so that a reader cannot tell whether they bind, and one is a permission that cannot be violated.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3)** is a compact surface. Its single imperative trigger sentence has no findings.
- **Body (lines 6–27)** is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the basic structure is sound.

## Findings

### Finding 1: R2 Explicit strength
- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering is required, and names no condition under which it may be skipped.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Assign severity before assigning an owner."
  - Demoted: remove from `## Rules` and state under `## Context`: "Assigning severity before assigning an owner is optional; this document does not require that order."

### Finding 2: R2 Explicit strength
- **Location:** line 12.
- **Quoted text:** "Try to reproduce the reported behavior before asking the reporter for more detail."
- **Why it fails:** "Try to" can mean that a reproduction attempt is mandatory, with success not required, or that the whole step is best-effort and may be skipped.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Attempt to reproduce the reported behavior before asking the reporter for more detail."
  - Demoted: remove from `## Rules` and state under `## Context`: "Attempting reproduction before asking the reporter for more detail is optional; this document does not require it."

### Finding 3: R2 Explicit strength
- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" admits unstated exceptions, so the reader cannot tell whether a given data-loss ticket must be escalated. An agent can skip escalation and still claim compliance.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Escalate to on-call when a ticket mentions data loss."
  - Demoted: remove from `## Rules` and state under `## Context`: "Escalating data-loss tickets to on-call is optional; this document does not require it."

### Finding 4: R2 Explicit strength
- **Location:** line 14.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** The sentence is phrased as an evaluation rather than a directive. It signals a preference but gives no override condition, so the reader cannot tell whether it is a requirement, a default, or a remark.
- **Severity:** material.
- **Suggested rewrite (author decision; the wording indicates a binding preference, so a default is offered as a third alternative):**
  - Promoted: "Link the ticket to an existing issue rather than opening a new one."
  - Default: "Prefer linking the ticket to an existing issue over opening a new one unless [override condition]." The author must supply the condition; the document states none.
  - Demoted: remove from `## Rules` and state under `## Context`: "Linking to an existing issue instead of opening a new one is a nonbinding preference; this document does not require it."

### Finding 5: R2 Explicit strength (secondary: R3 Verifiability)
- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" directs deliberation, not an action. The reader cannot tell whether closure is required, a default, or optional. Considering also leaves no output, tool call or artifact to check, so the rule as written cannot be violated.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Close tickets with no reporter response after fourteen days."
  - Demoted: remove from `## Rules` and state under `## Context`: "Tickets with no reporter response after fourteen days may be closed; this document does not require closure."

### Finding 6: R2 Explicit strength
- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" signals an ordering preference with unstated exceptions. The reader cannot tell when another ticket may go ahead of an enterprise ticket.
- **Severity:** material.
- **Suggested rewrite (author decision; "should" indicates a binding preference, so a default is offered as a third alternative):**
  - Promoted: "Triage tickets from enterprise accounts first."
  - Default: "Triage tickets from enterprise accounts first unless [override condition]." The author must supply the condition; the document states none.
  - Demoted: remove from `## Rules` and state under `## Context`: "Triaging enterprise-account tickets first is a nonbinding practice; this document does not require it."

### Finding 7: R2 Explicit strength
- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally", in a declarative sentence, states an aspiration. The reader cannot tell whether recording steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted: remove from `## Rules` and state under `## Context`: "Recording reproduction steps in the ticket itself rather than in a linked document is optional; this document does not require it."

### Finding 8: R1 Distinguishability
- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, not an obligation. Reassigning and not reassigning both comply, so it cannot fail, and a "rule" that cannot fail is context in the rule section.
- **Severity:** minor. The intended behavior (reassignment is allowed) is clear.
- **Suggested rewrite:** move out of `## Rules` into `## Context` or a labeled permissions section: "Reassigning a ticket that lands in the wrong queue is permitted."
- **Note:** If the author means that wrong-queue tickets must be reassigned, that is a policy change for the author to make, not a rewrite of this sentence.

### Finding 9: R2 Explicit strength
- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves it unclear whether a longer triage note is a violation or just a missed goal.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Keep the triage note under a paragraph."
  - Demoted: remove from `## Rules` and state under `## Context`: "A triage note under a paragraph is a nonbinding target; this document does not enforce a length."

### Finding 10: R2 Explicit strength (secondary: R1 Distinguishability)
- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** The sentence describes a practice in the passive voice with "typically". The reader cannot tell whether it directs the agent to close the newer duplicate or only reports what tends to happen. If it only reports, it is context sitting in the rule section.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Close duplicate tickets in favor of the older one."
  - Demoted: move unchanged to `## Context` and mark it nonbinding: "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day." is mandatory, atomic and checkable against ticket timestamps.
- **Line 16**, "Where possible, tag the affected component." is a mandatory imperative with an impossibility exception. Whether a component can be identified is checkable against the ticket, so the strength is not ambiguous.
- **Line 18**, "Avoid promising a fix date in the first reply." is an imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." is an explicit mandatory prohibition, checkable against output.
- **Line 27**, the sentence on why triage was formalized, is discretionary background and correctly sits in `## Context`.
- **R4:** no item bundles independently checkable obligations. Line 12 is a single ordering obligation.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation and the one-business-day acknowledgment govern different decisions.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 | 2 (one primary, one secondary) |
| R2 | 9 |
| R3 | 1 (secondary) |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|---|---|
| Material | 9 |
| Minor | 1 |

The per-rule total is 12 against 10 findings because Findings 5 and 10 each carry a secondary rule id.

The document's structure is sound: a labeled `## Rules` section, a separate `## Context` section, and a compact frontmatter trigger. The defect is almost entirely explicit strength. Nine of the fourteen rule items are hedged ("generally", "try to", "usually", "it is preferable", "consider", "should normally", "ideally", "aim to", "typically"), so a reader cannot tell which bind, which are defaults and which are remarks. That includes the data-loss escalation rule, where a missed obligation would matter most. One further item is a permission that cannot be violated and belongs outside the rule section. Four items — the acknowledgment deadline, component tagging, the fix-date prohibition and the cross-customer confidentiality rule — are clear and checkable as written. Every R2 finding needs an author decision before a rewrite can claim to preserve intent; the audit does not choose a strength for any of them.

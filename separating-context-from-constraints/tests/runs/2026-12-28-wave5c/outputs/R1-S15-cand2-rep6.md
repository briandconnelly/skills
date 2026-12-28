# Audit: `support-triage` — separation of context from constraints

Eight findings: seven material, one minor.
Seven of the fourteen items in `## Rules` do not say whether they bind, and one is a permission that cannot fail.
The structure is otherwise sound: rules sit in a labeled section and the one history sentence sits in `## Context`.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface. Its one imperative trigger sentence is clean.
- **Body (lines 6–27)** is a long-form surface with a dedicated `## Rules` section and a separate `## Context` section.

## Findings

### 1. R2 Explicit strength — line 11

- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" hedges the strength and names no exception. A reader cannot tell whether assigning an owner first is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, outside `## Rules`): "Assigning severity before assigning an owner is not required by this skill."
  - Default (if a binding default is intended): "Assign severity before assigning an owner unless <condition the author names>."

### 2. R2 Explicit strength — line 13

- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it open which data-loss tickets are exempt from escalation, and no override condition is given. An agent that skips escalation cannot be shown to have broken the rule.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, outside `## Rules`): "Escalating data-loss tickets to on-call is not required by this skill."
  - Default (if a binding default is intended): "Escalate to on-call when a ticket mentions data loss unless <condition the author names>."

### 3. R2 Explicit strength (secondary: R3 Verifiability) — line 15

- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" does not say whether closing is required, a default, or merely allowed. The only literal obligation is to consider, and no output, tool call or artifact could show that happened (R3).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this skill does not require it."

### 4. R2 Explicit strength — line 17

- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" hedges the strength and names no exception. A reader cannot tell whether triaging a non-enterprise ticket ahead of an enterprise one is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context, outside `## Rules`): "Triaging enterprise-account tickets first is not required by this skill."
  - Default (if a binding default is intended): "Triage tickets from enterprise accounts first unless <condition the author names>."

### 5. R2 Explicit strength — line 19

- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive, non-imperative sentence states an aspiration. A reader cannot tell whether recording the steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, outside `## Rules`): "Recording reproduction steps in the ticket itself rather than in a linked document is not required by this skill."

### 6. R1 Distinguishability — line 20

- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, not an obligation. No behavior violates it, so it is a "rule" that cannot fail, and it sits in the rule section.
- **Severity:** minor. The intent (reassignment is allowed) is clear.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a similar informative section, as "A ticket that lands in the wrong queue may be reassigned."
  If the author means that misrouted tickets must be reassigned, that is a policy change for the author to make; the current wording does not say it.

### 7. R2 Explicit strength — line 21

- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** The length of the note is entirely in the agent's control, so "Aim to" only hedges strength. A reader cannot tell whether a longer note is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, outside `## Rules`): "Keeping the triage note under a paragraph is not required by this skill."

### 8. R2 Explicit strength (secondary: R1 Distinguishability) — line 22

- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** This is a description of what "typically" happens, not a directive. It could be a rule (close the newer duplicate) or an observation about practice; if it is an observation, it is context inside the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context, outside `## Rules`): move the sentence unchanged to `## Context`: "Duplicate tickets are typically closed in favor of the older one."

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day." Mandatory imperative, checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." "Try to" here names the action, not the strength: reproduction can fail, so the obligation is to attempt it before asking. Whether the attempt came first is checkable against process artifacts.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." An explicit preference between two options, which is a defeasible default and therefore binding. It only applies when an existing issue is there to link.
- **Line 16**, "Where possible, tag the affected component." "Where possible" is a condition, not a strength hedge: the rule binds whenever a component can be identified, which is checkable against the ticket.
- **Line 18**, "Avoid promising a fix date in the first reply." Imperative prohibition, checkable against the text of the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Explicit mandatory prohibition, checkable against output.
- **Line 27**, the first-response-time history sentence. Discretionary context, correctly placed in `## Context`.
- **R4 and R5.** No rule bundles independently checkable obligations; lines 11 and 12 each state one ordering constraint. No two rules prescribe incompatible outcomes for the same decision.

Lines 12, 14 and 16 are the closest calls. If the author meant any of them as optional, the same promoted/demoted treatment as the findings above applies.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 Distinguishability | 2 (one primary, one secondary) |
| R2 Explicit strength | 7 |
| R3 Verifiability | 1 (secondary) |
| R4 Atomic obligations | 0 |
| R5 Reachable precedence | 0 |

| Severity | Findings |
|---|---|
| Material | 7 |
| Minor | 1 |

Two findings carry a secondary rule id, so the per-rule total of ten exceeds the eight findings.

The document's weakness is rule strength, not layout.
Seven rule-section items use hedges ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") with no override conditions, so a reader cannot tell which are requirements, which are defaults and which are observations; the data-loss escalation item is where that matters most.
One further item is a permission that belongs outside the rule section.
All seven R2 findings need an author decision before any rewrite can claim to preserve intended behavior.
The frontmatter description, the two unhedged mandatory rules (lines 10 and 23), the four items listed as not flagged, and the `## Context` sentence need no changes.

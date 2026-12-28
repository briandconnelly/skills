# Audit: `support-triage` — separation of context from constraints

Line numbers count the opening `---` of the frontmatter as line 1 (so `## Rules` is line 8 and `## Context` is line 25).

The document has two instruction-bearing surfaces:

- **Frontmatter description (line 3):** compact surface, one imperative trigger sentence. No findings.
- **Body (lines 6–27):** long-form, with a dedicated `## Rules` section and a separate `## Context` section. The structure is right; the findings are almost all about what sits inside the rule section.

## Findings

Ten findings: nine material, one minor.

### 1. R2 Explicit strength — line 11

- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering binds. No exception is named, so an agent that assigns an owner first cannot be judged right or wrong.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Severity is generally assigned before an owner; this document does not require that order."

### 2. R2 Explicit strength — line 12

- **Quoted text:** "Try to reproduce the reported behavior before asking the reporter for more detail."
- **Why it fails:** "Try to" has two readings. Either a reproduction attempt is required before any request for detail (and only success is uncertain), or the attempt itself is best-effort and may be skipped. The two readings prescribe different behavior.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory attempt): "Attempt to reproduce the reported behavior before asking the reporter for more detail."
  - Demoted (context, moved out of `## Rules`): "Reproducing the reported behavior before asking the reporter for more detail is encouraged; this document does not require it."

### 3. R2 Explicit strength — line 13

- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" implies exceptions but names none. The reader cannot tell which data-loss tickets may go unescalated, so a skipped escalation cannot be checked as a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."

### 4. R2 Explicit strength — line 14

- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** The sentence is an evaluation, not a directive. It signals a preference but gives no override condition, so the reader cannot tell whether opening a new issue when a matching one exists is a violation or merely a lesser choice.
- **Severity:** material.
- **Suggested rewrite (author decision):** the wording indicates some binding preference is intended, so a default is offered as a third alternative.
  - Promoted (mandatory): "Link the ticket to an existing issue rather than opening a new one."
  - Default: "Prefer linking the ticket to an existing issue over opening a new one unless [condition the author must supply]."
  - Demoted (context, moved out of `## Rules`): "Linking a ticket to an existing issue is preferable to opening a new one; this document does not require it."

### 5. R2 Explicit strength (secondary: R3 Verifiability) — line 15

- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" directs deliberation, not an action. The reader cannot tell whether closing is required, a default, or just permitted. Read literally, the only obligation is to consider, and no output, tool call or artifact could show whether that happened (R3).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require it."

### 6. R2 Explicit strength — line 17

- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" signals a default with exceptions, but the exceptions are not stated. The reader cannot tell when a non-enterprise ticket may legitimately be triaged ahead of an enterprise one.
- **Severity:** material.
- **Suggested rewrite (author decision):** "should … first" indicates some binding preference is intended, so a default is offered as a third alternative.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Default: "Triage tickets from enterprise accounts first unless [condition the author must supply]."
  - Demoted (context, moved out of `## Rules`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."

### 7. R2 Explicit strength — line 19

- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally", in a passive sentence with no actor, states an aspiration. The reader cannot tell whether recording the steps only in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Recording reproduction steps in the ticket itself rather than in a linked document is the ideal; this document does not require it."

### 8. R1 Distinguishability — line 20

- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission. Its strength is clear, but no behavior can violate it, and a "rule" that cannot fail does not belong in the rule section. Sitting among obligations, it blurs which items bind.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` (or a labeled permissions section) with the meaning unchanged: "Reassigning a ticket that lands in the wrong queue is permitted." Making reassignment an obligation would be a policy change that only the author can make.

### 9. R2 Explicit strength — line 21

- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves unclear whether a longer triage note is a violation or only a missed target. The length limit itself is checkable against the note; only its strength is ambiguous.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved out of `## Rules`): "A triage note under a paragraph is the target length; this document does not require it."

### 10. R2 Explicit strength (secondary: R1 Distinguishability) — line 22

- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** The sentence is a description of practice, hedged by "typically". The reader cannot tell whether it tells the agent to close the newer duplicate or only reports what tends to happen. If it only reports, it is context inside the rule section (R1).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context, moved to `## Context`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." — compact surface with its trigger marked by an imperative sentence.
- **Line 10**, "Acknowledge every ticket within one business day." — mandatory imperative, checkable against ticket timestamps.
- **Line 16**, "Where possible, tag the affected component." — "where possible" is a condition, not a hedge on strength: tag whenever the component can be identified, which is checkable against the ticket.
- **Line 18**, "Avoid promising a fix date in the first reply." — an imperative prohibition on a discrete act, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — explicit mandatory strength, checkable against replies.
- **Line 27**, the first-response-time history — discretionary context, correctly placed under `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no pair of rules prescribes incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions, and the duplicate-ticket and existing-issue rules (lines 22 and 14) act on different objects.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 Distinguishability | 2 (finding 8 primary, finding 10 secondary) |
| R2 Explicit strength | 9 (findings 1–7, 9, 10) |
| R3 Verifiability | 1 (finding 5 secondary) |
| R4 Atomic obligations | 0 |
| R5 Reachable precedence | 0 |

| Severity | Findings |
|---|---|
| Material | 9 (findings 1–7, 9, 10) |
| Minor | 1 (finding 8) |

The per-rule total (12) exceeds the finding count (10) because findings 5 and 10 each carry a secondary rule id.

**Overall assessment.** The document's structure is sound: rules sit in a labeled section, background sits in a separate `## Context` section, and nothing binding is buried in narrative. The defect is concentrated in rule strength. Of the fourteen items under `## Rules`, nine are hedged ("generally", "try to", "usually", "it is preferable", "consider", "should normally", "ideally", "aim to", "typically") so that a reader cannot tell whether they bind. One more is a permission that cannot fail and belongs outside the rule section. Only four items — acknowledge within one business day, tag the component where possible, avoid promising a fix date, and never share another customer's ticket contents — are clear as written. All nine strength findings need an author decision, because picking mandatory, default or nonbinding for the author would silently change policy.

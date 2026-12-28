# Audit: `support-triage` — separation of context from constraints

Nine findings: eight material, one minor.
Eight of the nine are hedged rules whose strength the reader cannot determine (R2); the ninth is a permission sitting in the rule section (R1).
The document's structure is otherwise sound: rules are in a labeled `## Rules` section and background is in `## Context`.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description** (line 3, compact): "Use when triaging inbound support tickets." is an imperative trigger, marked inline. No finding.
- **Body** (lines 6-27, long-form): rules are in a dedicated labeled section. Findings below.

## Findings

### 1. R2 Explicit strength
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" implies exceptions without naming any, so a reader cannot tell whether assigning an owner first is a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context, outside `## Rules`): "Severity is generally assigned before an owner; this document does not require that order."
- Default (the imperative suggests a binding preference): "Assign severity before assigning an owner unless [exception the author names]." The auditor cannot supply the exception.

### 2. R2 Explicit strength
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves it open which data-loss tickets need not be escalated, so a skipped escalation cannot be judged right or wrong.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context, outside `## Rules`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
- Default: "Escalate to on-call when a ticket mentions data loss unless [exception the author names]."

### 3. R2 Explicit strength
Location: line 14.
Quoted text: "It is preferable to link the ticket to an existing issue rather than opening a new one."
Why it fails: the wording indicates a preference but gives no override condition, so a reader cannot tell whether opening a new issue when a matching one exists is a violation or an acceptable choice.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Link the ticket to an existing issue rather than opening a new one when a matching issue exists."
- Demoted (context, outside `## Rules`): "Linking a ticket to an existing issue is preferable to opening a new one; this document does not require it."
- Default: "Prefer linking the ticket to an existing issue over opening a new one unless [exception the author names]."

### 4. R2 Explicit strength (secondary: R3)
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required or merely allowed. Read literally, the obligation is only to consider, which leaves no output, tool call, or artifact that could show it was done (R3).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
- Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### 5. R2 Explicit strength
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" implies unnamed exceptions, so a reader cannot tell when triaging another ticket ahead of an enterprise ticket is permitted.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Triage tickets from enterprise accounts first."
- Demoted (context, outside `## Rules`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."
- Default: "Triage tickets from enterprise accounts first unless [exception the author names]."

### 6. R2 Explicit strength
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a descriptive, non-imperative sentence reads as an aspiration; a reader cannot tell whether putting the steps in a linked document is a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted (context, outside `## Rules`): "Reproduction steps are ideally recorded in the ticket itself rather than in a linked document; this document does not require it."

### 7. R1 Distinguishability
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, not an obligation. No behavior violates it, so it is a "rule" that cannot fail and does not belong in `## Rules`.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into `## Context` or a separate permissions section: "A ticket that lands in the wrong queue may be reassigned."
If the author actually intends reassignment to be required, that is a policy change the author must make ("Reassign a ticket that lands in the wrong queue."); the auditor does not make it.

### 8. R2 Explicit strength
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" makes it unclear whether the length is a limit or a goal, so a longer note cannot be judged a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Keep the triage note under a paragraph."
- Demoted (context, outside `## Rules`): "The aim is a triage note under a paragraph; this document does not set a length limit."

### 9. R2 Explicit strength (secondary: R1)
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence is a passive description of what typically happens, not a directive. A reader cannot tell whether it instructs the agent to close the newer duplicate or only describes practice. If it is description, it is context inside the rule section (R1).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close a duplicate ticket in favor of the older one."
- Demoted (context, outside `## Rules`): move the sentence unchanged to `## Context`.

## Not flagged

- Line 10, "Acknowledge every ticket within one business day.": mandatory and checkable against ticket timestamps.
- Line 12, "Try to reproduce the reported behavior before asking the reporter for more detail.": here "try to" names the action, not the strength. Reproduction can fail, so the attempt is the obligation, and an attempt before the first request for detail is checkable in the ticket record. This is a judgment call; an author who wants no doubt could write "Attempt to reproduce… before asking…".
- Line 16, "Where possible, tag the affected component.": a mandatory rule with a feasibility condition. Whether the component was identifiable and a tag existed can be checked against the ticket. Also a judgment call.
- Line 18, "Avoid promising a fix date in the first reply.": a clear negative directive, checkable against the first reply.
- Line 23, "Never share another customer's ticket contents with a reporter.": mandatory and checkable against output.
- Line 27, the first-response-time sentence: discretionary background, correctly placed in `## Context`.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation, and the acknowledgement deadline govern different decisions.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 8, R3 1, R4 0, R5 0.
Counts per severity: material 8, minor 1.
Two findings carry a secondary rule id (finding 4: R3; finding 9: R1), so the per-rule total of eleven exceeds the nine findings.

The document separates rules from context structurally, and its two unhedged rules (lines 10 and 23) are clear and checkable. The weakness is strength: eight of the fourteen rule items are hedged with "generally", "usually", "preferable", "consider", "normally", "ideally", "aim to", or "typically", so a reader cannot tell which of them bind, and one further item is a permission that cannot be violated. All eight R2 findings need an author decision between a binding reading and a nonbinding one before a rewrite can claim to preserve intent; the default alternatives in findings 1, 2, 3, and 5 additionally need an exception the author must supply.

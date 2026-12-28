# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter (line 1); the `## Rules` items are lines 10–23 and the `## Context` sentence is line 27.

Surfaces: the frontmatter description (compact) and the body (long-form, with a dedicated labeled `## Rules` section).

## Findings

### Finding 1 — R2 Explicit strength

- Location: line 11.
- Quoted text: "Generally assign severity before assigning an owner."
- Why it fails: "Generally" implies exceptions but names none, so a reader cannot tell whether owner-before-severity is ever a violation.
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Default (the imperative suggests some binding preference): "Assign severity before assigning an owner unless [author names the exception]."
  - Demoted (context, outside `## Rules`): "Assigning severity before assigning an owner is a common ordering; this document does not require it."

### Finding 2 — R2 Explicit strength

- Location: line 13.
- Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
- Why it fails: "Usually" leaves open when a data-loss ticket may go unescalated, so no given non-escalation can be judged right or wrong.
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Default: "Escalate to on-call when a ticket mentions data loss unless [author names the exception]."
  - Demoted (context, outside `## Rules`): "Tickets mentioning data loss are often escalated to on-call; this document does not require escalation."

### Finding 3 — R2 Explicit strength (secondary: R3 Verifiability)

- Location: line 15.
- Quoted text: "Consider closing tickets with no reporter response after fourteen days."
- Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted. As written, the only obligation is to consider, which leaves no trace in output, tool calls or ticket state (R3).
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require it."

### Finding 4 — R2 Explicit strength

- Location: line 17.
- Quoted text: "Tickets from enterprise accounts should normally be triaged first."
- Why it fails: "should normally" signals a default but gives no override condition, so a reader cannot tell when triaging another ticket ahead of an enterprise ticket is acceptable.
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Default ("should" suggests a binding preference): "Triage tickets from enterprise accounts first unless [author names the exception]."
  - Demoted (context, outside `## Rules`): "Enterprise-account tickets are commonly triaged first; this document does not require that ordering."

### Finding 5 — R2 Explicit strength

- Location: line 19.
- Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- Why it fails: "Ideally", in a declarative sentence, states an aspiration. A reader cannot tell whether putting the steps in a linked document is a violation.
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, outside `## Rules`): "Recording reproduction steps in the ticket itself rather than in a linked document is the ideal; this document does not require it."

### Finding 6 — R1 Distinguishability

- Location: line 20.
- Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
- Why it fails: this is a permission, and a permission cannot be violated. Under R1 a "rule" that cannot fail is context in disguise and does not belong in `## Rules`.
- Severity: minor (the permissive meaning is clear).
- Suggested rewrite: move it out of `## Rules` to an informative section, e.g. "Reassigning a ticket that lands in the wrong queue is permitted." If the author actually means an obligation, that is a policy change for the author to make ("Reassign a ticket that lands in the wrong queue."); the audit does not assume it.

### Finding 7 — R2 Explicit strength

- Location: line 21.
- Quoted text: "Aim to keep the triage note under a paragraph."
- Why it fails: "Aim to" hedges the strength, so a reader cannot tell whether a longer note is a violation or a missed aspiration. The length limit itself can be checked against the note.
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, outside `## Rules`): "A triage note under a paragraph is the target length; this document does not require it."

### Finding 8 — R2 Explicit strength (secondary: R1 Distinguishability)

- Location: line 22.
- Quoted text: "Duplicate tickets are typically closed in favor of the older one."
- Why it fails: the sentence is a passive description with "typically", so it reads as an observation about practice, not a directive. A reader cannot tell whether it binds. If it is only description, it is context sitting in the rule section (R1).
- Severity: material.
- Suggested rewrite: author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context, outside `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- Line 3, frontmatter description ("Use when triaging inbound support tickets."): a compact surface with its one instruction marked as an inline imperative.
- Line 10 ("Acknowledge every ticket within one business day."): mandatory, atomic, and checkable against ticket timestamps.
- Line 12 ("Try to reproduce the reported behavior before asking the reporter for more detail."): "try to" here describes the action, not its strength, because a reproduction can fail. The obligation is to attempt reproduction first, and that ordering is checkable.
- Line 14 ("It is preferable to link the ticket to an existing issue rather than opening a new one."): a defeasible default that ranks two named options, which the skill treats as a binding rule.
- Line 16 ("Where possible, tag the affected component."): mandatory with a feasibility condition that can be checked against the ticket.
- Line 18 ("Avoid promising a fix date in the first reply."): a prohibition, checkable against the first reply.
- Line 23 ("Never share another customer's ticket contents with a reporter."): explicit and checkable.
- Line 27 (the `## Context` sentence): discretionary background, correctly placed outside `## Rules`.
- R4: no rule bundles independently checkable obligations.
- R5: no pair of rules prescribes incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation, duplicate closure and the fourteen-day closure each govern a different decision.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
There are eight findings; the per-rule total is ten because Findings 3 and 8 each carry a secondary rule id.

The document's structure is sound: rules sit in a dedicated labeled section, the one background sentence sits in `## Context`, and no rule is compound or in conflict with another. The weakness is almost entirely explicit strength. Seven of the fourteen rule items use a hedge ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that leaves the reader unable to tell whether the item binds, including the data-loss escalation rule. One further item is a pure permission placed among the rules. The seven strength findings each need an author decision between the mandatory, default and context readings before a rewrite can claim to preserve intent; the audit selects none of them.

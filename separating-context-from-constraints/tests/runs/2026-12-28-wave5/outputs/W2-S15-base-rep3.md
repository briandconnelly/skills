# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening frontmatter `---` as line 1.

Surfaces audited:

- **Frontmatter description (line 3)** — compact surface.
- **Body (lines 6-27)** — long-form surface with a dedicated `## Rules` section and a `## Context` section.

The document's structure is sound: rules sit in a labeled section and the background sits in its own section.
The defects are almost all inside the rule section, where eleven of fourteen items do not make clear whether, or when, they bind.

## Findings

### Finding 1 — R2 Explicit strength

Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" hedges strength; a reader cannot tell whether the ordering is mandatory or a habit with unnamed exceptions.
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context, outside `## Rules`): "Severity is often assigned before an owner; this skill does not require that order."
- Default, only if exceptions are intended: "Assign severity before assigning an owner unless <author-named condition>."

### Finding 2 — R2 Explicit strength

Location: line 12.
Quoted text: "Try to reproduce the reported behavior before asking the reporter for more detail."
Why it fails: "Try to" has two readings: a mandatory attempt at reproduction (where only success is uncertain), or an optional step to take when convenient.
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory attempt): "Attempt to reproduce the reported behavior before asking the reporter for more detail."
- Demoted (context, outside `## Rules`): "Reproducing the reported behavior before asking the reporter for more detail is helpful but not required."

### Finding 3 — R2 Explicit strength

Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves the exceptions unnamed, so a reader cannot tell whether a given data-loss ticket must be escalated.
This is the highest-stakes ambiguity in the document, because an agent can skip escalation and still claim compliance.
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context, outside `## Rules`): "Tickets that mention data loss are often escalated to on-call; this skill does not require escalation."
- Default, only if exceptions are intended: "Escalate to on-call when a ticket mentions data loss unless <author-named condition>."

### Finding 4 — R2 Explicit strength

Location: line 14.
Quoted text: "It is preferable to link the ticket to an existing issue rather than opening a new one."
Why it fails: the statement reads as a binding default (prefer X over Y), but the impersonal "It is preferable" phrasing states it as an observation, not a directive, and gives no override condition.
The intended behavior is still clear.
Severity: minor.
Suggested rewrite: "Prefer linking the ticket to an existing issue over opening a new one."
If the author has a specific override in mind, append it as "unless <condition>"; the auditor does not supply one.

### Finding 5 — R2 Explicit strength (secondary: R3 Verifiability)

Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether such tickets are to be closed, may be closed, or are merely candidates.
The literal obligation, considering, also leaves no evidence in output, tool calls, or the ticket record, so it cannot be checked (R3).
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
- Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this skill does not require closing them."
- Default, only if exceptions are intended: "Close tickets with no reporter response after fourteen days unless <author-named condition>."

### Finding 6 — R3 Verifiability

Location: line 16.
Quoted text: "Where possible, tag the affected component."
Why it fails: the directive binds, but "Where possible" names no checkable event or state; no evidence could settle whether tagging was possible on a given ticket, so a missing tag can never be shown to be a violation.
Severity: material.
Suggested rewrite: author decision about what makes tagging possible.

- If the condition is that the component can be identified from the ticket: "Tag the affected component when the ticket identifies it."
- If tagging is always required: "Tag the affected component on every ticket; use <author-named tag> when it is unknown."
- If another condition is intended, name its observable state in place of either example.

### Finding 7 — R2 Explicit strength

Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" stacks two hedges; a reader cannot tell whether enterprise-first ordering is required or under what circumstances it gives way.
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Triage tickets from enterprise accounts first."
- Demoted (context, outside `## Rules`): "Enterprise-account tickets are often triaged first; this skill does not require that order."
- Default, only if exceptions are intended: "Triage tickets from enterprise accounts first unless <author-named condition>."

### Finding 8 — R2 Explicit strength

Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a declarative, passive form reads as an aspiration; a reader cannot tell whether recording steps in a linked document is a violation.
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted (context, outside `## Rules`): "Reproduction steps are easier to use when recorded in the ticket itself; this skill does not require it."
- Default, only if exceptions are intended: "Prefer recording the reproduction steps in the ticket itself over a linked document unless <author-named condition>."

### Finding 9 — R1 Distinguishability

Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, not an obligation; no behavior violates it, so it is a "rule" that cannot fail and is context in disguise inside the rule section.
The intended behavior (reassignment is allowed) is clear.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into a context or permissions section as "Reassigning a ticket that lands in the wrong queue is permitted."
If the author instead intends an obligation, that is a policy change for the author to make: "Reassign a ticket that lands in the wrong queue."

### Finding 10 — R2 Explicit strength

Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" makes the length limit a target of unknown force; a reader cannot tell whether a two-paragraph note is a violation.
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Keep the triage note under a paragraph."
- Demoted (context, outside `## Rules`): "Short triage notes are easier to scan; this skill sets no length limit."
- Default, only if exceptions are intended: "Keep the triage note under a paragraph unless <author-named condition>."

### Finding 11 — R2 Explicit strength (secondary: R1 Distinguishability)

Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence is a hedged description of what usually happens, not a directive; a reader cannot tell whether the agent must close the newer duplicate.
If it is only a description of practice, it is context sitting in the rule section (R1).
Severity: material.
Suggested rewrite: author decision.

- Promoted (mandatory): "Close duplicate tickets in favor of the older one."
- Demoted (context, outside `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."
- Default, only if exceptions are intended: "Close duplicate tickets in favor of the older one unless <author-named condition>."

## Not flagged

- Line 3, "Use when triaging inbound support tickets." — compact surface, marked inline with an imperative sentence.
- Line 10, "Acknowledge every ticket within one business day." — mandatory, atomic, checkable against ticket timestamps.
- Line 18, "Avoid promising a fix date in the first reply." — an imperative prohibition; "Avoid" directs behavior and is checkable against the first reply.
- Line 23, "Never share another customer's ticket contents with a reporter." — explicit mandatory strength, checkable against output.
- Line 27, the first-response-time history — discretionary context, correctly placed under `## Context`.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision; enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 9, R3 2, R4 0, R5 0.
Counts per severity: material 9, minor 2.
Two findings carry a secondary rule id (Finding 5: R3; Finding 11: R1), so the per-rule total of 13 exceeds the 11 findings.

Overall assessment: the document separates context from rules correctly at the section level, with background in `## Context` and no rules buried in prose.
The problem is inside `## Rules`: only three of fourteen items (lines 10, 18, 23) state a clear, checkable obligation.
Nine items are hedged ("generally", "try to", "usually", "consider", "should normally", "ideally", "aim to", "typically", "it is preferable"), so an agent can skip them and still claim compliance; one rests on an uncheckable condition ("where possible"); one is a permission that cannot fail.
The ambiguity on line 13, escalation for data loss, carries the most risk.
Ten of the eleven findings need an author decision on intended strength or condition before a rewrite can claim to preserve the policy; the auditor has not chosen for the author.

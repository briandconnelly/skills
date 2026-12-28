# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1 (the `## Rules` items are lines 10–23, the `## Context` sentence is line 27).

The target has two instruction-bearing surfaces: the frontmatter `description` (compact) and the body (long-form, with a dedicated `## Rules` section and a separate `## Context` section).

## Findings

**Finding 1 — R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" hedges an action that is fully in the agent's control and names no exception, so a reader cannot tell whether the ordering is required or just the usual habit.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Assign severity before assigning an owner."
Demoted (context, outside `## Rules`): "Severity is often assigned before an owner; this skill does not require that order."
If a default is intended: "Assign severity before assigning an owner unless <condition the author names>."

**Finding 2 — R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" implies exceptions but names none, so the reader cannot tell when a data-loss ticket may go unescalated, or whether escalation binds at all.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
Demoted (context, outside `## Rules`): "Tickets that mention data loss are often escalated to on-call; this skill does not require escalation."
If a default is intended: "Escalate to on-call when a ticket mentions data loss unless <condition the author names>."

**Finding 3 — R2 Explicit strength** (secondary: R3)
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" leaves it unclear whether closing is required, a default, or merely allowed. As written, the only obligation is the act of considering, which no output, tool call or artifact can show.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this skill does not require closing them."

**Finding 4 — R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" signals unstated exceptions, so the reader cannot tell whether enterprise-first ordering binds or which tickets may jump ahead.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Triage tickets from enterprise accounts first."
Demoted (context, outside `## Rules`): "Enterprise-account tickets are often triaged first; this skill does not require that order."
If a default is intended: "Triage tickets from enterprise accounts first unless <condition the author names>."

**Finding 5 — R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a descriptive (non-imperative) sentence reads as an aspiration. Recording steps in the ticket is always within the agent's control, so the reader cannot tell when a linked document is acceptable, or whether it ever is.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
Demoted (context, outside `## Rules`): "Reproduction steps are easier to find in the ticket itself than in a linked document; this skill does not require either location."
If a default is intended: "Record the reproduction steps in the ticket itself unless <condition the author names>."

**Finding 6 — R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" hedges an outcome the agent fully controls, so the reader cannot tell whether a longer note is a violation. The limit itself is checkable against the note.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Keep the triage note to one paragraph or less."
Demoted (context, outside `## Rules`): "Triage notes are usually under a paragraph; this skill sets no length limit."

**Finding 7 — R2 Explicit strength**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence is descriptive, with "typically", so it reads equally well as an observation about current practice or as a directive with unstated exceptions.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Close duplicate tickets in favor of the older one."
Demoted (context, moved to `## Context`): "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."
If a default is intended: "Close duplicate tickets in favor of the older one unless <condition the author names>."

**Finding 8 — R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a pure permission. Its strength is clear (nonbinding), but no behavior can violate it, and a "rule" that cannot fail is context in disguise sitting in the rule section.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into `## Context` or a labeled permissions section, worded as "Reassigning a ticket that lands in the wrong queue is permitted."
If the author actually wants misrouted tickets reassigned, that is a policy change for the author to make ("Reassign a ticket that lands in the wrong queue."); the auditor does not select it.

## Not flagged

- Line 3, frontmatter `description` ("Use when triaging inbound support tickets."): a compact surface whose one instruction is marked inline with an imperative sentence.
- Line 10 ("Acknowledge every ticket within one business day."): mandatory, atomic, and checkable against timestamps.
- Line 12 ("Try to reproduce the reported behavior before asking the reporter for more detail."): reproduction can fail, so the attempt is the obligation rather than a hedge. An attempt made before the request for detail is checkable in the ticket record.
- Line 14 ("It is preferable to link the ticket to an existing issue rather than opening a new one."): a ranked default, and its fallback is built in, since a new issue is opened only when no existing one applies. This is the closest call among the unflagged lines; "Prefer linking the ticket to an existing issue over opening a new one." would state the same thing more directly.
- Line 16 ("Where possible, tag the affected component."): an imperative with a condition. The reader can tell it binds whenever the component can be identified, which is checkable against the ticket contents.
- Line 18 ("Avoid promising a fix date in the first reply."): a negative imperative, checkable against the first reply.
- Line 23 ("Never share another customer's ticket contents with a reporter."): explicitly mandatory and checkable.
- Line 27 (the first-response-time history): discretionary context, correctly placed in `## Context`.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation, duplicate closure and the fourteen-day closure govern different decisions.

No safety note: the document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 1, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
Finding 3 carries a secondary R3, so the per-rule total of nine exceeds the eight findings.

The document's structure is sound: rules sit in a dedicated `## Rules` section, the one background statement sits in `## Context`, and nothing binding is buried in narrative. The weakness is strength signalling inside the rule section. Seven of fourteen items use a hedge ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") on an action the agent fully controls, with no stated exception, so a reader cannot tell which bind; several of these, notably data-loss escalation, could plausibly change behavior. One further item is a permission that cannot fail and belongs outside the rule section. The two unhedged rules (lines 10 and 23) and four qualified but still clear ones (lines 12, 14, 16, 18) need no change. All seven R2 findings need an author decision, because the document does not reveal whether each was meant as mandatory, a default with exceptions, or non-binding.

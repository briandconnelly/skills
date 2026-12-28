# Audit: `support-triage` — separation of context from constraints

The target has two instruction-bearing surfaces: the frontmatter description (compact) and the body (long-form, with a labeled `## Rules` section).
Line numbers count from the opening `---` of the frontmatter as line 1.
The target contains no instructions directed at the auditor, so there is no safety note.

## Findings

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" hedges strength and names no exception, so a reader cannot tell whether the ordering is required or when it may be skipped.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context, moved out of `## Rules`): "Severity is often assigned before an owner; this document does not require that order."
- Default (only if exceptions are intended): "Assign severity before assigning an owner unless [author names the exception]."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves the highest-stakes rule in the document open; a reader cannot tell which data-loss tickets may go unescalated, and a skipped escalation cannot be judged a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context, moved out of `## Rules`): "Tickets that mention data loss are often escalated to on-call; this document does not require escalation."
- Default (only if exceptions are intended): "Escalate to on-call when a ticket mentions data loss unless [author names the exception]."

**3. R2 Explicit strength (secondary: R3 Verifiability)**
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required, a default, or merely allowed. As written, the only obligation is to consider, which no output, tool call, or artifact can show was done or not done.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
- Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" names no exception, so a reader cannot tell whether enterprise priority binds or when another ticket may go ahead of an enterprise one.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Triage tickets from enterprise accounts first."
- Demoted (context, moved out of `## Rules`): "Enterprise-account tickets are often triaged first; this document does not require that order."
- Default (only if exceptions are intended): "Triage tickets from enterprise accounts first unless [author names the exception]."

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally", in a descriptive rather than imperative sentence, reads as an aspiration; a reader cannot tell whether putting the steps in a linked document is a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted (context, moved out of `## Rules`): "Reproduction steps are easier to use when they are in the ticket itself; this document does not require that."

**6. R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, and its strength is clear: optional. Nothing the agent does or omits can violate it, so it is a statement that cannot fail sitting in the rule section.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into a context or permissions section as "Reassigning a ticket that lands in the wrong queue is permitted."
If the author actually wants misrouted tickets reassigned, that is a new obligation ("Reassign a ticket that lands in the wrong queue to the correct queue") and a policy change for the author to make, not a restatement.

**7. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" turns a checkable length limit into an aspiration; a longer note cannot be judged a violation. The limit itself is checkable against the note.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Keep the triage note under a paragraph."
- Demoted (context, moved out of `## Rules`): "Short triage notes, under a paragraph, are easier to scan; this document sets no length limit."

**8. R2 Explicit strength (secondary: R1 Distinguishability)**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence describes what typically happens instead of directing the agent, and "typically" names no exception. A reader cannot tell whether it is a rule to close the newer duplicate or an observation about practice; if it is an observation, it is context in the rule section.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close duplicate tickets in favor of the older one."
- Demoted (context, moved out of `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."
- Default (only if exceptions are intended): "Close duplicate tickets in favor of the older one unless [author names the exception]."

## Not flagged

- Line 3, "Use when triaging inbound support tickets.": compact surface, marked inline with an imperative.
- Line 10, "Acknowledge every ticket within one business day.": mandatory and checkable against ticket timestamps.
- Line 12, "Try to reproduce the reported behavior before asking the reporter for more detail.": "Try to" is the obligation, not a hedge. Reproduction can fail, so the rule requires an attempt, and whether one preceded the request for detail is checkable. The ordering is one obligation, so there is no R4 issue.
- Line 14, "It is preferable to link the ticket to an existing issue rather than opening a new one.": an explicit preference between two named alternatives. It reads as a default whose fallback is opening a new issue when no existing one matches. This is the closest call in the audit; if the author means "always link when a match exists", saying so would remove the doubt.
- Line 16, "Where possible, tag the affected component.": "Where possible" is a condition, not a hedge. The rule binds whenever the component can be identified, which is checkable against the ticket.
- Line 18, "Avoid promising a fix date in the first reply.": an imperative prohibition, checkable against the first reply.
- Line 23, "Never share another customer's ticket contents with a reporter.": mandatory and checkable against output.
- Line 27, the first-response-time sentence: discretionary background, correctly placed under `## Context`.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions, as do linking to an existing issue (line 14) and closing duplicates (line 22).

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1 — eight findings.
Two findings carry a secondary rule id (finding 3: R3; finding 8: R1), so the per-rule total of ten exceeds the eight findings.
Safety notes: none.

The document's structure is sound: rules sit in a labeled section, background sits in `## Context`, and the description is a clear imperative. The defect is concentrated in rule strength. Seven of the fourteen rule items use a hedge ("generally", "usually", "consider", "normally", "ideally", "aim to", "typically") that leaves the reader unable to tell whether the statement binds, and one item is a permission that cannot fail. The data-loss escalation rule on line 13 matters most, because the hedge makes a skipped escalation unjudgeable. All seven R2 findings need an author decision before any rewrite can claim to preserve intent; the alternatives above are labeled and none is selected. Six statements are sound as written, including three whose qualifiers ("try to reproduce", "where possible", "it is preferable") are an attempt obligation, a checkable condition, and an explicit default, not ambiguous hedges.

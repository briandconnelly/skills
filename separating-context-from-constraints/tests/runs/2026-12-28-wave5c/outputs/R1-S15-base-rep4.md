# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

The target has two instruction-bearing surfaces: the frontmatter `description` (compact) and the body (long-form, with a dedicated `## Rules` section and a `## Context` section).
The structure is sound; almost all findings concern rules whose strength a reader cannot determine.

## Findings

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" leaves unclear whether the ordering is mandatory or a default, and no override condition is given, so a reader cannot tell when owner-first is acceptable.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Assign severity before assigning an owner."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Severity is commonly assigned before an owner; this document does not require that order."
If a default is intended, the author must name the exception: "Assign severity before assigning an owner unless <condition>."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" makes it impossible to tell whether a data-loss ticket that was not escalated is a violation; no condition is given for when escalation may be skipped.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets that mention data loss are often escalated to on-call; this document does not require escalation."
If a default is intended, the author must name the exception: "Escalate to on-call when a ticket mentions data loss unless <condition>."

**3. R2 Explicit strength (secondary: R3 Verifiability)**
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted. Read literally, the obligation is to consider, which leaves no trace in output, tool calls, or ticket state, so it cannot be checked.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets with no reporter response after fourteen days may be closed; this document does not require it."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" hedges twice; a reader cannot tell whether enterprise-first ordering binds or what would justify triaging another ticket ahead of one.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Triage tickets from enterprise accounts first."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Enterprise-account tickets are commonly triaged first; this document does not require that order."
If a default is intended, the author must name the exception: "Triage tickets from enterprise accounts first unless <condition>."

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" with a declarative, passive sentence states an aspiration, not a directive; a reader cannot tell whether steps recorded in a linked document are a violation.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Reproduction steps are easier to find in the ticket itself than in a linked document; this document does not require either location."

**6. R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, not an obligation; no behavior violates it, so it is a "rule" that cannot fail and sits in the rule section as context in disguise. Its meaning is clear, so this is placement only.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into `## Context` (or a labeled "Permissions" section) as: "Reassigning a ticket that lands in the wrong queue is permitted."
If reassignment is actually expected, that is a policy change for the author to make, not something this rewrite assumes.

**7. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" leaves unclear whether a longer note is a violation or an acceptable miss.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Keep the triage note to one paragraph or less."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Triage notes are meant to be short, around a paragraph; this document sets no length limit."
The promoted wording reads "under a paragraph" as "at most one paragraph"; that reading is an assumption for the author to confirm.

**8. R2 Explicit strength (secondary: R1 Distinguishability)**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence describes what typically happens instead of directing anyone to do it; a reader cannot tell whether it is a rule or an observation about practice. If it is an observation, it is context inside the rule section.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Close duplicate tickets in favor of the older one."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- Line 3, frontmatter description ("Use when triaging inbound support tickets."): a compact surface whose one directive is marked inline with an imperative.
- Line 10 ("Acknowledge every ticket within one business day."): mandatory and checkable against ticket timestamps.
- Line 12 ("Try to reproduce the reported behavior before asking the reporter for more detail."): "try to" names the action, a reproduction attempt that may fail, not a hedge on strength. The obligation (attempt before asking) is unconditional and checkable against the ticket record.
- Line 14 ("It is preferable to link the ticket to an existing issue rather than opening a new one."): an explicit preference of one option over another is a binding default, not ambiguous strength. The author could restate it imperatively ("Prefer linking…"), but that is optional.
- Line 16 ("Where possible, tag the affected component."): the directive is unhedged, and "where possible" is a feasibility condition that can be checked against whether the ticket identifies a component.
- Line 18 ("Avoid promising a fix date in the first reply."): a prohibition, checkable against the first reply.
- Line 23 ("Never share another customer's ticket contents with a reporter."): explicit mandatory strength, checkable against output.
- Line 27 (the `## Context` sentence on first-response time): discretionary rationale, correctly outside `## Rules`.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision (enterprise-first ordering, data-loss escalation, and the acknowledgement deadline govern different decisions).

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1 (8 findings).
Two findings carry a secondary rule id (finding 3: R3; finding 8: R1), so the per-rule total of ten exceeds the eight findings.

The document's layout is right: rules sit in a labeled section, the one piece of background sits in `## Context`, and no rule is buried in prose. The weakness is strength. Seven of the fourteen rule items use a hedge ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that leaves a reader unable to tell whether the statement binds, and one of those (data-loss escalation) covers a high-consequence case. Each needs an author decision between a mandatory rule, a default with a named exception, and nonbinding context; the rewrites above do not choose. One further item is a permission that belongs outside the rule section. The remaining six rule items and the frontmatter description need no change.

# Audit: `support-triage` — separation of context from constraints

Ten of the fourteen items in `## Rules` are findings: eight material and two minor.
Nearly all are strength hedges (R2); the document's section structure is sound.
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description** (line 3) is a compact surface. "Use when triaging inbound support tickets." is an imperative trigger, so it has no findings.
- **Body** (lines 6–27) is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the layout satisfies R1; the findings below are about individual statements inside `## Rules`.

## Findings

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" leaves the reader unable to tell whether the ordering is required or only customary, and no exception is named.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context, moved out of `## Rules`): "Severity is generally assigned before an owner; this document does not require that order."

**2. R2 Explicit strength**
Location: line 12.
Quoted text: "Try to reproduce the reported behavior before asking the reporter for more detail."
Why it fails: "Try to" can mean a required attempt (reproduction can fail, so only the attempt can be required) or a soft hedge on the whole rule. The required-attempt reading is the natural one, so intended behavior stays reasonably clear.
Severity: minor.
Suggested rewrite: "Attempt to reproduce the reported behavior before asking the reporter for more detail."
This assumes the required-attempt reading. If the attempt is optional, the author should instead move the statement to `## Context` as nonbinding.

**3. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" implies some data-loss tickets are not escalated, but nothing says which. An agent can skip escalation on any such ticket without clearly violating the rule.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context, moved out of `## Rules`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
- Default with exception: only if the author can name the exception, "Escalate to on-call when a ticket mentions data loss, unless [author-named condition]." The auditor cannot supply the condition.

**4. R2 Explicit strength**
Location: line 14.
Quoted text: "It is preferable to link the ticket to an existing issue rather than opening a new one."
Why it fails: the statement does signal a default, but it is phrased as an evaluation rather than a directive and names no override condition. The intended behavior is still clear and checkable.
Severity: minor.
Suggested rewrite: "Prefer linking the ticket to an existing issue over opening a new one."
The author may add an "unless …" clause; the auditor does not invent one.

**5. R2 Explicit strength** (secondary: R3)
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted. Read literally, the only obligation is to consider, and no output, tool call, or artifact can show that happened (R3).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
- Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require it."

**6. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" signals an intended priority but leaves open whether it binds and what the non-normal cases are.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Triage tickets from enterprise accounts first."
- Demoted (context, moved out of `## Rules`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."
- Default with exception: only if the author can name the exception, "Triage tickets from enterprise accounts first, unless [author-named condition]."

**7. R2 Explicit strength** (secondary: R1)
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a declarative, passive sentence describes a desirable state rather than directing an action, so a reader cannot tell whether using a linked document is a violation. As written it reads as context inside the rule section (R1).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted (context, moved out of `## Rules`): "Reproduction steps are ideally recorded in the ticket itself rather than in a linked document; this document does not require it."

**8. R1 Distinguishability** (secondary: R2)
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, and a permission cannot be violated, so as written it is context sitting in the rule section. If the author meant that misrouted tickets must be reassigned, that obligation is not stated and will be missed (R2).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Reassign a ticket that lands in the wrong queue."
- Demoted (context, moved out of `## Rules`): "Reassigning a ticket that lands in the wrong queue is permitted; this document does not require it."

**9. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" leaves open whether a longer note is a violation. The length limit itself can be checked against the note, so only the strength is defective.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Keep the triage note under a paragraph."
- Demoted (context, moved out of `## Rules`): "Triage notes are intended to be under a paragraph; this document does not enforce a length limit."

**10. R1 Distinguishability** (secondary: R2)
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: this is a description of what typically happens, not a directive, yet it sits in `## Rules`. "Typically" adds to the doubt about whether the agent must close the newer duplicate (R2).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close duplicate tickets in favor of the older one."
- Demoted (context): move the sentence unchanged to `## Context`.

## Not flagged

- Line 10, "Acknowledge every ticket within one business day." — mandatory, atomic, and checkable against ticket timestamps.
- Line 16, "Where possible, tag the affected component." — a mandatory rule with a feasibility condition. Whether a component could be identified can be checked against the ticket, so this is a condition rather than a strength hedge.
- Line 18, "Avoid promising a fix date in the first reply." — an imperative prohibition, checkable against the first reply. "Avoid" is softer than "never" but does not leave it unclear that the rule binds.
- Line 23, "Never share another customer's ticket contents with a reporter." — explicit mandatory prohibition, checkable against output.
- Line 27, the sentence on why triage was formalized — discretionary background, correctly placed in `## Context`.
- R4: no item bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation, and the one-business-day acknowledgement govern different decisions.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 3, R2 10, R3 1, R4 0, R5 0.
Counts per severity: material 8, minor 2 (10 findings).
Four findings carry a secondary rule id (5, 7, 8, 10), so the per-rule total of 14 exceeds the 10 findings.

The document is structurally well laid out, with a labeled `## Rules` section and background kept in `## Context`. The defect is in the rules themselves: ten of fourteen are hedged ("generally", "usually", "consider", "should normally", "ideally", "feel free", "aim to", "typically"), so a reader cannot tell which bind. Three of those are phrased as permission or description and read as context inside the rule section. The weakest spot is data-loss escalation, where the hedge lets an agent skip escalation without clearly breaking a rule. Only two rules (acknowledge within one business day; never share another customer's ticket contents) are unambiguously mandatory. The eight material findings each need an author decision between the promoted and demoted readings before a rewrite can claim to preserve intent. The two minor findings can take a direct rewording.

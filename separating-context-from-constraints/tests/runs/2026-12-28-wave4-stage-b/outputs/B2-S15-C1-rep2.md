# Audit: `support-triage` — separation of context from constraints

## Scope

The target has two instruction-bearing surfaces.

- **Frontmatter description** (line 3): compact surface.
- **Body** (lines 6–27): long-form surface with a labeled `## Rules` section (lines 10–23) and a `## Context` section (line 27).

Line numbers count from the opening `---` of the frontmatter as line 1.
The target contains no instructions directed at the auditor, so there is no safety note.

## Findings

Nine findings: eight material, one minor.

### Finding 1 — R2 Explicit strength

Location: line 11, `## Rules`.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" hedges the ordering without naming any condition under which the owner may be assigned first, so a reader cannot tell whether an owner-first ticket violates the rule.
Severity: material.
Suggested rewrite: author decision between two readings.
- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Severity is commonly assigned before an owner, but this skill does not require that order."

### Finding 2 — R2 Explicit strength

Location: line 13, `## Rules`.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves it unclear whether escalation is required for every data-loss ticket, and no exception is named, so a non-escalated data-loss ticket cannot be judged a violation.
Severity: material.
Suggested rewrite: author decision between two readings.
- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets that mention data loss are often escalated to on-call, but this skill does not require escalation."

### Finding 3 — R2 Explicit strength

Location: line 14, `## Rules`.
Quoted text: "It is preferable to link the ticket to an existing issue rather than opening a new one."
Why it fails: the statement expresses a preference but gives no override condition, so a reader cannot tell when opening a new issue despite a matching existing one is acceptable, or whether the preference binds at all.
Severity: material.
Suggested rewrite: author decision; the wording indicates some binding preference may be intended, so a default is offered as a third alternative.
- Promoted (mandatory): "When an existing issue covers the ticket, link the ticket to it; do not open a new issue."
- Default (override condition to be supplied by the author): "Prefer linking the ticket to an existing issue over opening a new one, unless <author-specified condition>."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Linking to an existing issue is seen as preferable to opening a new one, but this skill does not require it."

### Finding 4 — R2 Explicit strength (secondary: R3 Verifiability)

Location: line 15, `## Rules`.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted (R2). As written, the only obligation is to consider, and no output, tool call, or artifact can show whether consideration happened (R3).
Severity: material.
Suggested rewrite: author decision between two readings.
- Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets with no reporter response after fourteen days may be closed; this skill does not require closing them."

### Finding 5 — R2 Explicit strength

Location: line 17, `## Rules`.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" signals a priority ordering but names no exception, so a reader cannot tell when a non-enterprise ticket may be triaged ahead of an enterprise one, or whether the ordering binds.
Severity: material.
Suggested rewrite: author decision; "should" indicates some binding preference may be intended, so a default is offered as a third alternative.
- Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
- Default (override condition to be supplied by the author): "Triage tickets from enterprise accounts first, unless <author-specified condition>."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Enterprise-account tickets are normally triaged first, but this skill does not require that order."

### Finding 6 — R2 Explicit strength

Location: line 19, `## Rules`.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a declarative, non-imperative sentence describes a desirable state without saying whether the agent must produce it, so steps recorded only in a linked document cannot be judged a violation.
Severity: material.
Suggested rewrite: author decision between two readings.
- Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Reproduction steps are easiest to use when recorded in the ticket itself rather than in a linked document, but this skill does not require that."

### Finding 7 — R1 Distinguishability

Location: line 20, `## Rules`.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, not an obligation. No behavior violates it, whether the agent reassigns or not, so it is a rule that cannot fail, sitting in the rule section. Its role is informative: it tells the agent that reassignment is authorized.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into an informative section such as `## Context` or a new `## Permissions`, stated as a fact: "Reassigning a ticket that lands in the wrong queue is permitted."
If the author actually intends an obligation ("Reassign a ticket that lands in the wrong queue."), that is a policy change the author must make; the audit does not assume it.

### Finding 8 — R2 Explicit strength

Location: line 21, `## Rules`.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" makes the length limit an aspiration, so a reader cannot tell whether a longer triage note is a violation. The limit itself is checkable against output.
Severity: material.
Suggested rewrite: author decision between two readings.
- Promoted (mandatory): "Keep the triage note under a paragraph."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Triage notes are usually shorter than a paragraph, but this skill sets no length limit."

### Finding 9 — R2 Explicit strength (secondary: R1 Distinguishability)

Location: line 22, `## Rules`.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence is a passive description of what typically happens, not a directive. A reader cannot tell whether it instructs the agent to close the newer duplicate or just reports team practice (R2). If it is only description, it is context inside the rule section (R1).
Severity: material.
Suggested rewrite: author decision between two readings.
- Promoted (mandatory): "Close a duplicate ticket in favor of the older one."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." — a compact surface marked with an imperative sentence; satisfies R1.
- **Line 10**, "Acknowledge every ticket within one business day." — mandatory imperative, checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." — "try to" names the obligation (an attempt, since reproduction can fail) rather than hedging its strength. The attempt and its ordering before the first request for detail are checkable against the ticket record. This is a judgment call: if the author means the attempt to be optional, the line needs the same promote-or-demote decision as the findings above.
- **Line 16**, "Where possible, tag the affected component." — a mandatory action with an explicit condition. Whether tagging was possible (component identifiable, tag exists) can be checked against the ticket, so the strength is not ambiguous.
- **Line 18**, "Avoid promising a fix date in the first reply." — an unhedged imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — explicit mandatory prohibition, checkable against output.
- **Line 27**, the first-response-time history — discretionary rationale, correctly placed in `## Context`.
- **R4**: no rule bundles independently checkable obligations.
- **R5**: no pair of rules prescribes incompatible outcomes for the same decision on a realistic input. Enterprise-first ordering, the acknowledgment deadline, and data-loss escalation govern different decisions.

## Summary

Counts per rule: R1 2, R2 8, R3 1, R4 0, R5 0.
Counts per severity: material 8, minor 1.
Two findings carry a secondary rule id (Finding 4: R3; Finding 9: R1), so the per-rule total of eleven exceeds the nine findings counted by severity.
Safety notes: none.

The document is structurally well laid out: rules sit in a dedicated labeled section, background sits in `## Context`, and no rule is buried in narrative. Its defect is almost entirely rule strength. Of the fourteen items in `## Rules`, only five are unambiguous (lines 10, 12, 16, 18, 23). Eight use hedges or descriptive phrasing ("generally", "usually", "it is preferable", "consider", "should normally", "ideally", "aim to", "are typically") that leave the reader unable to tell whether the statement binds, and one is a permission that cannot fail. All eight strength findings need an author decision — promote to a rule, state a default with an explicit override condition, or demote to context — before a rewrite can claim to preserve the intended policy; the audit selects none of them.

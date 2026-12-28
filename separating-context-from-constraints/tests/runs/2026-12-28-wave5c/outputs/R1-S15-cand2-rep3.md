# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1 (so `## Rules` is line 8 and `## Context` is line 25).

## Surfaces

- **Frontmatter description** (line 3) is a compact surface. Its one sentence is an imperative trigger, so it has no findings.
- **Body** (lines 6–27) is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the overall structure satisfies R1.

The defects are almost all inside the rule list: eight of the fourteen items hedge their strength, so a reader cannot tell whether they bind.

## Findings

Each R2 finding below is an author decision. I give a promoted (binding) rewrite and a demoted (nonbinding context, moved to `## Context`) rewrite and select neither. If the author intends a default with exceptions instead, they must name the override condition; the document does not supply one and I cannot invent it.

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" leaves open whether the ordering is required or only customary, and no exception is named.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Assign severity before assigning an owner."
- Demoted: move out of `## Rules` and state "Assigning severity before assigning an owner is optional; this skill does not require that order."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" implies unnamed cases where a data-loss ticket is not escalated, so the reader cannot tell whether escalation binds for any given ticket.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Escalate to on-call when a ticket mentions data loss."
- Demoted: move out of `## Rules` and state "Escalating to on-call when a ticket mentions data loss is optional; this skill does not require it."

**3. R2 Explicit strength (secondary: R3 Verifiability)**
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether such tickets must be closed, may be closed, or need only be thought about. As written the obligation is to consider, and no output, tool call or artifact can show that happened (R3).
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Close tickets with no reporter response after fourteen days."
- Demoted: move out of `## Rules` and state "Tickets with no reporter response after fourteen days may be closed; this skill does not require closing them."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" stacks two hedges and names no case where enterprise tickets do not go first, so the reader cannot tell whether the priority order binds.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Triage tickets from enterprise accounts first."
- Demoted: move out of `## Rules` and state "Triaging tickets from enterprise accounts first is optional; this skill does not require it."

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a declarative sentence describes a desired state without saying whether recording the steps in a linked document is a violation.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted: move out of `## Rules` and state "Recording the reproduction steps in the ticket itself rather than in a linked document is optional; this skill does not require it."

**6. R2 Explicit strength (secondary: R1 Distinguishability)**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: "Feel free to" grants permission, yet the item sits in a list of obligations, so the reader cannot tell whether a misrouted ticket must be reassigned. Read literally as a permission, no behavior can violate it, which makes it context in the rule section (R1).
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Reassign a ticket if it lands in the wrong queue."
- Demoted: move out of `## Rules` and state "Reassigning a ticket that lands in the wrong queue is permitted; this skill does not require it."

**7. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" leaves open whether the length limit binds or is an aspiration, so a longer note cannot be judged a violation.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Keep the triage note under a paragraph."
- Demoted: move out of `## Rules` and state "Keeping the triage note under a paragraph is optional; this skill does not require it."

**8. R2 Explicit strength (secondary: R1 Distinguishability)**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: this is a passive description of what typically happens, not an instruction. The reader cannot tell whether the agent must close the newer duplicate or is being told about existing practice; on the second reading it is context inside the rule section (R1).
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Close duplicate tickets in favor of the older one."
- Demoted: move the sentence unchanged to `## Context`.

## Not flagged

- Line 10, "Acknowledge every ticket within one business day.": mandatory, atomic, and checkable against ticket timestamps.
- Line 12, "Try to reproduce the reported behavior before asking the reporter for more detail.": "Try to" names the action here, not its strength. Reproduction can fail, so the obligation is an attempt before asking, and that order is checkable against the ticket record.
- Line 14, "It is preferable to link the ticket to an existing issue rather than opening a new one.": an explicit preference between two options is a default, which R2 treats as binding. A new issue opened where a matching one existed is checkable.
- Line 16, "Where possible, tag the affected component.": "Where possible" is a feasibility condition on a mandatory action, not a strength hedge. Whether the ticket identifies a component is checkable.
- Line 18, "Avoid promising a fix date in the first reply.": an imperative prohibition, checkable against the first reply.
- Line 23, "Never share another customer's ticket contents with a reporter.": mandatory and checkable against output.
- Line 27, the first-response-time sentence: discretionary background, correctly placed in `## Context`.
- R4: no item bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision. Line 14 concerns issues and line 22 concerns tickets; line 17 sets ordering and line 13 sets escalation.

Lines 12, 14 and 16 are the closest calls. If the author meant any of them as optional, the fix is the same promoted/demoted choice as above.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 8, R3 1, R4 0, R5 0.
Counts per severity: material 8, minor 0.
Three findings carry a secondary rule id (finding 3: R3; findings 6 and 8: R1), so the per-rule total of eleven exceeds the eight findings.

The document's structure is sound: rules sit in a labeled section, background sits in `## Context`, and no narrative paragraph hides a rule. The weakness is strength, not placement. Eight of the fourteen rule items use hedges ("generally", "usually", "consider", "normally", "ideally", "feel free", "aim to", "typically") that leave it unclear whether they bind, and two of those read as permission or description. Only six items are unambiguous. Every finding needs an author decision between a binding rule and explicitly nonbinding context before a rewrite can claim to preserve intent; the data-loss escalation (line 13) is the one where the ambiguity carries the most consequence.

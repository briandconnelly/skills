# Audit: `support-triage` — separation of context from constraints

Eight findings: seven material, one minor.
The document's structure is sound (a labeled `## Rules` section and a separate `## Context` section), but half of the rule items are hedged so that a reader cannot tell whether they bind.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description** (line 3): compact surface. It is a single imperative trigger statement and has no findings.
- **Body** (lines 6–27): long-form surface. Its rules sit in a dedicated labeled section, as R1 requires.

## Findings

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" leaves the reader unable to tell whether the ordering is mandatory or optional, and names no condition under which the order may be reversed.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Severity is usually assigned before an owner; this document does not require that order."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves it unclear whether data-loss escalation is required, and names no case in which it may be skipped. This is the highest-stakes rule in the document, and as written an agent can skip escalation without violating it.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets mentioning data loss are usually escalated to on-call; this document does not require escalation."
- Default with exception (the wording suggests some binding preference is intended): "Escalate to on-call when a ticket mentions data loss, unless [author to name the exception]." The auditor cannot supply the exception.

**3. R2 Explicit strength** (secondary: R3 Verifiability)
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" could be a closure rule, a permission, or a suggestion, so its strength is ambiguous (R2). As written the only obligation is to consider, and no output, tool call, or artifact could show whether that happened (R3).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close tickets that have had no reporter response for fourteen days."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" leaves it unclear whether enterprise-first ordering binds, and names no case in which another ticket goes ahead.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Enterprise-account tickets are normally triaged first; this document does not require that order."
- Default with exception (the wording suggests some binding preference is intended): "Triage tickets from enterprise accounts first, unless [author to name the exception]."

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally", in a declarative sentence, reads as an aspiration. The reader cannot tell whether putting reproduction steps in a linked document is a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Record reproduction steps in the ticket itself, not in a linked document."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Reproduction steps are easier to use when recorded in the ticket itself; this document does not require it."

**6. R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission. Its strength is clear (optional), but no behavior can violate it, so it is a "rule" that cannot fail sitting in the rule section.
Severity: minor. The intended behavior is clear.
Suggested rewrite: move it out of `## Rules` into `## Context` or a separate `## Permissions` section, stated plainly: "A ticket that lands in the wrong queue may be reassigned." If the author actually intends an obligation ("Reassign a ticket that lands in the wrong queue"), that is a policy change the author must make. The auditor does not assume it.

**7. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: the length of the note is entirely in the writer's control, so "Aim to" only softens the rule. The reader cannot tell whether a two-paragraph note violates it.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Keep the triage note to one paragraph or less."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Short triage notes, under a paragraph, are easier to scan; this document sets no length limit."

**8. R2 Explicit strength** (secondary: R1 Distinguishability)
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: this is a passive description of what "typically" happens, not a directive. The reader cannot tell whether it tells the agent to close the newer duplicate or only describes team practice (R2). If it is description, it is context inside the rule section (R1).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close a duplicate ticket in favor of the older one."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Duplicates are typically closed in favor of the older ticket; this document does not require it."

## Considered and not flagged

Six rule items contain softening words but were not flagged. These were judgment calls, most of all line 14.

- Line 10, "Acknowledge every ticket within one business day." Mandatory and checkable against ticket timestamps.
- Line 12, "Try to reproduce the reported behavior before asking the reporter for more detail." Reproduction can fail through no fault of the triager, so "Try to" names the obligation (an attempt, made before asking) and does not hedge it. The attempt and its ordering can be checked against the ticket record.
- Line 14, "It is preferable to link the ticket to an existing issue rather than opening a new one." An explicit preference between two named options, so it is a default and counts as binding. The override is implicit: no matching issue exists. Stating it ("Link to an existing issue; open a new one only when none matches") would be clearer.
- Line 16, "Where possible, tag the affected component." "Where possible" is a feasibility condition on a mandatory rule: the rule binds whenever the component can be identified from the ticket.
- Line 18, "Avoid promising a fix date in the first reply." An imperative prohibition, checkable against the first reply.
- Line 23, "Never share another customer's ticket contents with a reporter." Mandatory and checkable.

Also not flagged:

- Line 27, the `## Context` sentence about first-response time. It is rationale, correctly kept out of `## Rules`.
- R4: every rule item states a single obligation.
- R5: no two rules prescribe incompatible outcomes for the same decision on a realistic input.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
Two findings carry a secondary rule id (finding 3: R3; finding 8: R1), so the per-rule total of ten exceeds the eight findings.

The document separates rules from background correctly at the section level, and its single context sentence is in the right place. The defect is almost entirely explicit strength: seven of the fourteen rule items use frequency or aspiration hedges ("generally", "usually", "consider", "normally", "ideally", "aim to", "typically") that leave the reader unable to tell whether the statement binds. That includes the data-loss escalation rule, where the ambiguity matters most. One further item is a permission that cannot fail and belongs outside the rule section. All seven material findings need an author decision between a binding and a nonbinding reading; the auditor has not chosen for the author.

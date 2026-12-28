# Audit: `support-triage` — separation of context from constraints

Eight findings: seven material (all R2, ambiguous strength) and one minor (R1).
Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3), compact.** "Use when triaging inbound support tickets." is an inline imperative trigger. No finding.
- **Body (lines 6–27), long-form.** It has a dedicated `## Rules` section and a separate `## Context` section, so the overall structure is sound. The findings are about individual items inside `## Rules`.

## Findings

Every R2 finding below is an author decision: the hedge does not tell me whether the statement binds, so I give a promoted (mandatory) and a demoted (nonbinding context) rewrite and select neither.
If the author instead intends a default with exceptions, they must name the exceptions; the document names none, so I have not drafted that form.

### 1. R2 Explicit strength — material

- **Location:** line 11, `## Rules` item 2.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves unclear whether the ordering is required or just the usual habit, and names no case where the reverse order is acceptable. An owner assigned before severity cannot be judged a violation.
- **Promoted:** "Assign severity before assigning an owner."
- **Demoted:** move to `## Context`: "Severity is commonly assigned before an owner; this document does not require that order."

### 2. R2 Explicit strength — material

- **Location:** line 13, `## Rules` item 4.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" admits unnamed exceptions, so a data-loss ticket that was not escalated cannot be judged a violation. This is the highest-stakes ambiguity in the document, because an agent can decline to escalate and still claim compliance.
- **Promoted:** "Escalate to on-call when a ticket mentions data loss."
- **Demoted:** move to `## Context`: "Tickets that mention data loss are often escalated to on-call; this document does not require it."

### 3. R2 Explicit strength (secondary: R3 Verifiability) — material

- **Location:** line 15, `## Rules` item 6.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" leaves unclear whether the obligation is to close the ticket, to weigh closing it, or nothing. As written, the only directed act is considering, which leaves no trace in output, tool calls, or ticket state that could be checked (R3).
- **Promoted:** "Close a ticket when the reporter has not responded for fourteen days."
- **Demoted:** move to `## Context`: "Closing a ticket after fourteen days without a reporter response is permitted; this document does not require it."

### 4. R2 Explicit strength — material

- **Location:** line 17, `## Rules` item 8.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" stacks two hedges and names no condition under which a non-enterprise ticket may go first. A reader cannot tell whether enterprise-first is a binding ordering rule or a description of typical practice.
- **Promoted:** "Triage tickets from enterprise accounts before other tickets."
- **Demoted:** move to `## Context`: "Enterprise-account tickets are commonly triaged first; this document does not require that order."

### 5. R2 Explicit strength — material

- **Location:** line 19, `## Rules` item 10.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive, non-imperative sentence reads as an aspiration. A reader cannot tell whether steps recorded only in a linked document violate the rule.
- **Promoted:** "Record the reproduction steps in the ticket itself, not in a linked document."
- **Demoted:** move to `## Context`: "Reproduction steps recorded in the ticket itself are easier to use than steps in a linked document; this document does not require either location."

### 6. R2 Explicit strength — material

- **Location:** line 21, `## Rules` item 12.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** the length limit itself is checkable against the note, but "Aim to" leaves unclear whether a longer note is a violation or an acceptable miss. Keeping a note short is fully in the writer's control, so "aim" here is a hedge rather than a description of the action.
- **Promoted:** "Keep the triage note to one paragraph or less."
- **Demoted:** move to `## Context`: "Triage notes of a paragraph or less are easier to scan; this document sets no length limit."
- **Note for the author:** "under a paragraph" literally means shorter than one paragraph. The promoted rewrite assumes one full paragraph is acceptable; adjust it if that is not the intent.

### 7. R2 Explicit strength — material

- **Location:** line 22, `## Rules` item 13.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence is descriptive ("are typically closed"), not directive, and "typically" admits unnamed exceptions. It reads equally well as an observation about what happens and as an instruction to close the newer duplicate.
- **Promoted:** "Close a duplicate ticket in favor of the older ticket."
- **Demoted:** move to `## Context`: "Duplicate tickets are often closed in favor of the older one; this document does not require it."

### 8. R1 Distinguishability — minor

- **Location:** line 20, `## Rules` item 11.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a clear permission, not an obligation. No behavior violates it, so it is a "rule" that cannot fail, sitting in the rules section. The intent is clear, which is why this is minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` (or a separate `## Permissions` section) as "Reassigning a ticket that lands in the wrong queue is permitted."
- **If the author meant a requirement,** that is a policy change for them to make, not one I can make by rewrite: "Reassign a ticket that lands in the wrong queue to the correct queue."

## Not flagged

- **Line 10,** "Acknowledge every ticket within one business day." Mandatory and checkable against ticket timestamps.
- **Line 12,** "Try to reproduce the reported behavior before asking the reporter for more detail." Reproduction can fail, so the attempt is the obligation: attempt it before asking. That is checkable against the ticket record. This is the closest call in the audit, since "try to" is a hedge elsewhere; if the author means the attempt is optional, it becomes an R2 finding like the others.
- **Line 14,** "It is preferable to link the ticket to an existing issue rather than opening a new one." A stated default (prefer linking over opening) whose override is built in: with no matching issue, a new one is opened. An imperative form ("Prefer linking…") would be cleaner, but the strength is not ambiguous.
- **Line 16,** "Where possible, tag the affected component." Mandatory with a feasibility condition. Whether the component can be identified is a checkable state of the ticket, unlike "when appropriate".
- **Line 18,** "Avoid promising a fix date in the first reply." Reads as a prohibition and is checkable against the first reply.
- **Line 23,** "Never share another customer's ticket contents with a reporter." Mandatory and checkable against output.
- **Line 27,** the first-response-time history. Discretionary context, correctly placed in `## Context`.
- **R4:** no item bundles independently checkable obligations. The "X before Y" items (lines 11, 12) are each one ordering obligation.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering and data-loss escalation govern different decisions; linking tickets to issues and closing duplicate tickets act on different objects.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 1, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
Finding 3 carries a secondary rule id (R3), so the per-rule total of nine exceeds the eight findings counted by severity.

The document's structure is right: rules sit in a labeled section, the one piece of background sits in `## Context`, and no rule is buried in prose. The defect is inside the rules section, where half of the fourteen items are hedged ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") so that a reader cannot tell whether they bind, and one item is a permission that cannot fail. Only two items (lines 10 and 23) are stated as unambiguous mandates, and four more are clear enough to follow and check. All seven R2 findings need an author decision between the promoted and demoted readings before a rewrite can claim to preserve intent; the data-loss escalation item (finding 2) is the one to settle first.

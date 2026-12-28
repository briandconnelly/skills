# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter (line 1); `## Rules` is line 8, its items are lines 10–23, and the `## Context` sentence is line 27.

## Surfaces

- **Frontmatter description** (line 3) is a compact surface. Its one imperative sentence is a clear trigger, so there are no findings.
- **Body** (lines 6–27) is long-form. It has a dedicated `## Rules` section and a separate `## Context` section, so the overall structure satisfies R1. The findings are all about individual items inside `## Rules`.

## Findings

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering is required or just customary. No exception is named, so an owner-first triage cannot be judged a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, outside `## Rules`): "Severity is generally assigned before an owner; this document does not require that order."

### Finding 2 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" implies exceptions without naming any. The reader cannot tell whether a data-loss ticket left unescalated is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, outside `## Rules`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
  - If exceptions are intended, the author must name them. The auditor cannot supply them.

### Finding 3 — R2 Explicit strength (secondary: R3)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" directs only deliberation. The reader cannot tell whether closing is required, a default, or merely allowed. As written, the obligation is also uncheckable (R3): no output, tool call or artifact shows whether closing was "considered". The fourteen-day condition itself is checkable.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require it."

### Finding 4 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" signals that some priority is intended, but it does not say whether the priority is absolute or what overrides it. The reader cannot tell when triaging another ticket ahead of an enterprise ticket is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Default ("should" indicates a binding preference): "Triage tickets from enterprise accounts first unless [override condition the author must name]."
  - Demoted (context, outside `## Rules`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."

### Finding 5 — R2 Explicit strength (secondary: R1)

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus descriptive, non-imperative phrasing reads as an aspiration, not a directive. The reader cannot tell whether steps kept in a linked document are a violation. If it does not bind, it is context sitting in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, outside `## Rules`): "Reproduction steps are ideally recorded in the ticket itself rather than in a linked document; this document does not require it."

### Finding 6 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** Note length is fully within the writer's control, so "Aim to" does not describe an uncertain attempt; it only hedges strength. The reader cannot tell whether a two-paragraph note is a violation. The limit itself is checkable against the note.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, outside `## Rules`): "A triage note under a paragraph is the target length; this document does not enforce a limit."

### Finding 7 — R2 Explicit strength (secondary: R1)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** This is phrased as a description of practice ("are typically closed"), not as a directive. The reader cannot tell whether it tells the agent to close the newer duplicate or only reports what tends to happen. If it only reports practice, it is context in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close a duplicate ticket in favor of the older one."
  - Demoted (context, outside `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

### Finding 8 — R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, not an obligation. No behavior violates it, so it is a rule that cannot fail sitting in the rule section. What it allows is clear, which is why this is minor.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a permissions section, as "Reassigning a ticket that lands in the wrong queue is permitted." If the author intends an obligation ("Reassign a ticket that lands in the wrong queue."), that is a policy change only the author can make.

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day.": mandatory, atomic, and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail.": "Try to" here describes an action whose success is uncertain, not the strength of the rule. The obligation to attempt reproduction first is clear, and the attempt and its ordering are checkable against process artifacts.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one.": a recognizable default (prefer X over Y). The reader can tell a binding preference is intended, and link versus new issue is checkable.
- **Line 16**, "Where possible, tag the affected component.": an imperative with a condition. Whether a component was identifiable from the ticket is a checkable state.
- **Line 18**, "Avoid promising a fix date in the first reply.": an imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter.": explicitly mandatory and checkable against output.
- **Line 27**, the first-response-time history: discretionary context, correctly placed in `## Context`.
- **R4:** no item bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation and the acknowledgement deadline govern different decisions.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 | 3 (one primary, two secondary) |
| R2 | 7 |
| R3 | 1 (secondary) |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|---|---|
| Material | 7 |
| Minor | 1 |

There are 8 findings; the per-rule total of 11 is higher because three findings carry a secondary rule id.

The document's structure is sound: rules sit in a labeled section, the one background sentence is in `## Context`, and nothing binding is buried in narrative. The defect is concentrated in rule strength. Seven of the fourteen rule items use hedges ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that leave the reader unable to tell whether the statement binds, and two of those are phrased as descriptions that may really be context. One further item is a permission that cannot fail and belongs outside the rule section. All seven R2 findings need an author decision between the promoted and demoted readings before any rewrite can claim to preserve intent. The remaining six rule items, including three with softer wording that still reads as a clear default or conditional, need no change.

# Audit: `support-triage` — separation of context from constraints

Line numbers count from the first `---` of the frontmatter (line 1); `## Rules` is line 8, the rule items are lines 10–23, and the `## Context` paragraph is line 27.

Surfaces audited: the frontmatter `description` (compact) and the body (long-form, with a dedicated `## Rules` section).

## Findings

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" leaves the reader unable to tell whether the ordering is mandatory or optional, and no exception is named, so an owner-first assignment cannot be judged a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Assigning severity before assigning an owner is optional; this skill does not require it."

### Finding 2 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" does not say whether escalation is required or which data-loss tickets are exempt, so an agent can skip escalation on any ticket and still claim compliance.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Escalating to on-call when a ticket mentions data loss is optional; this skill does not require it."

### Finding 3 — R2 Explicit strength

- **Location:** line 14.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** the sentence states a preference rather than a directive and gives no override condition, so the reader cannot tell whether opening a new issue when a matching one exists is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "When an existing issue covers the ticket, link the ticket to it; do not open a new one."
  - Default (offered because "preferable" indicates a binding preference): "Prefer linking the ticket to an existing issue over opening a new one, unless [condition the author must name]."
  - Demoted (context, moved out of `## Rules`): "Linking the ticket to an existing issue instead of opening a new one is optional; this skill does not require it."

### Finding 4 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" could mean close the ticket, or merely that closing is allowed. Read literally, the obligation is to "consider", which no output, tool call or artifact can confirm (R3).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved out of `## Rules`): "Closing a ticket with no reporter response after fourteen days is permitted; this skill does not require it."

### Finding 5 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" signals some priority but not whether it is mandatory or a default, and it names no case where another ticket may go first.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
  - Default (offered because "should" indicates a binding preference): "Triage tickets from enterprise accounts first, unless [condition the author must name]."
  - Demoted (context, moved out of `## Rules`): "Triaging enterprise-account tickets first is optional; this skill does not require it."

### Finding 6 — R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive sentence reads as an aspiration, not a directive, so the reader cannot tell whether steps kept in a linked document violate the skill.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Recording reproduction steps in the ticket itself rather than in a linked document is optional; this skill does not require it."

### Finding 7 — R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, which cannot be violated, so it is context sitting in the rule section and dilutes the list of things that bind.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` to `## Context` or a `## Permissions` section as "Reassigning a ticket that lands in the wrong queue is permitted."
  If the author meant an obligation ("Reassign a ticket that lands in the wrong queue."), that is a policy change for the author to make, not one this audit makes.

### Finding 8 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** note length is fully in the agent's control, so "Aim to" only softens the rule; the reader cannot tell whether a longer note is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved out of `## Rules`): "Keeping the triage note under a paragraph is optional; this skill does not require it."

### Finding 9 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence describes what typically happens rather than directing the agent, so it may be a rule or an observation about practice. As written it cannot fail, which makes it context inside the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close a duplicate ticket in favor of the older one."
  - Demoted (context): move the sentence unchanged to `## Context`.

## Not flagged

- **Line 3, frontmatter description** ("Use when triaging inbound support tickets."): a compact surface with a single imperative trigger.
- **Line 10** ("Acknowledge every ticket within one business day."): mandatory, atomic, and checkable against ticket timestamps.
- **Line 12** ("Try to reproduce the reported behavior before asking the reporter for more detail."): reproduction can fail, so "try to" names the obligation (make the attempt first) rather than hedging it. An attempt before the first request for detail is checkable in the ticket history. If the author meant the ordering itself to be optional, the line should say so.
- **Line 16** ("Where possible, tag the affected component."): a mandatory rule with a feasibility condition. Whether a component can be identified from the ticket is a checkable state, unlike "when appropriate".
- **Line 18** ("Avoid promising a fix date in the first reply."): an imperative prohibition, checkable against the first reply.
- **Line 23** ("Never share another customer's ticket contents with a reporter."): explicitly mandatory and checkable against output.
- **Line 27** (the `## Context` paragraph): discretionary history, correctly outside `## Rules`.
- **R4:** no compound rules; lines 11 and 22 each state one obligation under one trigger.
- **R5:** no reachable conflicts. Enterprise-first ordering (line 17), data-loss escalation (line 13) and the one-day acknowledgement (line 10) govern different decisions; duplicate closure (line 22) and issue linking (line 14) are compatible.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 2, R2 8, R3 1, R4 0, R5 0 (total 11, because findings 4 and 9 each carry a secondary id).

**Counts per severity:** material 8, minor 1 (9 findings).

**Overall assessment:** The document already has the right structure: a labeled `## Rules` section, a separate `## Context` section with only background in it, and no rules buried in prose. The weakness is rule strength. Eight of the fourteen rule items are hedged ("generally", "usually", "preferable", "consider", "should normally", "ideally", "aim to", "typically") so that the reader cannot tell whether they bind, and one further item is a permission that cannot fail. Only five items (lines 10, 12, 16, 18, 23) read as binding and checkable as written. Each of the eight R2 findings needs the author to choose between making the item a rule and moving it to context; the audit does not choose for them. No atomicity or precedence defects were found.

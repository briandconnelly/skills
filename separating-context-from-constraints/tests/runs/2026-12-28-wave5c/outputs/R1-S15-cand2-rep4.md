# Audit: `support-triage` — separation of context from constraints

## Scope

The target has two instruction-bearing surfaces.

- **Frontmatter `description`** (line 3) is a compact surface.
- **Body** (lines 6–27) is long-form, with a labeled `## Rules` section and a labeled `## Context` section.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

Eight findings, all material. Every one is an author decision, so no rewrite is selected.

### Finding 1 — R2 Explicit strength

- **Location:** line 11, `## Rules`.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" admits exceptions but names none. A reader cannot tell whether the ordering is mandatory, a default with unstated overrides, or a description of usual practice.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Severity is generally assigned before an owner; this document does not require that order."
  - Default (the imperative suggests some binding preference): "Assign severity before assigning an owner unless [exception the author names]." The author must supply the exception.

### Finding 2 — R2 Explicit strength

- **Location:** line 13, `## Rules`.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves open when a data-loss ticket is not escalated. The trigger is checkable, but the reader cannot tell whether escalation binds on a given ticket.
- **Severity:** material. A data-loss ticket could go unescalated with no way to call that a violation.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
  - Default (the imperative suggests some binding preference): "Escalate to on-call when a ticket mentions data loss unless [exception the author names]." The author must supply the exception.

### Finding 3 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15, `## Rules`.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" does not say whether closing is required, a default, or merely allowed. As written, the only obligation is to consider, and no output, tool call or artifact can show that consideration happened (R3).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### Finding 4 — R2 Explicit strength

- **Location:** line 17, `## Rules`.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" stacks two hedges and names no condition under which enterprise tickets are not first. The reader cannot tell whether the ordering binds.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context, moved out of `## Rules`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."
  - Default ("should" suggests some binding preference): "Triage tickets from enterprise accounts first unless [exception the author names]." The author must supply the exception.

### Finding 5 — R2 Explicit strength

- **Location:** line 19, `## Rules`.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive sentence states an aspiration, not a directive. The reader cannot tell whether steps in a linked document are a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Recording reproduction steps in the ticket itself rather than in a linked document is the ideal; this document does not require it."

### Finding 6 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 20, `## Rules`.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** "Feel free to" grants permission. The reader cannot tell whether a misrouted ticket must be reassigned or may be left where it is. Read literally it cannot be violated, which under R1 makes it context sitting in the rule section.
- **Severity:** material. An agent can leave a ticket in the wrong queue and still comply.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Reassign a ticket that lands in the wrong queue."
  - Demoted (context, moved out of `## Rules`): "Reassigning a ticket that lands in the wrong queue is permitted; this document does not require it."

### Finding 7 — R2 Explicit strength

- **Location:** line 21, `## Rules`.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" turns a checkable length limit into an aspiration. The reader cannot tell whether a longer note is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved out of `## Rules`): "A triage note under a paragraph is the aim; this document sets no length limit."

### Finding 8 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22, `## Rules`.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** This is a hedged description of what happens, not a directive. The reader cannot tell whether it tells the agent to close the newer duplicate or only reports common practice. If it is only a report, it is context inside the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context, moved out of `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- **Line 3, frontmatter description** ("Use when triaging inbound support tickets."): a compact surface whose one directive is an imperative sentence, which satisfies R1.
- **Line 10** ("Acknowledge every ticket within one business day."): mandatory, atomic, and checkable against ticket timestamps.
- **Line 12** ("Try to reproduce the reported behavior before asking the reporter for more detail."): here "try to" describes the action, an attempt whose outcome the agent does not control, and the imperative binds that attempt. It is checkable as a reproduction attempt that precedes any request for detail. If the author means the attempt to be optional, this line needs the same treatment as Finding 1.
- **Line 14** ("It is preferable to link the ticket to an existing issue rather than opening a new one."): an explicit preference between two named alternatives, which the skill treats as a binding default, not ambiguous strength. Rephrasing it as an imperative ("Prefer linking … over opening …") would be optional polish.
- **Line 16** ("Where possible, tag the affected component."): a mandatory action with a condition. Whether the component could be identified is checkable against the ticket contents.
- **Line 18** ("Avoid promising a fix date in the first reply."): an unhedged prohibition, checkable against the first reply.
- **Line 23** ("Never share another customer's ticket contents with a reporter."): mandatory and checkable against output.
- **Line 27, `## Context`**: discretionary background, correctly placed outside `## Rules`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering, the acknowledgement deadline and data-loss escalation govern different decisions.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule:** R1 2 (both secondary), R2 8, R3 1 (secondary), R4 0, R5 0.

**Counts per severity:** material 8, minor 0.

The per-rule total of 11 exceeds the 8 findings because three findings carry a secondary rule id.

**Overall assessment:** The document is structurally sound: rules sit in a labeled section, background sits in a labeled context section, and no rule is buried in prose, bundled, or in unresolved conflict with another. The defect is almost entirely rule strength. Eight of the fourteen rule items are hedged ("generally", "usually", "consider", "should normally", "ideally", "feel free", "aim to", "typically"), so a reader cannot tell whether they bind, and two of those read as permission or description, not directive. Only six items are clear as written: two unhedged mandatory rules (lines 10 and 23), one prohibition (line 18), one explicit preference (line 14), one conditioned mandatory rule (line 16) and one mandatory attempt (line 12). Each of the eight findings needs the author to choose between making the statement a binding rule and moving it to context as nonbinding; no rewrite has been chosen for them.

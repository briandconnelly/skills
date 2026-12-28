# Audit: `support-triage` — separation of context from constraints

Eight findings: seven material, one minor.
Line numbers count from the opening `---` of the frontmatter as line 1.

The target has two instruction-bearing surfaces.
The frontmatter description is compact and has no findings.
The body is long-form; it has a labeled `## Rules` section (lines 10–23) and a `## Context` section (line 27).

## Findings

### Finding 1: R2 Explicit strength

- **Location:** line 11, `## Rules`.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" says exceptions exist but names none, so a reader cannot tell whether the ordering is mandatory or optional.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Assigning severity before assigning an owner is optional; this skill does not enforce the order."
  - If a default with exceptions is intended, the author must name the exceptions: "Assign severity before assigning an owner unless [author-supplied condition]."

### Finding 2: R2 Explicit strength

- **Location:** line 13, `## Rules`.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it open whether a data-loss mention must trigger escalation or whether the agent may skip it, and no skip condition is given.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Escalating to on-call when a ticket mentions data loss is optional; this skill does not enforce it."
  - If a default with exceptions is intended, the author must name them: "Escalate to on-call when a ticket mentions data loss unless [author-supplied condition]."

### Finding 3: R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15, `## Rules`.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" does not say whether closing is required, a default, or only permitted. As written, the only obligation is to consider, which leaves nothing in output, tool calls, or the ticket to check (R3).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this skill does not require it."

### Finding 4: R2 Explicit strength

- **Location:** line 17, `## Rules`.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" implies unnamed exceptions, so a reader cannot tell whether enterprise-first ordering binds on a given queue.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context, moved out of `## Rules`): "Triaging tickets from enterprise accounts first is optional; this skill does not enforce the order."
  - If a default with exceptions is intended, the author must name them: "Triage tickets from enterprise accounts first unless [author-supplied condition]."

### Finding 5: R2 Explicit strength

- **Location:** line 19, `## Rules`.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a passive description with no actor reads as an aspiration, so a reader cannot tell whether putting the steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Recording the reproduction steps in the ticket itself rather than in a linked document is ideal but not required."
  - Default (the wording indicates a preference): "Prefer recording the reproduction steps in the ticket itself over a linked document."

### Finding 6: R1 Distinguishability

- **Location:** line 20, `## Rules`.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, so it cannot be violated; a "rule" that cannot fail is context sitting in the rule section.
- **Severity:** minor. The intended behavior (reassignment is allowed) is clear.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a `## Permissions` section: "A ticket that lands in the wrong queue may be reassigned."
  If the author meant a requirement, that is a policy change for them to make ("Reassign a ticket that lands in the wrong queue."); the current text does not say so.

### Finding 7: R2 Explicit strength

- **Location:** line 21, `## Rules`.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves it unclear whether the length limit is a hard cap or an aspiration, so a longer note cannot be judged a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved out of `## Rules`): "A triage note under a paragraph is the target length; this skill does not enforce it."

### Finding 8: R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22, `## Rules`.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence describes what typically happens and does not direct the agent to do it, so it is unclear whether it binds. If it is only a description, it is context inside the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context): move the sentence unchanged to `## Context`.

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." A compact surface with an inline imperative trigger.
- **Line 10**, "Acknowledge every ticket within one business day." Mandatory, atomic, and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." Here "try to" names the action, not the strength: reproduction can fail, so the obligation is the attempt, and it comes before asking the reporter. The attempt and its ordering are checkable against the ticket record.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." A stated preference between two named alternatives is a default, which is a binding rule. Its condition is built in: it applies when an existing issue covers the ticket.
- **Line 16**, "Where possible, tag the affected component." The tagging is unhedged; "where possible" is a condition that can be checked against whether the ticket identifies a component.
- **Line 18**, "Avoid promising a fix date in the first reply." An unhedged prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Mandatory and checkable against replies.
- **Line 27**, the first-response-time history. Discretionary context, correctly placed under `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering and data-loss escalation govern different decisions (queue order and escalation).

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
Two findings carry a secondary rule id (Finding 3: R3; Finding 8: R1), so the per-rule total of ten exceeds the eight findings.

The document's structure is sound: rules sit in a labeled section and the one piece of history sits in `## Context`.
The defect is within the rule section, where half of the fourteen items use hedges ("generally", "usually", "consider", "normally", "ideally", "aim to", "typically") that leave their strength undecidable, and one item is a permission that cannot fail.
The seven strength findings each need an author decision, because picking mandatory or optional on the author's behalf would change policy.
The most consequential is the data-loss escalation rule on line 13.
Five items are clean as written (lines 10, 12, 16, 18, 23), and line 14 is a legitimate default.

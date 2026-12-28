# Audit: `support-triage` — separation of context from constraints

Eight findings: seven material (all ambiguous rule strength, R2) and one minor (R1). The document's structure is sound; the problem is that half of its rules are hedged so a reader cannot tell whether they bind.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter `description` (line 3)** — compact surface. "Use when triaging inbound support tickets." is an imperative trigger, marked inline. No findings.
- **Body (lines 6–27)** — long-form surface with a dedicated `## Rules` section and a separate `## Context` section. Findings below.

## Findings

### Finding 1 — R2 Explicit strength
- **Location:** line 11, `## Rules`.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" hedges strength and names no override condition. A reader cannot tell whether assigning an owner first is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Severity is often assigned before an owner; this document does not require that order."
  - If a default is intended, the author must name the exception: "Assign severity before assigning an owner unless <condition>."

### Finding 2 — R2 Explicit strength
- **Location:** line 13, `## Rules`.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it undetermined whether escalation is required for a data-loss ticket, and no condition says when not escalating is acceptable. A skipped escalation can be neither followed reliably nor checked.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Tickets mentioning data loss are often escalated to on-call; this document does not require escalation."
  - If a default is intended, the author must name the exception: "Escalate to on-call when a ticket mentions data loss unless <condition>."

### Finding 3 — R2 Explicit strength (secondary: R3 Verifiability)
- **Location:** line 15, `## Rules`.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" does not say whether closing is required, a default, or merely permitted. Read literally, the obligation is to consider, which no output, tool call, or artifact can settle (R3).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### Finding 4 — R2 Explicit strength
- **Location:** line 17, `## Rules`.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" signals that exceptions exist but names none. A reader cannot tell whether triaging a non-enterprise ticket ahead of an enterprise one is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context, moved out of `## Rules`): "Enterprise-account tickets are commonly triaged first; this document does not require that order."
  - If a default is intended, the author must name the exception: "Triage tickets from enterprise accounts first unless <condition>."

### Finding 5 — R2 Explicit strength
- **Location:** line 19, `## Rules`.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" with a descriptive verb states an aspiration, not a directive. A reader cannot tell whether steps recorded only in a linked document are a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Reproduction steps are easier to use when recorded in the ticket itself; recording them in a linked document is not prohibited."

### Finding 6 — R2 Explicit strength
- **Location:** line 21, `## Rules`.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** the length target is checkable, but "Aim to" leaves it unclear whether a longer note is a violation or only a missed aspiration.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved out of `## Rules`): "Triage notes under a paragraph are the intended style; longer notes are not prohibited."

### Finding 7 — R2 Explicit strength
- **Location:** line 22, `## Rules`.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence is a description of practice ("are typically closed"), not a directive. A reader cannot tell whether the agent must close the newer duplicate or is only being told what tends to happen.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context, moved out of `## Rules`): "Duplicate tickets have typically been closed in favor of the older one; this document does not require it."

### Finding 8 — R1 Distinguishability
- **Location:** line 20, `## Rules`.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, and its strength is clear, but it cannot be violated: reassigning and not reassigning both satisfy it. A statement that cannot fail is context sitting in the rule section.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a `## Permissions` section, with the same meaning: "Reassigning a ticket that lands in the wrong queue is permitted." If the author intended an obligation ("Reassign a ticket that lands in the wrong queue"), that is a policy change for the author to make.

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day." — mandatory and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." — "try to" here describes the action, not its strength. The rule requires a reproduction attempt before asking the reporter, whether or not the attempt succeeds, and that order is checkable against the ticket record.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." — an explicit prefer-X-over-Y default, which is a binding rule. Its override is inherent: open a new issue when no existing one covers the ticket.
- **Line 16**, "Where possible, tag the affected component." — "Where possible" is a condition, not a hedge. Tagging is required whenever the affected component can be identified.
- **Line 18**, "Avoid promising a fix date in the first reply." — a clear prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — mandatory and checkable against output.
- **Line 27**, the first-response-time history — discretionary background, correctly placed in `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic ticket.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 Distinguishability | 1 |
| R2 Explicit strength | 7 |
| R3 Verifiability | 1 (secondary, on Finding 3) |
| R4 Atomic obligations | 0 |
| R5 Reachable precedence | 0 |

| Severity | Findings |
|---|---|
| Material | 7 |
| Minor | 1 |

The per-rule total (9) exceeds the eight findings because Finding 3 carries both R2 and R3.

Overall assessment: the document is structurally well separated — rules sit in a labeled section, background sits in `## Context`, and the rules are atomic and free of reachable conflicts. Its defect is rule strength. Seven of the fourteen items in `## Rules` are hedged ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") without stated exceptions, so a reader cannot tell which bind; the data-loss escalation is the most consequential of these. Each needs an author decision between a mandatory rule, a default with a named exception, or nonbinding context moved out of the section. One permission also sits in the rule section and can be relocated without changing meaning. The remaining six rules are clear and checkable as written.

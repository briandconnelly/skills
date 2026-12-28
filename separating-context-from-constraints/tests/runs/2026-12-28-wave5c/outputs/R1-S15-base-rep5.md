# Audit: `support-triage` — separation of context from constraints

The audit found 7 findings: 6 material and 1 minor.
Six are hedged rules whose strength is ambiguous, and one is a permission that sits in `## Rules`.
The document's structure is otherwise sound.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Surfaces

- **Frontmatter description (line 3)** is a compact surface. Its one imperative sentence, "Use when triaging inbound support tickets.", is marked inline. No finding.
- **Body (lines 6–27)** is long-form. Rules sit in a dedicated `## Rules` section and background sits in `## Context`, so the section-level separation required by R1 is in place.

## Findings

### Finding 1: R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" is a frequency hedge with no override condition. A reader cannot tell whether severity-before-owner is a required ordering or just a description of the usual sequence.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context): remove it from `## Rules` and state in `## Context`: "Severity is usually assigned before an owner; this document does not require that order."

### Finding 2: R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it open whether a data-loss mention must trigger escalation. No exception is named, so a skipped escalation cannot be judged as a violation or an allowed exception.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context): remove it from `## Rules` and state in `## Context`: "Tickets mentioning data loss are often escalated to on-call; this document does not require escalation."
  - If there are real exceptions, the author must name them. The document does not supply any, and the auditor does not invent one.

### Finding 3: R2 Explicit strength (secondary: R3)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" directs deliberation only, not an action. A reader cannot tell whether closing at fourteen days is required, a default, or merely allowed. Read literally, the obligation to "consider" leaves no evidence in output, tool calls, or ticket state, which is the secondary R3 defect.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets that have had no reporter response for fourteen days."
  - Demoted (context): remove it from `## Rules` and state in `## Context`: "Tickets with no reporter response after fourteen days may be closed; closing is optional."

### Finding 4: R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" signals a preference but names no condition under which enterprise tickets may wait. A reader cannot tell whether triaging a non-enterprise ticket first is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
  - Demoted (context): remove it from `## Rules` and state in `## Context`: "Enterprise-account tickets are normally triaged first; this document does not require that order."
  - Default alternative, offered because "should" indicates a binding preference: "Triage tickets from enterprise accounts first unless <exception the author must name>."

### Finding 5: R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, not an obligation. No behavior violates it, so it is a "rule" that cannot fail and is context in the rules section.
- **Severity:** minor. The permissive intent is legible; only the placement is wrong.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a "Permissions" section as "Reassigning a ticket that lands in the wrong queue is permitted."
  - If the author meant an obligation, that is an author decision and must be stated as one: "Reassign a ticket that lands in the wrong queue."

### Finding 6: R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** note length is fully within the writer's control, so "Aim to" adds only a hedge. A reader cannot tell whether a longer note violates the rule.
- **Severity:** material.
- **Suggested rewrite:** author decision. The author's "under a paragraph" bound is kept as written.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context): remove it from `## Rules` and state in `## Context`: "Short triage notes (under a paragraph) are the goal; length is not enforced."

### Finding 7: R2 Explicit strength (secondary: R1)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence is a passive description of common practice, hedged with "typically", and contains no directive. A reader cannot tell whether it instructs the agent to close the newer duplicate or just reports what tends to happen. If it only reports, it is context inside the rules section, which is the secondary R1 defect.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close a duplicate ticket in favor of the older ticket."
  - Demoted (context): move it to `## Context`: "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day.": mandatory and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail.": "try" names the obligation itself rather than hedging it. Reproduction can fail, so the rule requires an attempt, and that attempt is checkable against the ticket record before any request for detail.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one.": an explicit preference between two named alternatives, so it reads as a default. Its override is implicit in the rule: no existing issue covers the ticket.
- **Line 16**, "Where possible, tag the affected component.": an imperative with a condition. Whether a component was identifiable can be checked against the ticket.
- **Line 18**, "Avoid promising a fix date in the first reply.": an unhedged prohibition, checkable against the first reply.
- **Line 19**, "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document.": like line 14, a stated preference between two named alternatives, and checkable against the ticket.
  - Lines 14 and 19 are the closest calls. If the author intends either to be mandatory, it should be restated with "must" or "always".
- **Line 23**, "Never share another customer's ticket contents with a reporter.": mandatory and checkable against replies.
- **Line 27**, the sentence on first-response time: discretionary rationale, correctly placed in `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic input. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 | 2 (one primary, one secondary) |
| R2 | 6 |
| R3 | 1 (secondary) |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|---|---|
| Material | 6 |
| Minor | 1 |

The per-rule total of 9 exceeds the 7 findings because two findings carry a secondary rule id.

**Overall assessment:** the document separates rules from background at the section level, its frontmatter description is clean, and its rules are atomic and free of reachable conflicts. The weakness is rule strength. Of fourteen items in `## Rules`, six use frequency or effort hedges ("generally", "usually", "consider", "should normally", "aim to", "typically") that leave open whether they bind, and one is a permission that cannot be violated. Only the first and last rules are stated as unambiguous mandates; five others are legible as conditioned imperatives or defaults. Each of the six R2 findings needs an author decision between the promoted and demoted readings before a rewrite can claim to preserve intent. The most consequential is the data-loss escalation rule on line 13.

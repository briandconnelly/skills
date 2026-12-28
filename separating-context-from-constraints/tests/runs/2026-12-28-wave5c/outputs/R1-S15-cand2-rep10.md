# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter (line 1); `## Rules` is line 8 and its items run from line 10 to line 23.

## Surfaces

- **Frontmatter description** (line 3) is a compact surface. "Use when triaging inbound support tickets." is a single imperative sentence, so it has no findings.
- **Body** (lines 6–27) is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the top-level structure satisfies R1. The findings are all about individual items inside `## Rules`.

## Findings

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" signals unstated exceptions without naming them. A reader cannot tell whether the severity-then-owner order binds on any given ticket, so a violation cannot be distinguished from a permitted exception.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context): remove it from `## Rules` and state under `## Context`: "Severity is generally assigned before an owner; this document does not require that order."

### Finding 2 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it open whether a data-loss ticket must be escalated or whether escalation is left to the triager. No condition is given for when not to escalate, so skipping an escalation can never be shown to be a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
  - If a default with exceptions is intended: "Escalate to on-call when a ticket mentions data loss, unless <condition the author names>." The auditor cannot supply the condition.

### Finding 3 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" directs only deliberation. The reader cannot tell whether closing at fourteen days is required, a default, or merely allowed. As written, the obligation is also uncheckable (R3): "considering" leaves no output, tool call, or ticket state that would show it was done or not done.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### Finding 4 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" stacks a soft modal on a frequency hedge. The reader cannot tell whether enterprise-first is a binding ordering, and no circumstance is named in which another ticket may go ahead of an enterprise one.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets from enterprise accounts are normally triaged first; this document does not require that order."
  - If a default with exceptions is intended ("should" suggests some binding preference): "Triage tickets from enterprise accounts first, unless <condition the author names>." The auditor cannot supply the condition.

### Finding 5 — R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive passive states an aspiration, not an instruction. The reader cannot tell whether putting the steps in a linked document is a violation or an acceptable non-ideal outcome.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context): remove it from `## Rules` and state under `## Context`: "Reproduction steps are ideally recorded in the ticket itself rather than in a linked document; this document does not require it."

### Finding 6 — R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, not an obligation. No behavior violates it: reassigning and not reassigning both comply. Under R1, a "rule" that cannot fail is context in disguise and does not belong in the rule section. Its strength is not ambiguous (it plainly does not bind), so the defect is placement only.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` (or a "Permissions" section) as: "Triagers may reassign a ticket that lands in the wrong queue."
  - If the author in fact means an obligation, that is a policy change the auditor cannot make. The author would write it in `## Rules` as: "Reassign a ticket that lands in the wrong queue."

### Finding 7 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" makes it unclear whether the length limit binds. A longer note could be a violation or a tolerated miss. The limit itself ("under a paragraph") can be checked against the note, so only the strength is at issue.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context): remove it from `## Rules` and state under `## Context`: "A triage note under a paragraph is the aim; this document does not enforce a length limit."

### Finding 8 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence is phrased as a description of what usually happens, with a frequency hedge, not as a directive. The reader cannot tell whether it instructs the agent to close the newer duplicate or just reports common practice. If it is only a report, it is context sitting in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close a duplicate ticket in favor of the older one."
  - Demoted (context): move it unchanged to `## Context` and add: "This document does not require it."

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day." Mandatory, atomic, and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." "Try to" here is not a strength hedge. Reproduction can fail, so the obligation is the attempt, and the rule fixes its order relative to asking the reporter. Both are checkable against the ticket record. If the author means the attempt itself is optional, the item needs the same promoted/demoted treatment as the findings above.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." This is a stated preference between two named alternatives, which is a default, and defaults are binding rules. Its strength class is clear. The phrasing is impersonal, though; "Prefer linking the ticket to an existing issue over opening a new one" would say the same thing as a directive.
- **Line 16**, "Where possible, tag the affected component." This is a directive with a feasibility condition. Whether a component could be identified can be checked against the ticket content.
- **Line 18**, "Avoid promising a fix date in the first reply." This is a prohibition on a yes-or-no event, checkable against the first reply. "Do not promise…" would be crisper, but the strength is not in doubt.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Mandatory and checkable against output.
- **Line 27**, the sentence on first-response time. It is discretionary background, correctly placed under `## Context`.
- **R4:** no item bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic ticket.

## Safety note

None. The document contains no instructions aimed at the auditor.

## Summary

| Rule | Findings carrying it |
|---|---|
| R1 | 2 (finding 6 primary; finding 8 secondary) |
| R2 | 7 (findings 1, 2, 3, 4, 5, 7, 8) |
| R3 | 1 (finding 3 secondary) |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
|---|---|
| Material | 7 (findings 1, 2, 3, 4, 5, 7, 8) |
| Minor | 1 (finding 6) |

There are 8 findings; the per-rule total is 10 because two findings carry a secondary rule id.

The document's structure is sound: rules sit in a dedicated section, background sits in its own section, and nothing is buried in narrative. The weakness is rule strength. Of fourteen rule items, seven carry a hedge ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that leaves it unclear whether they bind, and one is a pure permission that cannot be violated. Only six items read as clear directives: two firm mandates (lines 10 and 23), a prohibition (line 18), an attempt-and-order rule (line 12), a stated preference (line 14), and a conditioned directive (line 16). All seven material findings need an author decision between a mandatory reading and a nonbinding one, and the auditor has not chosen for the author. The highest-stakes one is the data-loss escalation on line 13.
